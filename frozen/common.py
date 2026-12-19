from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any

ACTIVITIES = ("Home", "Work", "School", "Others", "Travel")
ACTIVITY_INDEX = {a: i for i, a in enumerate(ACTIVITIES)}
N_SLOTS = 24


AGE_BANDS = (
    ("Child", ["under 4 yrs old", "5-14 yrs old"]),
    ("Youth", ["15-19 yrs old", "20-24 yrs old"]),
    ("YoungAdult", ["25-29 yrs old", "30-34 yrs old"]),
    ("Mid", ["35-39 yrs old", "40-44 yrs old", "45-49 yrs old"]),
    ("Older", ["50-54 yrs old", "55-59 yrs old"]),
    ("Senior", ["60-64 yrs old", "65-69 yrs old", "70 yrs old & above"]),
)

EMPLOYMENT_GROUPS = {
    "FullTime": {"Employed Full-time"},
    "PartTime": {"Employed Part-time"},
    "Student": {"Full time student", "Student"},
    "Unemployed": {"Unemployed (currently looking)", "Unemployed (not looking)"},
    "Retired": {"Retired (not employed and not looking)"},
    "Homemaker": {"Homemaker"},
    "Other": set(),
}

WEEKDAY_DAYS = {"Mon", "Tue", "Wed", "Thu", "Thur", "Fri"}


def age_band(age: str) -> str:
    if age is None:
        return "Unknown"
    for band, raws in AGE_BANDS:
        if age in raws:
            return band
    return "Unknown"


def employment_group(emp: str) -> str:
    if emp is None:
        return "Other"
    for g, raws in EMPLOYMENT_GROUPS.items():
        if emp in raws:
            return g
    return "Other"


def weekday_flag(dow: str) -> str:
    if dow is None:
        return "Unknown"
    return "WD" if dow in WEEKDAY_DAYS else "WE"


def persona_segment(persona: dict[str, Any]) -> tuple[str, str, str]:

    return (
        age_band(persona.get("age")),
        employment_group(persona.get("employment")),
        weekday_flag(persona.get("day_of_week")),
    )


def load_jsonl(path: str | Path) -> list[dict[str, Any]]:
    out = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def save_jsonl(records: list[dict[str, Any]], path: str | Path):
    with open(path, "w") as f:
        for r in records:
            f.write(json.dumps(r) + "\n")


def validate_diary(diary: list[str]) -> tuple[bool, str]:

    if not isinstance(diary, list):
        return False, f"diary not a list (got {type(diary).__name__})"
    if len(diary) != N_SLOTS:
        return False, f"diary length {len(diary)} != {N_SLOTS}"
    for i, a in enumerate(diary):
        if not isinstance(a, str) or a not in ACTIVITY_INDEX:
            return False, f"slot {i}: {a!r} not in ACTIVITIES"
    return True, "ok"


HERE = Path(__file__).resolve().parent
DATA_DIR = HERE / "data"
TRAIN_PATH = DATA_DIR / "train.jsonl"
VAL_PATH = DATA_DIR / "val.jsonl"
TEST_PATH = DATA_DIR / "test.jsonl"


def list_segments(records) -> Counter:

    c = Counter()
    for r in records:
        c[persona_segment(r["persona"])] += 1
    return c
