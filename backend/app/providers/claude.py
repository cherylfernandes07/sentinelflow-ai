import os
from anthropic import AsyncAnthropic
from dotenv import load_dotenv

load_dotenv()

client = AsyncAnthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY")
)

class ClaudeProvider:

    async def generate(self, message: str) -> str:

        response = await client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=1024,
            messages=[
                {
                    "role": "user",
                    "content": message
                }
            ]
        )

        return response.content[0].text
    
# import asyncio

# class ClaudeProvider:
#     async def generate(self, message: str) -> str:
#         await asyncio.sleep(0.5)
#         return f"[Claude fallback response]: {message}"