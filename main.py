import os

# One dish, one trick: the mug of black tea lifts every browned bit off
# the searing pan and deepens the gravy without anyone guessing why.
ENTRY = (
    "Grandma's beef stew: deglaze the searing pan with a mug of black tea "
    "and let it blip for three hours, till the carrots surrender and the "
    "whole house smells like nobody's in trouble."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
