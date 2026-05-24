import os
import random
import time
from datetime import datetime


class Dashboard:
    def __init__(self, commands=None):
        self.commands = commands or {}
        self.booted = False

    def glitch(self, text):
        chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ<>/=+*#@"
        output = ""

        for char in text:
            if random.random() < 0.03:
                output += random.choice(chars)
            else:
                output += char

        return output

    def boot_sequence(self):
        os.system("cls" if os.name == "nt" else "clear")

        boot_logs = [
            "[+] Booting PIKACHU...",
            "[+] Loading neural engine...",
            "[+] Initializing security layer...",
            "[+] Connecting event system...",
            "[+] Loading AI modules...",
            "[+] Mounting memory core...",
            "[+] Starting dashboard backend...",
            "[+] System online...",
        ]

        print("")
        for log in boot_logs:
            print(self.glitch(log))
            time.sleep(0.08)

        time.sleep(0.2)

    def render(self, last_output="System ready."):
        if not self.booted:
            self.boot_sequence()
            self.booted = True

        command_lines = "\n".join(
            f"  > {name:<12} :: {description}"
            for name, description in self.commands.items()
        )
        current_time = datetime.now().strftime("%H:%M:%S")

        os.system("cls" if os.name == "nt" else "clear")

        print(f"""
                                                            
    ██████╗ ██╗██╗  ██╗ █████╗  ██████╗██╗  ██╗██╗   ██╗
    ██╔══██╗██║██║ ██╔╝██╔══██╗██╔════╝██║  ██║██║   ██║
    ██████╔╝██║█████╔╝ ███████║██║     ███████║██║   ██║
    ██╔═══╝ ██║██╔═██╗ ██╔══██║██║     ██╔══██║██║   ██║
    ██║     ██║██║  ██╗██║  ██║╚██████╗██║  ██║╚██████╔╝
    ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝ ╚═════╝

==========================================================
            PIKACHU AI CONTROL SYSTEM BY SAFIN
==========================================================

STATUS          :: ONLINE
AI CORE         :: ACTIVE
SECURITY        :: ARMED
EVENT SYSTEM    :: RUNNING
MEMORY CORE     :: CONNECTED
TIME            :: {current_time}

==========================================================

COMMAND CENTER

{command_lines}
  > security     :: Activate security mode
  > remember     :: Save memory: remember key=value
  > clear        :: Clear terminal
  > exit         :: Shutdown PIKACHU

==========================================================

LAST RESULT

{last_output}

==========================================================

PIKACHU terminal ready.
""")
