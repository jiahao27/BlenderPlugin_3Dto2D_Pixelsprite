"""Run the Sprite Baker image algorithm tests with any Python that has NumPy."""

import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from sprite_baker.image_processing import parse_palette, quantize_rgba


class ImageProcessingTests(unittest.TestCase):
    def test_fixed_palette_keeps_alpha_and_transparent_pixels(self):
        palette = parse_palette("#FF0000，0000ff; #FF0000")
        pixels = np.asarray([[[230, 20, 0, 128], [20, 0, 240, 255], [13, 14, 15, 0]]], dtype=np.uint8)
        expected = [[[255, 0, 0, 128], [0, 0, 255, 255], [13, 14, 15, 0]]]
        np.testing.assert_array_equal(quantize_rgba(pixels, palette=palette), expected)
        with self.assertRaises(ValueError):
            parse_palette("#eee")

    def test_transparent_image_and_single_color_palette(self):
        pixels = np.asarray([[[13, 14, 15, 0]]], dtype=np.uint8)
        palette = parse_palette("#abcdef")
        np.testing.assert_array_equal(quantize_rgba(pixels, palette=palette), pixels)
        pixels[0, 0, 3] = 255
        np.testing.assert_array_equal(quantize_rgba(pixels, palette=palette), [[[171, 205, 239, 255]]])


if __name__ == "__main__":
    unittest.main()
