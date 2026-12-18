"""Tests for the ARPAV PM10 alert bulletin ("semaforo antismog")."""

from __future__ import annotations

import unittest
from datetime import date, datetime, timedelta
from unittest.mock import AsyncMock, patch

from tests.ha_stubs import install_stubs_if_needed

install_stubs_if_needed()

from homeassistant.config_entries import ConfigEntry  # noqa: E402
from homeassistant.core import HomeAssistant  # noqa: E402

from custom_components.arpa_veneto_meteo.api import parse_pm10_alert_csv  # noqa: E402
from custom_components.arpa_veneto_meteo.const import (  # noqa: E402
    CONF_COMUNE_ID,
    CONF_INFER_CONDITION,
    CONF_INFER_CONDITION_DISABLED,
    CONF_PM10_ALERT,
    CONF_SECTION_AIR_QUALITY,
    CONF_STATION_ID,
    CONF_STATION_NAME,
    CONF_ZONE_ID,
    CONF_ZONE_NAME,
    ROME_TZ,
)
from custom_components.arpa_veneto_meteo.coordinator import (  # noqa: E402
    ArpaVenetoDataUpdateCoordinator,
)
from custom_components.arpa_veneto_meteo.models import (  # noqa: E402
    ArpaVenetoData,
    Pm10Alert,
    Pm10AlertLevel,
    StationObservation,
)
from custom_components.arpa_veneto_meteo.pm10_areas import PM10_AREAS  # noqa: E402
from custom_components.arpa_veneto_meteo.sensor import SENSOR_DESCRIPTIONS  # noqa: E402

# CSVBULPM10.csv as ARPAV published it on Friday 18 December 2026
SAMPLE_CSV = """,ven 18/12/2026,sab 19/12/2026,dom 20/12/2026,lun 21/12/2026
Area Venezia,1,0,0,0
Area Treviso,2,0,0,0
Area Padova,1,0,0,0
Area Vicenza,1,0,0,0
Area Verona,1,0,0,0
Area Belluno,0,0,0,0
Area Feltre,0,0,0,0
Area Castelfranco V.,1,0,0,0
Area Conegliano,0,0,0,0
Area Mansue',0,0,0,0
Area Mirano,1,0,0,0
Area San Dona' di P.,2,0,0,0
Area Chioggia,1,0,0,0
Area Adria,1,0,0,0
Area Rovigo,1,0,0,0
Area Badia Polesine,1,0,0,0
Area Este,1,0,0,0
Area Cinto Euganeo,1,0,0,0
Area Monselice,1,0,0,0
Area Piove di Sacco,1,0,0,0
Area Cittadella,1,0,0,0
Area Bassano,0,0,0,0
Area Schio,0,0,0,0
Area Legnago,1,0,0,0
Area San Bonifacio,1,0,0,0
"""
PADOVA_ISTAT = 28060
CORTINA_ISTAT = 25016
SENSOR = next(d for d in SENSOR_DESCRIPTIONS if d.key == "pm10_alert_level")


class TestPm10AlertParsing(unittest.TestCase):
    """The CSV and the area table agree with each other."""

    def test_csv_gives_every_area_and_day(self) -> None:
        """Each area has the four bulletin days with their levels."""
        alerts = parse_pm10_alert_csv(SAMPLE_CSV)
        self.assertEqual(len(alerts), 25)
        treviso = alerts["Treviso"]
        self.assertEqual([d.day for d in treviso.days], [date(2026, 12, 18) + timedelta(days=i) for i in range(4)])
        self.assertEqual(treviso.level_on(date(2026, 12, 18)), 2)
        self.assertEqual(treviso.level_on(date(2026, 12, 19)), 0)
        self.assertIsNone(treviso.level_on(date(2026, 12, 22)))
        self.assertIn("San Dona' di P.", alerts)

    def test_bad_values_and_empty_file(self) -> None:
        """A missing or unknown level is None; an empty file gives no areas."""
        alerts = parse_pm10_alert_csv(",lun 21/12/2026,mar 22/12/2026\nArea Padova,n.d.,3\n")
        self.assertEqual([d.level for d in alerts["Padova"].days], [None, None])
        self.assertEqual(parse_pm10_alert_csv(""), {})

    def test_every_municipality_maps_to_a_csv_area(self) -> None:
        """The generated table covers Veneto and only uses the CSV's area labels."""
        labels = set(parse_pm10_alert_csv(SAMPLE_CSV))
        self.assertEqual(len(PM10_AREAS), 563)
        self.assertEqual({a for a in PM10_AREAS.values() if a is not None}, labels)
        self.assertEqual(PM10_AREAS[PADOVA_ISTAT], "Padova")
        self.assertIsNone(PM10_AREAS[CORTINA_ISTAT])


def _entry(comune_id: int, enabled: bool = True) -> ConfigEntry:
    """Return a config entry with the PM10 alert option."""
    return ConfigEntry(
        entry_id="pm10_alert",
        data={
            CONF_STATION_ID: 300000202,
            CONF_STATION_NAME: "Padova (PD)",
            CONF_ZONE_ID: 10,
            CONF_ZONE_NAME: "Padova e pianura centrale",
            CONF_COMUNE_ID: comune_id,
        },
        options={
            CONF_INFER_CONDITION: CONF_INFER_CONDITION_DISABLED,
            CONF_SECTION_AIR_QUALITY: {CONF_PM10_ALERT: enabled},
        },
    )


class TestPm10AlertCoordinator(unittest.IsolatedAsyncioTestCase):
    """The coordinator finds the area once and caches the bulletin."""

    async def _run(self, istat: int, ticks: int = 2) -> tuple[ArpaVenetoDataUpdateCoordinator, list, AsyncMock, AsyncMock]:
        """Run ``ticks`` updates for a municipality with the given ISTAT code."""
        coord = ArpaVenetoDataUpdateCoordinator(HomeAssistant(), _entry(comune_id=7))
        obs = StationObservation(station_id=300000202, station_name="Padova", values={"temperature": 8.0})
        alerts = parse_pm10_alert_csv(SAMPLE_CSV)
        comuni = AsyncMock(return_value=({7: "Comune"}, {7: 10}, {7: istat}))
        fetch = AsyncMock(side_effect=alerts.get)
        results = []
        with (
            patch.object(coord.api, "async_get_station_observations", AsyncMock(return_value=obs)),
            patch.object(coord.api, "async_get_ultime24ore", AsyncMock(return_value={})),
            patch.object(coord.api, "async_get_forecast_symbols", AsyncMock(return_value=[])),
            patch.object(coord.api, "async_get_bulletin_text", AsyncMock(return_value=None)),
            patch.object(coord.api, "async_get_comuni", comuni),
            patch.object(coord.api, "async_get_pm10_alert", fetch),
        ):
            for _ in range(ticks):
                results.append(await coord._async_update_data())
        return coord, results, comuni, fetch

    async def test_area_resolved_once_and_bulletin_cached(self) -> None:
        """Padova gets its area's levels; the second tick uses the cache."""
        coord, results, comuni, fetch = await self._run(PADOVA_ISTAT)
        self.assertEqual(coord.pm10_area, "Padova")
        self.assertEqual(results[0].pm10_alert.level_on(date(2026, 12, 18)), 1)
        self.assertIs(results[1].pm10_alert, results[0].pm10_alert)
        self.assertEqual(comuni.call_count, 1)
        self.assertEqual(fetch.call_count, 1)
        self.assertTrue(SENSOR.include_fn(coord, results[0]))

    async def test_mountain_municipality_has_no_sensor(self) -> None:
        """Cortina is not covered: no CSV download and no sensor."""
        coord, results, _comuni, fetch = await self._run(CORTINA_ISTAT)
        self.assertTrue(coord.pm10_area_resolved)
        self.assertIsNone(coord.pm10_area)
        self.assertIsNone(results[0].pm10_alert)
        self.assertEqual(fetch.call_count, 0)
        self.assertFalse(SENSOR.include_fn(coord, results[0]))

    def test_sensor_kept_when_area_not_resolved_yet(self) -> None:
        """A failed first lookup still creates the sensor; the option off does not."""
        coord = ArpaVenetoDataUpdateCoordinator(HomeAssistant(), _entry(comune_id=7))
        self.assertTrue(SENSOR.include_fn(coord, ArpaVenetoData()))
        off = ArpaVenetoDataUpdateCoordinator(HomeAssistant(), _entry(comune_id=7, enabled=False))
        self.assertFalse(SENSOR.include_fn(off, ArpaVenetoData()))


class TestPm10AlertSensor(unittest.TestCase):
    """The sensor shows today's level and the next days."""

    def test_state_and_attributes(self) -> None:
        """Today orange, tomorrow green, past days left out of the forecast."""
        today = datetime.now(ROME_TZ).date()
        alert = Pm10Alert(
            area="Padova",
            days=(
                Pm10AlertLevel(day=today - timedelta(days=1), level=2),
                Pm10AlertLevel(day=today, level=1),
                Pm10AlertLevel(day=today + timedelta(days=1), level=0),
            ),
        )
        data = ArpaVenetoData(pm10_alert=alert)
        self.assertEqual(SENSOR.value_fn(data), "orange")
        attrs = SENSOR.attrs_fn(data)
        self.assertEqual(attrs["area"], "Padova")
        self.assertEqual(attrs["level"], 1)
        self.assertEqual(attrs["tomorrow"], "green")
        self.assertEqual([d["level"] for d in attrs["forecast"]], ["orange", "green"])

    def test_unknown_out_of_season(self) -> None:
        """A bulletin that does not cover today (May to September) gives no state."""
        old = Pm10Alert(area="Padova", days=(Pm10AlertLevel(day=date(2026, 4, 30), level=0),))
        self.assertIsNone(SENSOR.value_fn(ArpaVenetoData(pm10_alert=old)))
        self.assertIsNone(SENSOR.value_fn(ArpaVenetoData()))
        self.assertEqual(SENSOR.attrs_fn(ArpaVenetoData()), {})


if __name__ == "__main__":
    unittest.main()
