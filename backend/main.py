import os, shutil, tempfile, threading, time
from fastapi import FastAPI, File, HTTPException, Request, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from faster_whisper import WhisperModel

MAX_BYTES = 25 * 1024 * 1024
MAX_SECONDS = 45 * 60
PER_HOUR = 5
ORIGINS = os.getenv("ALLOWED_ORIGINS", "http://localhost:5500").split(",")

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=ORIGINS, allow_methods=["POST"], allow_headers=["*"])
model = WhisperModel(os.getenv("MODEL", "base.en"), device="cpu", compute_type="int8")
busy = threading.Semaphore(1)
hits: dict[str, list[float]] = {}

def limit(ip: str):
    now = time.time()
    recent = [t for t in hits.get(ip, []) if now - t < 3600]
    if len(recent) >= PER_HOUR:
        raise HTTPException(429, "Hourly limit reached. Try again later.")
    hits[ip] = recent + [now]

def stamp(s: float) -> str:
    ms = int(s * 1000)
    return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/transcribe")
def transcribe(request: Request, file: UploadFile = File(...)):
    limit(request.headers.get("x-forwarded-for", request.client.host).split(",")[-1].strip())
    if not file.size or file.size > MAX_BYTES:
        raise HTTPException(413, "Audio must be under 25 MB.")
    if not busy.acquire(blocking=False):
        raise HTTPException(503, "Server is busy. Try again in a few minutes.")
    try:
        with tempfile.NamedTemporaryFile(suffix=".mp3") as tmp:
            shutil.copyfileobj(file.file, tmp)
            tmp.flush()
            try:
                segments, info = model.transcribe(tmp.name, vad_filter=True)
            except Exception:
                raise HTTPException(400, "Could not read that audio.")
            if info.duration > MAX_SECONDS:
                raise HTTPException(413, "Audio must be 45 minutes or shorter.")
            segs = list(segments)
    finally:
        busy.release()
    return {
        "text": " ".join(s.text.strip() for s in segs),
        "srt": "\n".join(f"{i}\n{stamp(s.start)} --> {stamp(s.end)}\n{s.text.strip()}\n" for i, s in enumerate(segs, 1)),
    }
