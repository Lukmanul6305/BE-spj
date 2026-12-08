from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from app.database.database import Base
from app.models.enums import RoleEnum

class Bidang(Base):
    __tablename__ = "bidang"

    id = Column(Integer, primary_key=True, index=True)
    nama_bidang = Column(String(150), unique=True, nullable=False)
    is_blocked = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    users = relationship("User", back_populates="bidang")
    sub_kegiatan = relationship("SubKegiatan", back_populates="bidang")


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    nama_lengkap = Column(String(150), nullable=False)
    jabatan = Column(String(100), nullable=True)
    role = Column(Enum(RoleEnum), default=RoleEnum.user, nullable=False)
    bidang_id = Column(Integer, ForeignKey("bidang.id"), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    bidang = relationship("Bidang", back_populates="users")


class SubKegiatan(Base):
    __tablename__ = "sub_kegiatan"

    id = Column(Integer, primary_key=True, index=True)
    bidang_id = Column(Integer, ForeignKey("bidang.id"), nullable=False)
    kode_sub_kegiatan = Column(String(50), nullable=True)
    nama_sub_kegiatan = Column(String(255), nullable=False)

    bidang = relationship("Bidang", back_populates="sub_kegiatan")
    pengajuan_spp = relationship("PengajuanSPP", back_populates="sub_kegiatan")