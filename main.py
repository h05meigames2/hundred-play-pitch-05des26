"""Entry for make.fun — The Hundred-Play Pitch Jam.

Writes a four-line game pitch (Name / Hook / Core loop / Why replay)
to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Python 3 stdlib only, no network, deterministic.
"""

import os

ENTRY = (
    "Name: Apothecary of Small Apocalypses\n"
    "Hook: You brew potions for customers preparing for the end of the world, "
    "one tiny apocalypse at a time.\n"
    "Core loop: A customer slams a doomsday on your counter: meteor, kraken, "
    "tax audit, and in thirty seconds you grab three ingredients, stir, and "
    "hand over a potion that either saves them or makes it gloriously worse.\n"
    "Why replay: Every customer brings a new disaster, every ingredient hides "
    "a secret second effect, and every failed potion mutates the shop itself, "
    "so no two shifts ever serve the same end of the world.\n"
)


def main() -> None:
    # Gate check, same rules the sealed scorer applies: UTF-8 text of
    # 1 to 800 characters, not only whitespace.
    text = ENTRY.encode("utf-8").decode("utf-8")
    if not 1 <= len(text) <= 800:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-800")
    if not text.strip():
        raise SystemExit("entry is only whitespace")

    # The judge brief scores a four-line pitch: a name, a one-sentence
    # hook, the core loop of the first thirty seconds, and why each run
    # would be different. A pitch missing a line loses to any complete
    # one, so refuse to write an incomplete pitch.
    lines = text.rstrip("\n").split("\n")
    labels = ("Name:", "Hook:", "Core loop:", "Why replay:")
    if len(lines) != 4 or not all(
        line.startswith(label) for line, label in zip(lines, labels)
    ):
        raise SystemExit("entry must be exactly the four labelled lines")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)

    # Re-read and verify byte-for-byte, so what the judge reads is
    # exactly what was checked.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise SystemExit("verification failed: entry.txt differs")
    print(f"Wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
