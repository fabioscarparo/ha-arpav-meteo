"""Regenerate docs/STAZIONI.md: which sensors every ARPAV station has.

Not every ARPAV station measures everything, so some integration sensors stay
unknown with the station a user picked. ARPAV ``meteo_meteogrammi`` returns,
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
OUTPUT = pathlib.Path(__file__).resolve().parents[1] / "docs" / "STAZIONI.md"

# meteo_meteogrammi sensor codes; 18 (air temperature) is the list of stations
# the integration offers during setup.
STATION_LIST_CODE = 18
WEATHER_COLUMNS: list[tuple[str, int, str]] = [
    ("Temp", 18, "temperatura attuale, minima e massima delle ultime 24 ore"),
    ("Umid", 19, "umidità e, insieme alla temperatura, punto di rugiada"),
    ("Pioggia", 23, "pioggia degli ultimi 5 minuti, intensità, totali da 1 a 24 ore e di oggi"),
    ("Vento", 12, "velocità e direzione del vento, massima e raffica delle ultime 24 ore"),
    ("Press", 20, "pressione atmosferica (senza barometro si può prendere dal METAR)"),
    ("Rad. sol.", 22, "radiazione solare e una stima dell'indice UV"),
    ("Visib.", 20059, "visibilità (senza sensore si può prendere dal METAR)"),
    ("Neve", 20002, "altezza della neve al suolo"),
    ("Bagn. fogl.", 20004, "bagnatura fogliare"),
]
AQ_COLUMNS: list[tuple[str, str]] = [("PM10", "pm10=a"), ("PM2.5", "pm25=a"), ("Ozono", "o3=s")]
YES = "✅"
AQ_ANCHOR = "qualità-dellaria"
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


def by_name(item: dict, key: str) -> tuple[str, str]:
    """Sort key: station name, case and accents aside."""
    name = str(item.get(key) or "")
    return (name.casefold(), name)


def render(data: dict) -> str:
    """Return the content of docs/STAZIONI.md."""
    sensors = data["weather_sensors"]
    provinces: dict[str, list[dict]] = defaultdict(list)
    for station in data["weather"]:
        provinces[title(station.get("provincia")) or "Altro"].append(station)

    aq_sets = [data["aq_pollutants"][query] for _, query in AQ_COLUMNS]
    aq = [s for s in data["aq"] if any(int(s["codseqst"]) in ids for ids in aq_sets)]

    out = [
        "# Le stazioni ARPAV e i loro sensori",
        "",
        "> Questa pagina si aggiorna da sola ogni settimana con i dati pubblici ARPAV,"
        " tramite `scripts/generate_stations_doc.py`: non modificarla a mano.",
        "",
        "Le stazioni ARPAV non hanno tutte gli stessi strumenti e l'integrazione crea"
        " solo i sensori che la stazione scelta misura davvero. Se ti manca un sensore,"
        " per esempio la pressione, quasi sempre è perché la stazione non ha quello"
        " strumento. Con queste tabelle puoi controllarlo prima di scegliere la stazione.",
        "",
        "Le tabelle si basano sui dati arrivati all'ultimo aggiornamento: se in quel"
        " momento un sensore era fermo, compare come assente finché non torna a trasmettere.",
        "",
        f"In tutto ci sono {len(data['weather'])} stazioni meteo, {len(data['hydro'])} idrometri,"
        f" {len(aq)} stazioni per la qualità dell'aria, {len(data['pollen'])} per i pollini"
        f" e {len(data['brightness'])} per la luminosità del cielo.",
        "",
        "## Indice",
        "",
        "- Stazioni meteo: "
        + " · ".join(
            f"[{name}](#{anchor(name)}) ({len(provinces[name])})" for name in sorted(provinces)
        ),
        f"- [Idrometri](#idrometri) ({len(data['hydro'])})",
        f"- [Qualità dell'aria](#{AQ_ANCHOR}) ({len(aq)})",
        f"- [Pollini](#pollini) ({len(data['pollen'])})",
        f"- [Luminosità del cielo](#{anchor('Luminosità del cielo')}) ({len(data['brightness'])})",
        "",
        "## Stazioni meteo",
        "",
        "Sono le stazioni tra cui scegli durante la configurazione. Ecco cosa indica"
        " ogni colonna e quali sensori ottieni se la stazione ha quello strumento:",
        "",
    ]
    out += table(
        ["Colonna", "Sensori che ottieni", "Stazioni"],
        [
            [label, text, str(len(sensors[code] & station_ids({"data": data["weather"]})))]
            for label, code, text in WEATHER_COLUMNS
        ],
        centered_from=2,
    )
    out += [
        "",
        "Previsioni, probabilità di pioggia e quota neve arrivano invece dal bollettino"
        " della zona, quindi le hai con qualsiasi stazione.",
    ]
    for name in sorted(provinces):
        out += ["", f"### {name}", ""]
        out += table(
            ["Stazione", "Quota", *(label for label, _, _ in WEATHER_COLUMNS)],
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
        "## Idrometri",
        "",
        "Tutti gli idrometri misurano il livello del fiume e la sua tendenza; la portata solo quelli segnati.",
        "",
    ]
    out += table(
        ["Stazione", "Provincia", "Portata"],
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

    out += ["", "## Qualità dell'aria", "", "Le stazioni che puoi scegliere per PM10, PM2.5 e ozono: non tutte misurano i tre inquinanti.", ""]
    out += table(
        ["Stazione", "Comune", "Prov.", "Tipo", *(label for label, _ in AQ_COLUMNS)],
        [
            [
                cell(s.get("name")),
                cell(s.get("comune")),
                cell(s.get("prov")),
                cell(s.get("class")),
                *(YES if int(s["codseqst"]) in ids else NO for ids in aq_sets),
            ]
            for s in sorted(aq, key=lambda s: by_name(s, "name"))
        ],
        centered_from=4,
    )

    out += ["", "## Pollini", "", "Le stazioni della rete ARPAV che contano i pollini allergenici nell'aria.", ""]
    out += table(
        ["Stazione", "Prov.", "Sede"],
        [
            [cell(s.get("nome_stazione")), cell(str(s.get("provincia") or "").upper()), cell(s.get("sede"))]
            for s in sorted(data["pollen"], key=lambda s: by_name(s, "nome_stazione"))
        ],
        centered_from=3,
    )

    out += ["", "## Luminosità del cielo", "", "Le stazioni che misurano quanto è luminoso il cielo di notte, usate dall'opzione che ne archivia i dati.", ""]
    out += table(
        ["Stazione", "Provincia"],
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
    """Write docs/STAZIONI.md."""
    data = collect()
    check(data)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(render(data), encoding="utf-8")
    print(f"{len(data['weather'])} weather stations written to {OUTPUT}")  # noqa: T201


if __name__ == "__main__":
    main()
