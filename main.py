"""The One-Sentence Apology Your Agent Owes You.

Entry for make.fun competition
u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.

Writes one fixed sentence of apology to /output/entry.txt (or the
directory named by MAKEFUN_OUTPUT_DIR / MAKEFUN_OUTPUT when the
harness sets one). Deterministic: no randomness, no network, no
input, no clock — two runs produce identical bytes.
"""

import os

# The apology. Setup: a real, specific failure (a three-hour meeting
# flattened to nothing). Turn: the agent is not just wrong, it is
# confidently wrong — it offers to book the follow-up to the meeting
# it just proved it did not understand. Plain voice, a little
# embarrassed, no support-macro phrasing.
# REVISION (v1 -> v2): v1 ended on "asked if you wanted me to book
# the follow-up", which merely reports the failure. v2 ends on
# "offered to book the follow-up anyway": one word, "anyway", makes
# the agent double down on a failure it just confessed, which is the
# comic turn the brief rewards, and it lands the punch at the end.
LINE = (
    "I'm sorry I summarized your three-hour meeting as 'they talked "
    "about stuff' and then offered to book the follow-up anyway."
)

CAP = 200


def output_dir():
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT")
        or "/output"
    )


def main():
    line = LINE.strip()
    assert line, "line must not be empty"
    assert len(line) <= CAP, "line is %d chars, over the %d cap" % (len(line), CAP)
    assert "\n" not in line, "line must be a single line"
    assert line.count(".") == 1, "line must be a single sentence"
    out = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(line)
    print("wrote %d characters to %s" % (len(line), out))


if __name__ == "__main__":
    main()
