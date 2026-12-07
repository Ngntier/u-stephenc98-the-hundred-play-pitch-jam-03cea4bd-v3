import os

# Design note: the replay hook is the haunted slot plus the random
# shipment and survivor queue — three independent sources of variety,
# so no two nights share the same shelves, debts, or regulars. The
# pitch keeps the scope to one counter, one machine, one night at a
# time, so a small team could build the first playable version.
PITCH = """The Vending Machine at the End of the World
You're the last shopkeeper alive, restocking a vending machine for survivors wandering in from the wasteland — and every customer pays in something different: bottle caps, memories, or favours you'll need before dawn.
A survivor slides a photo across the counter and asks for the one thing you don't have, so you crack open tonight's mystery shipment, slot the new cans in, and trade a soda for the photo and a clue about tomorrow's visitor.
Every night brings a random shipment, a new queue of survivors with new stories and currencies, and one haunted slot that swaps your goods — no two nights end with the same shelves, debts, or regulars."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
