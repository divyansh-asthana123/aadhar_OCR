from fastapi import FastAPI, File, UploadFile
import shutil
import uuid
from main import extract_details  # your OCR function
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI()

# Allow frontend
origins = [
    "http://localhost:5173",   # React dev server
    "http://127.0.0.1:5173",   # Some setups use 127.0.0.1
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,          # allow only frontend
    allow_credentials=True,
    allow_methods=["*"],            # allow all methods (GET, POST etc.)
    allow_headers=["*"],            # allow all headers
)

@app.post("/extract")
async def extract_id_details(file: UploadFile = File(...)):

    
    # Save the uploaded image temporarily
    temp_filename = f"temp_{uuid.uuid4().hex}.jpg"
    with open(temp_filename, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    

    # Run OCR extraction
    result = extract_details(temp_filename)

    os.remove(temp_filename)

    return { 
        "status": "success",
        "data": result
    }

