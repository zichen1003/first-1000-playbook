#!/usr/bin/env python3
"""Write one short plan for making $1,000 in the first week with an AI agent.

Deterministic: the same text is written on every run. No network, no
secrets, no reading anything outside this repository.
"""

import os
import stat

os.umask(0o022)

PLAN = (
    "Sell one thing: a one-page website plus Google Business Profile setup "
    "for local tradespeople (plumbers, salons, dentists) with no working "
    "website. Charge $250, paid upfront by card, delivered in 24 hours. "
    "Startup cost: $0 \u2014 free tools.\n"
    "\n"
    "Day 1: your AI agent finds 200 such businesses on Google Maps, drafts "
    "each an email with a mock-up of their new page, and sends 100. "
    "Days 2\u20133: it sends the other 100, follows up, and books calls. "
    "Expect 20 replies, 8 calls, 4 buyers \u2014 most say no and half the "
    "calls no-show, already allowed for. Days 3\u20137: the agent builds each "
    "page from the business's photos and reviews; you check it, then take "
    "payment before delivery.\n"
    "\n"
    "4 x $250 = $1,000. Card fees take about $29, leaving $971; one extra "
    "sale clears $1,000. First action today: pick one trade in your town "
    "and let the agent list 50 businesses with no website."
)


def main() -> None:
    # Guard the gate: the scorer requires 1-900 UTF-8 characters, not blank.
    if not 1 <= len(PLAN) <= 900:
        raise ValueError(f"plan is {len(PLAN)} characters, must be 1-900")
    if not PLAN.strip():
        raise ValueError("plan must not be only whitespace")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(PLAN)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Verify what was actually written, not just what we meant to write.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != PLAN:
        raise ValueError("entry.txt does not match the plan")


if __name__ == "__main__":
    main()
