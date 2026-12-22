"""Three percent, one decision."""

LINE = (
    "At 3%, I have one photo left in me: choose between your parking spot "
    "and the sunset. You chose the sunset. We are walking."
)


def phone_says():
    return LINE


if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(phone_says())
