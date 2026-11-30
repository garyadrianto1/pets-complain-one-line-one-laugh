import os

LINE = "He bought me a bed. I sleep in the box it came in. He bought me a bigger box. I sleep in the first box."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
        f.write(LINE)


if __name__ == "__main__":
    main()
