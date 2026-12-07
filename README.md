# BoreSight

[![CI](https://github.com/iamnotai123-sudo/boresight/actions/workflows/ci.yml/badge.svg)](https://github.com/iamnotai123-sudo/boresight/actions/workflows/ci.yml)

**Live app: <https://boresight.streamlit.app/>**

A web app for geotechnical engineers: upload borehole data and get classified logs, SPT design values, cross-sections, a plan map, a 3D ground model and a PDF report. It is a thin interface over the [openbore](https://github.com/iamnotai123-sudo/openbore) library, which does all the engineering calculations.

> **Engineering disclaimer.** Demo data is synthetic. Geology between boreholes is inferred, and all outputs are preliminary estimates from empirical correlations. They must be checked by a qualified geotechnical engineer and are not for design use as they stand.

## What you can do

- Load the demo project, or upload CSV, Excel or AGS4 files.
- See validation messages and AGS4 format issues for your data.
- Choose options (classification system, SPT correlations, footing) or accept the defaults.
- Download the results and the PDF report.
- When data needed for a classification is missing, such as LL and PL for sands with fines, the app says what to add instead of guessing a symbol. Add it and re-run.

## Run locally

```bash
git clone [https://github.com/iamnotai123-sudo/boresight.git](https://github.com/iamnotai123-sudo/boresight.git)
cd boresight
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Development

```bash
pip install -r requirements.txt pytest ruff
ruff check .
pytest -q
```

## Data and privacy

Uploaded files are processed in your session only. The app has no accounts and does not save project data. Do not upload data you are not permitted to share with a public service.

## Licence

AGPL-3.0-or-later. See [LICENSE](LICENSE). The calculation engine is [openbore](https://github.com/iamnotai123-sudo/openbore).
