from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Date, Numeric, Float, ForeignKey, Enum
from sqlalchemy.orm import relationship
from app.database.database import Base
from app.models.enums import JenisUsulanEnum, StatusUsulanEnum

class PengajuanSPP(Base):
    __tablename__ = "pengajuan_spp"

    id = Column(Integer, primary_key=True, index=True)
    nomor_spp = Column(String(100), unique=True, index=True, nullable=False)
    sub_kegiatan_id = Column(Integer, ForeignKey("sub_kegiatan.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    jenis_usulan = Column(Enum(JenisUsulanEnum), nullable=False)
    nominal_usulan = Column(Numeric(15, 2), nullable=False)
    status_usulan = Column(Enum(StatusUsulanEnum), default=StatusUsulanEnum.menunggu_verifikasi)
    
    tanggal_pencairan = Column(Date, nullable=True)
    batas_akhir_spj = Column(Date, nullable=True)
    tanggal_input_tbp_sipd = Column(Date, nullable=True)
    
    admin_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    sub_kegiatan = relationship("SubKegiatan", back_populates="pengajuan_spp")
    bpp_pengusul = relationship("User", foreign_keys=[user_id])
    admin_penyetuju = relationship("User", foreign_keys=[admin_id])
    checklist = relationship("ChecklistKelengkapanSPP", back_populates="spp", uselist=False, cascade="all, delete-orphan")
    laporan_spj = relationship("LaporanSPJ", back_populates="spp", uselist=False, cascade="all, delete-orphan")


class ChecklistKelengkapanSPP(Base):
    __tablename__ = "checklist_kelengkapan_spp"

    id = Column(Integer, primary_key=True, index=True)
    spp_id = Column(Integer, ForeignKey("pengajuan_spp.id"), unique=True, nullable=False)
    
    is_spp_valid = Column(Boolean, default=False)
    is_ringkasan_spp_valid = Column(Boolean, default=False)
    is_sesuai_spd = Column(Boolean, default=False)
    is_sesuai_dpa = Column(Boolean, default=False)
    is_surat_pernyataan_valid = Column(Boolean, default=False)
    
    is_ba_keadaan_kas_valid = Column(Boolean, nullable=True)
    persentase_penggunaan_gu = Column(Float, nullable=True)
    is_rincian_sp2d_lalu_valid = Column(Boolean, nullable=True)
    is_pengesahan_lpj_lalu_valid = Column(Boolean, nullable=True)
    is_sts_kelebihan_dana_valid = Column(Boolean, nullable=True)
    
    is_rincian_belanja_bud_valid = Column(Boolean, nullable=True)
    tanggal_penelitian = Column(Date, default=datetime.utcnow)

    spp = relationship("PengajuanSPP", back_populates="checklist")