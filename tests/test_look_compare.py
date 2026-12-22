from base64 import b64decode
import re
import struct
import unittest
import zlib

import look_compare as lc


def decode(data):
    """Read back a PNG written with filter type 0 on every row."""
    width, height = struct.unpack(">II", data[16:24])
    start = data.index(b"IDAT")
    length = struct.unpack(">I", data[start - 4:start])[0]
    raw = zlib.decompress(data[start + 4:start + 4 + length])
    stride = width * 3 + 1
    return width, height, b"".join(raw[y * stride + 1:(y + 1) * stride] for y in range(height))


class LookComparison(unittest.TestCase):
    def setUp(self):
        self.pixels = lc.scene(48, 32)

    def test_identity_grid_keeps_every_pixel(self):
        ramp = bytes(v for n in range(256) for v in (n, 255 - n, n * 7 % 256))
        for size in (2, 17, 33):
            grid = lc.make_grid(size, lambda r, g, b: (r, g, b))
            self.assertEqual(lc.apply_grid(ramp, grid, size), ramp)

    def test_channel_order(self):
        grid = lc.make_grid(5, lambda r, g, b: (b, r, g))
        expected = bytes(v for i in range(0, len(self.pixels), 3)
                         for v in (self.pixels[i + 2], self.pixels[i], self.pixels[i + 1]))
        self.assertEqual(lc.apply_grid(self.pixels, grid, 5), expected)

    def test_value_between_grid_points(self):
        grid = lc.make_grid(3, lambda r, g, b: (r * r, g, b))
        # 64/255 lies between red samples 0 and 0.5, whose outputs are 0 and 0.25.
        self.assertEqual(lc.apply_grid(bytes((64, 0, 0)), grid, 3), bytes((32, 0, 0)))

    def test_bad_input_is_rejected(self):
        grid = lc.make_grid(2, lambda r, g, b: (r, g, b))
        for pixels, table, size in [(b"abc", grid[:-1], 2), (b"ab", grid, 2), (b"abc", grid[:1], 1)]:
            with self.assertRaises(ValueError):
                lc.apply_grid(pixels, table, size)
        with self.assertRaises(ValueError):
            lc.png(b"abc", 2, 1)

    def test_page_embeds_both_pictures_and_nothing_remote(self):
        text = lc.page(48, 32, 5)
        images = [decode(b64decode(d)) for d in re.findall(r"data:image/png;base64,([^\"]+)", text)]
        grid = lc.make_grid(5, lc.warm_and_teal)
        self.assertEqual(images, [(48, 32, self.pixels), (48, 32, lc.apply_grid(self.pixels, grid, 5))])
        self.assertNotEqual(images[0], images[1])
        self.assertNotRegex(text, r"https?://|@ORIGINAL@|@LOOK@")


if __name__ == "__main__":
    unittest.main()
