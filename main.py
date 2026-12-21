"""One Cloud, Zero Mercy: rain falls only on the white laundry."""
from pathlib import Path
import shutil

def main() -> None:
    source = Path(__file__).with_name("entry.png")
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    # Ship the generated 1024x1024 entry image unchanged.
    shutil.copyfile(source, output)

if __name__ == "__main__":
    main()
