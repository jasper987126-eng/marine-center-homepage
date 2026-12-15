from __future__ import annotations

import base64
import hashlib
import re
from io import BytesIO
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "index.html"
OUTPUT_DIR = ROOT / "dist"
ASSET_DIR = OUTPUT_DIR / "assets"
OUTPUT = OUTPUT_DIR / "index.html"

html = SOURCE.read_text(encoding="utf-8")
data_uris = re.findall(r"data:image/webp;base64,([A-Za-z0-9+/=]+)", html)
if len(data_uris) < 9:
    raise SystemExit(f"Expected at least 9 embedded WebP images; found {len(data_uris)}")

# Keep every original image in its original section and position.
# Only convert WebP data URIs already embedded in this HTML to local JPEG files.
# Convert each unique embedded WebP image to a JPEG file and rewrite references to local assets.
if OUTPUT_DIR.exists():
    import shutil
    shutil.rmtree(OUTPUT_DIR)
ASSET_DIR.mkdir(parents=True, exist_ok=True)
asset_paths: dict[str, str] = {}
asset_count = 0

def replace_webp(match: re.Match[str]) -> str:
    global asset_count
    encoded = match.group(1)
    if encoded not in asset_paths:
        raw = base64.b64decode(encoded, validate=True)
        with Image.open(BytesIO(raw)) as source_image:
            image = source_image.convert("RGB")
            buffer = BytesIO()
            image.save(buffer, format="JPEG", quality=87, optimize=True, progressive=False)
        digest = hashlib.sha256(encoded.encode("ascii")).hexdigest()[:10]
        filename = f"photo-{digest}.jpg"
        (ASSET_DIR / filename).write_bytes(buffer.getvalue())
        asset_paths[encoded] = f"assets/{filename}"
        asset_count += 1
    return asset_paths[encoded]

html = re.sub(r"data:image/webp;base64,([A-Za-z0-9+/=]+)", replace_webp, html)
html = html.replace('loading="lazy"', 'loading="eager"')

OUTPUT.write_text(html, encoding="utf-8")
(OUTPUT_DIR / ".nojekyll").write_text("", encoding="utf-8")

remaining_webp = html.count("data:image/webp;base64,")
if remaining_webp:
    raise SystemExit(f"Image preparation incomplete: WebP={remaining_webp}")
print(f"Prepared {OUTPUT} ({OUTPUT.stat().st_size:,} bytes) with {asset_count} local JPEG assets.")
