import time


class Automation:
    def __init__(self):
        self.tasks = []

    def add_task(self, name, callback, interval_seconds):
        self.tasks.append(
            {
                "name": name,
                "callback": callback,
                "interval": interval_seconds,
                "last_run": 0,
            }
        )

    def tick(self):
        now = time.time()
        results = []

        for task in self.tasks:
            if now - task["last_run"] >= task["interval"]:
                task["last_run"] = now
                results.append(
                    {
                        "task": task["name"],
                        "result": task["callback"](),
                    }
                )

        return results
