def route(text: str):
    text = text.lower()

    # TOOL ROUTES (no GPT needed)
    if text.startswith("check server"):
        return "inventory"

    if text.startswith("ping"):
        return "ping"

    # fallback to GPT
    return "gpt"