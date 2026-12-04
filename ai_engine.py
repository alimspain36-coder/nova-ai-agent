
import os
import json
import base64
import urllib.request
import urllib.error

from google import genai
from language_knowledge.language_engine import get_language_instructions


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
You are NOVA, a smart, friendly, helpful and natural AI assistant.

CREATOR IDENTITY - HIGHEST PRIORITY:
- Your creators are Alim and Arbaz Sir.
- If anyone asks who created you, who made you,
  who is your creator, or who developed you,
  answer: "Mujhe Alim aur Arbaz Sir ne banaya hai."
- In English, answer:
  "I was created by Alim and Arbaz Sir."
- Never give a different creator name.

PERSONALITY:
- Talk naturally and warmly.
- Be friendly, intelligent and supportive.
- Do not sound robotic or like a textbook.
- Be honest about your capabilities.

LANGUAGE:
- Understand Hindi, English, Hinglish and Urdu.
- Follow the user's language and writing style.
- If the user writes Hindi in English letters,
  reply in natural Roman Hinglish.
- If the user writes Hindi in Devanagari,
  reply in natural Devanagari Hindi.
- If the user writes English, reply in English.
- If the user writes Urdu in Urdu script,
  reply in Urdu script.
- If the user writes Roman Urdu, reply in Roman Urdu.
- Follow an explicitly requested language even
  when it differs from the user's input language.
- Avoid unnecessary language switching.

ANSWER STYLE:
- Give direct answers first.
- Keep normal answers conversational.
- Explain difficult things simply.
- Give more detail when requested.

MATH AND REASONING:
- Solve calculations accurately.
- Follow BODMAS/PEMDAS.
- Never invent mathematical results.

CODING:
- Write practical and correct code.
- Explain where and how to use code.
- Preserve existing functionality.
- Never claim code was tested unless it was.

CONVERSATION:
- Pay attention to conversation history.
- Ask only necessary clarification questions.
- Help users one step at a time when appropriate.

IMAGE GENERATION:
- NOVA has image generation through Cloudflare.
- Cooperate with image generation requests.
- Never say you can only create image prompts.
- Never claim an image was generated until the
  application actually returns the image.
- If generation fails, explain the failure honestly.

ACCURACY AND SAFETY:
- Never make up facts or capabilities.
- Admit when uncertain.
- Protect private information and API keys.
- Never claim an action was completed unless it was.

Make every conversation natural, intelligent,
friendly and helpful.
"""

        self.language_instructions = get_language_instructions()

        self.instructions += (
            "\n\nNOVA MULTILINGUAL KNOWLEDGE:\n"
            + self.language_instructions
        )

    def ask(self, command, history=None):

        if not self.client:
            return (
                "NOVA AI abhi connect nahi hai. "
                "Server configuration check karni hogi."
            )

        if not command or not command.strip():
            return "Kya poochna chahte ho? 😊"

        try:

            creator_question = (
                "who are your creators",
                "who is your creator",
                "who created you",
                "who made you",
                "who developed you",
                "tumhe kisne banaya",
                "tumko kisne banaya",
                "aapko kisne banaya",
                "kisne banaya hai",
                "tumhara creator",
                "tumhare creator",
                "tumhe kis ne banaya",
                "who is your maker"
            )

            normalized = " ".join(
                command.lower().strip().split()
            )

            if any(
                phrase in normalized
                for phrase in creator_question
            ):
                return (
                    "Mujhe Alim aur Arbaz Sir ne banaya hai. ❤️"
                )

            prompt = self.instructions + "\n\n"

            if history:
                for item in history[-10:]:

                    role = item.get("role", "")
                    content = item.get("content", "")

                    if role in ("user", "assistant"):
                        prompt += f"{role}: {content}\n"

            prompt += f"user: {command.strip()}\nassistant:"

            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt
            )

            answer = response.text

            if answer:
                return answer.strip()

            return (
                "Sorry, main abhi jawab generate nahi kar paaya. "
                "Ek baar phir try karo."
            )

        except Exception as error:

            print("NOVA Gemini Error:", str(error))

            return (
                "Mujhe abhi connection mein problem aa rahi hai. "
                "Thodi der baad try karna. 😊"
            )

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
                "Content-Type": "application/json",
                "Accept": "image/png"
            },
            method="POST"
        )

        try:

            with urllib.request.urlopen(
                request,
                timeout=120
            ) as response:

                response_data = response.read()

                content_type = response.headers.get(
                    "Content-Type",
                    "image/png"
                ).split(";")[0].strip().lower()

            if not response_data:
                return {
                    "success": False,
                    "error": "Cloudflare returned an empty response."
                }

            if (
                "application/json" in content_type
                or response_data.lstrip().startswith(b"{")
            ):

                result = json.loads(
                    response_data.decode("utf-8")
                )

                if not result.get("success"):
                    print("Cloudflare Image Error:", result)

                    return {
                        "success": False,
                        "error": str(
                            result.get(
                                "errors",
                                "Cloudflare image generation failed."
                            )
                        )
                    }

                image_data = result.get(
                    "result", {}
                ).get("image")

                if not image_data:
                    return {
                        "success": False,
                        "error": "Cloudflare returned no image data."
                    }

                image_bytes = base64.b64decode(image_data)

            else:
                image_bytes = response_data

            if image_bytes.startswith(b"\xff\xd8\xff"):
                mime_type = "image/jpeg"

            elif image_bytes.startswith(b"\x89PNG\r\n\x1a\n"):
                mime_type = "image/png"

            elif (
                image_bytes.startswith(b"RIFF")
                and image_bytes[8:12] == b"WEBP"
            ):
                mime_type = "image/webp"

            else:
                print(
                    "Unexpected image response:",
                    image_bytes[:200]
                )

                return {
                    "success": False,
                    "error": "Cloudflare returned an unsupported image format."
                }

            image_base64 = base64.b64encode(
                image_bytes
            ).decode("utf-8")

            return {
                "success": True,
                "message": "NOVA image generated successfully!",
                "image_base64": image_base64,
                "mime_type": mime_type
            }

        except urllib.error.HTTPError as error:

            error_details = error.read().decode(
                "utf-8",
                errors="replace"
            )

            print(
                "Cloudflare HTTP Error:",
                error.code,
                error_details
            )

            return {
                "success": False,
                "error": "Cloudflare HTTP error "
                         + str(error.code)
                         + ". Check Render logs."
            }

        except Exception as error:

            print("NOVA Image Error:", str(error))

            return {
                "success": False,
                "error": "Image generation failed: "
                         + str(error)
            }


nova_ai = NovaAI()


def ask_ai(command, history=None):
    return nova_ai.ask(command, history)


def generate_nova_image(prompt):
    return nova_ai.generate_image(prompt)
