from sqlalchemy import Column, Integer, String, Text
from .database import Base
from pydantic import BaseModel
from typing import Optional

# -----------------------------------------------------------------
# SKEMA PYDANTIC (untuk API) - INI KITA UBAH
# Ini adalah "bentuk" data JSON yang akan kita kirim ke frontend.
# -----------------------------------------------------------------
class GadgetSchema(BaseModel):
    id: int
    nama_model: str
    body: Optional[str] = None
    display: Optional[str] = None
    platform: Optional[str] = None
    memory: Optional[str] = None
    main_camera: Optional[str] = None
    selfie_camera: Optional[str] = None
    sound: Optional[str] = None
    comms: Optional[str] = None
    features: Optional[str] = None
    battery: Optional[str] = None
    price: Optional[str] = None
    brand: Optional[str] = None

    model_config = {
        "from_attributes": True
    }

# -----------------------------------------------------------------
# MODEL SQLAlchemy (untuk Database) - INI YANG KITA UBAH
# Kita membuat satu class untuk setiap tabel di MySQL.
# Semua class ini memiliki struktur kolom yang sama.
# -----------------------------------------------------------------

class BaseGadget(Base):
    """
    Kelas dasar abstrak untuk semua tabel ponsel.
    SQLAlchemy akan memetakan kolom-kolom ini ke setiap kelas turunan.
    """
    __abstract__ = True  # Ini bukan tabel, hanya template
    
    id = Column(Integer, primary_key=True, index=True)
    nama_model = Column(String(255), index=True)
    body = Column(Text, nullable=True)
    display = Column(Text, nullable=True)
    platform = Column(Text, nullable=True)
    memory = Column(Text, nullable=True)
    main_camera = Column(Text, nullable=True)
    selfie_camera = Column(Text, nullable=True)
    sound = Column(Text, nullable=True)
    comms = Column(Text, nullable=True)
    features = Column(Text, nullable=True)
    battery = Column(Text, nullable=True)
    price = Column(String(255), nullable=True)

# Sekarang kita buat model konkret untuk setiap tabel
class ApplePhone(BaseGadget):
    __tablename__ = "apple_phones"

class HuaweiPhone(BaseGadget):
    __tablename__ = "huawei_phones"

class InfinixPhone(BaseGadget):
    __tablename__ = "infinix_phones"

class ItelPhone(BaseGadget):
    __tablename__ = "itel_phones"

class OppoPhone(BaseGadget):
    __tablename__ = "oppo_phones"

class RealmePhone(BaseGadget):
    __tablename__ = "realme_phones"

class SamsungPhone(BaseGadget):
    __tablename__ = "samsung_phones"

class TecnoPhone(BaseGadget):
    __tablename__ = "tecno_phones"

class VivoPhone(BaseGadget):
    __tablename__ = "vivo_phones"

class XiaomiPhone(BaseGadget):
    __tablename__ = "xiaomi_phones"

# Daftar semua model tabel untuk di-query
ALL_GADGET_MODELS = [
    ApplePhone,
    HuaweiPhone,
    InfinixPhone,
    ItelPhone,
    OppoPhone,
    RealmePhone,
    SamsungPhone,
    TecnoPhone,
    VivoPhone,
    XiaomiPhone
]
