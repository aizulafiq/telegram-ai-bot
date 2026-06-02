def route(text: str):
    text = text.lower().strip()

    if "check server" in text:
        return "inventory"

    return "gpt"