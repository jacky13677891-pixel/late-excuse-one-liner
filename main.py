"""Write the Funniest Excuse for Being Late entry to /output/entry.txt."""
import os

# The excuse is built from short pieces so the file stays easy to read.
PARTS = [
    "Sorry I'm late \u2014 my GPS rerouted me",
    "through my own past decisions,",
    "and the traffic there was worse",
    "than on the highway.",
]

ENTRY_TEXT = " ".join(PARTS)


def write_entry():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    assert 1 <= len(ENTRY_TEXT) <= 199, "entry must be 1 to 199 characters"
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
