import enum

class RoleEnum(str, enum.Enum):
    admin = "admin"
    user = "user"  # BPP / Staf Bidang

class JenisUsulanEnum(str, enum.Enum):
    GU = "GU"
    TU = "TU"

class StatusUsulanEnum(str, enum.Enum):
    menunggu_verifikasi = "menunggu_verifikasi"
    disetujui = "disetujui"
    ditolak = "ditolak"

class StatusVerifikasiSPJEnum(str, enum.Enum):
    menunggu_verifikasi = "menunggu_verifikasi"
    sesuai = "sesuai"
    tidak_sesuai = "tidak_sesuai"

class JenisBuktiEnum(str, enum.Enum):
  kuitansi = "kuitansi"
  nota = "nota"
  daftar_hadir = "daftar_hadir"
  surat_undangan = "surat_undangan"
  pajak = "pajak"
  rekap_pajak = "rekap_pajak"

class StatusValidasiEnum(str, enum.Enum):
    valid = "valid"
    tidak_valid = "tidak_valid"