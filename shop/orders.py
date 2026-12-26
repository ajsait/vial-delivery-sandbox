import json


def save_order(order, path):
    """Append one order, as returned by checkout, to path as a line of JSON.

    If the file ends in an unfinished line, that line is ended first.
    Simultaneous saves from several computers to a network share can lose orders.
    """
    line = json.dumps(order).encode("utf-8") + b"\n"
    with open(path, "a+b") as file:
        if file.tell() > 0:
            file.seek(-1, 2)
            if file.read(1) != b"\n":
                line = b"\n" + line
        file.write(line)
