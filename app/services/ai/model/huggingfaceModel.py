from huggingface_hub import InferenceClient

from app.core.config import Settings
from app.services.ai.base import AIModel

class HuggingFaceModel(AIModel):
    def __init__(self):
        self.llm = InferenceClient(
            provider="hf-inference",
            api_key=Settings.HUGGINGFACE_KEY,
        )
    def image_to_text(self, img_path: str, model:str = "Salesforce/blip-image-captioning-base") -> str:
        return self.llm.image_to_text(img_path, model=model)

    def generate_text(self, prompt:str, model:str):
        return self.llm.chat(prompt, model)