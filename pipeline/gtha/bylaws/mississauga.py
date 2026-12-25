"""Mississauga Traffic By-law 0555-2000 schedules (www.mississauga.ca/publication/traffic-by-law/)."""
from __future__ import annotations

from .common import apply_schedules

import re
from urllib.parse import urljoin

from bs4 import BeautifulSoup
import requests

PAGE_URL = "https://www.mississauga.ca/publication/traffic-by-law/"
BASE = "https://www.mississauga.ca/wp-content/uploads/"
BL = "Mississauga Traffic By-law 0555-2000"
H4 = {"highway": "HIGHWAY", "side": "SIDE", "between": "BETWEEN", "times": "TIMES"}

SCHEDULE_SPECS = [
    (4, "NO_STOPPING", None, f"No Stopping ({BL}, Schedule 4)", H4),
    (3, "NO_PARKING", None, f"No Parking ({BL}, Schedule 3)", H4),
    (5, "FREE_LIMIT", None, f"Parking for restricted periods ({BL}, Schedule 5)", {**H4, "max": "MAXIMUM"}),
    (1, "FREE_LIMIT", "limit_exemption", f"Five-hour limit exemption ({BL}, Schedule 1)", {**H4, "max": "MAXIMUM"}),
    (8, "PERMIT", None, f"Permit parking ({BL}, Schedule 8)", H4),
    (
        7,
        "PAID",
        "machine",
        f"Parking meters ({BL}, Schedule 7)",
        {"highway": "HIGHWAY", "side": "SIDE", "between": "BETWEEN", "max": "PERIOD", "fee": "RATE", "times": "TIMES"},
    ),
]

def fetch_schedules() -> list[dict]:
    resp = requests.get(
        PAGE_URL,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=30,
    )
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")
    links: dict[int, str] = {}

    for a in soup.find_all("a", href=True):
        href = urljoin(PAGE_URL, a["href"].strip())
        if ".pdf" not in href.lower():
            continue
        blob = " ".join([a.get_text(" ", strip=True), a.get("title", ""), href])
        m = re.search(r"schedule[-_\s]*0?([1-9]\d*)(?![a-z0-9])", blob, re.I)
        if not m:
            continue
        num = int(m.group(1))
        if num not in links or re.search(rf"schedule[-_]?0?{num}\b", href, re.I):
            links[num] = href

    schedules = []
    for num, code, kind, label, header in SCHEDULE_SPECS:
        url = links.get(num)
        if not url:
            continue
        item = {"url": url, "code": code}
        if kind is not None:
            item["kind"] = kind
        item["label"] = label
        item["header"] = header
        schedules.append(item)
    return schedules

SCHEDULES = fetch_schedules()

def apply(builder) -> None:
    apply_schedules(builder, "mississauga", "Mississauga", SCHEDULES)
