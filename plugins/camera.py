import datetime
from utils.system import run_command

def take_photo():

    filename = datetime.datetime.now().strftime(
        "%Y%m%d_%H%M%S.jpg"
    )

    path = f"/sdcard/{filename}"

    result = run_command("termux-camera-photo", [path])

    if result["ok"]:
        print(f"\nPhoto saved: {path}")
        result["path"] = path
    else:
        print(f"\n{result['message']}")

    return result


class Plugin:
    def run(self, *args):
        return take_photo()
