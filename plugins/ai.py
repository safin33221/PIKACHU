from core.memory import Memory


def answer(question):
    question = question.strip()
    memory = Memory().read()
    owner = memory.get("owner", "Safin")

    if "your name" in question.lower():
        return "I am CyberCore."

    if "owner" in question.lower():
        return f"My owner is {owner}."

    return (
        "I can run local CyberCore commands right now. "
        "Try: youtube, google, wifi, battery, photo, lock, scan <target>, or security."
    )


class Plugin:
    def run(self, *args):
        question = " ".join(str(arg) for arg in args)
        response = answer(question)
        return {"ok": True, "message": response, "output": response}
