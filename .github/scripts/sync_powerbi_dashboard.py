"""Keep the Power BI dashboard spotlight in README.md in step with the project's latest build.

Reads from github.com/<owner>/fresh-meat-powerbi-dashboard:
  - docs/kpis.json                      headline numbers written by the project's build
  - powerbi/*.SemanticModel tables      to count tables and DAX measures
  - powerbi/*.Report pages              to count report pages
  - last commit of the summary image    so the README image refreshes when it changes

Then rewrites two things in README.md and nothing else:
  - the block between POWERBI-DASHBOARD:START and END
  - the dashboard row of the "Featured projects" table

If anything is missing or looks wrong it exits with an error and leaves README.md untouched.
Standard library only.
"""

import json
import os
import re
import sys
import urllib.parse
import urllib.request

OWNER = os.environ.get("GH_USER", "Rajdeep-Sutariya")
REPO = os.environ.get("DASHBOARD_REPO", "fresh-meat-powerbi-dashboard")
BRANCH = os.environ.get("DASHBOARD_BRANCH", "main")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
README = os.environ.get("README_PATH", "README.md")

START = "<!-- POWERBI-DASHBOARD:START -->"
END = "<!-- POWERBI-DASHBOARD:END -->"
IMAGE_PATH = "docs/img/summary-card.png"

REPO_URL = f"https://github.com/{OWNER}/{REPO}"
LIVE_URL = f"https://{OWNER.lower()}.github.io/{REPO}/"
RAW = f"https://raw.githubusercontent.com/{OWNER}/{REPO}/{BRANCH}"
API = f"https://api.github.com/repos/{OWNER}/{REPO}"


def get(url, raw=False):
    req = urllib.request.Request(url, headers={"User-Agent": "profile-sync"})
    if not raw:
        req.add_header("Accept", "application/vnd.github+json")
        if TOKEN:
            req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = resp.read().decode("utf-8")
    return body if raw else json.loads(body)


def model_stats():
    tree = get(f"{API}/git/trees/{BRANCH}?recursive=1")
    if tree.get("truncated"):
        sys.exit("Repository tree was truncated; cannot count model files safely.")
    paths = [t["path"] for t in tree["tree"] if t["type"] == "blob"]

    tables = [p for p in paths if re.fullmatch(r"powerbi/[^/]+\.SemanticModel/definition/tables/[^/]+\.tmdl", p)]
    pages = [p for p in paths if re.fullmatch(r"powerbi/[^/]+\.Report/definition/pages/[^/]+/page\.json", p)]

    measures = 0
    for p in tables:
        text = get(f"{RAW}/{urllib.parse.quote(p)}", raw=True)
        measures += len(re.findall(r"^\s*measure\s", text, flags=re.MULTILINE))

    return {"tables": len(tables), "pages": len(pages), "measures": measures}


def image_version():
    commits = get(f"{API}/commits?path={IMAGE_PATH}&sha={BRANCH}&per_page=1")
    if not commits:
        sys.exit(f"{IMAGE_PATH} has no commits in {REPO}.")
    return commits[0]["sha"][:7]


def load_kpis():
    k = json.loads(get(f"{RAW}/docs/kpis.json", raw=True))
    h, t = k["history"], k["holdout_13_weeks"]
    lo, hi = h["weekday_shrink_pct_of_received_range"]
    return {
        "stores": h["stores"],
        "products": h["products"],
        "weeks": round(h["days"] / 7),
        "sat_shrink": h["saturday_shrink_pct_of_received"],
        "wk_lo": lo,
        "wk_hi": hi,
        "shrink": t["shrink_cost_change_pct"],
        "markdown": t["markdown_change_pct"],
        "gp": t["gross_profit_change_pct"],
        "sales": t["net_sales_change_pct"],
        "oos_before": t["stockout_rate_pct"][0],
        "oos_after": t["stockout_rate_pct"][1],
    }


def pct(x, signed=True):
    """-42.7 -> '−42.7%', 0.4 -> '+0.4%' (true minus sign, one decimal)."""
    s = f"{abs(x):.1f}%"
    if not signed:
        return s
    return ("−" if x < 0 else "+") + s


def sanity_check(k, m):
    problems = []
    if not (m["tables"] and m["measures"] and m["pages"]):
        problems.append(f"empty model counts {m}")
    if not k["shrink"] < 0:
        problems.append("shrink change is not a reduction")
    if not 0 < k["sat_shrink"] < 100:
        problems.append("Saturday shrink % out of range")
    if problems:
        sys.exit("Refusing to update README: " + "; ".join(problems))


def build_block(k, m, img):
    image = f"{RAW}/{IMAGE_PATH}?v={img}"
    alt = (
        "Dashboard summary: the Saturday truck causes most of the meat waste; "
        "a forecast-based plan cuts shrink in a 13-week test"
    )
    live = (
        f"**[Try the interactive dashboard]({LIVE_URL})**: pick a store and see where its meat waste "
        "comes from and what to order next. No sign-in needed."
    )
    question = (
        "**Business question:** where does a grocery meat department lose money, "
        "and how much would a better delivery plan save?"
    )
    finding = (
        f"- **Finding:** {pct(k['sat_shrink'], False)} of packs from the Saturday truck "
        f"were written off, against {k['wk_lo']:.1f}–{k['wk_hi']:.1f}% on other days."
    )
    test = (
        f"- **13-week test of a forecast-based plan:** shrink {pct(k['shrink'])}, "
        f"markdowns {pct(k['markdown'])}, gross profit {pct(k['gp'])}, sales {pct(k['sales'])}. "
        "The report shows the trade-off on the same page: empty-shelf days "
        f"{k['oos_before']:.1f}% → {k['oos_after']:.1f}%."
    )
    built = (
        f"- **Built with:** Power BI, DAX ({m['measures']} measures), Power Query, "
        f"a star-schema model ({m['tables']} tables), {m['pages']} report pages, "
        "and GitHub Actions that check every total and validate the report files."
    )
    data = (
        f"- **Data:** simulated sales for {k['stores']} stores and {k['products']} products "
        f"over {k['weeks']} weeks, priced with real Canadian shelf prices."
    )
    links = f"[Live dashboard]({LIVE_URL}) · [Open the project]({REPO_URL}) · [See the report]({REPO_URL}#the-dashboard)"
    return "\n".join([
        START,
        "### Spotlight: Fresh Meat Power BI Dashboard",
        "",
        live,
        "",
        f'<a href="{LIVE_URL}"><img src="{image}" width="720" alt="{alt}"></a>',
        "",
        question,
        "",
        finding,
        test,
        built,
        data,
        "",
        links,
        "",
        "<sub>This section updates itself from the project's latest build.</sub>",
        END,
    ])


def build_row(k, m):
    return (
        f"| [Fresh Meat Power BI Dashboard]({REPO_URL}) ([live dashboard]({LIVE_URL})) "
        "| Where does a meat department lose money, and what would a better delivery plan save? "
        "| Power BI, DAX, Power Query, GitHub Actions "
        f"| {m['pages']}-page report, {m['measures']} DAX measures; Saturday truck drives most waste; "
        f"plan cuts shrink {pct(abs(k['shrink']), False)} in a 13-week test |"
    )


def update_readme(text, block, row):
    # 1. Spotlight block: replace if present, else insert before "### What I do".
    if START in text and END in text:
        text = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.DOTALL)
    elif "### What I do" in text:
        text = text.replace("### What I do", block + "\n\n### What I do", 1)
    else:
        sys.exit("Could not find where to place the spotlight block.")

    # 2. Featured table row: replace the existing row, else add it as the first row.
    lines = text.split("\n")
    row_idx = next((i for i, l in enumerate(lines) if l.startswith(f"| [Fresh Meat Power BI Dashboard]({REPO_URL})")), None)
    if row_idx is not None:
        lines[row_idx] = row
    else:
        try:
            head = lines.index("### Featured projects")
        except ValueError:
            sys.exit("Could not find the Featured projects table.")
        sep = next(i for i in range(head, len(lines)) if lines[i].startswith("|---"))
        lines.insert(sep + 1, row)
    return "\n".join(lines)


def main():
    k = load_kpis()
    m = model_stats()
    sanity_check(k, m)
    img = image_version()

    with open(README, encoding="utf-8") as f:
        old = f.read()
    new = update_readme(old, build_block(k, m, img), build_row(k, m))

    if new == old:
        print("README already up to date.")
        return
    with open(README, "w", encoding="utf-8") as f:
        f.write(new)
    print(f"README updated: {m['pages']} pages, {m['tables']} tables, {m['measures']} measures, image {img}.")


if __name__ == "__main__":
    main()
