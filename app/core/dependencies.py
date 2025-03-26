from fastapi import Depends

from app.services.ai.model.langchainModel import LangChainModel
from app.services.ai.model.openaiModel import OpenAIModel



def get_ai_model(model_name: str = "openai"):
    models = {
        "openai": OpenAIModel(),
        #"huggingface": HuggingFaceModel(),
        "langchain": LangChainModel(),
    }
    return models.get(model_name, OpenAIModel())  # Par défaut OpenAI
