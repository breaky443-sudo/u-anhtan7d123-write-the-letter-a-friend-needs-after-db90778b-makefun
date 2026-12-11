"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short letter (max 700 characters) to a friend after their
first crypto mistake to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/
entry.txt / $ENTRY_OUTPUT when set). Deterministic, standard library
only. Note: the kit gate is 700 CHARACTERS, not words.

The letter names how the mistake feels, passes on exactly one honest
lesson worth keeping, and leaves the friend steadier and more willing
to keep going. Warmth beats cleverness: plain spoken, no lecture, no
list of tips, no market explainer.

Candidate lessons considered (one lesson only, per the brief):
1. "Only risk money you can afford to lose" — true, but a stock phrase
   every beginner has already heard. Weak.
2. "If you can't explain in one sentence why you're buying, you're
   hoping, not investing" — good, but the shape is familiar.
3. "Decide your exit before you enter" — practical, but cold.
4. "When someone online is thrilled for you to buy, ask what they gain
   if you do" — specific, earned, names the actual trap (strangers
   cheering a stranger's buy), and it is a question the friend can
   carry into every future trade. BEST.
5. "The market doesn't know you exist, so don't take it personally" —
   comforting, but not a lesson to keep.
Picked #4; revised twice (see edits: opening tightened to the 2 a.m.
balance-check image, ending sharpened to "call me first, before the
button").
"""

import os
import tempfile

LETTER = (
    "Hey. That churning-stomach, can't-sleep feeling? I know it — I "
    "checked my balance eleven times in one night, as if the eleventh "
    "look would apologise for the first ten. Here's the one thing I wish "
    "I'd known before my first loss: when someone online is thrilled "
    "for you to buy, ask what they get if you do. Nobody cheers for a "
    "stranger out of kindness. The money's gone, and that hurts, but it "
    "doesn't make you foolish — it makes you early, while the lesson is "
    "still cheap. You can keep going; just bring the question with you "
    "next time. And call me first, before the button — I'll always "
    "pick up."
)


def main():
    if not 1 <= len(LETTER) <= 700:
        raise ValueError("letter must be 1 to 700 characters, got %d" % len(LETTER))
    output = os.environ.get("ENTRY_OUTPUT")
    if not output:
        output = os.path.join(
            os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output", "entry.txt"
        )
    directory = os.path.dirname(output) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(LETTER)
        os.chmod(tmp, 0o644)
        os.replace(tmp, output)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
