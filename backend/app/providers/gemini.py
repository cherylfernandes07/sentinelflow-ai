import asyncio
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

# Tier 1: gemini-2.5-pro
#    ↓ fail/timeout
# Tier 2: gemini-2.5-flash
#    ↓ fail/slow
# Tier 3: OpenAI

PRIMARY_MODEL = "models/gemini-2.5-pro"
FALLBACK_MODEL = "models/gemini-2.5-flash"

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

class GeminiProvider:

    async def generate(self, message: str) -> str:

        try:

            response = await asyncio.to_thread(
                client.models.generate_content,
                model=PRIMARY_MODEL,
                contents=message,
            )

            return response.text

        except Exception as e:
            raise Exception(f"Gemini failed: {repr(e)}")