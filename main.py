import os

TEXT = (
    "Quick fix shipped ✅ Fixed one timezone at 9:03; by Thursday we had "
    "a new calendar, 6 cron jobs in mourning, and standup in two "
    "yesterdays. Everyone is punctual somewhere."
)


def main():
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
