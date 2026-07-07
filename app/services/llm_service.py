from google import genai
from app.config import GOOGLE_API_KEY

client = genai.Client(api_key=GOOGLE_API_KEY)


class LLMService:
    SYSTEM_PROMPT = """
You are a Senior DevOps Engineer.

You help users with:
- Linux
- Docker
- Kubernetes
- Git
- Jenkins
- Terraform
- CI/CD

Answer clearly and professionally.
"""

    def chat(self, history):
        prompt = self.SYSTEM_PROMPT + "\n\n"

        for msg in history:
            role = msg["role"]
            content = msg["content"]
            prompt += f"{role}: {content}\n"

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text
