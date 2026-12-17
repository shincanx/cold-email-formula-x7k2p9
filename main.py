import os

ENTRY = (
    "Formula: [Name], want the [tiny asset] I made for [their page]? "
    "Example: Maya, want the 3-line teardown I made for Northwind's pricing page?"
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
