"""Write the one-line excuse this entry is judged on.

The gate wants a single line of 1 to 140 characters in
/output/entry.txt, so the whole program is the line itself,
kept short enough to say out loud to a manager with a straight
face and odd enough to be remembered afterwards.
"""

import os

EXCUSE = (
    "Sorry I'm late, my neighbour's goat got into my car, took "
    "the driver's seat, and treated every request to leave as a negotiation."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
