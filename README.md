## Rajdeep Sutariya — Data & Business Analyst · Machine Learning

I spent 5 years in store operations at a large national grocery retailer, working on replenishment, shrink and markdowns.
Now I turn that kind of data into SQL reports, forecasts and machine learning models that tell managers what to order, cut or fix. Next goal: data science and AI engineering.

**Open to:** Data Scientist · Data Engineer · Data Analyst · Business Analyst · BI Analyst roles in Halifax or remote (Canada)

### Spotlight: Refund Fraud Intelligence

**[Try the interactive dashboard](https://rajdeep-sutariya.github.io/refund-fraud-intelligence/)**: set your own review costs and see how much refund abuse you would stop. No sign-in needed.

<a href="https://rajdeep-sutariya.github.io/refund-fraud-intelligence/"><img src="https://raw.githubusercontent.com/Rajdeep-Sutariya/refund-fraud-intelligence/main/docs/img/dashboard.png" width="720" alt="Interactive dashboard: three sliders set claims reviewed per week, review cost and goodwill cost, and the page shows the net savings"></a>

**Business question:** which "missing", "expired" or "broken" refund claims are false, and how do you stop them without punishing honest customers?

- **Savings:** reviewing the riskiest claims keeps about 46% of the money lost to abuse, against 18% for a simple rule (average of five simulated datasets).
- **Fairness:** about 2% of honest claims get a second look, and no claim is ever denied automatically.
- **Not every spike is fraud:** the system also spots a failing fridge or a stealing courier from honest customers' claims. It caught 9 of 10 planted failures.
- **Built with:** Python, dbt and DuckDB, LightGBM, forecasting, a local language model that writes case notes, a scoring API, and a 7-page Power BI report.
- **Data:** simulated claims for six fictional companies, shaped by real Statistics Canada sales, with Canadian Anti-Fraud Centre reports and food recalls analysed alongside.

[Live dashboard](https://rajdeep-sutariya.github.io/refund-fraud-intelligence/) · [Open the project](https://github.com/Rajdeep-Sutariya/refund-fraud-intelligence) · [See the report](https://github.com/Rajdeep-Sutariya/refund-fraud-intelligence#the-power-bi-report)

<!-- POWERBI-DASHBOARD:START -->
### Spotlight: Fresh Meat Power BI Dashboard

**[Try the interactive dashboard](https://rajdeep-sutariya.github.io/fresh-meat-powerbi-dashboard/)**: pick a store and see where its meat waste comes from and what to order next. No sign-in needed.

<a href="https://rajdeep-sutariya.github.io/fresh-meat-powerbi-dashboard/"><img src="https://raw.githubusercontent.com/Rajdeep-Sutariya/fresh-meat-powerbi-dashboard/main/docs/img/summary-card.png?v=b046148" width="720" alt="Dashboard summary: the Saturday truck causes most of the meat waste; a forecast-based plan cuts shrink in a 13-week test"></a>

**Business question:** where does a grocery meat department lose money, and how much would a better delivery plan save?

- **Finding:** 18.3% of packs from the Saturday truck were written off, against 2.5–3.3% on other days.
- **13-week test of a forecast-based plan:** shrink −42.7%, markdowns −23.0%, gross profit +38.8%, sales +0.4%. The report shows the trade-off on the same page: empty-shelf days 5.9% → 6.7%.
- **Built with:** Power BI, DAX (31 measures), Power Query, a star-schema model (11 tables), 4 report pages, and GitHub Actions that check every total and validate the report files.
- **Data:** simulated sales for 8 stores and 60 products over 50 weeks, priced with real Canadian shelf prices.

[Live dashboard](https://rajdeep-sutariya.github.io/fresh-meat-powerbi-dashboard/) · [Open the project](https://github.com/Rajdeep-Sutariya/fresh-meat-powerbi-dashboard) · [See the report](https://github.com/Rajdeep-Sutariya/fresh-meat-powerbi-dashboard#the-dashboard)

<sub>This section updates itself from the project's latest build.</sub>
<!-- POWERBI-DASHBOARD:END -->

### What I do

- **Forecast demand.** I build time-series and day-type models that drive inventory decisions.
- **Detect anomalies and classify.** I train scikit-learn models and judge them on recall and precision, not only accuracy.
- **Give decision-makers answers they can use.** I write SQL, define KPIs and build reports that answer one business question clearly.

### Featured projects

| Project | Business question | Tools | Result |
|---|---|---|---|
| [Refund Fraud Intelligence](https://github.com/Rajdeep-Sutariya/refund-fraud-intelligence) ([live dashboard](https://rajdeep-sutariya.github.io/refund-fraud-intelligence/)) | Which refund claims are false, and what is it worth to check them? | Python, dbt, DuckDB, LightGBM, FastAPI, local LLM, Power BI | Simulated claims, real Canadian retail data: keeps about 46% of abuse losses; about 2% of honest claims get a second look |
| [Fresh Meat Power BI Dashboard](https://github.com/Rajdeep-Sutariya/fresh-meat-powerbi-dashboard) ([live dashboard](https://rajdeep-sutariya.github.io/fresh-meat-powerbi-dashboard/)) | Where does a meat department lose money, and what would a better delivery plan save? | Power BI, DAX, Power Query, GitHub Actions | 4-page report, 31 DAX measures; Saturday truck drives most waste; plan cuts shrink 42.7% in a 13-week test |
| [Fresh Meat Replenishment Optimization](https://github.com/Rajdeep-Sutariya/fresh-meat-replenishment-optimization) | How much fresh meat should each store get on weekdays, weekends and long weekends? | Python, pandas, SQL (SQLite), Matplotlib | Simulated 13-week hold-out, 8 stores × 60 products: shrink −43%, markdowns −23%, gross profit +39%, sales held |
| [LTE Traffic Anomaly Detection](https://github.com/Rajdeep-Sutariya/lte-traffic-anomaly-detection) | Which cells and time slots show unusual traffic, so operations can act early? | Python, scikit-learn, Flask, Chart.js | 98% accuracy, 95.7% recall on 36.8K records across 33 cells; unusual traffic rises 15:00–23:00 |
| [Symptom-Based Disease Prediction](https://github.com/Rajdeep-Sutariya/symptom-disease-prediction) | Which condition best matches a set of symptoms? | Python, scikit-learn, Flask, SQLite | 41 conditions from 132 symptoms; doctor and lab directory backed by SQL |

<!-- LATEST-PROJECTS:START -->
### Latest projects

- [symptom-disease-prediction](https://github.com/Rajdeep-Sutariya/symptom-disease-prediction) — Predicts 41 conditions from 132 symptoms with a decision tree, plus a SQLite-backed doctor and lab directory. Python, scikit-learn, Flask. _(updated 2026-12-15)_
- [lte-traffic-anomaly-detection](https://github.com/Rajdeep-Sutariya/lte-traffic-anomaly-detection) — Flags unusual LTE cell traffic with 98% accuracy and 95.7% recall across 33 cells; unusual traffic peaks 15:00-23:00. Python, scikit-learn, Flask. _(updated 2026-12-15)_
- [fresh-meat-replenishment-optimization](https://github.com/Rajdeep-Sutariya/fresh-meat-replenishment-optimization) — Fresh meat demand forecast and delivery plan for 8 stores. In a simulated 13-week hold-out: shrink -43%, markdowns -23%, gross profit +39%. _(updated 2026-12-15)_
<!-- LATEST-PROJECTS:END -->

### Tech stack

| Area | Tools |
|---|---|
| Analysis | Python, pandas, NumPy, Jupyter |
| BI / Viz | Power BI (DAX, Power Query, star-schema modeling), Matplotlib, Seaborn, Chart.js |
| Data engineering | SQL (DuckDB, SQLite, SQLAlchemy), dbt, Parquet, Excel, CSV/ETL pipelines |
| ML | scikit-learn, LightGBM (classification, anomaly detection, clustering), statsmodels (forecasting) |
| AI / Serving | Local language models (Qwen2.5 with llama.cpp), FastAPI, Flask |
| Automation | Git, pytest, GitHub Actions (data checks, report validation, scheduled updates) |

### Contact

[LinkedIn](https://www.linkedin.com/in/rajdeepkumarsutariya) · [rajdeep.sr73@gmail.com](mailto:rajdeep.sr73@gmail.com) · Halifax, NS
