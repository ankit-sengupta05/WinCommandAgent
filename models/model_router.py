from core.llm_engine import LLMEngine

class ModelRouter:
    def __init__(self):
        self.models = {
            "reasoning": "deepseek-r1:7b",
            "coding": "codellama",
            "general": "gemma"
        }

    def get_engine(self, task_type):
        model = self.models.get(task_type, "deepseek-r1:7b")
        return LLMEngine(model)