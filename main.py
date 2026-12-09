import os

ENTRY = "SOL 24h low $58.40: $62.9 was rejected twice and there is no bid between the Dec-8 wick at $58.70 and $57.60."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
