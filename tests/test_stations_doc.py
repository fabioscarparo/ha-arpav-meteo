"""Tests for scripts/generate_stations_doc.py (the docs/STATIONS.md generator)."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "generate_stations_doc.py"
_spec = importlib.util.spec_from_file_location("generate_stations_doc", SCRIPT)
gen = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gen)


def _data() -> dict:
    """Return a small download: two Padova stations and one in Belluno."""
    weather = [
        {"codseqst": 2, "nome_stazione": "Campodarsego", "provincia": "PADOVA", "quota": 16.0},
        {"codseqst": 1, "nome_stazione": "agna", "provincia": "PADOVA", "quota": 1.4},
        {"codseqst": 3, "nome_stazione": "Arabba | Pordoi", "provincia": "BELLUNO", "quota": None},
    ]
    sensors = {code: {1, 2, 3} for code in {18, *(c for _, c, _ in gen.WEATHER_COLUMNS)}}
    sensors[20] = {2}  # pressure only at Campodarsego
    sensors[20002] = {3}  # snow only at Arabba
    return {
        "weather": weather,
        "weather_sensors": sensors,
        "hydro": [{"codseqst": 10, "nome_stazione": "Adige a Albaredo", "provincia": "VERONA"}],
        "hydro_discharge": set(),
        "aq": [
            {"codseqst": 20, "name": "Aps1", "comune": "Padova", "prov": "PD", "class": "Industriale"},
            {"codseqst": 21, "name": "Unused", "comune": "Rovigo", "prov": "RO", "class": "Fondo"},
        ],
        "aq_pollutants": {"pm10=a": {20}, "pm25=a": {99}, "o3=s": {20}},
        "pollen": [{"nome_stazione": "Padova", "provincia": "pd", "sede": "Via Giustiniani, 2"}],
        "brightness": [{"codseqst": 30, "nome_stazione": "Masi", "provincia": "PADOVA"}],
    }


class StationsDocTest(unittest.TestCase):
    """The generated Markdown lists the right sensors, sorted and stable."""

    def setUp(self) -> None:
        """Render the sample download."""
        self.doc = gen.render(_data())
        self.lines = self.doc.splitlines()

    def _row(self, start: str) -> list[str]:
        """Return the cells of the first table row starting with ``start``."""
        line = next(line for line in self.lines if line.startswith(f"| {start}"))
        return [cell.strip() for cell in line.strip("|").split("|")]

    def test_weather_rows_follow_each_sensor_list(self) -> None:
        """A station gets a check mark only for the sensors ARPAV lists for it."""
        labels = [label for label, _, _ in gen.WEATHER_COLUMNS]
        campodarsego = dict(zip(labels, self._row("Campodarsego")[2:], strict=True))
        agna = dict(zip(labels, self._row("agna")[2:], strict=True))
        self.assertEqual(campodarsego["Press."], gen.YES)
        self.assertEqual(agna["Press."], gen.NO)
        self.assertEqual(agna["Snow"], gen.NO)
        self.assertEqual(self._row("agna")[1], "1\u00a0m")

    def test_provinces_sorted_and_names_safe(self) -> None:
        """Provinces and stations are sorted; a pipe in a name cannot break the table."""
        self.assertLess(self.doc.index("### Belluno"), self.doc.index("### Padova"))
        self.assertLess(self.doc.index("| agna |"), self.doc.index("| Campodarsego |"))
        self.assertEqual(self._row("Arabba")[:2], ["Arabba / Pordoi", gen.NO])
        self.assertIn("[Padova](#padova) (2)", self.doc)

    def test_other_networks(self) -> None:
        """Air quality keeps only offered stations; pollen provinces are upper case."""
        self.assertEqual(self._row("Aps1")[3:], ["Industrial", gen.YES, gen.NO, gen.YES])
        self.assertNotIn("Unused", self.doc)
        self.assertEqual(self._row("Padova | PD")[1], "PD")
        self.assertEqual(self._row("Adige a Albaredo")[1:], ["Verona", gen.NO])
        self.assertIn("[Air quality](#air-quality) (1)", self.doc)
        self.assertIn("[River gauges](#river-gauges) (1)", self.doc)

    def test_output_is_stable_and_uses_short_dashes(self) -> None:
        """Same input, same file; no timestamps and no long dashes."""
        self.assertEqual(self.doc, gen.render(_data()))
        self.assertNotIn("\u2014", self.doc)
        self.assertNotIn("\u2013", self.doc)

    def test_partial_download_is_refused(self) -> None:
        """An empty sensor list stops the run instead of wiping a column."""
        data = _data()
        gen.check(data)
        data["weather_sensors"][20] = set()
        with self.assertRaises(SystemExit):
            gen.check(data)


if __name__ == "__main__":
    unittest.main()
