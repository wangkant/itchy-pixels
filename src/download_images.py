"""Download the SCIN images listed in scin_cases.csv into data/raw/images/ (about 12.6 GB)."""
import csv
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
BUCKET = "https://storage.googleapis.com/dx-scin-public-data/"
PATH_COLUMNS = ("image_1_path", "image_2_path", "image_3_path")


def image_paths():
    with open(RAW / "scin_cases.csv", newline="", encoding="utf-8") as f:
        return sorted({row[c] for row in csv.DictReader(f) for c in PATH_COLUMNS if row[c]})


def fetch(path):
    """Return None on success, or the path and HTTP status on failure."""
    out = RAW / "images" / Path(path).name
    if out.exists():
        return None
    part = out.with_suffix(".part")  # an interrupted run never leaves a truncated .png
    try:
        urllib.request.urlretrieve(BUCKET + path, part)
    except urllib.error.HTTPError as e:
        return f"{path}: HTTP {e.code}"
    part.replace(out)
    return None


if __name__ == "__main__":
    (RAW / "images").mkdir(exist_ok=True)
    paths = image_paths()
    failed = []
    with ThreadPoolExecutor(16) as pool:
        for i, error in enumerate(pool.map(fetch, paths), 1):
            if error:
                failed.append(error)
            if i % 500 == 0:
                print(f"{i}/{len(paths)}")
    print(f"{len(paths) - len(failed)} of {len(paths)} images in {RAW / 'images'}")
    print(*failed, sep="\n")
