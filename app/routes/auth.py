from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import buat_token, verify_password
from app.database.database import get_db
from app.models.master import User
from app.schemas.captcha import LoginWithCaptchaRequest
from app.services.captcha_service import captcha_service

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login")
def login(payload: LoginWithCaptchaRequest, db: Session = Depends(get_db)):
    if not captcha_service.verify_and_consume(payload.captcha_id, payload.captcha_input):
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST, "Kode CAPTCHA salah atau sudah kadaluwarsa!"
        )

    user = db.query(User).filter(User.username == payload.username.strip()).first()
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Username atau password salah")

    # 3. Akun harus aktif
    if not user.is_active:
        raise HTTPException(
            status.HTTP_403_FORBIDDEN, "Akun dinonaktifkan. Hubungi administrator."
        )

    # 4. Role akun harus sama dengan halaman login yang dipakai
    if user.role.value != payload.required_role:
        raise HTTPException(
            status.HTTP_403_FORBIDDEN, "Akun ini tidak bisa masuk lewat halaman ini"
        )

    # 5. Berhasil: kirim token dan data singkat user
    return {
        "message": "Login berhasil!",
        "access_token": buat_token(user.id, user.role.value),
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "username": user.username,
            "nama_lengkap": user.nama_lengkap,
            "role": user.role.value,
        },
    }