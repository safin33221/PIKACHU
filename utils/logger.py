import datetime
import os

def log(text):

    os.makedirs("data/logs", exist_ok=True)

    with open(
        "data/logs/system.log",
        "a"
    ) as f:

        f.write(
            f"{datetime.datetime.now()} : {text}\n"
        )
