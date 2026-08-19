from dataclasses import dataclass

from app.config import Settings


@dataclass(frozen=True)
class SupabaseResources:
    enabled: bool
    reason: str


def get_supabase_resources(settings: Settings) -> SupabaseResources:
    if not settings.supabase_url or not settings.supabase_service_role_key:
        return SupabaseResources(enabled=False, reason="Supabase credentials are not configured.")
    return SupabaseResources(enabled=True, reason="Supabase credentials are configured.")
