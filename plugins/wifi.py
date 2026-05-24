from utils.system import run_command

def wifi_info():

    return run_command("termux-wifi-connectioninfo")


class Plugin:
    def run(self, *args):
        return wifi_info()
