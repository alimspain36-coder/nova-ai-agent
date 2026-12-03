import os
import json
import base64
import urllib.request
import urllib.error

from google import genai


class NovaAI:

    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")

        self.model = os.getenv(
            "GEMINI_MODEL",
            "gemini-3.5-flash-lite"
        )

        self.cloudflare_account_id = os.getenv(
            "CLOUDFLARE_ACCOUNT_ID"
        )

        self.cloudflare_token = os.getenv(
            "CLOUDFLARE_API_TOKEN"
        )

        self.image_model = "@cf/black-forest-labs/flux-1-schnell"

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

        if not self.cloudflare_account_id or not self.cloudflare_token:
            return {
                "success": False,
                "error": "Cloudflare credentials are missing."
            }

        if not prompt or not prompt.strip():
            return {
                "success": False,
                "error": "Please enter an image prompt."
            }

        url = (
            "https://api.cloudflare.com/client/v4/accounts/"
            + self.cloudflare_account_id
            + "/ai/run/"
            + self.image_model
        )

        payload = json.dumps({
            "prompt": prompt.strip()
        }).encode("utf-8")

        request = urllib.request.Request(
            url,
            data=payload,
            headers={
                "Authorization": "Bearer " + self.cloudflare_token,
                "Content-Type": "application/json"
            },
            method="POST"
        )

        try:
            with urllib.request.urlopen(
                request,
                timeout=120
            ) as response:
                response_data = response.read()

            result = json.loads(response_data.decode("utf-8"))

            if not result.get("success"):
                print("Cloudflare Image Error:", result)
                return {
                    "success": False,
                    "error": "Cloudflare could not generate the image."
                }

            image_data = result.get("result", {}).get("image")

            if not image_data:
                print("Cloudflare returned no image data:", result)
                return {
                    "success": False,
                    "error": "No image was returned."
                }

            return {
                "success": True,
                "message": "NOVA image generated successfully!",
                "image_base64": image_data,
                "mime_type": "image/png"
            }

        except urllib.error.HTTPError as error:
            error_details = error.read().decode(
                "utf-8",
                errors="replace"
            )
            print("Cloudflare HTTP Error:", error.code, error_details)

            return {
                "success": False,
                "error": "Cloudflare image request failed. Check server logs."
            }

        except Exception as error:
            print("Cloudflare Image Error:", str(error))

            return {
                "success": False,
                "error": "Image generation failed. Please try again."
            }


nova_ai = NovaAI()


def ask_ai(command, history=None):
    return nova_ai.ask(command, history)


def generate_nova_image(prompt):
    return nova_ai.generate_image(prompt)
            
