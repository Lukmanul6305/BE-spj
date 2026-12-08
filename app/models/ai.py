from datetime import datetime
from sqlalchemy import Column, Integer, Boolean, DateTime, Numeric, Float, Text, ForeignKey, Enum
from sqlalchemy.orm import relationship
from app.database.database import Base
from app.models.enums import StatusValidasiEnum

class HasilDeteksiAI(Base):
    __tablename__ = "hasil_deteksi_ai"

    id = Column(Integer, primary_key=True, index=True)
    dokumen_id = Column(Integer, ForeignKey("dokumen_spj.id"), unique=True, nullable=False)
    status_ai = Column(Enum(StatusValidasiEnum), nullable=False)
    teks_ocr = Column(Text, nullable=True)
    nominal_terbaca_ai = Column(Numeric(15, 2), nullable=True)
    ada_tanda_tangan = Column(Boolean, default=False)
    ada_stempel = Column(Boolean, default=False)
    skor_kepercayaan = Column(Float, default=0.0)
    alasan_ai = Column(Text, nullable=True)
    processed_at = Column(DateTime, default=datetime.utcnow)

    dokumen = relationship("DokumenSPJ", back_populates="hasil_ai")