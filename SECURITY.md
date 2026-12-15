# Security and data handling

ResilienceOps is an educational portfolio application, not an enterprise security-reviewed service.

- **Use synthetic data only.** Do not submit real employee records, private email addresses or confidential reports.
- Bundled employee records are fabricated and use `example.org` addresses.
- Uploads are parsed during the application session; no database or permanent application storage is implemented. A hosting provider may still log or retain information.
- CSV upload is limited to 5 MB and 100,000 rows by application checks; the Streamlit server also has a 5 MB upload limit.
- CSV and Excel exports escape common spreadsheet-formula prefixes, but this is not a substitute for comprehensive security review.
- No email delivery, corporate integrations, secrets or authentication are included.
- Report results indicate geographic *potential exposure*, not verified individual impact.

If you find a vulnerability, do not publish sensitive reproduction data in a public issue. Contact the repository owner privately after publication.
