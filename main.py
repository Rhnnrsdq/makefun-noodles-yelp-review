import os

LINE = (
    "★☆☆☆☆ Third packet this week, 2am, same unwashed mug, essay due at "
    "nine. Didn't even wait the full three minutes. Worst regular I've got. "
    "Only regular I've got. See you tomorrow."
)


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
