"""Smart-fridge one-liner entry. handwritten dec18"""
from os import environ, makedirs
from os.path import join

TEXT = 'Fourth visit, still no new food has spawned: the cheese has filed a restraining order and the leftover rice sends its regards.'
MAX_CHARS = 180


def check_gate(text, cap):
    assert text, "blank entry"
    assert len(text) <= cap, f"{len(text)} exceeds {cap}"
    assert all(ord(ch) >= 32 for ch in text), "control character found"
    return text


def fits():
    return len(TEXT) <= MAX_CHARS


def destination():
    folder = environ.get("MAKEFUN_OUTPUT_DIR", ".")
    makedirs(folder, exist_ok=True)
    return join(folder, "entry.txt")


def run():
    body = check_gate(TEXT, MAX_CHARS)
    with open(destination(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(body)
        handle.write("\n")


if __name__ == "__main__":
    run()
