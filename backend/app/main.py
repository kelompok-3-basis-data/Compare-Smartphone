from fastapi import FastAPI
from .routers import gadget
from fastapi.middleware.cors import CORSMiddleware
from .database import engine
from . import models # Pastikan ini di-import

# Ini akan membuat tabel jika belum ada (berguna untuk masa depan)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Perbandingan Gadget")

# Pengaturan CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://192.168.1.2:3000"], # Tambahkan IP ini
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(gadget.router, prefix="/api", tags=["Gadgets"])

@app.get("/")
def read_root():
    return {"message": "Selamat datang di API Perbandingan Gadget"}
