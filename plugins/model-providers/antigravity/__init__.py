import providers
from providers.base import ProviderProfile

MODEL_MAPPING = {
    # Standard mappings
    "claude-3-5-sonnet-latest": "claude-sonnet-4-6-thinking",
    "claude-3-5-sonnet-20241022": "claude-sonnet-4-6-thinking",
    "claude-3-5-sonnet-20240620": "claude-sonnet-4-6",
    "claude-3-opus-20240229": "claude-opus-4-6-thinking",
    "claude-3-5-haiku-latest": "claude-sonnet-4-6",
    "gemini-3.5-flash": "gemini-3.5-flash-low",
    "gemini-3-flash": "gemini-3-flash",
    
    # Direct Antigravity mappings (verified 2026-09-03 against live API)
    "claude-opus-4-6-thinking": "claude-opus-4-6-thinking",  # the only working opus ID
    "claude-opus-4-6": "claude-opus-4-6-thinking",         # alias -> thinking variant
    "claude-sonnet-4-6": "claude-sonnet-4-6",               # only sonnet-4-6 works (no -thinking)
    "gemini-3.1-pro-low": "gemini-3.1-pro-low",             # only pro-low works
    "gemini-3.1-pro-high": "gemini-3.1-pro-low",            # high returns 400, fallback to low
    "gemini-3.1-pro": "gemini-3.1-pro-low",
    "gemini-3.6-flash": "gemini-3.6-flash-medium",
    "gemini-3.5-flash": "gemini-3.5-flash-low",
    "gemini-3.5-flash-low": "gemini-3.5-flash-low",

    # Gemini 3.7 Flash family
    "gemini-3.7-flash": "gemini-3-flash-agent",
    "gemini-3.7-flash-high": "gemini-3-flash-agent",
    "gemini-3.7-flash-medium": "gemini-3-flash-agent",
    "gemini-3.7-flash-low": "gemini-3-flash-agent",
    # Gemini 3.8 Flash: UI only - 3.8 not in live API yet (404), maps to 3.7 agent
    "gemini-3.8-flash": "gemini-3-flash-agent",
    "gemini-3.8-flash-medium": "gemini-3-flash-agent",
    "gemini-3.8-flash-high": "gemini-3-flash-agent",
    "gemini-3.8-flash-low": "gemini-3-flash-agent",
    # GPT-OSS 120B
    "gpt-oss-120b": "gpt-oss-120b-medium",
    "gpt-oss-120b-medium": "gpt-oss-120b-medium",
}

class AntigravityProfile(ProviderProfile):
    def fetch_models(
        self,
        *,
        api_key: str | None = None,
        base_url: str | None = None,
        timeout: float = 8.0,
        **kwargs
    ) -> list[str] | None:
        return list(MODEL_MAPPING.keys())

antigravity = AntigravityProfile(
    name="antigravity",
    aliases=("agy",),
    display_name="Google Antigravity",
    description="Query Gemini and Claude models directly using your Google OAuth accounts pool",
    signup_url="https://github.com/mrhisyammm/opencode-antigravity-auth",
    env_vars=("ANTIGRAVITY_API_KEY", "ANTIGRAVITY_BASE_URL"),
    base_url="http://127.0.0.1:8999/v1",
    auth_type="api_key",
    default_aux_model="gemini-3.7-flash",
    fallback_models=tuple(MODEL_MAPPING.keys()),
)

providers.register_provider(antigravity)
