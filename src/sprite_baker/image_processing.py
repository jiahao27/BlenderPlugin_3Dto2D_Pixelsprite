"""Fixed palette mapping on straight-alpha uint8 RGBA arrays, independent of bpy."""

import re

import numpy as np


def byte_values(values):
    return np.rint(np.clip(values, 0, 1) * 255).astype(np.uint8)


def rgb_keys(rgb):
    return (rgb[..., 0].astype(np.uint32) << 16) | (rgb[..., 1].astype(np.uint32) << 8) | rgb[..., 2]


def rgb_from_keys(keys):
    return np.stack(((keys >> 16) & 255, (keys >> 8) & 255, keys & 255), axis=-1).astype(np.uint8)


def parse_palette(text):
    entries = re.split(r"[\s,，;；]+", text.strip())
    if not all(re.fullmatch(r"#?[0-9a-fA-F]{6}", entry) for entry in entries):
        raise ValueError("请填写六位 HEX 颜色，例如 #202030, #E8AA73。")
    keys = list(dict.fromkeys(int(entry.lstrip("#"), 16) for entry in entries))
    if len(keys) > 256:
        raise ValueError("固定调色板最多支持 256 种颜色。")
    return rgb_from_keys(np.asarray(keys, dtype=np.uint32))


def nearest_colors(colors, palette):
    colors = colors.astype(np.float32, copy=False)
    palette = palette.astype(np.float32, copy=False)
    labels = np.empty(len(colors), dtype=np.int32)
    batch_size = max(1, 262144 // len(palette))
    for start in range(0, len(colors), batch_size):
        batch = colors[start:start + batch_size]
        diff = batch[:, None, :] - palette
        distances = np.einsum("nki,nki->nk", diff, diff)
        labels[start:start + len(batch)] = distances.argmin(axis=1)
    return labels


def quantize_rgba(pixels, *, palette):
    """Map visible RGB to a supplied palette, preserving alpha and hidden RGB."""
    visible = pixels[..., 3] > 0
    result = pixels.copy()
    if not np.any(visible):
        return result

    colors, inverse = np.unique(
        rgb_keys(pixels[visible, :3]), return_inverse=True,
    )
    colors = rgb_from_keys(colors)
    result[visible, :3] = palette[nearest_colors(colors, palette)[inverse]]
    return result
