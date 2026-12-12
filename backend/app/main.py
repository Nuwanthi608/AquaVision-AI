
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image, UnidentifiedImageError

app = FastAPI(
    title="AquaVision AI",
    description="AI-powered Water Surface Pollution Detection",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "Welcome to AquaVision AI",
        "status": "Backend is running"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/api/models/status")
def model_status():
    return {
        "waste_detection": "not_configured",
        "oil_spill_segmentation": "not_configured"
    }

@app.post("/api/analyze")
async def analyze_image(file: UploadFile = File(...)):

    allowed_types = [
        "image/jpeg",
        "image/png",
        "image/webp"
    ]

    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="Only JPG, PNG and WEBP images are allowed."
        )

    content = await file.read()

    if not content:
        raise HTTPException(400, "Empty image.")

    if len(content) > 15 * 1024 * 1024:
        raise HTTPException(413, "Maximum image size is 15 MB.")

    filename = f"{uuid4().hex}.jpg"
    file_path = UPLOAD_DIR / filename

    try:
        from io import BytesIO

        with Image.open(BytesIO(content)) as image:
            image.verify()

        with Image.open(BytesIO(content)) as image:
            width, height = image.size

    except (UnidentifiedImageError, OSError):
        raise HTTPException(400, "Invalid image file.")

    file_path.write_bytes(content)

    return {
        "message": "Image uploaded successfully",
        "filename": filename,
        "image_width": width,
        "image_height": height,
        "waste_detection": "AI model not configured yet",
        "oil_spill_detection": "AI model not configured yet",
        "status": "upload_success"
    }
