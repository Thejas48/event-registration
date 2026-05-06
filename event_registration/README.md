# Event Registration Website

A simple event registration website with a frontend form and backend storage using Flask.

## Features

- Registration form with name, email, phone, and session selection
- Backend storage of participants in `participants.json`
- Participant listing page at `/participants`

## Run locally

1. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

2. Start the app:

```powershell
python app.py
```

3. Open `http://127.0.0.1:5000` in your browser.

## Notes

- `participants.json` stores registration data.
- Update `app.secret_key` in `app.py` before deploying to production.
