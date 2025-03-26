from app.services.ai.base import AIModel

class LangChainModel(AIModel):
    def __init__(self):
        #self.llm = openai(openai_api_key=Settings.OPENAI_API_KEY)
        pass
    def generate_text(self, prompt: str) -> str:
        return self.llm.predict(prompt)
