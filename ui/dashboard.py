import os
import random
import time
from datetime import datetime

class Dashboard:

    def __init__(self, commands=None):

        self.commands = commands or {}

    def glitch(self, text):

        chars = "█▓▒░<>/=+*#@"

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

            "[+] Booting PIKACHU CORE...",
            "[+] Loading Neural Engine...",
            "[+] Initializing Security Layer...",
            "[+] Connecting Event System...",
            "[+] Loading AI Modules...",
            "[+] Mounting Memory Core...",
            "[+] Activating Surveillance System...",
            "[+] Starting WebSocket Streams...",
            "[+] System Online..."
        ]

        print("\n")

        for log in boot_logs:

            print(self.glitch(log))

            time.sleep(0.15)

        time.sleep(0.5)

    def render(self):

        self.boot_sequence()

        command_lines = "\n".join(

            f"  ⚡ {name:<12} :: {description}"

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
            PIKACHU AI CONTROL SYSTEM BY - SAFIN
==========================================================

STATUS          :: ONLINE
AI CORE         :: ACTIVE
SECURITY        :: ARMED
EVENT SYSTEM    :: RUNNING
SURVEILLANCE    :: ENABLED
MEMORY CORE     :: CONNECTED
WEBSOCKET       :: LIVE
TIME            :: {current_time}

==========================================================

COMMAND CENTER

{command_lines}

  ⚡ security     :: Activate security mode
  ⚡ monitor      :: Start monitoring system
  ⚡ scan         :: Scan local network
  ⚡ memory       :: Open memory system
  ⚡ logs         :: Show system logs
  ⚡ clear        :: Clear terminal
  ⚡ exit         :: Shutdown PIKACHU

==========================================================

LIVE SYSTEM LOGS

[+] Neural engine initialized
[+] Security modules armed
[+] AI assistant online
[+] Plugins synchronized
[+] Surveillance engine active
[+] Awaiting operator command...

==========================================================

root@pikachu:~#
""")