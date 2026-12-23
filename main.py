import os

LINE = (
    "It's 3 p.m., I've been empty since 11, and the water bottle "
    "won't stop smirking. Refill me, coward."
)


def main():
    text = " ".join(LINE.split())
    assert 1 <= len(text) <= 160, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
