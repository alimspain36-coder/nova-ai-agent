
class NovaBrain:

    def __init__(self):
        self.name = "NOVA"
        self.status = "Ready"

    def process(self, command):
        command = command.strip()

        if not command:
            return "Please give me a command."

        return f"I received your command: {command}"


nova = NovaBrain()

def ask_nova(command):
    return nova.process(command)
