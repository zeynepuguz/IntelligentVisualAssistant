#API cevap şemaları

from pydantic import BaseModel


class VLMResponse(BaseModel):
    success: bool
    prompt: str
    answer: str
    model: str