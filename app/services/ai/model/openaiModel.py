import openai
from app.services.ai.base import AIModel
from app.core.config import Settings

class OpenAIModel(AIModel):
    def __init__(self):
        openai.api_key = Settings.OPENAI_KEY

    def generate_text(self, prompt: str) -> str:
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}]
        )
        return response["choices"][0]["message"]["content"]
