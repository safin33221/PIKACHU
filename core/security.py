from plugins.camera import take_photo
from plugins.lock import lock_screen
from core.event_bus import event_bus
from utils.system import command_exists, run_command

class SecurityEngine:

    def activate(self):

        print("\n[ SECURITY MODE ]")
        event_bus.emit("security_started", {})

        if command_exists("termux-vibrate"):
            run_command("termux-vibrate")

        photo_result = take_photo()

        if command_exists("termux-tts-speak"):
            run_command("termux-tts-speak", ["Unauthorized access detected"])

        lock_result = lock_screen()

        result = {
            "ok": True,
            "message": "Security mode activated",
            "photo": photo_result,
            "lock": lock_result,
        }
        event_bus.emit("security_completed", result)
        return result
