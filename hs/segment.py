from __future__ import annotations

from typing import Any

from frozen.common import age_band, employment_group, weekday_flag

FULLTIME_FIXED_WORKPLACE_AGE_BANDS = {"YoungAdult", "Mid", "Older", "Senior"}


def hs_persona_segment(persona: dict[str, Any]) -> tuple[str, str, str]:
    emp = persona.get("employment")
    age = age_band(persona.get("age"))
    if emp == "Full time student":
        emp_group = "Student"
    elif emp == "Self-employed":
        emp_group = "SelfEmployed"
    elif emp == "Employed Full-time" and age in FULLTIME_FIXED_WORKPLACE_AGE_BANDS:
        fixed_workplace = persona.get("fixed_workplace")
        if fixed_workplace == "Yes":
            emp_group = "FullTimeFixed"
        elif fixed_workplace == "No - No fixed place":
            emp_group = "FullTimeMobile"
        elif fixed_workplace == "Yes, work from home":
            emp_group = "FullTimeWFH"
        else:
            emp_group = "FullTime"
    else:
        emp_group = employment_group(emp)
    return (
        age,
        emp_group,
        weekday_flag(persona.get("day_of_week")),
    )
