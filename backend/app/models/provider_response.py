from pydantic import BaseModel
from typing import Optional

class ProviderResponse(BaseModel):
    response: str
    provider: str

    fallback: bool = False
    system_status: str = "healthy"

    user_message: Optional[str] = None

    events: list[str] = []

    error_type: Optional[str] = None