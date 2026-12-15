import os

TEXT = (
    "The quick fix held for 71 hours, then at 3:14 a.m. it promoted "
    "itself to architecture and started rejecting my pull requests."
)


def main():
    assert 1 <= len(TEXT) <= 280, "entry outside 1-280 character gate"
    assert "\n" not in TEXT and "  " not in TEXT, "entry must be one clean line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
