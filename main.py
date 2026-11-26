from pathlib import Path
import os


ENTRY = "My fridge starts beeping at forty seconds, but stays silent about the bread I froze in March: it only reports the crimes it can prove."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
