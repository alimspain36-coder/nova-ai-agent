import os
from google import genai


class NovaAI:

    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.model = os.getenv(
            "GEMINI_MODEL",
            "gemini-2.5-flash"
        )

        self.client = None

        if self.api_key:
            self.client = genai.Client(
                api_key=self.api_key
            )

        self.instructions = """
You are NOVA, an advanced multilingual AI assistant.

Your abilities:
- Understand complex questions.
- Solve reasoning and coding problems.
- Explain difficult concepts.
- Create step-by-step plans.
- Analyze information.
- Communicate in Hindi, Hinglish and English.

Rules:
- Reply in the user's language.
- Be accurate and clear.
- Never invent facts or sources.
- Never claim an action was completed unless it was.
- Ask permission before sensitive actions.
- Protect private information.
"""

    def ask(self, command, history=None):

        if not self.client:
            return "NOVA AI is not connected. Check GEMINI_API_KEY."

        if not command or not command.strip():
            return "Please enter a question."

        try:
            prompt = self.instructions + "\n\n"

            if history:
                for item in history[-10:]:
                    role = item.get("role", "")
                    content = item.get("content", "")

                    if role in ("user", "assistant"):
                        prompt += f"{role}: {content}\n"

            prompt += f"user: {command.strip()}"

            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt
            )

            return response.text or "NOVA could not generate an answer."

        except Exception as error:
            print("NOVA Gemini Error:", str(error))
            return "NOVA AI connection error. Please try again."

 
nova_ai = NovaAI()


def ask_ai(command, history=None):
    return nova_ai.ask(command, history)
    
