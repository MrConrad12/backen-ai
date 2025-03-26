from abc import ABC, abstractmethod

class AIModel(ABC):
    @abstractmethod
    def generate_text(self, prompt: str) -> str:
        pass
