import os

from openai import OpenAI

from .prompts import build_prompt


class LlmService:
    def __init__(self, api_key: str | None = None, model: str | None = None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY", "")
        self.model = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    def build_request(self, action: str, text: str) -> dict:
        prompt = build_prompt(action, text)
        return {
            "model": self.model,
            "input": prompt,
        }

    def generate(self, action: str, text: str) -> str:
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY is not set")

        request_payload = self.build_request(action, text)
        client = OpenAI(api_key=self.api_key)
        response = client.responses.create(**request_payload)
        return response.output_text.strip()
