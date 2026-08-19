from pathlib import Path

from fastapi.testclient import TestClient

import main


client = TestClient(main.app)
VALID_FIELDS = {
    "full_name": "Nguyen Van A",
    "email": "a@example.com",
    "phone": "0987654321",
    "course": "FastAPI",
}


def avatar_file(filename="avatar.jpg", content=b"fake-image", content_type="image/jpeg"):
    return {"avatar": (filename, content, content_type)}


def test_whitespace_only_name_returns_400(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "UPLOAD_DIR", tmp_path)
    response = client.post(
        "/students/register",
        data={**VALID_FIELDS, "full_name": "   "},
        files=avatar_file(),
    )
    assert response.status_code == 400
    assert list(tmp_path.iterdir()) == []


def test_phone_with_letters_returns_400(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "UPLOAD_DIR", tmp_path)
    response = client.post(
        "/students/register",
        data={**VALID_FIELDS, "phone": "09876abcde"},
        files=avatar_file(),
    )
    assert response.status_code == 400
    assert list(tmp_path.iterdir()) == []


def test_pdf_avatar_returns_400(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "UPLOAD_DIR", tmp_path)
    response = client.post(
        "/students/register",
        data=VALID_FIELDS,
        files=avatar_file("student-profile.pdf", b"%PDF", "application/pdf"),
    )
    assert response.status_code == 400
    assert list(tmp_path.iterdir()) == []


def test_avatar_over_2mb_returns_413(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "UPLOAD_DIR", tmp_path)
    oversized_content = b"x" * (main.MAX_FILE_SIZE + 1)
    response = client.post(
        "/students/register",
        data=VALID_FIELDS,
        files=avatar_file(content=oversized_content),
    )
    assert response.status_code == 413
    assert list(tmp_path.iterdir()) == []


def test_duplicate_original_filenames_are_stored_separately(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "UPLOAD_DIR", tmp_path)
    first = client.post(
        "/students/register",
        data=VALID_FIELDS,
        files=avatar_file(content=b"first"),
    )
    second = client.post(
        "/students/register",
        data={**VALID_FIELDS, "email": "b@example.com"},
        files=avatar_file(content=b"second"),
    )

    assert first.status_code == 200
    assert second.status_code == 200
    first_path = Path(first.json()["data"]["avatar"])
    second_path = Path(second.json()["data"]["avatar"])
    assert first_path.name != second_path.name
    assert first_path.read_bytes() == b"first"
    assert second_path.read_bytes() == b"second"


def test_invalid_email_returns_400(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "UPLOAD_DIR", tmp_path)
    response = client.post(
        "/students/register",
        data={**VALID_FIELDS, "email": "invalid-email"},
        files=avatar_file(),
    )
    assert response.status_code == 400
    assert list(tmp_path.iterdir()) == []


def test_unlisted_course_returns_400(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "UPLOAD_DIR", tmp_path)
    response = client.post(
        "/students/register",
        data={**VALID_FIELDS, "course": "Java Advanced"},
        files=avatar_file(),
    )
    assert response.status_code == 400
    assert list(tmp_path.iterdir()) == []
