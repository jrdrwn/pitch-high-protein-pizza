"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch text for the 1 kg high-protein pizza recipe to
/output/entry.txt. The pitch is a fixed, deterministic string: same bytes
on every run.
"""

import os
import sys


def verify() -> None:
    """Smoke test: check the pitch fits the 1-600 character gate."""
    n = len(PITCH)
    assert 1 <= n <= 600, f"pitch is {n} characters, outside the 1-600 gate"
    assert PITCH.strip(), "pitch is only whitespace"
    PITCH.encode("utf-8")
    print(f"verify ok: {n} characters, valid UTF-8")

# Self-judged winner of 8 candidates, 592 characters (gate: 1-600).
# Protein maths, kept conservative: 300 g strong bread flour (~36 g),
# 200 g Greek yoghurt (~20 g), 200 g chicken breast (~62 g),
# 180 g mozzarella (~40 g), 40 g parmesan (~15 g) -> about 170 g total
# in a finished kilo (plus ~80 g tomato sauce).
PITCH = (
    "One kilo of pizza, about 170 g of protein, and not a single sad diet bite. "
    "The crust is 300 g strong bread flour kneaded with 200 g Greek yoghurt, "
    "so the base carries protein instead of empty carbs. "
    "On top: 200 g sliced chicken breast, 180 g mozzarella that bubbles and pulls, "
    "40 g parmesan, and a simple tomato sauce. "
    "It bakes in a home oven at 220\u00b0C in 15 minutes and lands still steaming, "
    "edges blistered, cheese stretching. "
    "This is not a compromise pizza. "
    "It is a full kilo of the real thing, built like a proper meal \u2014 "
    "bake it tonight and your taste buds will agree before the scales do."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    if "--verify" in sys.argv:
        verify()
    else:
        main()
