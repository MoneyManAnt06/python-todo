import json

def save_to_file(filename, data):
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)

def load_from_file(filename):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
