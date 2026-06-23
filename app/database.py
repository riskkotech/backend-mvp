from supabase import create_client, Client
from app.config import settings

_client: Client | None = None


def get_supabase() -> Client:
    """Return a singleton Supabase admin client (uses secret key — bypasses RLS)."""
    global _client
    if _client is None:
        if not settings.supabase_url or not settings.supabase_secret_key:
            raise RuntimeError(
                "SUPABASE_URL and SUPABASE_SECRET_KEY must be set in environment."
            )
        _client = create_client(settings.supabase_url, settings.supabase_secret_key)
    return _client
