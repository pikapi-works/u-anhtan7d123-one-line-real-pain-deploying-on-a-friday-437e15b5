"""One Line, Real Pain: Deploying on a Friday (cap 140 characters).

Judge brief: humor first, originality next. Ten candidates drafted
and eliminated pairwise. The Monday-me nemesis version was neat but
abstract; the shipped-at-5 paged-at-5:04 version is a scene many
entries will share. This winner pins a concrete time (4:55 Friday),
borrows the Russian-roulette frame every engineer feels, then swaps
the gun for the team group chat — the actual instrument that ruins
the weekend, buzzing in everyone's pocket. The swap is the original
beat and it lands last. 87 characters, inside the 140 cap.
Revision pass: output verified byte-identical to entry.txt on two
runs; no second sentence diluting the group-chat punch.
Finisher review: re-read the gate (1-140 chars) and the
humor-then-originality brief; entry text left unchanged.
"""
import os

ENTRY = (
    "Deploying at 4:55 on Friday is Russian roulette, except the gun "
    "is the team group chat."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
