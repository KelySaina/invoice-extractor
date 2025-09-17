from fastapi import FastAPI, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from extractor.parser import parse_invoice_text
import pytesseract
from PIL import Image
import uvicorn
import io

app = FastAPI()

# Allow CORS for UI (if UI runs on different port)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.post("/extract")
async def extract(file: UploadFile):
    image = Image.open(io.BytesIO(await file.read()))
    text = pytesseract.image_to_string(image)
    parsed_fields = parse_invoice_text(text)
    return {
        "extracted_text": text,
        "parsed_fields": parsed_fields
    }

@app.post("/extract-selected")
async def extract_selected(file: UploadFile, selected_fields: str = Form(...)):
    """
    selected_fields: comma-separated field names
    """
    image = Image.open(io.BytesIO(await file.read()))
    text = pytesseract.image_to_string(image)
    parsed_fields = parse_invoice_text(text)

    selected_keys = [f.strip() for f in selected_fields.split(",")]
    result = {k: parsed_fields.get(k) for k in selected_keys if k in parsed_fields}

    return {"selected_fields": result}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)