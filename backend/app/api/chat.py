from fastapi import APIRouter
from pydantic import BaseModel

from app.orchestrator.failover import FailoverEngine

router = APIRouter()

engine = FailoverEngine()


class ChatRequest(BaseModel):
    message: str


@router.post("/chat")
async def chat(request: ChatRequest):

    result = await engine.generate(request.message)

    return result


# from fastapi import APIRouter
# from pydantic import BaseModel
# from app.orchestrator.failover import FailoverEngine

# router = APIRouter()
# engine = FailoverEngine()

# class ChatRequest(BaseModel):
#     message: str

# @router.post("/chat")
# async def chat(request: ChatRequest):
#     result = await engine.generate(request.message)
#     return result