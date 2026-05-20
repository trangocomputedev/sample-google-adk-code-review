import asyncio
import json
import sys
from dotenv import load_dotenv
load_dotenv()

from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from src.agents import code_review_orchestrator


async def review_diff(diff_text: str) -> dict:
    session_service = InMemorySessionService()
    session = await session_service.create_session(
        app_name="code-review-pipeline",
        user_id="ci-bot",
    )
    runner = Runner(
        agent=code_review_orchestrator,
        app_name="code-review-pipeline",
        session_service=session_service,
    )
    from google.genai import types
    response = await runner.run_async(
        user_id="ci-bot",
        session_id=session.id,
        new_message=types.Content(
            role="user",
            parts=[types.Part(text=diff_text)],
        ),
    )
    last = [e async for e in response][-1]
    return json.loads(last.content.parts[0].text)


if __name__ == "__main__":
    diff = open(sys.argv[1]).read()
    result = asyncio.run(review_diff(diff))
    print(json.dumps(result, indent=2))
