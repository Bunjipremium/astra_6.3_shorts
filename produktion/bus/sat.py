"""Mosaic two Copernicus Sentinel-2 L2A images in a local Mercator frame."""

from pathlib import Path
import numpy as np
from PIL import Image
import rasterio as rio
from rasterio.windows import from_bounds
from rasterio.warp import reproject, transform_bounds, Resampling
import os

B = Path(__file__).resolve().parents[2] / "build"
B.mkdir(exist_ok=True)
W, H = 3200, 5000
# Width in metres in EPSG:3857, centred on Boundary Bay.
width = 53200
cx, cy = rio.warp.transform("EPSG:4326", "EPSG:3857", [-122.917], [49.034])
T = rio.Affine(width / W, 0, cx[0] - width / 2, 0, -width / W, cy[0] + width * H / W / 2)
bounds = rio.transform.array_bounds(H, W, T)
canvas = np.zeros((3, H, W), dtype="uint8")
with rio.Env(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", GDAL_HTTP_MAX_RETRY=2):
    for t in ("DV", "EV"):
        url = f"https://sentinel-cogs.s3.us-west-2.amazonaws.com/sentinel-s2-l2a-cogs/10/U/{t}/2025/8/S2C_10U{t}_20250822_0_L2A/TCI.tif"
        print(url, flush=True)
        file = B / (t + ".tif")
        with rio.open(str(file) if file.exists() else url) as src:
            bb = transform_bounds("EPSG:3857", src.crs, *bounds)
            r = (
                from_bounds(
                    *(max(bb[0], src.bounds.left), bb[1], min(bb[2], src.bounds.right), bb[3]),
                    src.transform,
                )
                .round_offsets()
                .round_lengths()
            )
            data = src.read(window=r)
            reproject(
                data,
                canvas,
                src_transform=src.window_transform(r),
                src_crs=src.crs,
                dst_transform=T,
                dst_crs="EPSG:3857",
                src_nodata=0,
                init_dest_nodata=False,
                resampling=Resampling.bilinear,
            )
assert np.count_nonzero(canvas[0]) > 0.996 * H * W
Image.fromarray(canvas.transpose(1, 2, 0)).save(B / "delta.jpg", quality=96, subsampling=0)
