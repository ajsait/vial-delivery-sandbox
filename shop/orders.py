import json
import os


def save_order(order, path):
    """Append one order, as returned by checkout, to path as a line of JSON."""
    line = json.dumps(order).encode("utf-8") + b"\n"
    with open(path, "a+b") as f:
        if f.seek(0, os.SEEK_END) > 0:
            f.seek(-1, os.SEEK_END)
            if f.read(1) != b"\n":
                line = b"\n" + line  # keep an unterminated last line separate
        f.write(line)
