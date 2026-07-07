from app.services.llm_service import LLMService


class Planner:

    def __init__(self):
        self.llm = LLMService()

    def plan(self, history):
        return self.llm.chat(history)
