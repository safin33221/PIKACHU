from utils.system import open_url


def open_youtube():
    return open_url("https://youtube.com")

class Plugin:

    def run(self):

        return open_youtube()
