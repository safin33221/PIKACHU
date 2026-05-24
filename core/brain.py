from plugins.youtube.plugin import open_youtube
from plugins.google import open_google
from plugins.wifi import wifi_info
from plugins.battery import battery_info
from plugins.camera import take_photo
from plugins.lock import lock_screen
from plugins.scanner import network_scan
from plugins.ai import answer
from core.event_bus import event_bus
from utils.logger import log

class Brain:

    def __init__(self):
        self.commands = {
            "youtube": {
                "description": "Open YouTube",
                "handler": lambda _cmd: open_youtube(),
            },
            "google": {
                "description": "Open Google",
                "handler": lambda _cmd: open_google(),
            },
            "wifi": {
                "description": "Show Wi-Fi connection info",
                "handler": lambda _cmd: wifi_info(),
            },
            "battery": {
                "description": "Show battery status",
                "handler": lambda _cmd: battery_info(),
            },
            "photo": {
                "description": "Take a photo with the Termux camera API",
                "handler": lambda _cmd: take_photo(),
            },
            "lock": {
                "description": "Lock the Android screen",
                "handler": lambda _cmd: lock_screen(),
            },
            "scan": {
                "description": "Run nmap against a target, for example: scan 192.168.1.1",
                "handler": self._scan,
            },
            "ask": {
                "description": "Ask the local assistant a question",
                "handler": self._ask,
            },
            "help": {
                "description": "Show available commands",
                "handler": lambda _cmd: self.help(),
            },
        }

    def available_commands(self):
        return {
            name: data["description"]
            for name, data in self.commands.items()
        }

    def help(self):
        lines = ["Available commands:"]
        for name, description in self.available_commands().items():
            lines.append(f"- {name}: {description}")

        message = "\n".join(lines)
        print(f"\n{message}")
        return {"ok": True, "message": message, "output": message}

    def process(self, cmd):

        cmd = (cmd or "").strip().lower()

        if not cmd:
            return {"ok": False, "message": "No command provided", "output": ""}

        for name, data in self.commands.items():
            if cmd == name or cmd.startswith(f"{name} "):
                log(f"command: {cmd}")
                event_bus.emit("command_started", {"command": cmd})
                result = data["handler"](cmd)
                normalized = self._normalize_result(result)
                event_bus.emit(
                    "command_completed",
                    {"command": cmd, "result": normalized},
                )
                return normalized

        result = {"ok": False, "message": f"Unknown command: {cmd}", "output": ""}
        print(f"\n{result['message']}")
        event_bus.emit("command_unknown", {"command": cmd})
        return result

    def _scan(self, cmd):
        parts = cmd.split(maxsplit=1)
        if len(parts) < 2:
            return {"ok": False, "message": "Usage: scan <ip-or-host>", "output": ""}

        return network_scan(parts[1])

    def _ask(self, cmd):
        question = cmd.removeprefix("ask").strip()
        if not question:
            return {"ok": False, "message": "Usage: ask <question>", "output": ""}

        response = answer(question)
        print(f"\nAI: {response}")
        return {"ok": True, "message": response, "output": response}

    def _normalize_result(self, result):
        if result is None:
            return {"ok": True, "message": "Done", "output": ""}
        if isinstance(result, dict):
            return {
                "ok": bool(result.get("ok", True)),
                "message": result.get("message", "Done"),
                "output": result.get("output", ""),
                **{k: v for k, v in result.items() if k not in {"ok", "message", "output"}},
            }
        return {"ok": True, "message": str(result), "output": str(result)}
