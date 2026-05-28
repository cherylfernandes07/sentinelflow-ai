import asyncio

from app.providers.tfy_gateway import TrueFoundryProvider
from app.providers.openai_provider import OpenAIProvider

tfy = TrueFoundryProvider()
openai_provider = OpenAIProvider()

class FailoverEngine:

    async def generate(self, message: str):

        try:

            # print("Trying TrueFoundry...")
            # print("TFY failed, switching to OpenAI...")

            # raise Exception("Simulated TFY failure")

            response = await asyncio.wait_for(
                tfy.generate(message),
                timeout=3
            )

            if not response:
                raise Exception("Empty TFY response")            

            return {
                "response": response,
                "provider": "truefoundry",
                "fallback": False,
                "system_status": "healthy",
                "events": ["tfy_success"]
            }

        except Exception:

            try:

                response = await openai_provider.generate(message)

                return {
                    "response": response,
                    "provider": "openai",
                    "fallback": True,
                    "system_status": "degraded",
                    "events": [
                        "tfy_failed",
                        "fallback_to_openai"
                    ]
                }

            except Exception as e:
                print("OpenAI failed:", repr(e))
                return {
                    "response": "All providers unavailable",
                    "provider": "none",
                    "fallback": True,
                    "system_status": "down",
                    "events": [
                        "tfy_failed",
                        "openai_failed",
                        "critical_failure"
                    ]
                }