import os

LINE = "Leftover's Birthday: stick a candle in yesterday's leftovers, sing one quiet verse, then eat the guest of honor."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
