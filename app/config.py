from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Supabase — use Publishable key for public ops, Secret key for admin (bypasses RLS)
    supabase_url:            str = ""
    supabase_publishable_key: str = ""
    supabase_secret_key:     str = ""

    # Resend — email delivery
    resend_api_key:   str = ""
    resend_from_email: str = "RISKKO <noreply@riskko.tech>"

    # CORS — set to your Vercel frontend URL in production
    frontend_url: str = "http://localhost:3000"

    # Internal
    environment: str = "development"

    model_config = {"env_file": ".env", "extra": "ignore"}


settings = Settings()
