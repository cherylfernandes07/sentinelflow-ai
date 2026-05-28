import os
from google.adk.agents import Agent, RunConfig
from google.adk.models.lite_llm import LiteLlm
from google.adk.agents.run_config import StreamingMode
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("TRUEFOUNDRY_API_KEY")
print("TFY KEY EXISTS:", bool(API_KEY))

agent = Agent(
    name="chat_agent",
    model=LiteLlm(
        model="google-gemini/gemini-3-flash-preview",
        custom_llm_provider="openai",
        base_url="https://gateway.truefoundry.ai",
        api_key=API_KEY,
        max_tokens=2500,
        stream=False,
    ),
    description="SentinelFlow agent",
    instruction="You are a reliable AI assistant.",
    tools=[],
)

session_service = InMemorySessionService()

runner = Runner(
    agent=agent,
    app_name="sentinelflow",
    session_service=session_service,
)

class TrueFoundryProvider:

    async def generate(
        self,
        message: str,
        user_id: str = "user",
        session_id: str = "session"
    ) -> str:
        try:
            await session_service.create_session(
                app_name="sentinelflow",
                user_id=user_id,
                session_id=session_id
            )
        except:
            pass
        content = types.Content(
            role="user",
            parts=[types.Part(text=message)]
        )

        # run_config = RunConfig(
        #     streaming_mode=StreamingMode.SSE
        # )

        run_config = RunConfig()

        chunks = []

        async for event in runner.run_async(
            user_id=user_id,
            session_id=session_id,
            new_message=content,
            run_config=run_config
        ):

            if event.content:

                for part in event.content.parts:

                    if hasattr(part, "text") and part.text:
                        chunks.append(part.text)

        return "".join(chunks).strip()   