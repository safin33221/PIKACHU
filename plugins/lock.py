from utils.system import run_command

def lock_screen():

    return run_command("input", ["keyevent", "26"])


class Plugin:
    def run(self, *args):
        return lock_screen()
