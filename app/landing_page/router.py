import resend
from fastapi import APIRouter, HTTPException

from app.config import settings
from app.database import get_supabase
from app.landing_page.schemas import WaitlistForm, ContactForm, SuccessResponse

router = APIRouter()


def _send_email(to: list[str], subject: str, html: str) -> None:
    if not settings.resend_api_key:
        return
    resend.api_key = settings.resend_api_key
    resend.Emails.send({
        "from":    settings.resend_from_email,
        "to":      to,
        "subject": subject,
        "html":    html,
    })


@router.post("/waitlist", response_model=SuccessResponse)
def submit_waitlist(form: WaitlistForm):
    try:
        get_supabase().table("waitlist").insert({
            "nombre":      form.nombre,
            "email":       form.email,
            "despacho":    form.despacho,
            "clientes":    form.clientes,
            "sistema":     form.sistema,
            "frustracion": form.frustracion,
        }).execute()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al guardar: {e}")

    _send_email(
        to=[form.email],
        subject="¡Tu lugar en RISKKO está reservado!",
        html=f"""
        <p>Hola <strong>{form.nombre}</strong>,</p>
        <p>Recibimos tu solicitud de acceso anticipado a RISKKO.</p>
        <p>Te contactaremos pronto para agendar tu demo personalizada.</p>
        <br>
        <p>— El equipo de RISKKO</p>
        """,
    )
    _send_email(
        to=["riskko.tech@gmail.com"],
        subject=f"[Waitlist] Nuevo registro: {form.despacho}",
        html=f"""
        <p><strong>Despacho:</strong> {form.despacho}</p>
        <p><strong>Nombre:</strong> {form.nombre}</p>
        <p><strong>Email:</strong> {form.email}</p>
        <p><strong>Clientes:</strong> {form.clientes or '—'}</p>
        <p><strong>Sistema:</strong> {form.sistema or '—'}</p>
        <p><strong>Frustración:</strong> {form.frustracion or '—'}</p>
        """,
    )

    return SuccessResponse(ok=True, message="Lugar reservado. Te contactamos pronto.")


@router.post("/contact", response_model=SuccessResponse)
def submit_contact(form: ContactForm):
    try:
        get_supabase().table("contact").insert({
            "nombre":  form.nombre,
            "empresa": form.empresa,
            "email":   form.email,
            "mensaje": form.mensaje,
        }).execute()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al guardar: {e}")

    _send_email(
        to=["riskko.tech@gmail.com"],
        subject=f"[Contacto] {form.empresa} — {form.nombre}",
        html=f"""
        <p><strong>Empresa:</strong> {form.empresa}</p>
        <p><strong>Nombre:</strong> {form.nombre}</p>
        <p><strong>Email:</strong> {form.email}</p>
        <p><strong>Mensaje:</strong> {form.mensaje}</p>
        """,
    )

    return SuccessResponse(ok=True, message="Mensaje recibido. Te respondemos en menos de 24 horas.")
