import json


def save_order(order, path):
    """Append one checked-out order to the file at path, as one line of JSON."""
    line = json.dumps(order) + "\n"
    with open(path, "a", encoding="utf-8") as f:
        f.write(line)
