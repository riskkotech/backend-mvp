from pydantic import BaseModel, EmailStr
from typing import Optional


class WaitlistForm(BaseModel):
    nombre: str
    email: EmailStr
    despacho: str
    clientes: Optional[str] = None
    sistema: Optional[str] = None
    frustracion: Optional[str] = None


class ContactForm(BaseModel):
    nombre: str
    empresa: str
    email: EmailStr
    mensaje: str


class SuccessResponse(BaseModel):
    ok: bool
    message: str
