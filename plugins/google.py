from utils.system import open_url

def open_google():

    return open_url("https://google.com")


class Plugin:
    def run(self, *args):
        return open_google()
