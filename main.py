import os

ENTRY = (
    "Thank you for the two drops: we've framed them as a museum "
    "exhibit. Admission to view them is one fresh pot, made by you."
)
LIMIT = 180


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
