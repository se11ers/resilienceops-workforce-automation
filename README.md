# ResilienceOps

### Workforce Exposure Intelligence & Incident Reporting

**Python · Streamlit · pandas · openpyxl · GitHub Actions**

ResilienceOps is an independently developed, browser-based Python application for analyzing **potential workforce exposure** during fictional disruption scenarios. It standardizes workforce data, provides interactive geographic and departmental analysis, and generates professionally formatted Excel assessments and communication drafts for human review.

**[Launch the live application](https://resilienceops-workforce-automation-ync4nvd9brkymbgogibha7.streamlit.app/)** · **[View the source code](https://github.com/se11ers/resilienceops-workforce-automation)**

> **Portfolio demonstration:** All bundled employee records are synthetic. Geographic matching indicates *potential exposure*, not confirmed employee impact. The application does not send notifications or connect to corporate systems.

## Application preview

The deployed application provides a geographic exposure dashboard and an incident assessment workflow.

<!-- After adding screenshots to the repository, uncomment and update these lines:
![ResilienceOps workforce exposure dashboard](assets/dashboard-overview.png)
![ResilienceOps incident assessment interface](assets/incident-assessment.png)
![Excel executive summary](assets/excel-executive-summary.png)
-->

**Screenshots:** 
<img width="1697" height="781" alt="image" src="https://github.com/user-attachments/assets/173cc4da-9c50-4a32-9970-da5196666b02" />
<img width="1696" height="831" alt="image" src="https://github.com/user-attachments/assets/8507fb6d-b11e-4915-8352-3facb2ffc5db" />
<img width="897" height="762" alt="image" src="https://github.com/user-attachments/assets/857421ff-df14-4b20-8990-e3366bc96f5c" />

## Key features

| Capability | Implementation |
|---|---|
| Workforce data ingestion | Upload CSV files or use a bundled fictional dataset |
| Schema normalization | Support two differently labeled workforce report formats |
| Geographic analysis | Cascade filters by state, city, and department |
| Interactive dashboard | Workforce metrics, distribution charts, and location summaries |
| Data quality | Flag missing values and duplicate employee IDs |
| Excel reporting | Generate a formatted, six-worksheet incident assessment workbook |
| Communication preparation | Create a downloadable draft requiring human review |
| Automated quality checks | Run regression and security tests through GitHub Actions |

## Live demonstration scenario

The included deterministic dataset contains **1,000 fictional employees**, spanning **10 states, 20 cities, six departments, and 50 manager IDs**.

To reproduce the featured scenario:

1. Launch the app using the link above.
2. Select **AZ** for State and **Phoenix** for City.
3. Leave Department set to **All departments**.
4. Review the dashboard and select **Incident assessment**.
5. Download the Excel workbook and review the executive summary.

| Metric | Expected result |
|---|---:|
| Workforce records reviewed | 1,000 |
| Potentially exposed records | 50 |
| Unique manager IDs in selection | 31 |
| Full-dataset data-quality warnings | 3 |

These values have been verified in the deployed dashboard and downloaded Excel assessment. The counts are derived from fictional location records, not a real incident.

## Excel assessment package

Each downloadable `.xlsx` assessment contains:

1. **Executive Summary:** Incident details, four highlighted KPIs, department snapshot, and interpretation notes.
2. **Departments:** Potential exposure counts by department.
3. **Managers:** Potential exposure counts by manager ID.
4. **Locations:** State and city breakdown.
5. **Filtered Workforce:** Records matching the selected analysis scope.
6. **Data Quality:** Validation warnings for the uploaded dataset.

The notification draft is a separate downloadable text file. **No messages are sent.**

## Technology stack

- **Python:** Data-processing and reporting logic.
- **Streamlit:** Interactive browser interface and downloads.
- **pandas:** Dashboard tables and visualizations.
- **openpyxl:** Excel workbook creation and formatting.
- **unittest:** Automated regression and security tests.
- **GitHub Actions:** CI checks on Python 3.10 and 3.12.
- **Streamlit Community Cloud:** Public application hosting.

## Architecture

The application separates the interface from its processing and reporting modules:

```text
app.py                         Streamlit user interface
src/processing.py              CSV normalization, validation, filtering, export
src/reports.py                 Excel assessment and notification draft generation
src/generate_data.py           Reproducible synthetic data generator
tests/                         Automated regression and security tests
sample_data/                   Fictional CSV datasets and example Excel workbook
.github/workflows/tests.yml    GitHub Actions CI configuration
.streamlit/config.toml         Streamlit theme and server configuration
DEPLOYMENT.md                  Deployment and browser-review checklist
SECURITY.md                    Data protection and limitations
CHANGELOG.md                   Development history
```

> **Repository layout:** If these files are inside a `resilienceops/` directory in GitHub, run the commands below from that directory. Keep the existing repository layout unless intentionally restructuring it.

## Run locally

Python 3.10+ is recommended. From the folder containing `app.py`:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m streamlit run app.py
```

You can also deploy the project using Streamlit Community Cloud. See `DEPLOYMENT.md` for publication and browser-testing guidance.

## Testing and validation

- **20 automated tests** passed during development.
- **GitHub Actions:** Both Python 3.10 and Python 3.12 jobs passed in the published repository.
- **Live application:** Geographic filtering, metrics, charts, and incident assessment were reviewed in the deployed browser interface.
- **Excel export:** A workbook generated by the deployed app was downloaded, opened in Microsoft Excel, and checked against the dashboard's workforce metrics.
- **Defensive exports:** Tests cover common spreadsheet formula-injection patterns.

Automated tests and successful demonstrations do **not** establish production security or suitability for real emergency response.

## Engineering decisions

- **Modular design:** Data processing and workbook generation can be tested independently of Streamlit.
- **Reproducible test data:** Deterministic synthetic fixtures support predictable regression tests.
- **Schema flexibility:** Normalization maps alternate column headers to a canonical data model.
- **Human oversight:** The app generates drafts rather than sending notifications.
- **Defensive output handling:** Formula-like text is escaped during CSV and Excel export.

## Privacy, security, and limitations

- All bundled records are fictional, including employee IDs and `example.org` email addresses.
- **Do not upload confidential, proprietary, or real employee information to the public demo.**
- The app does not authenticate users, persist workforce data in an application database, verify incidents, or provide a production audit trail.
- A hosting provider may retain logs or other operational information even when the application itself does not implement persistent storage.
- Location-based matches should not be interpreted as confirmation of employee safety or actual disruption impact.

See [SECURITY.md](SECURITY.md) for additional details.

## Project status

**v1.0 — Portfolio release:** Public GitHub repository and deployed Streamlit demonstration, with automated CI and validated synthetic incident-reporting workflow.

## License

MIT. See [LICENSE](LICENSE).
