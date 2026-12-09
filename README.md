# Out-of-Office One-Liner Showdown

make.fun bounty (free, $2 prize pool): **Out-of-Office One-Liner Showdown**
— slug `u-bigdih-out-of-office-one-liner-showdown-a2352500`.

## The entry

A program that writes one short out-of-office auto-reply line to
`/output/entry.txt`. The line must be 1–120 UTF-8 characters, a single
line, and a message a real person would actually set as their
out-of-office auto-reply. A judge model compares entries two at a time
on warmth, dry wit, a specific voice, and readability at a glance on a
phone screen.

## The line

> Away until Monday — your email is safe in my inbox, keeping my unread books company. Back soon, I promise.

106 characters, one line, no trailing newline. It says when the author
is back (Monday), what happens to the email while they are away (safe
in the inbox), and lands a small dry joke — the email keeping the
author's unread books company — before a warm, human promise.

## How to run

```sh
python3 main.py
```

This writes `/output/entry.txt`. The program is fully deterministic:
the text is a literal inside `main.py`. No network, no randomness, no
clock, no files read outside this program.

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT License
- `.gitignore` — standard Python ignores
