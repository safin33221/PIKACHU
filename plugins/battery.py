from utils.system import run_command

def battery_info():

    return run_command("termux-battery-status")


class Plugin:
    def run(self, *args):
        return battery_info()
