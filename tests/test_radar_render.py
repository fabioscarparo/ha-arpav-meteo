"""The radar mosaic served by the image entity must read on light and dark backgrounds."""

from __future__ import annotations

import io
import unittest
from datetime import UTC, datetime
from unittest.mock import AsyncMock, patch

from PIL import Image, ImageDraw

from tests.ha_stubs import install_stubs_if_needed

install_stubs_if_needed()

from homeassistant.config_entries import ConfigEntry  # noqa: E402
from homeassistant.core import HomeAssistant  # noqa: E402

from custom_components.arpa_veneto_meteo.const import (  # noqa: E402
    CONF_RADAR_MOSAIC,
    CONF_RADAR_SOURCE,
    CONF_RADAR_TEOLO,
    CONF_STATION_ID,
    CONF_STATION_NAME,
    CONF_ZONE_ID,
    CONF_ZONE_NAME,
)
from custom_components.arpa_veneto_meteo.coordinator import (  # noqa: E402
    ArpaVenetoDataUpdateCoordinator,
)
from custom_components.arpa_veneto_meteo.image import ArpaVenetoRadarImageEntity  # noqa: E402
from custom_components.arpa_veneto_meteo.models import RadarFrame  # noqa: E402
from custom_components.arpa_veneto_meteo.radar_render import (  # noqa: E402
    BORDER_RGB,
    DARK_BACKGROUND_RGB,
    relative_luminance,
    render_mosaic,
)

NAVY = (0, 0, 172)  # weakest precipitation class of the ARPAV scale
GREEN = (60, 240, 80)
YELLOW = (255, 255, 0)


def _contrast(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    la, lb = relative_luminance(a), relative_luminance(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def _mosaic(width: int = 400, height: int = 300) -> bytes:
    """A small mosaic like ARPAV's: transparent, 1 px black borders, a few scale colors."""
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.line([(0, 150), (width - 1, 150)], fill=(0, 0, 0, 255), width=1)
    draw.rectangle([40, 40, 80, 80], fill=(*NAVY, 255))
    draw.rectangle([160, 40, 200, 80], fill=(*GREEN, 255))
    draw.rectangle([280, 40, 320, 80], fill=(*YELLOW, 255))
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


def _open(data: bytes) -> Image.Image:
    image = Image.open(io.BytesIO(data))
    image.load()
    return image.convert("RGBA")


class TestRenderMosaic(unittest.TestCase):
    def setUp(self) -> None:
        self.out = _open(render_mosaic(_mosaic()))

    def test_keeps_size_and_transparent_background(self) -> None:
        self.assertEqual(self.out.size, (400, 300))
        self.assertEqual(self.out.getpixel((380, 280))[3], 0)

    def test_borders_are_grey_and_thicker(self) -> None:
        for y in (149, 150, 151):
            self.assertEqual(self.out.getpixel((200, y)), (*BORDER_RGB, 255), y)
        self.assertGreaterEqual(_contrast(BORDER_RGB, (255, 255, 255)), 3)
        self.assertGreaterEqual(_contrast(BORDER_RGB, DARK_BACKGROUND_RGB), 3)

    def test_weakest_class_is_lifted_for_dark_backgrounds(self) -> None:
        r, g, b, a = self.out.getpixel((60, 60))
        self.assertEqual(a, 255)
        self.assertGreaterEqual(_contrast((r, g, b), DARK_BACKGROUND_RGB), 3)
        self.assertGreater(b, r)  # still a blue
        self.assertGreater(b, g)

    def test_other_scale_colors_are_unchanged(self) -> None:
        self.assertEqual(self.out.getpixel((180, 60)), (*GREEN, 255))
        self.assertEqual(self.out.getpixel((300, 60)), (*YELLOW, 255))

    def test_large_mosaic_is_scaled_down(self) -> None:
        out = _open(render_mosaic(_mosaic(3240, 2432)))
        self.assertEqual(out.size, (1600, 1201))


class TestRadarImageEntityRendering(unittest.IsolatedAsyncioTestCase):
    def _entity(self, source: str) -> tuple[ArpaVenetoRadarImageEntity, ArpaVenetoDataUpdateCoordinator]:
        hass = HomeAssistant()
        entry = ConfigEntry(
            entry_id=f"radar_{source}",
            data={
                CONF_STATION_ID: 300000202,
                CONF_STATION_NAME: "Padova (PD)",
                CONF_ZONE_ID: 10,
                CONF_ZONE_NAME: "Padova e pianura centrale",
            },
            options={CONF_RADAR_SOURCE: source},
        )
        coordinator = ArpaVenetoDataUpdateCoordinator(hass, entry)
        return ArpaVenetoRadarImageEntity(hass, coordinator, entry), coordinator

    @staticmethod
    def _frame(source: str, data: bytes, content_type: str) -> RadarFrame:
        return RadarFrame(
            source=source, content_type=content_type, image_bytes=data, observed_at=datetime.now(UTC)
        )

    async def test_mosaic_is_served_rendered(self) -> None:
        entity, coordinator = self._entity(CONF_RADAR_MOSAIC)
        frame = self._frame(CONF_RADAR_MOSAIC, _mosaic(), "image/png")
        with patch.object(coordinator.api, "async_get_radar_frame", AsyncMock(return_value=frame)):
            data = await entity.async_image()
        self.assertEqual(_open(data).getpixel((200, 150)), (*BORDER_RGB, 255))
        self.assertEqual(entity._attr_content_type, "image/png")

    async def test_local_radar_is_served_unchanged(self) -> None:
        entity, coordinator = self._entity(CONF_RADAR_TEOLO)
        frame = self._frame(CONF_RADAR_TEOLO, b"\xff\xd8JPEG", "image/jpeg")
        with patch.object(coordinator.api, "async_get_radar_frame", AsyncMock(return_value=frame)):
            data = await entity.async_image()
        self.assertEqual(data, b"\xff\xd8JPEG")

    async def test_unreadable_mosaic_falls_back_to_the_original(self) -> None:
        entity, coordinator = self._entity(CONF_RADAR_MOSAIC)
        frame = self._frame(CONF_RADAR_MOSAIC, b"\x89PNGBROKEN", "image/png")
        with (
            patch.object(coordinator.api, "async_get_radar_frame", AsyncMock(return_value=frame)),
            self.assertLogs("custom_components.arpa_veneto_meteo.image", level="WARNING") as logs,
        ):
            data = await entity.async_image()
        self.assertEqual(data, b"\x89PNGBROKEN")
        self.assertIn("serving it unchanged", logs.output[0])


if __name__ == "__main__":
    unittest.main()
