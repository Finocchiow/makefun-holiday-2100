"""Leftover's Birthday - a tiny holiday for today."""

from pathlib import Path

NAME = "Leftover's Birthday: "
RITUAL = "stick a candle in yesterday's leftovers, "
FINALE = "sing one quiet verse, then eat the guest of honor."


def compose_holiday():
    fragments = [NAME, RITUAL, FINALE]
    return "".join(fragments)


def sanity_check(text):
    assert text.startswith("Leftover's Birthday:"), "holiday needs its name"
    assert "candle" in text, "no candle, no birthday"
    return text


def deliver(message):
    destination = Path("/output")
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(message + "\n", encoding="utf-8")
    print(message)


if __name__ == "__main__":
    deliver(sanity_check(compose_holiday()))
