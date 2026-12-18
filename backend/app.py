import io
import os
import threading
from functools import lru_cache

import cv2
import numpy as np
import requests
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from PIL import Image

app = FastAPI(title="Lyra Manga Engine", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

_model_lock = threading.Lock()

@lru_cache(maxsize=1)
def get_manga_ocr():
    from manga_ocr import MangaOcr
    return MangaOcr()

async def read_image(upload: UploadFile):
    raw = await upload.read()
    try:
        return Image.open(io.BytesIO(raw)).convert("RGB")
    except Exception:
        raise HTTPException(400, "Image invalide")

@app.get("/")
def root():
    return {"name": "Lyra Manga Engine", "status": "ok", "endpoints": ["/ocr", "/inpaint", "/translate"]}

@app.post("/ocr")
async def manga_ocr(image: UploadFile = File(...)):
    pil = await read_image(image)
    # Manga OCR is trained for Japanese manga, including vertical and horizontal text.
    with _model_lock:
        text = get_manga_ocr()(pil)
    return {"text": text.strip()}

@app.post("/inpaint")
async def inpaint(image: UploadFile = File(...), mask: UploadFile = File(...)):
    original = await image.read()
    mask_bytes = await mask.read()
    src = cv2.imdecode(np.frombuffer(original, np.uint8), cv2.IMREAD_COLOR)
    msk = cv2.imdecode(np.frombuffer(mask_bytes, np.uint8), cv2.IMREAD_GRAYSCALE)
    if src is None or msk is None or src.shape[:2] != msk.shape[:2]:
        raise HTTPException(400, "Image ou masque invalide")
    # Dilate the mask slightly to cover anti-aliased character edges.
    kernel = np.ones((3, 3), np.uint8)
    msk = cv2.dilate(msk, kernel, iterations=1)
    restored = cv2.inpaint(src, msk, 3, cv2.INPAINT_TELEA)
    ok, encoded = cv2.imencode(".png", restored)
    if not ok:
        raise HTTPException(500, "Échec de la restauration")
    from fastapi.responses import Response
    return Response(content=encoded.tobytes(), media_type="image/png")

class TranslationRequest(BaseModel):
    text: str
    source: str = "ja"
    target: str = "fr"

@app.post("/translate")
def translate(body: TranslationRequest):
    if not body.text.strip():
        return {"translation": ""}
    try:
        response = requests.get(
            "https://api.mymemory.translated.net/get",
            params={"q": body.text[:450], "langpair": f"{body.source}|{body.target}"},
            timeout=20,
        )
        response.raise_for_status()
        data = response.json()
        if data.get("responseStatus") != 200:
            raise ValueError(data.get("responseDetails", "Service de traduction indisponible"))
        return {"translation": data.get("responseData", {}).get("translatedText", body.text)}
    except Exception as exc:
        raise HTTPException(502, f"Traduction indisponible : {exc}")
