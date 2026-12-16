# ResilienceOps

**Workforce Exposure Intelligence & Incident Reporting**  
An original, independently developed Python portfolio project using **100% synthetic data**.

>**Portfolio demonstration only:** Geographic matching indicates *potential* workforce exposure, not confirmed impact. No notifications are sent.

## Highlights
- Streamlit dashboard with four KPI cards and cascading state, city and department filters.
- Two fictional CSV input schemas normalized into one consistent format.
- Department/state visualizations, top-location summaries and data-quality warnings.
- Professional six-sheet Excel incident assessment and human-review notification draft.
- Deterministic sample: **1,000 fictional employees, 10 states, 20 cities, six departments and 50 manager IDs**.
- Automated Python tests and GitHub Actions CI configuration.

## Live Demo
https://resilienceops-workforce-automation-ync4nvd9brkymbgogibha7.streamlit.app/

## Demo Scenario
1. Load the bundled fictional dataset.
2. Select **AZ** then **Phoenix**.
3. Observe **50 potentially exposed records**, **31 unique manager IDs** and **3 full-dataset data-quality warnings**.
4. Open **Incident assessment** and download the Excel report.
5. Review the fictional notification draft. The app cannot send messages.

A pre-generated Excel report is at `sample_data/fictional_phoenix_assessment.xlsx`.

## Run Locally
Python 3.10+ recommended, on a personal or otherwise authorized device:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m streamlit run app.py
```

## Architecture
```text
app.py                         Streamlit dashboard
src/processing.py              CSV normalization, validation, analysis and export
src/reports.py                 Excel assessment and notification draft
src/generate_data.py           Reproducible synthetic data generator
tests/                         Automated regression and security tests
sample_data/                   Two fictional CSV schemas and Excel example
.github/workflows/tests.yml    GitHub Actions test workflow
.streamlit/config.toml         Theme and upload configuration
DEPLOYMENT.md                  Publication and browser QA checklist
SECURITY.md                    Data protection and limitations
CHANGELOG.md                   Version history
```

## Engineering Decisions
- **Separation of concerns:** processing and report generation are testable independently of Streamlit.
- **Repeatable tests:** seeded fictional data produces predictable regression results.
- **Schema normalization:** different input headers map to a stable internal schema.
- **Defensive export:** formula-like values are escaped before CSV and Excel output.
- **Human-in-the-loop:** communications are drafts only; no delivery integrations.

## Limitations
- No login, audit trail, persistent storage, incident verification or production security controls.
- Only CSV input is supported; Excel is an output format.
- Do not upload confidential information to hosted deployments.
- CI configuration is provided but has **not** yet executed on GitHub.
- Streamlit scripted interaction tests have passed; public browser visual testing and deployment are pending.

## Publication
Follow [DEPLOYMENT.md](DEPLOYMENT.md) for GitHub and Streamlit Community Cloud instructions, including a pre-publication privacy review.

## License
MIT. See [LICENSE](LICENSE).

## Resilience Ops Dashboard Overview
<img width="1691" height="782" alt="image" src="https://github.com/user-attachments/assets/9d3b6204-0f9d-496a-a690-6bedff911ce3" />

## Incident Assessment Interface
<img width="1697" height="845" alt="image" src="https://github.com/user-attachments/assets/701528c6-0573-4a45-b53f-16ffdf1a5294" />

## Excel Executive Summary
<img width="952" height="762" alt="image" src="https://github.com/user-attachments/assets/b34441da-b2d6-48f3-9df0-85c12e44b5ee" />


