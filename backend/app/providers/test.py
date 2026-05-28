import asyncio
from google.adk.agents import Agent, RunConfig
from google.adk.models.lite_llm import LiteLlm
from google.adk.agents.run_config import StreamingMode
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.genai import types
import json
import os

API_KEY = os.getenv("TRUEFOUNDRY_API_KEY")
chat_agent = Agent(
    name="chat_agent",
    model=LiteLlm(
        model="google-gemini/gemini-3-flash-preview",
        custom_llm_provider="openai",
        base_url="https://gateway.truefoundry.ai",
        api_key=API_KEY,
        max_tokens=2500,
        stream=True,
        extra_headers={
            "X-TFY-METADATA": '{}',
            "X-TFY-LOGGING-CONFIG": '{"enabled": true}',
        },
    ),
    description="Basic example agent",
    instruction="You are a helpful assistant",
    tools=[],
)

async def test() -> str:
    run_config = RunConfig(
      streaming_mode=StreamingMode.SSE
    )
    session_service = InMemorySessionService()
    await session_service.create_session(
        app_name="test_app",
        user_id="user",
        session_id="session"
    )
    runner = Runner(
        agent=chat_agent,
        app_name="test_app",
        session_service=session_service
    )

    content = types.Content(role='user', parts=[types.Part(text="Enter your prompt here")])

    async for event in runner.run_async(
        user_id="user",
        session_id="session",
        new_message=content,
        run_config=run_config
    ):
        if event.content and event.content.parts and event.content.parts[0].text:
            print(event.content.parts[0].text, end="", flush=True)        
      
        if(event.is_final_response()):
          print()
          break

if __name__ == "__main__":
    asyncio.run(test())
