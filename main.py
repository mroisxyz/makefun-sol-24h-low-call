import os

ENTRY = "SOL 24h low $58.40: two $62.9 rejections and a Dec-8 shelf at $58.70 mean the tape tests $58 first."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
