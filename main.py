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
ui.render(last_output)


def show_result(text):
    print("\n" + "=" * 58)
    print("RESULT")
    print("=" * 58)
    print(text)

while True:

    cmd = input("\nPIKACHU > ").strip().lower()

    if cmd == "exit":

        voice.speak("Goodbye")

        break

    elif cmd == "security":

        result = security.activate()
        last_output = result.get("message", "Security mode activated")
        show_result(last_output)

    elif cmd.startswith("remember "):

        _, _, value = cmd.partition("remember ")
        key, _, stored_value = value.partition("=")

        if key and stored_value:
            memory.save(key.strip(), stored_value.strip())
            last_output = f"Remembered {key.strip()}"
            voice.speak(last_output)
            show_result(last_output)
        else:
            last_output = "Usage: remember key=value"
            show_result(last_output)

    elif cmd in {"clear", "dashboard", "ui"}:

        last_output = "Dashboard refreshed."
        ui.render(last_output)

    else:

        result = brain.process(cmd)
        if result.get("output"):
            last_output = result["output"]
        elif result.get("message"):
            last_output = result["message"]
        else:
            last_output = "Done"
        show_result(last_output)
