# Video to audio + AI transcripts

## 1. Set up (VS Code)
Install VS Code (with the Python extension) and Python 3.11. Open this folder, then Terminal > New Terminal.

## 2. Run the website
    cd frontend
    python build.py
    python extras.py
    python -m http.server 5500 -d site
Open http://localhost:5500

## 3. Run the AI backend (second terminal)
    cd backend
    python -m venv .venv
    .venv\Scripts\activate        (Mac/Linux: source .venv/bin/activate)
    pip install -r requirements.txt
    uvicorn main:app --port 8000
The first start downloads the model. Then set API="http://localhost:8000" in frontend/extras.py and repeat step 2.
Choose "For transcription", convert, then press "Get transcript". SRT times in each part start at zero.

## 4. Put the site online (free tier)
Set SITE and EMAIL in build.py, run build.py and extras.py, then upload frontend/site to Cloudflare Pages.

## 5. Put the AI online (only when visitors want it)
Google Cloud needs a billing account and can charge you. Create a budget alert first (an alert does not stop spending).
Install the gcloud CLI, then:

    gcloud auth login
    gcloud config set project YOUR_PROJECT_ID
    gcloud run deploy v2a-api --source backend --region us-central1 --allow-unauthenticated --memory 2Gi --cpu 2 --concurrency 4 --max-instances 2 --timeout 900 --set-env-vars ALLOWED_ORIGINS=https://YOURDOMAIN.com

Put the printed URL in API, rebuild and upload again.

## Scaling later
- More traffic: raise --max-instances (costs rise with it).
- Long jobs: add a job queue (Cloud Tasks) and Cloud Storage.
- Paid plan: add logins and payments, and keep the rate limit in a database (it is per instance now, and resets on restart).
