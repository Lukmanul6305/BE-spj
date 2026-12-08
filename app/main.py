from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.routes import captcha, auth
from app.core.config import settings
import app.models 

app = FastAPI(
    title="AI Backend API",
    description="Backend API with AI Activator",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in settings.cors_origins.split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(captcha.router, prefix="/api")
app.include_router(auth.router, prefix="/api")


@app.get("/")
async def root():
    return {"message": "Backend AI berhasil dijalankan!"}


@app.get("/test-db")
def test_database_connection(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        jumlah_tabel = db.execute(
            text("SELECT count(*) FROM information_schema.tables WHERE table_schema = 'public'")
        ).scalar()
        return {
            "status": "Sukses",
            "message": "Berhasil terhubung ke database db_spj_dinkes!",
            "jumlah_tabel": jumlah_tabel,
        }
    except Exception as e:
        return {"status": "Gagal", "message": f"Koneksi gagal: {str(e)}"}


@app.get("/health")
async def health():
    return {"status": "healthy"}