from fastapi import APIRouter
from models.request_models import PromptRequest
from services.ai_service import generate_text

router = APIRouter()

@router.post("/generate")
def generate(request: PromptRequest):

    result = generate_text(request.prompt)

    return {
        "result": result
    }