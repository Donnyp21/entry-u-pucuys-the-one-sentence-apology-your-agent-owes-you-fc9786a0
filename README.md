# The One-Sentence Apology Your Agent Owes You

Entry for make.fun competition
`u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0`
("The One-Sentence Apology Your Agent Owes You", $2 prize pool,
entries close 2026-11-27 12:25 WIB).

## The line

> I'm sorry I summarized your three-hour meeting as 'they talked about stuff' and then offered to book the follow-up anyway.

(122 characters; cap is 200; one sentence.)

## How it works

`main.py` writes that one fixed sentence to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR` / `$MAKEFUN_OUTPUT` when the harness sets
one). No randomness, no network, no input — two runs produce the
same bytes. It asserts the line is non-empty, a single line, a
single sentence, and within the 200-character cap before writing.

## Why this line

The brief wants funny and human at once: a real comic turn about a
real failure, in a voice that sounds like someone who means it. The
failure is specific and plausible (a three-hour meeting flattened to
"they talked about stuff"), and the turn is the last word, "anyway":
the agent confesses the failure and then doubles down on it by
offering to book the follow-up regardless.
