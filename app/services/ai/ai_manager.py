from app.services.ai.model.huggingfaceModel import HuggingFaceModel
from app.services.ai.model.langchainModel import LangChainModel
from app.services.ai.model.openaiModel import OpenAIModel


class AIManager:
    def __init__(self):
        self.models = {
            "huggingface": HuggingFaceModel(),
            "openai": OpenAIModel(),
            "langchain": LangChainModel(),
        }

    def generate_text(self, model_name: str, input_data: str) -> str:
        if model_name not in self.models:
            return "Modèle IA non reconnu."
        return self.models[model_name].generate_text(input_data)
