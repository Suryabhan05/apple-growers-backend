# Apple Growers Backend (Twilio-enabled)

This repository is a ready-to-deploy backend for the Apple Growers Marketplace app.
Click the button below to deploy to Render with one click.

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/Suryabhan05/apple-growers-backend)

## What this repo contains
- FastAPI backend with Twilio OTP integration (fallback to console logging if Twilio not configured)
- SQLite for quick testing (no external DB required)
- Device registration endpoint for push tokens
- `render.yaml` for automatic service creation on Render
- `.env.example` for environment variables

## Quick start (local)
1. Create a virtualenv and install deps:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and optionally set Twilio credentials:
   ```bash
   cp .env.example .env
   ```

3. Run locally:
   ```bash
   uvicorn main:app --reload --port 8000
   ```

4. API docs: http://127.0.0.1:8000/docs

## Notes for Render deployment
- After clicking the **Deploy to Render** button you'll be prompted to configure the service. Add the environment variables from `.env.example` (set TWILIO_* if you want SMS to work).
- If you don't set Twilio, OTPs will be printed in the server logs and you can use them to login from the app.
