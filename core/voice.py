from utils.system import command_exists, run_command

class VoiceEngine:

    def speak(self, text):

        print(f"\nAI: {text}")

        if command_exists("termux-tts-speak"):
            run_command("termux-tts-speak", [text])
