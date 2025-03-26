from fastapi import APIRouter, Depends
from app.models.message import MessageRequest
from app.services.ai.base import AIModel
from app.core.dependencies import get_ai_model

router = APIRouter()

@router.post("/generate")
def generate_text(request: MessageRequest, ai_model: AIModel = Depends(get_ai_model)):
    return {"response": ai_model.generate_text(request.prompt)}
