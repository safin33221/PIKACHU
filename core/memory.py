import json
import os

class Memory:

    def __init__(self, path="data/memory.json"):
        self.path = path

    def _ensure_file(self):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        if not os.path.exists(self.path):
            with open(self.path, "w") as f:
                json.dump({}, f)

    def save(self, key, value):

        self._ensure_file()

        with open(self.path, "r") as f:

            data = json.load(f)

        data[key] = value

        with open(self.path, "w") as f:

            json.dump(data, f, indent=4)

    def read(self):

        self._ensure_file()

        with open(self.path, "r") as f:

            return json.load(f)
