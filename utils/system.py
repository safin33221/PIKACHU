import os
import platform
import shutil
import subprocess
import webbrowser


def command_exists(command):
    return shutil.which(command) is not None


def is_termux():
    return command_exists("termux-tts-speak") or "ANDROID_ROOT" in os.environ


def run_command(command, args=None):
    args = args or []

    if not command_exists(command):
        return {
            "ok": False,
            "message": f"Command not available: {command}",
            "output": "",
        }

    try:
        result = subprocess.run(
            [command, *args],
            check=False,
            capture_output=True,
            text=True,
        )
    except OSError as exc:
        return {"ok": False, "message": str(exc), "output": ""}

    output = (result.stdout or result.stderr or "").strip()
    return {
        "ok": result.returncode == 0,
        "message": "Command completed" if result.returncode == 0 else "Command failed",
        "output": output,
    }


def open_url(url):
    if command_exists("termux-open-url"):
        return run_command("termux-open-url", [url])

    opened = webbrowser.open(url)
    return {
        "ok": opened,
        "message": f"Opened {url}" if opened else f"Could not open {url}",
        "output": "",
    }
