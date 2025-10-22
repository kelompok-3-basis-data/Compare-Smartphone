from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models
from ..database import get_db
from ..models import GadgetSchema
from typing import List, Dict, Type

router = APIRouter()

#Buat sebuah "peta" untuk mencocokkan string brand dengan Model tabelnya
#Ini PENTING untuk endpoint baru kita
GADGET_MODEL_MAP: Dict[str, Type[models.BaseGadget]] = {
    model.__tablename__: model for model in models.ALL_GADGET_MODELS
}


@router.get("/all_gadgets", response_model=List[GadgetSchema], tags=["Gadgets (All)"])
def get_all_gadgets(db: Session = Depends(get_db)):
    """
    #Mengambil data dari SEMUA tabel ponsel dan menggabungkannya.
   # Kita juga menambahkan field 'brand' secara manual.
    """
    all_gadgets = []
    
    for table_model in models.ALL_GADGET_MODELS:
        brand_name = table_model.__tablename__
        gadgets_from_brand = db.query(table_model).all()
        
        for gadget in gadgets_from_brand:
            # Ubah model SQLAlchemy menjadi Pydantic Schema
            gadget_schema = GadgetSchema.model_validate(gadget)
            
            # Tambahkan brand secara manual
            gadget_schema.brand = brand_name
            
            all_gadgets.append(gadget_schema)
            
    return all_gadgets


@router.get("/gadget/{brand}/{gadget_id}", response_model=GadgetSchema, tags=["Gadgets (Single)"])
def get_gadget_by_id(brand: str, gadget_id: int, db: Session = Depends(get_db)):
    """
    #Mengambil satu gadget spesifik berdasarkan brand (nama tabel) dan ID-nya.
    #Contoh: /api/gadget/apple_phones/1
    """
    
    # 1. Cari model tabel yang benar dari "peta" kita
    table_model = GADGET_MODEL_MAP.get(brand)
    
    # 2. Jika brand tidak ditemukan, kirim error 404
    if not table_model:
        raise HTTPException(status_code=404, detail="Brand not found")
        
    # 3. Query gadget spesifik dari tabel yang benar
    gadget = db.query(table_model).filter(table_model.id == gadget_id).first()
    
    # 4. Jika gadget tidak ditemukan, kirim error 404
    if not gadget:
        raise HTTPException(status_code=404, detail="Gadget not found")
        
    # 5. Ubah ke Pydantic dan tambahkan brand
    gadget_schema = GadgetSchema.model_validate(gadget)
    gadget_schema.brand = brand

    return gadget_schema
