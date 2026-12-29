# Employee Engagement & Burnout Diagnostics


**Live dashboard:** [Open the Employee Engagement Dashboard](https://employee-engagement-analytics-amalrs3000.streamlit.app/)
A Streamlit dashboard and exploratory analysis project for engagement, satisfaction, workload, work-life balance, and career-stage signals.

## Dashboard features

- Filter by department, job role, overtime, low-engagement threshold, and company tenure.
- Review engagement and satisfaction patterns by department, role, and job level.
- Explore overtime, frequent travel, and work-life balance signals.
- Review aggregate priority segments and suggested follow-up actions.
- Compare attrition groups as descriptive context only.

## Run locally

Use Python 3.11 or newer, then install dependencies and start Streamlit:

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS or Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

The dashboard reads `data/Palo Alto Networks.csv`. `data/employee_engagement_final.csv` is the prepared derivative used in the original analysis workflow. The supplied project datasets are included in this public internship repository.

## Analysis notes

See [analysis_brief.md](analysis_brief.md) for the methods, definitions, findings, recommendations, and limitations. The dashboard's engagement and burnout indicators are exploratory group-level screens; they are not clinical measures or individual employment decisions.

## Repository structure

```text
app.py                          Streamlit dashboard
analysis_brief.md               Research and executive summary
01_data_exploration.ipynb       Exploratory notebook
data/                           Source and prepared CSV datasets
assets/                         Dashboard illustrations
.streamlit/config.toml          Theme settings
requirements.txt                Python dependencies
```

## Deployment

The app entry point is `app.py`. It can be deployed from this repository on Streamlit Community Cloud; dependency versions are declared in `requirements.txt`.
