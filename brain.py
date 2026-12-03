
from datetime import datetime


class NovaBrain:
    def __init__(self):
        self.name = "NOVA"

    def process(self, command):
        text = command.lower().strip()

        if not text:
            return "Please kuch bolo. Main sun raha hoon!"

        # Greetings
        greetings = [
            "hello", "hi", "hey", "hii",
            "namaste", "नमस्ते", "salaam", "सलाम"
        ]

        if any(word in text for word in greetings):
            return "Hello! Main NOVA hoon. Batao, main aapki kya help kar sakta hoon?"

        # How are you?
        if any(word in text for word in [
            "kaise ho", "kaisa hai", "kaisi ho",
            "how are you", "कैसे हो", "कैसा है"
        ]):
            return "Main bilkul theek hoon! Aap kaise ho?"

        # Name
        if any(word in text for word in [
            "your name", "who are you", "tumhara naam",
            "aapka naam", "naam kya hai", "तुम्हारा नाम"
        ]):
            return "Mera naam NOVA hai. Main aapka personal assistant hoon!"

        # Time
        if any(word in text for word in [
            "time", "samay", "kitne baje", "समय", "वक्त"
        ]):
            return datetime.now().strftime(
                "Abhi %I:%M %p baj rahe hain."
            )

        # Date
        if any(word in text for word in [
            "date", "today", "tarikh", "aaj ki date",
            "तारीख", "आज कौन सा दिन"
        ]):
            return datetime.now().strftime(
                "Aaj %d %B %Y hai."
            )

        # Thanks
        if any(word in text for word in [
            "thank you", "thanks", "shukriya",
            "dhanyawad", "धन्यवाद", "शुक्रिया"
        ]):
            return "Aapka welcome! Main hamesha help ke liye ready hoon."

        # What are you doing?
        if any(word in text for word in [
            "kya kar rahe ho", "what are you doing",
            "kya karte ho", "क्या कर रहे हो"
        ]):
            return "Main aapse baat kar raha hoon aur aapki commands samajhne ki koshish kar raha hoon!"

        # Capabilities
        if any(word in text for word in [
            "help", "what can you do", "kya kar sakte ho",
            "tum kya kar sakte ho", "मदद"
        ]):
            return (
                "Main NOVA hoon! Abhi main greetings, "
                "basic questions, date, time aur simple commands "
                "samajh sakta hoon. Mujhe aur powerful banaya ja raha hai."
            )

        # Goodbye
        if any(word in text for word in [
            "bye", "goodbye", "alvida", "बाय"
        ]):
            return "Goodbye! Phir milenge. NOVA hamesha ready hai!"

        # Default response
        return (
            "Main aapki baat samajhne ki koshish kar raha hoon, "
            "lekin is command ke liye mujhe abhi aur capabilities chahiye."
        )


nova = NovaBrain()


def ask_nova(command):
    return nova.process(command)
