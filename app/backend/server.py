from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import os
import shutil

from crypto_core.encryptor import AES256Encryptor

app = FastAPI()

# ✅ Enable CORS (important for React)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change to frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Temp folder for files
UPLOAD_DIR = "temp_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# 🔐 ENCRYPT ROUTE
@app.post("/encrypt/")
async def encrypt_file(file: UploadFile = File(...), password: str = Form(...)):
    input_path = os.path.join(UPLOAD_DIR, file.filename)

    # Save uploaded file
    with open(input_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Output file path
    output_path = input_path + ".enc"

    # Encrypt
    AES256Encryptor.encrypt_file(input_path, output_path, password)

    return FileResponse(
        output_path,
        filename=file.filename + ".enc",
        media_type="application/octet-stream"
    )


# 🔓 DECRYPT ROUTE
@app.post("/decrypt/")
async def decrypt_file(file: UploadFile = File(...), password: str = Form(...)):
    input_path = os.path.join(UPLOAD_DIR, file.filename)

    # Save uploaded file
    with open(input_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Remove .enc extension
    if file.filename.endswith(".enc"):
        original_name = file.filename[:-4]  # remove .enc
    else:
        original_name = "decrypted_file"

    output_path = os.path.join(UPLOAD_DIR, original_name)

    # Decrypt
    AES256Encryptor.decrypt_file(input_path, output_path, password)

    return FileResponse(
        output_path,
        filename="decrypted_" + original_name,
        media_type="application/octet-stream"
    )