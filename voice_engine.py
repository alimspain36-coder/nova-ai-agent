
class NovaVoice:

    def __init__(self):
        self.language = "auto"
        self.status = "ready"

    def process_voice_text(self, text):

        if not text or not text.strip():
            return {
                "success": False,
                "message": "No voice command received"
            }

        return {
            "success": True,
            "command": text.strip(),
            "status": "received",
            "assistant": "NOVA"
        }


voice = NovaVoice()
