
import os
from openai import OpenAI


class NovaAI:

    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.model = os.getenv("OPENAI_MODEL", "gpt-6")

        self.client = None

        if self.api_key:
            self.client = OpenAI(
                api_key=self.api_key
            )

        self.instructions = """
You are NOVA, an advanced multilingual AI assistant.

Your capabilities:
- Understand complex questions.
- Perform logical reasoning and problem solving.
- Help with programming and debugging.
- Explain difficult concepts clearly.
- Create step-by-step plans.
- Analyze information supplied by the user.
- Communicate naturally in Hindi, Hinglish and English.

Rules:
- Reply in the language used by the user.
- Be accurate, helpful and clear.
- Never invent facts or claim to have searched the internet
  unless a search tool was actually used.
- Never claim an action was completed unless it really was.
- Ask permission before sensitive external actions.
- Protect passwords, API keys and private information.
"""

    def ask(self, command, history=None):

        if not self.client:
            return (
                "NOVA AI is not connected. "
                "Please configure OPENAI_API_KEY in Render."
            )

        if not command or not command.strip():
            return "Please enter a question."

        messages = []

        if history:
            for item in history[-10:]:
                if item.get("role") in ("user", "assistant"):
                    messages.append({
                        "role": item["role"],
                        "content": str(item.get("content", ""))
                    })

        messages.append({
            "role": "user",
            "content": command.strip()
        })

        try:
            response = self.client.responses.create(
                model=self.model,
                instructions=self.instructions,
                input=messages
            )

            return response.output_text or (
                "I could not generate an answer."
            )

        except Exception as error:
            print("NOVA AI Error:", str(error))
            return (
                "NOVA AI connection mein problem aa rahi hai. "
                "Please check the API configuration."
            )


nova_ai = NovaAI()


def ask_ai(command, history=None):
    return nova_ai.ask(command, history)
    
