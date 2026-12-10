"""The vacuum pays no rent, yet somehow I am the one apologizing to it.

One line, delivered flat, the way the sticky note on my counter read.
"""

# Tightened after a second read: the takeover lands harder without "now",
# and four fewer characters is four fewer characters the vacuum can bill me for.
sticky_note_verdict = (
    "My robot vacuum leaves sticky notes judging my crumbs, "
    "so I eat toast over the sink like a tenant who owes it rent."
)


def hand_over_the_apartment():
    line = sticky_note_verdict.strip()
    assert "\n" not in line, "the robot insists on exactly one line"
    assert 1 <= len(line) <= 240, "even a vacuum respects the 240-character lease"
    with open("/output/entry.txt", "w", encoding="utf-8") as sink_side:
        sink_side.write(line + "\n")


if __name__ == "__main__":
    hand_over_the_apartment()
