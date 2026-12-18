"""Regenerate docs/STATIONS.md: which sensors every ARPAV station has.

Not every ARPAV station measures everything, and the integration creates only
the sensors of the chosen station. ARPAV ``meteo_meteogrammi`` returns,
for one sensor code, every station whose sensor sent a recent value: one call
per sensor gives the whole table. River discharge is only in each hydrometric
station's own table, so those are read one by one.

The output has no timestamp, so the weekly workflow commits only when stations
or sensors change. Run it by hand with:

    python3 scripts/generate_stations_doc.py
"""

from __future__ import annotations

import json
import pathlib
import time
import urllib.request
from collections import defaultdict

API = "https://api.arpa.veneto.it/REST/v1"
POLLEN_INDEX = "https://www.arpa.veneto.it/risorse/data-meteo/pollini/pollini.json"
USER_AGENT = "ha-arpav-meteo-stations-doc/1.0 (https://github.com/fabioscarparo/ha-arpav-meteo)"
OUTPUT = pathlib.Path(__file__).resolve().parents[1] / "docs" / "STATIONS.md"

# meteo_meteogrammi sensor codes; 18 (air temperature) is the list of stations
# the integration offers during setup.
STATION_LIST_CODE = 18
WEATHER_COLUMNS: list[tuple[str, int, str]] = [
    ("Temp", 18, "current temperature, 24-hour minimum and maximum"),
    ("Humid.", 19, "humidity and, together with the temperature, dew point"),
    ("Rain", 23, "rain in the last 5 minutes, intensity, totals from 1 to 24 hours and today's total"),
    ("Wind", 12, "wind speed and direction, 24-hour maximum and gust"),
    ("Press.", 20, "atmospheric pressure (without a barometer it can come from METAR)"),
    ("Solar", 22, "solar radiation and an estimated UV index"),
    ("Visib.", 20059, "visibility (without a sensor it can come from METAR)"),
    ("Snow", 20002, "snow depth on the ground"),
    ("Leaf wet.", 20004, "leaf wetness"),
]
AQ_COLUMNS: list[tuple[str, str]] = [("PM10", "pm10=a"), ("PM2.5", "pm25=a"), ("Ozone", "o3=s")]
# ARPAV station classes, in Italian in the feed
AQ_TYPES = {"fondo": "Background", "industriale": "Industrial", "traffico": "Traffic"}
YES = "✅"
NO = "-"


def fetch_json(url: str, attempts: int = 3) -> dict:
    """GET a JSON document (ARPAV pollen files start with a UTF-8 BOM), retrying slow replies."""
    request = urllib.request.Request(
        url, headers={"Accept": "application/json", "User-Agent": USER_AGENT}
    )
    for attempt in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.loads(response.read().decode("utf-8-sig"))
        except (OSError, ValueError):
            # One slow ARPAV reply should not cost the whole weekly refresh
            if attempt == attempts:
                raise
            time.sleep(5 * attempt)
    raise AssertionError("unreachable")


def rows(payload: dict) -> list[dict]:
    """Return the ``data`` list of an ARPAV payload."""
    return [item for item in payload.get("data") or [] if isinstance(item, dict)]


def station_ids(payload: dict) -> set[int]:
    """Return the ``codseqst`` of every station in a payload."""
    return {int(item["codseqst"]) for item in rows(payload) if item.get("codseqst") is not None}


def unique_by_id(items: list[dict]) -> list[dict]:
    """Keep the first row of each ``codseqst``."""
    seen: dict[int, dict] = {}
    for item in items:
        if item.get("codseqst") is not None:
            seen.setdefault(int(item["codseqst"]), item)
    return list(seen.values())


def collect() -> dict:
    """Download everything the document lists."""
    weather_url = f"{API}/meteo_meteogrammi?rete=MGRAMMI&orario=0&coordcd="
    by_code = {
        code: fetch_json(f"{weather_url}{code}")
        for code in sorted({STATION_LIST_CODE, *(c for _, c, _ in WEATHER_COLUMNS)})
    }
    hydro = unique_by_id(
        rows(fetch_json(f"{API}/meteo_meteogrammilivello?coordcd=20005&orario=0&rete=MGRAMMI"))
    )
    with_discharge: set[int] = set()
    for station in hydro:
        sid = int(station["codseqst"])
        table = fetch_json(f"{API}/meteo_meteogrammi_tabella?codseqst={sid}")
        if any(item.get("tipo") == "PORT" for item in rows(table)):
            with_discharge.add(sid)
        time.sleep(0.2)  # be gentle with ARPAV
    aq_url = f"{API}/aria_elenco_stazioni/aria_elenco_stazioni_point"
    return {
        "weather": unique_by_id(rows(by_code[STATION_LIST_CODE])),
        "weather_sensors": {code: station_ids(payload) for code, payload in by_code.items()},
        "hydro": hydro,
        "hydro_discharge": with_discharge,
        "aq": rows(fetch_json(aq_url)),
        "aq_pollutants": {query: station_ids(fetch_json(f"{aq_url}?{query}")) for _, query in AQ_COLUMNS},
        "pollen": rows(fetch_json(POLLEN_INDEX)),
        "brightness": unique_by_id(
            rows(fetch_json(f"{API}/meteo_meteogrammi?rete=MGRAMMIBRI&coordcd=20067&orario=0"))
        ),
    }


def cell(value: object) -> str:
    """Return a table cell, safe for Markdown."""
    text = " ".join(str(value or "").split())
    return text.replace("|", "/") or NO


def title(value: object) -> str:
    """Return a province or town name in title case ("VENEZIA" -> "Venezia")."""
    return str(value or "").strip().title()


def altitude(value: object) -> str:
    """Return an altitude in meters, or a dash (no-break space: "1520 m" never wraps)."""
    try:
        return f"{float(value):.0f}\u00a0m"
    except (TypeError, ValueError):
        return NO


def anchor(heading: str) -> str:
    """Return the GitHub anchor of a heading."""
    kept = "".join(ch for ch in heading.lower() if ch.isalnum() or ch in " -")
    return kept.replace(" ", "-")


def table(header: list[str], body: list[list[str]], centered_from: int) -> list[str]:
    """Return a Markdown table, columns from ``centered_from`` centered."""
    align = [":---" if i < centered_from else ":---:" for i in range(len(header))]
    lines = [f"| {' | '.join(header)} |", f"| {' | '.join(align)} |"]
    lines += [f"| {' | '.join(row)} |" for row in body]
    return lines


def aq_type(value: object) -> str:
    """Return the English name of an ARPAV air quality station class."""
    text = cell(value)
    return AQ_TYPES.get(text.casefold(), text)


def by_name(item: dict, key: str) -> tuple[str, str]:
    """Sort key: station name, case and accents aside."""
    name = str(item.get(key) or "")
    return (name.casefold(), name)


def render(data: dict) -> str:
    """Return the content of docs/STATIONS.md."""
    sensors = data["weather_sensors"]
    provinces: dict[str, list[dict]] = defaultdict(list)
    for station in data["weather"]:
        provinces[title(station.get("provincia")) or "Other"].append(station)

    aq_sets = [data["aq_pollutants"][query] for _, query in AQ_COLUMNS]
    aq = [s for s in data["aq"] if any(int(s["codseqst"]) in ids for ids in aq_sets)]

    out = [
        "# ARPAV stations and their sensors",
        "",
        "> This page updates itself every week from ARPAV's public data, through"
        " `scripts/generate_stations_doc.py`: don't edit it by hand.",
        "",
        "ARPAV stations don't all have the same instruments, and the integration only"
        " creates the sensors your station actually measures. If a sensor is missing,"
        " pressure for example, it's almost always because the station doesn't have that"
        " instrument. These tables let you check before you pick a station.",
        "",
        "The tables reflect the data received at the last update: a sensor that was down"
        " at that moment shows as missing until it starts reporting again.",
        "",
        f"In total there are {len(data['weather'])} weather stations, {len(data['hydro'])} river"
        f" gauges, {len(aq)} air quality stations, {len(data['pollen'])} pollen stations and"
        f" {len(data['brightness'])} sky brightness stations.",
        "",
        "## Contents",
        "",
        "- Weather stations: "
        + " · ".join(
            f"[{name}](#{anchor(name)}) ({len(provinces[name])})" for name in sorted(provinces)
        ),
        f"- [River gauges](#{anchor('River gauges')}) ({len(data['hydro'])})",
        f"- [Air quality](#{anchor('Air quality')}) ({len(aq)})",
        f"- [Pollen](#{anchor('Pollen')}) ({len(data['pollen'])})",
        f"- [Sky brightness](#{anchor('Sky brightness')}) ({len(data['brightness'])})",
        "",
        "## Weather stations",
        "",
        "These are the stations you choose from during setup. Here is what each column"
        " means and which sensors you get when the station has that instrument:",
        "",
    ]
    out += table(
        ["Column", "Sensors you get", "Stations"],
        [
            [label, text, str(len(sensors[code] & station_ids({"data": data["weather"]})))]
            for label, code, text in WEATHER_COLUMNS
        ],
        centered_from=2,
    )
    out += [
        "",
        "Forecasts, precipitation probability and snow line come from the zone bulletin"
        " instead, so you get them with any station.",
    ]
    for name in sorted(provinces):
        out += ["", f"### {name}", ""]
        out += table(
            ["Station", "Altitude", *(label for label, _, _ in WEATHER_COLUMNS)],
            [
                [
                    cell(s.get("nome_stazione")),
                    altitude(s.get("quota")),
                    *(YES if int(s["codseqst"]) in sensors[code] else NO for _, code, _ in WEATHER_COLUMNS),
                ]
                for s in sorted(provinces[name], key=lambda s: by_name(s, "nome_stazione"))
            ],
            centered_from=1,
        )

    out += [
        "",
        "## River gauges",
        "",
        "Every river gauge measures the water level and its trend; only the ones marked"
        " also measure discharge.",
        "",
    ]
    out += table(
        ["Station", "Province", "Discharge"],
        [
            [
                cell(s.get("nome_stazione")),
                cell(title(s.get("provincia"))),
                YES if int(s["codseqst"]) in data["hydro_discharge"] else NO,
            ]
            for s in sorted(data["hydro"], key=lambda s: by_name(s, "nome_stazione"))
        ],
        centered_from=2,
    )

    out += [
        "",
        "## Air quality",
        "",
        "The stations you can choose for PM10, PM2.5 and ozone: not all of them measure all three.",
        "",
    ]
    out += table(
        ["Station", "Municipality", "Prov.", "Type", *(label for label, _ in AQ_COLUMNS)],
        [
            [
                cell(s.get("name")),
                cell(s.get("comune")),
                cell(s.get("prov")),
                aq_type(s.get("class")),
                *(YES if int(s["codseqst"]) in ids else NO for ids in aq_sets),
            ]
            for s in sorted(aq, key=lambda s: by_name(s, "name"))
        ],
        centered_from=4,
    )

    out += ["", "## Pollen", "", "The ARPAV network stations that count allergenic pollen in the air.", ""]
    out += table(
        ["Station", "Prov.", "Address"],
        [
            [cell(s.get("nome_stazione")), cell(str(s.get("provincia") or "").upper()), cell(s.get("sede"))]
            for s in sorted(data["pollen"], key=lambda s: by_name(s, "nome_stazione"))
        ],
        centered_from=3,
    )

    out += [
        "",
        "## Sky brightness",
        "",
        "The stations that measure how bright the night sky is, used by the option that"
        " archives their readings.",
        "",
    ]
    out += table(
        ["Station", "Province"],
        [
            [cell(s.get("nome_stazione")), cell(title(s.get("provincia")))]
            for s in sorted(data["brightness"], key=lambda s: by_name(s, "nome_stazione"))
        ],
        centered_from=2,
    )
    return "\n".join(out) + "\n"


def check(data: dict) -> None:
    """Refuse a partial download: an empty list would wipe a whole column."""
    empty = [str(code) for code, ids in data["weather_sensors"].items() if not ids]
    empty += [query for query, ids in data["aq_pollutants"].items() if not ids]
    empty += [key for key in ("weather", "hydro", "aq", "pollen", "brightness") if not data[key]]
    if empty:
        raise SystemExit(f"ARPAV returned no stations for: {', '.join(empty)}")


def main() -> None:
    """Write docs/STATIONS.md."""
    data = collect()
    check(data)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(render(data), encoding="utf-8")
    print(f"{len(data['weather'])} weather stations written to {OUTPUT}")  # noqa: T201


if __name__ == "__main__":
    main()
