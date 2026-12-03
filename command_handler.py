
from brain import ask_nova
from voice_engine import voice

def handle_command(command, source="text"):

    if source == "voice":
        result = voice.process_voice_text(command)

        if not result["success"]:
            return result

        command = result["command"]

    response = ask_nova(command)

    return {
        "success": True,
        "input": command,
        "source": source,
        "response": response
    }
