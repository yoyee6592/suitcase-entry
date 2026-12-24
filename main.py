"""
One Line From Your Suitcase After the Trip.

Draft v2 (revised after review of v1).
Review notes: v1's weight joke was generic, with no concrete trip
detail and a predictable punchline. V2 contrasts the owner's light
packing with the souvenirs crammed in on the way home, keeps the
suitcase's first-person voice, and saves the joke for the end.
Local check: 151 characters, single line, within the 1-160 gate.
"""

ENTRY = (
    "You packed three shirts for five days, then stuffed me with a snow "
    "globe, two jars of jam and 'emergency' shoes — I need a vacation "
    "from your vacation."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
