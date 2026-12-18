from flask import Blueprint, current_app

ai_bp = Blueprint("ai", __name__, template_folder="../../templates/ai")

AI_NOTICE = (
    "The AI features need an OpenAI API key. "
    "Everything else in the app works without one."
)


def ai_enabled() -> bool:
    """True when an OpenAI key is configured, so the AI surfaces can run."""
    return bool(current_app.config.get("OPENAI_API_KEY"))


from features.ai import routes  # noqa: E402
