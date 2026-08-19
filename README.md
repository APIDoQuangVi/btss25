# Bai tap 1 - Sua loi bieu mau dang ky ho so sinh vien

## Phan 1. Phat hien loi

| Test case | Du lieu dau vao | Ket qua hien tai | Ket qua mong doi | Nguyen nhan sai |
|---|---|---|---|---|
| 1 | `full_name = "   "` | 200 OK | 400 Bad Request | Code chi so sanh voi chuoi rong, khong dung `strip()`. |
| 2 | `phone = "09876abcde"` | 200 OK | 400 Bad Request | Chi kiem tra do dai, khong kiem tra toan bo ky tu la chu so. |
| 3 | `avatar = student-profile.pdf` | 200 OK va luu file | 400 Bad Request | Khong kiem tra phan mo rong hoac MIME type. |
| 4 | Anh co kich thuoc lon hon 2 MB | 200 OK va luu file | 413 Payload Too Large | Khong gioi han kich thuoc file truoc khi ghi. |
| 5 | Hai request cung gui `avatar.jpg` | Request sau ghi de file truoc | Hai file co ten luu tru khac nhau | Tao duong dan tu truc tiep tu `avatar.filename`. |
| 6 | `email = "invalid-email"` | 200 OK | 400 Bad Request | Khong co kiem tra email. |
| 7 | `course = "Java Advanced"` | 400 Bad Request | 400 Bad Request | Truong hop nay da duoc kiem tra dung trong code goc. |

## Phan 2. Cach sua

- Dung `strip()` cho cac truong chuoi truoc khi validation.
- Email phai chua ky tu `@`.
- So dien thoai phai co dung 10 ky tu va tat ca la chu so.
- Khoa hoc phai nam trong tap `ALLOWED_COURSES`.
- Avatar phai co duoi JPG/JPEG/PNG va MIME type anh tuong ung.
- Doc toi da `2 MB + 1 byte`; neu vuot qua thi tra ve 413 va khong ghi file.
- Tao ten file bang `uuid4()`, khong dung truc tiep ten do nguoi dung gui.
- Moi validation deu dien ra truoc lenh ghi file.

## Chay ung dung

```powershell
pip install -r requirements.txt
uvicorn main:app --reload
```

Mo `http://127.0.0.1:8000/docs` de thu endpoint.

## Chay test

```powershell
pytest -q
```
