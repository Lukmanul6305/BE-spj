from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Date, Numeric, Text, ForeignKey, Enum
from sqlalchemy.orm import relationship
from app.database.database import Base
from app.models.enums import StatusVerifikasiSPJEnum, JenisBuktiEnum, StatusValidasiEnum

class LaporanSPJ(Base):
    __tablename__ = "laporan_spj"

    id = Column(Integer, primary_key=True, index=True)
    spp_id = Column(Integer, ForeignKey("pengajuan_spp.id"), unique=True, nullable=False)
    tanggal_upload_spj = Column(DateTime, default=datetime.utcnow)
    status_verifikasi_spj = Column(Enum(StatusVerifikasiSPJEnum), default=StatusVerifikasiSPJEnum.menunggu_verifikasi)
    tanggal_verifikasi_spj = Column(Date, nullable=True)
    rekomendasi = Column(Text, nullable=True)
    admin_verifikator_id = Column(Integer, ForeignKey("users.id"), nullable=True)

    spp = relationship("PengajuanSPP", back_populates="laporan_spj")
    admin_verifikator = relationship("User", foreign_keys=[admin_verifikator_id])
    dokumen_list = relationship("DokumenSPJ", back_populates="laporan_spj", cascade="all, delete-orphan")


class DokumenSPJ(Base):
    __tablename__ = "dokumen_spj"

    id = Column(Integer, primary_key=True, index=True)
    spj_id = Column(Integer, ForeignKey("laporan_spj.id"), nullable=False)
    nama_file = Column(String(255), nullable=False)
    file_path = Column(String(500), nullable=False)
    jenis_bukti = Column(Enum(JenisBuktiEnum), default=JenisBuktiEnum.kuitansi, nullable=False)
    nominal_input = Column(Numeric(15, 2), nullable=False)
    
    status_final = Column(Enum(StatusValidasiEnum), default=StatusValidasiEnum.tidak_valid, nullable=False)
    is_edited_by_admin = Column(Boolean, default=False)
    catatan_edit_admin = Column(Text, nullable=True)
    edited_by_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    uploaded_at = Column(DateTime, default=datetime.utcnow)

    laporan_spj = relationship("LaporanSPJ", back_populates="dokumen_list")
    admin_editor = relationship("User", foreign_keys=[edited_by_id])
    hasil_ai = relationship("HasilDeteksiAI", back_populates="dokumen", uselist=False, cascade="all, delete-orphan")