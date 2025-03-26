from fastapi import APIRouter, HTTPException
from app.services.ai.ai_manager import AIManager

router = APIRouter()

@router.post("/generate/")
async def generate_text(prompt: str):
    ai = AIManager()
    try:
        response = ai.generate_text("openai",prompt)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


