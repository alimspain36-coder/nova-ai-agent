import os
import base64
from google import genai


class NovaAI:

    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")

        self.model = os.getenv(
            "GEMINI_MODEL",
            "gemini-3.5-flash-lite"
        )

        self.image_model = os.getenv(
            "NOVA_IMAGE_MODEL",
            "gemini-2.5-flash-image"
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

    def generate_image(self, prompt):

        if not self.client:
            return {
                "success": False,
                "error": "NOVA AI is not connected."
            }

        if not prompt or not prompt.strip():
            return {
                "success": False,
                "error": "Please enter an image prompt."
            }

        try:
            response = self.client.models.generate_content(
                model=self.image_model,
                contents=(
                    "Generate a high-quality image based on this prompt: "
                    + prompt.strip()
                ),
                config={
                    "response_modalities": ["TEXT", "IMAGE"]
                }
            )

            image_data = None
            mime_type = "image/png"
            description = ""

            for part in response.parts:
                if part.text:
                    description += part.text

                if part.inline_data:
                    image_data = base64.b64encode(
                        part.inline_data.data
                    ).decode("utf-8")

                    mime_type = (
                        part.inline_data.mime_type or "image/png"
                    )

            if not image_data:
                return {
                    "success": False,
                    "error": "The image model did not return an image.",
                    "message": description
                }

            return {
                "success": True,
                "message": description or "Image generated successfully.",
                "image_base64": image_data,
                "mime_type": mime_type
            }

        except Exception as error:
            print("NOVA Image Error:", str(error))
            return {
                "success": False,
                "error": "Image generation failed. Please try again."
            }


nova_ai = NovaAI()


def ask_ai(command, history=None):
    return nova_ai.ask(command, history)


def generate_nova_image(prompt):
    return nova_ai.generate_image(prompt)
            
