
from datetime import datetime

class NovaBrain:

    def __init__(self):
        self.name = "NOVA"

    def process(self, command):

        text = command.lower().strip()

        # Greeting
        if any(word in text for word in [
            "hello", "hi", "hey", "namaste", "नमस्ते"
        ]):
            return "Hello! I am NOVA. How can I help you?"

        # Identity
        if "your name" in text or "who are you" in text:
            return "I am NOVA, your personal AI assistant."

        # Time
        if "time" in text or "समय" in text:
            return datetime.now().strftime(
                "The current time is %I:%M %p"
            )

        # Date
        if "date" in text or "तारीख" in text:
            return datetime.now().strftime(
                "Today's date is %d %B %Y"
            )

        # Capabilities
        if "help" in text or "what can you do" in text:
            return (
                "I can understand commands, "
                "manage basic tasks and assist you."
            )

        return (
            "I understood your command, but I need "
            "more AI capabilities to complete this task."
        )


nova = NovaBrain()

def ask_nova(command):
    return nova.process(command)
