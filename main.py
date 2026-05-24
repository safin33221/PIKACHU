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

voice.speak("CyberCore initialized")

while True:

    ui.render()

    cmd = input("\nCyberCore > ").lower()

    if cmd == "exit":

        voice.speak("Goodbye")

        break

    elif cmd == "security":

        security.activate()

    elif cmd.startswith("remember "):

        _, _, value = cmd.partition("remember ")
        key, _, stored_value = value.partition("=")

        if key and stored_value:
            memory.save(key.strip(), stored_value.strip())
            voice.speak(f"Remembered {key.strip()}")
        else:
            print("\nUsage: remember key=value")

    else:

        result = brain.process(cmd)
        if result.get("output"):
            print(result["output"])
        elif result.get("message"):
            print(result["message"])
