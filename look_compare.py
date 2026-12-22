"""Build an offline before/after page from a synthetic still and look. No device or firmware."""

from base64 import b64encode
from functools import lru_cache
from pathlib import Path
import struct
import zlib

OUTPUT = Path(__file__).resolve().parent / "build" / "look-comparison.html"
PATCHES = ((186, 62, 54), (222, 156, 60), (92, 146, 78), (58, 134, 160), (72, 82, 156), (204, 156, 130))
SPHERES = ((0.24, 0.50, 0.15, PATCHES[0]), (0.52, 0.44, 0.20, PATCHES[5]), (0.79, 0.52, 0.13, PATCHES[3]))


def mix(a, b, amount):
    return tuple(x + (y - x) * amount for x, y in zip(a, b))


def scene(width, height):
    """Draw three lit spheres above color patches and a gray ramp, as RGB bytes."""
    pixels = bytearray()
    for row in range(height):
        y = (row + 0.5) / height
        for column in range(width):
            x = (column + 0.5) / width
            if y >= 0.91:
                color = (255 * min(int(x * 12), 11) / 11,) * 3
            elif y >= 0.82:
                color = PATCHES[min(int(x * 6), 5)]
            else:
                if y < 0.56:
                    color = mix((70, 88, 104), (198, 186, 170), 0.25 + 0.6 * y + 0.3 * x)
                else:
                    color = mix((150, 128, 108), (98, 80, 70), (y - 0.56) / 0.26)
                for cx, cy, radius, base in SPHERES:
                    # Distances use the image height so spheres stay round.
                    dx = (x - cx) * width / height / radius
                    shadow = ((dx - 0.25) / 1.25) ** 2 + ((y - cy - radius) / radius / 0.22) ** 2
                    if shadow < 1:
                        color = mix(color, (24, 22, 26), 0.7 * (1 - shadow))
                for cx, cy, radius, base in SPHERES:
                    dx = (x - cx) * width / height / radius
                    dy = (y - cy) / radius
                    distance = (dx * dx + dy * dy) ** 0.5
                    cover = min(max((1 - distance) * radius * height + 0.5, 0), 1)
                    if cover:
                        dz = max(1 - distance * distance, 0) ** 0.5
                        light = max(-0.5 * dx - 0.6 * dy + 0.62 * dz, 0)
                        lit = mix(tuple(c * (0.12 + 1.0 * light) for c in base), (255,) * 3, 0.7 * light ** 24)
                        color = mix(color, lit, cover)
            pixels += bytes(min(max(round(c), 0), 255) for c in color)
    return bytes(pixels)


def make_grid(size, transform):
    """Sample a transform of 0..1 RGB values, with red changing fastest as in a CUBE file."""
    steps = [n / (size - 1) for n in range(size)]
    return tuple(tuple(transform(r, g, b)) for b in steps for g in steps for r in steps)


def warm_and_teal(r, g, b):
    """An invented look: more contrast, teal shadows and warm highlights."""
    luma = 0.2126 * r + 0.7152 * g + 0.0722 * b
    result = []
    for value, shadow, highlight in zip((r, g, b), (-0.05, 0.025, 0.06), (0.07, 0.015, -0.08)):
        value = luma + (value - luma) * 0.88
        value += 0.55 * (value * value * (3 - 2 * value) - value)
        result.append(min(max(value + shadow * (1 - luma) + highlight * luma, 0), 1))
    return result


def apply_grid(pixels, grid, size):
    """Apply a cubic RGB grid with trilinear interpolation. The input stays unchanged."""
    if size < 2 or len(grid) != size ** 3:
        raise ValueError("Grid length must be the cube of a size of at least 2")
    if len(pixels) % 3:
        raise ValueError("Expected three bytes per pixel")

    @lru_cache(maxsize=None)
    def look(r, g, b):
        corners = [(0, 1.0)]
        for value, step in ((r, 1), (g, size), (b, size * size)):
            position = value * (size - 1) / 255
            low = min(int(position), size - 2)
            part = position - low
            corners = [(index + (low + side) * step, weight * share) for index, weight in corners
                       for side, share in ((0, 1 - part), (1, part))]
        return bytes(min(max(round(255 * sum(grid[i][channel] * w for i, w in corners)), 0), 255)
                     for channel in range(3))

    return b"".join(look(*pixels[i:i + 3]) for i in range(0, len(pixels), 3))


def png(pixels, width, height):
    """Encode RGB bytes as a PNG that carries pixels and no other metadata."""
    if len(pixels) != width * height * 3:
        raise ValueError("Pixel data must match the dimensions")

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    rows = b"".join(b"\0" + pixels[i:i + width * 3] for i in range(0, len(pixels), width * 3))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(rows, 9)) + chunk(b"IEND", b""))


PAGE = """<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:">
<title>Look comparison · LUMIX S5 Research</title>
<style>
:root{color-scheme:light dark}
body{max-width:960px;margin:0 auto;padding:24px 16px;font:16px/1.5 system-ui,sans-serif}
h1{font-size:1.5rem;line-height:1.2;margin:0 0 4px}
p{margin:0 0 16px}
#frame{position:relative;overflow:hidden;border-radius:6px}
#frame:focus-within{outline:3px solid Highlight;outline-offset:3px}
img{display:block;width:100%}
#look,#split{position:absolute;inset:0;width:100%;height:100%}
#look{clip-path:inset(0 0 0 50%)}
#line{position:absolute;top:0;bottom:0;left:50%;width:2px;margin-left:-1px;background:#fff;box-shadow:0 0 3px #000}
#split{margin:0;opacity:0;cursor:ew-resize;touch-action:pan-y;appearance:none;-webkit-appearance:none}
#split::-webkit-slider-thumb{-webkit-appearance:none;width:1px;height:100%}
#split::-moz-range-thumb{width:1px;height:100%;border:0}
.labels{display:flex;justify-content:space-between;margin:8px 0 20px}
</style>
<h1>Look comparison</h1>
<p>Drag across the picture, or use the arrow keys.</p>
<div id="frame">
<img src="@ORIGINAL@" alt="Three lit spheres above color patches and a gray ramp, without the look">
<img id="look" src="@LOOK@" alt="The same scene with more contrast, teal shadows and warm highlights">
<div id="line"></div>
<input id="split" type="range" min="0" max="100" step="any" value="50" aria-label="Share of the picture showing the original" autocomplete="off">
</div>
<div class="labels"><span>Original</span><span>Warm and teal look</span></div>
<p>The scene and the look are both synthetic. This page shows what a color grid does to a still on a computer. It says nothing about how an S5 would render the look or show it in live view.</p>
<script>
"use strict";
const split = document.getElementById("split");
function show() {
  document.getElementById("look").style.clipPath = `inset(0 0 0 ${split.value}%)`;
  document.getElementById("line").style.left = split.value + "%";
  split.setAttribute("aria-valuetext", Math.round(split.value) + "% original");
}
split.addEventListener("input", show);
split.addEventListener("keydown", event => {
  const step = {ArrowLeft: -2, ArrowDown: -2, ArrowRight: 2, ArrowUp: 2}[event.key];
  if (!step) return;
  event.preventDefault();
  split.value = Number(split.value) + step;
  show();
});
show();
</script>
</html>
"""


def page(width=720, height=480, size=17):
    original = scene(width, height)
    changed = apply_grid(original, make_grid(size, warm_and_teal), size)
    text = PAGE
    for name, pixels in (("@ORIGINAL@", original), ("@LOOK@", changed)):
        text = text.replace(name, "data:image/png;base64," + b64encode(png(pixels, width, height)).decode())
    return text


def main():
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(page(), encoding="utf-8")
    print("Open this file in a browser:", OUTPUT)


if __name__ == "__main__":
    main()
