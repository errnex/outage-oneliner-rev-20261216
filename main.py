import os

# One calm sentence for the 3 A.M. status page: production down, data safe,
# rollback ETA in 9 minutes, panic rescheduled to business hours (128 chars).
LINE = "3:07 a.m.: production is down, your data is safe, rollback lands in 9 minutes, and panic has been rescheduled to business hours."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
