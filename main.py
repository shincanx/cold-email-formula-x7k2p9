import os

ENTRY = (
    "Formula: [Name], want the [tiny asset] I made for [their page]? "
    "Example: Maya, want the 3-line teardown I made for Northwind's pricing page?"
)


def main():
    os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
    out = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
