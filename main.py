"""The Hundred-Play Pitch Jam -- entry for make.fun bounty
u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.

Writes one four-line game pitch (v01 "Tide Ledger", 655 characters)
to /output/entry.txt.
Deterministic: stdlib only, no clock, no randomness, no network.
"""

import os

PITCH = 'Tide Ledger\nYou are the lighthouse keeper whose ledger decides which ships reach shore, and one wrong stamp can sink the boat you meant to save.\nIn the first 30 seconds you choose which of three freighters gets the safe channel, stamp the other two toward the rocks, and ring the fog bell twice to guide the saved one through the fog, while the harbourmaster shouts tide times you already know are wrong.\nEvery run shuffles 40 tide tables, 12 fog patterns and 9 harbour captains who lie about their cargo and a lamp that dims when you condemn a ship, so the coast you saved yesterday floods tonight and the ledger keeps the names of every ship you sank.'

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def main():
    # Create /output if missing; overwrite entry.txt only, leave any
    # other files already in /output untouched.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
