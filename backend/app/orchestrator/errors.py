def normalize_provider_error(error: Exception):
    error_text = str(error).lower()

    if "429" in error_text:
        return {
            "error_type": "rate_limit",
            "event": "gemini_rate_limited",
            "user_message": (
                "Primary provider temporarily unavailable. "
                "Switching to backup provider."
            ),
            "system_status": "degraded"
        }

    if "timeout" in error_text:
        return {
            "error_type": "timeout",
            "event": "provider_timeout",
            "user_message": (
                "Primary provider response timed out. "
                "Fallback provider activated."
            ),
            "system_status": "degraded"
        }

    return {
        "error_type": "unknown",
        "event": "provider_failure",
        "user_message": (
            "Primary provider unavailable. "
            "Using backup provider."
        ),
        "system_status": "degraded"
    }