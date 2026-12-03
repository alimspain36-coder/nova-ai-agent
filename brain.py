class NovaBrain:

    def __init__(self):
        self.name = "NOVA"

    def process(self, command):
        return f"NOVA received: {command}"


nova = NovaBrain()

def ask_nova(command):
    return nova.process(command)
