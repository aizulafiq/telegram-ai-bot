import json

def get_server(name):
    with open("data/servers.json", "r") as f:
        servers = json.load(f)

    for s in servers:
        if s["name"].lower() == name.lower():
            return s

    return None