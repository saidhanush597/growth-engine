# Growth Funnel & Experimentation Engine

Where do users of a subscription app drop off, and does an onboarding checklist help?
All data is **simulated** (the checklist effect is built into the generator), so this shows method, not real business results.

## Run
    pip install -r requirements.txt
    python data/generate_data.py
    python analysis/report.py
    streamlit run dashboard/app.py

## Contents
- `sql/`: funnel, cohort retention, channel queries
- `analysis/`: unit economics, A/B test, memo generator
- `experiments/backlog.md`: 10 ideas ranked by ICE
- `reports/growth_memo.md`: findings and decision
- `dashboard/app.py`: Streamlit dashboard
