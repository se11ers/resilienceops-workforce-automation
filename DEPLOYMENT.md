# Deployment and publication checklist

## Before publication
- [ ] Review the entire repository for company names, internal paths, real people, access tokens and sensitive information.
- [ ] Confirm the work is permitted under applicable employer intellectual-property and outside-project policies.
- [ ] Use a personal device and personal account for publication; do not bypass workplace restrictions.
- [ ] Verify that all bundled datasets are synthetic (`example.org` email addresses).
- [ ] Run `python -m unittest discover -s tests -v` and inspect the Excel example.
- [ ] Review `README.md`, `LICENSE`, `SECURITY.md` and `CHANGELOG.md`.

## Publish from a personal computer
1. Extract the ZIP and open the `resilienceops` directory.
2. Create a **new empty public repository** named `resilienceops-workforce-automation` on GitHub using a personal account.
3. Upload the contents of the `resilienceops` folder, preserving `.github/workflows/tests.yml` and `.streamlit/config.toml`.
4. Check the GitHub Actions **Python tests** workflow after the upload. This workflow is included but has **not** run on GitHub yet.
5. Inspect the repository's public view for accidental files or sensitive content.

## Deploy to Streamlit Community Cloud
1. Sign in to Streamlit Community Cloud with the personal GitHub account.
2. Choose **Create app** and select the public repository and branch.
3. Set the main file path to `app.py` and deploy.
4. Open the deployed app in a desktop and mobile browser.
5. Select AZ / Phoenix and verify **50** potentially exposed employees and **31** manager IDs.
6. Test both synthetic CSV formats, a header-only CSV, an invalid schema and the Excel download.
7. Open the generated Excel workbook and check all six sheets.
8. Record the public app URL in the README only after the deployment succeeds.

## Browser review checklist
- [ ] All four metric cards are readable at 320 px and desktop widths.
- [ ] Filter selections cascade correctly; no unexpected empty state.
- [ ] Department and state charts render without clipping.
- [ ] Data Quality warnings are readable.
- [ ] Workbook and notification draft download buttons work.
- [ ] No browser console errors or Python tracebacks.
- [ ] No confidential records or external corporate services are involved.

## Important limitations
- No authentication, rate limiting, incident verification, or data retention guarantees.
- Hosted uploads are processed by the remote application; use only synthetic data.
- This is an educational demonstration and should not be used for real emergencies.
- The app has been tested with Streamlit's test harness, not visually certified in a public browser.
