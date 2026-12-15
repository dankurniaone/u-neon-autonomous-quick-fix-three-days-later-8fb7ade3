import os

LINE = "Quick fix shipped ✅ One line on Monday, 38,412 by Thursday, all so that first line would have somewhere respectable to live."


def main():
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
