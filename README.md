# University Management System

A Streamlit web app to manage colleges, students and teachers. Built with Python OOP (classes and inheritance), functions and list comprehensions.

## Features

- Create colleges (empty and duplicate names are rejected)
- Add students (roll number, name, branch) and teachers (subject, name, branch) to a college
- List the students and teachers of a college
- List all colleges

Data is kept in the Streamlit session, so it resets when the browser tab is reloaded.

## Run locally

Requires Python 3.9+.

```bash
pip install -r requirements.txt
streamlit run main.py
```

Then open http://localhost:8501.

## Tests

```bash
pip install pytest
python -m pytest -v test_app.py
```

The tests use Streamlit's `AppTest` to drive every page and the full create college → add student/teacher → list flow. They run on every push and pull request through GitHub Actions (`.github/workflows/ci.yml`).

## Deploy

Push to GitHub and deploy for free on [Streamlit Community Cloud](https://share.streamlit.io) with `main.py` as the entry file.
