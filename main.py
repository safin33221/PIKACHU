from core.voice import VoiceEngine
from core.brain import Brain
from core.security import SecurityEngine
from ui.dashboard import Dashboard
from core.memory import Memory

voice = VoiceEngine()
brain = Brain()
security = SecurityEngine()
memory = Memory()
ui = Dashboard(brain.available_commands())
last_output = "PIKACHU ready. Type help to see commands."

voice.speak("PIKACHU initialized")

while True:

    ui.render(last_output)

    cmd = input("\nPIKACHU > ").lower()

    if cmd == "exit":

        voice.speak("Goodbye")

        break

    elif cmd == "security":

        result = security.activate()
        last_output = result.get("message", "Security mode activated")

    elif cmd.startswith("remember "):

        _, _, value = cmd.partition("remember ")
        key, _, stored_value = value.partition("=")

        if key and stored_value:
            memory.save(key.strip(), stored_value.strip())
            last_output = f"Remembered {key.strip()}"
            voice.speak(last_output)
        else:
            last_output = "Usage: remember key=value"

    elif cmd == "clear":

        last_output = "Screen cleared."

    else:

        result = brain.process(cmd)
        if result.get("output"):
            last_output = result["output"]
        elif result.get("message"):
            last_output = result["message"]
        else:
            last_output = "Done"
