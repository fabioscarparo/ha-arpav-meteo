"""Make the Veneto radar mosaic readable on light and dark backgrounds.

ARPAV draws the mosaic as a transparent overlay for a light map: 1 px black borders and a
precipitation scale whose weakest class is a dark navy. Shown as it is, the borders vanish on a
dark background (Home Assistant's dark theme) and almost vanish anywhere once the 3240 px image
is scaled down to a dialog or a card. This module renders a copy that works on both:

- borders in a mid grey, thick enough to survive scaling down;
- precipitation colors too dark for a dark background lifted toward white, just enough to
  reach 3:1 contrast; every other color of the ARPAV scale is kept as it is;
- the background stays transparent, and the image is scaled down to a size that is still sharp
  in a dialog.

It uses Pillow, a Home Assistant core dependency. It is CPU bound: run it in the executor.
"""

from __future__ import annotations

import io

from PIL import Image, ImageChops, ImageFilter

# Width served to the frontend: sharp in the more-info dialog, a fraction of the original pixels
RENDER_WIDTH = 1600
# Mid grey: at least 3:1 contrast on white and on Home Assistant's dark card (#1c1c1c)
BORDER_RGB = (138, 138, 138)
# A pixel of the source is a border when all its channels are below this (black, anti-aliased)
BORDER_MAX_CHANNEL = 48
# Background the precipitation colors must stand out on: Home Assistant's dark card
DARK_BACKGROUND_RGB = (28, 28, 28)
MIN_CONTRAST = 3.0


def _channel_luminance(channel: int) -> float:
    """Return the linear-light value of one sRGB channel."""
    value = channel / 255
    return value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    """Return the WCAG relative luminance of an sRGB color."""
    r, g, b = rgb
    return (
        0.2126 * _channel_luminance(r)
        + 0.7152 * _channel_luminance(g)
        + 0.0722 * _channel_luminance(b)
    )


def lift_to_luminance(rgb: tuple[int, int, int], target: float) -> tuple[int, int, int]:
    """Mix a color toward white until its luminance reaches target; lighter colors stay as they are."""
    if relative_luminance(rgb) >= target:
        return rgb

    def mix(k: float) -> tuple[int, int, int]:
        """Return the color mixed with white by the fraction k."""
        r, g, b = (round(c + (255 - c) * k) for c in rgb)
        return (r, g, b)

    low, high = 0.0, 1.0
    for _ in range(14):
        k = (low + high) / 2
        if relative_luminance(mix(k)) >= target:
            high = k
        else:
            low = k
    return mix(high)


def render_mosaic(data: bytes) -> bytes:
    """Return a PNG of the mosaic readable on light and dark backgrounds."""
    source = Image.open(io.BytesIO(data))
    source.load()
    image = source.convert("RGBA")
    width = min(RENDER_WIDTH, image.width)
    height = max(1, round(image.height * width / image.width))
    red, green, blue, alpha = image.split()

    # Borders: the opaque near-black pixels
    brightest = ImageChops.lighter(ImageChops.lighter(red, green), blue)
    border = ImageChops.multiply(
        brightest.point(lambda v: 255 if v < BORDER_MAX_CHANNEL else 0), alpha
    )

    # Precipitation: everything else, with the colors too dark for a dark background lifted.
    # The scale is a handful of exact colors, so they are replaced before any resampling.
    precipitation = image.copy()
    precipitation.putalpha(ImageChops.subtract(alpha, border))
    target = MIN_CONTRAST * (relative_luminance(DARK_BACKGROUND_RGB) + 0.05) - 0.05
    rgb = precipitation.convert("RGB")
    for _, color in rgb.getcolors(1 << 16) or []:
        lifted = lift_to_luminance(color, target)
        if lifted == color:
            continue
        exact = ImageChops.difference(rgb, Image.new("RGB", rgb.size, color)).convert("L")
        mask = ImageChops.multiply(exact.point(lambda v: 255 if v == 0 else 0), precipitation.getchannel("A"))
        precipitation.paste((*lifted, 255), mask=mask)

    # Scale down: precipitation with premultiplied alpha (no dark fringes), borders by coverage,
    # then widened to about 3 px so the lines survive a further scaling down in the browser
    precipitation = (
        precipitation.convert("RGBa").resize((width, height), Image.Resampling.LANCZOS).convert("RGBA")
    )
    border = border.resize((width, height), Image.Resampling.BOX)
    border = border.point(lambda v: min(255, v * 3)).filter(ImageFilter.MaxFilter(3))

    result = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    result.paste((*BORDER_RGB, 255), mask=border)
    result = Image.alpha_composite(result, precipitation)

    buffer = io.BytesIO()
    result.save(buffer, format="PNG", optimize=True)
    return buffer.getvalue()
