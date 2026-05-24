from utils.system import run_command

def network_scan(ip):

    return run_command("nmap", [ip])


class Plugin:
    def run(self, *args):
        if not args:
            return {"ok": False, "message": "Usage: scanner <ip-or-host>", "output": ""}

        return network_scan(args[0])
