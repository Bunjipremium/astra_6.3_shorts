"""Portable fallback for GDAL builds without HTTP range support."""

from urllib.request import urlopen, Request
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

B = Path(__file__).resolve().parents[2] / "build"
B.mkdir(exist_ok=True)


def cache(t):
    url = f"https://sentinel-cogs.s3.us-west-2.amazonaws.com/sentinel-s2-l2a-cogs/10/U/{t}/2025/8/S2C_10U{t}_20250822_0_L2A/TCI.tif"
    path = B / (t + ".tif")
    with urlopen(Request(url, headers={"Range": "bytes=0-2047"}), timeout=30) as r:
        total = int(r.headers["Content-Range"].split("/")[-1])
    if path.exists() and path.stat().st_size == total:
        return
    step = 8 * 1024 * 1024

    def read(a):
        b = min(total, a + step) - 1
        for attempt in range(3):
            try:
                with urlopen(Request(url, headers={"Range": f"bytes={a}-{b}"}), timeout=45) as r:
                    assert (
                        r.headers.get("Content-Range") == f"bytes {a}-{b}/{total}"
                    ), r.headers.get("Content-Range")
                    part = r.read()
                assert len(part) == b - a + 1
                return part
            except Exception:
                if attempt == 2:
                    raise

    with ThreadPoolExecutor(4) as pool, path.with_suffix(".partial").open("wb") as f:
        for i, chunk in enumerate(pool.map(read, range(0, total, step))):
            f.write(chunk)
            if i % 10 == 0:
                print(t, i, flush=True)
    path.with_suffix(".partial").rename(path)


if __name__ == "__main__":
    for t in ("DV", "EV"):
        cache(t)
