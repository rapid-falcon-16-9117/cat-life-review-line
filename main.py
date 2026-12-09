import os

LINE = "Lease renewal: he pays $1,900 a month for a flat I own, works 60 hours a week, and still eats standing up. I have fired better humans for less."


def main():
    assert 1 <= len(LINE) <= 199, "entry outside 1-199 gate"
    if not 90 <= len(LINE) <= 160:
        print(f"warning: entry is {len(LINE)} chars, outside 90-160 sweet spot")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
