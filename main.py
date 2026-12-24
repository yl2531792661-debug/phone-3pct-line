"""One line from a phone at 3%, for a make.fun bounty.

Three angles were drafted: a triage choice between photos, directions
and the group chat; 47 open tabs and no charger; and honesty about
the screenshot folder. The triage won because everyone has lived that
exact negotiation, and the group-chat detail lands the punchline in
the back half of the sentence where it belongs.
Revised after re-reading the brief: one sentence, phone voice,
comfortably inside the 140-character gate.
"""
import os

ENTRY = (
    "3% left, so choose: your photos, your directions, "
    "or the group chat you were only pretending to read."
)


def main() -> None:
    # Gate first: never write an entry that breaks the 140-char limit.
    assert 1 <= len(ENTRY) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
