from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, File, Form, HTTPException, UploadFile

app = FastAPI()
UPLOAD_DIR = Path(__file__).parent / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

ALLOWED_COURSES = {
    "Python Basic",
    "FastAPI",
    "Data Analysis",
}
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png"}
ALLOWED_CONTENT_TYPES = {"image/jpeg", "image/png"}
MAX_FILE_SIZE = 2 * 1024 * 1024


@app.post("/students/register")
async def register_student(
    full_name: str = Form(...),
    email: str = Form(...),
    phone: str = Form(...),
    course: str = Form(...),
    avatar: UploadFile = File(...),
):
    full_name = full_name.strip()
    email = email.strip()
    phone = phone.strip()
    course = course.strip()

    if not full_name:
        raise HTTPException(status_code=400, detail="Full name is required")

    if "@" not in email:
        raise HTTPException(status_code=400, detail="Invalid email address")

    if len(phone) != 10 or not phone.isdigit():
        raise HTTPException(status_code=400, detail="Invalid phone number")

    if course not in ALLOWED_COURSES:
        raise HTTPException(status_code=400, detail="Course is not available")

    extension = Path(avatar.filename or "").suffix.lower()
    if extension not in ALLOWED_EXTENSIONS or avatar.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(status_code=400, detail="Avatar must be a JPG or PNG image")

    content = await avatar.read(MAX_FILE_SIZE + 1)
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="Avatar file is too large")

    stored_filename = f"{uuid4().hex}{extension}"
    file_path = UPLOAD_DIR / stored_filename
    file_path.write_bytes(content)

    return {
        "success": True,
        "message": "Registration successful",
        "data": {
            "full_name": full_name,
            "email": email,
            "phone": phone,
            "course": course,
            "avatar": str(file_path),
        },
    }
