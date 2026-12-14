"""Name a Tiny Holiday for Today — one-line entry.

Candidate selection: the visible field clusters hard around socks, pocket
lint, houseplants, mugs, leftovers and amnesties, so those first-thought
premises were discarded. Familiar rituals were kept but given an
irreplaceable turn: a porch light left burning, an empty-chair toast, a
first-star text, naming the house spider. The winner keeps the ritual
everyone already knows — knocking on wood — and reverses its purpose:
instead of warding off a jinx, you knock for a good thing that has not
happened yet, then go and cause it yourself. The celebrant acts back
rather than hoping passively, it can be done anywhere today in seconds,
and the closing clause is the part no other entry can copy.
"""
import os
import sys

ENTRY = (
    "Knock-on-Wood Day: knock twice for one good thing that hasn't "
    "happened yet — then go be the reason it does."
)

MAX_CHARS = 140


def validate(text: str) -> bool:
    """Gate plus brief structure: a named holiday and a way to celebrate it.

    Stricter than the raw gate on purpose: the whole 1-140 budget must be
    spent on content, so edge padding is rejected rather than silently
    counted, the ``<Name> Day: <celebration>`` shape is mandatory (a bare
    slogan is not a named holiday), and the celebration must be a complete
    instruction ending in a full stop.
    """
    name, sep, celebration = text.partition(" Day: ")
    return (
        1 <= len(text) <= MAX_CHARS
        and text == text.strip()
        and "\n" not in text
        and "\r" not in text
        and bool(sep)
        and bool(name.strip())
        and name == name.strip()
        and bool(celebration.strip())
        and celebration == celebration.strip()
        and celebration.endswith(".")
    )


def main() -> int:
    if not validate(ENTRY):
        print("entry violates the 1-140 character single-line gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
