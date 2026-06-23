from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from extract_text import extract_text
from ai_analysis import generate_ddr
from pdf_generator import create_pdf
from image_extractor import extract_images

import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "DDR AI Backend Running"
    }


@app.post("/upload")
async def upload_files(
    inspection: UploadFile = File(...),
    thermal: UploadFile = File(...)
):
    try:
        inspection_path = os.path.join(
            UPLOAD_FOLDER,
            inspection.filename
        )

        thermal_path = os.path.join(
            UPLOAD_FOLDER,
            thermal.filename
        )

        with open(inspection_path, "wb") as f:
            f.write(await inspection.read())

        with open(thermal_path, "wb") as f:
            f.write(await thermal.read())

        print("FILES SAVED")

        inspection_text = extract_text(
            inspection_path
        )

        thermal_text = extract_text(
            thermal_path
        )

        inspection_images = extract_images(
            inspection_path
        )

        thermal_images = extract_images(
            thermal_path
        )

        print(inspection_images)
        print(thermal_images)

        print("TEXT EXTRACTED")

        ddr_report = generate_ddr(
            inspection_text,
            thermal_text
        )

        pdf_file = create_pdf(ddr_report)

        print("AI FINISHED")

        return {
            "ddr_report": ddr_report,
            "pdf_file": pdf_file,
            "inspection_images": inspection_images if inspection_images else "Image Not Available",
            "thermal_images": thermal_images if thermal_images else "Image Not Available"
        }

    except Exception as e:
        return {
            "error": str(e)
        }


@app.get("/download")
def download_pdf():
    return FileResponse(
        "ddr_report.pdf",
        media_type="application/pdf",
        filename="DDR_Report.pdf"
    )