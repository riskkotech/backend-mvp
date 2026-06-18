from fastapi import APIRouter

from app.landing_page.schemas import WaitlistForm, ContactForm, SuccessResponse

router = APIRouter()


@router.post("/waitlist", response_model=SuccessResponse)
def submit_waitlist(form: WaitlistForm):
    # TODO: save to Supabase
    # from app.config import settings
    # supabase = create_client(settings.supabase_url, settings.supabase_key)
    # supabase.table("waitlist").insert(form.model_dump()).execute()
    print(f"[waitlist] {form.email} — {form.despacho}")
    return SuccessResponse(ok=True, message="Lugar reservado. Te contactamos pronto.")


@router.post("/contact", response_model=SuccessResponse)
def submit_contact(form: ContactForm):
    # TODO: save to Supabase + send email via Resend
    print(f"[contact] {form.email} — {form.empresa}")
    return SuccessResponse(ok=True, message="Mensaje recibido. Te respondemos en menos de 24 horas.")
