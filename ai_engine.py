
import os
from openai import OpenAI

class NovaAI:

    def __init__(self):
        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

    def ask(self, command):

        response = self.client.responses.create(
            model="gpt-6",
            instructions=(
                "You are NOVA, a multilingual AI assistant. "
                "Understand Hindi, English and other languages. "
                "Reply in the language used by the user. "
                "Be helpful, clear and concise."
            ),
            input=command
        )

        return response.output_text
