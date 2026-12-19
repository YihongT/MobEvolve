from __future__ import annotations

from typing import Any

DEEP_NIGHT_HOME_SLOTS = []
MIDNIGHT_RARE_TAIL_SLOTS = {0, 1, 2, 3}
EARLY_MORNING_HOME_SLOT = 4
PREDAWN_HOME_SLOT = 5
LATE_NIGHT_HOME_SLOT = 23
MAX_TRAVEL_RUN = 3
MAX_OTHERS_RUN = 6
YOUNG_HOMEMAKER_MAX_OTHERS_RUN = 8
MIDNIGHT_TRAVEL_BRIDGE_FROM_SLOT0 = True
MIDNIGHT_RARE_BRIDGE_TO_SLOT3 = True
LATE_WORK_BRIDGE_TO_SLOT22 = False
MORNING_TRAVEL_BRIDGE_TO_SLOT9 = False
WORK_GAP_FILL_SLOTS = set(range(8, 18))
MAX_HOME_GAP_IN_WORK_RUN = 2
MAX_TRAVEL_GAP_IN_WORK_RUN = 1
SCHOOL_GAP_FILL_SLOTS = set(range(7, 18))
MAX_NON_SCHOOL_GAP_IN_SCHOOL_RUN = 2
STUDENT_WEEKDAY_SCHOOL_HOME_FILL_SLOTS = (10, 11, 12, 13)
STUDENT_WEEKDAY_SCHOOL_CONTEXT_SLOTS = range(8, 17)
STUDENT_WEEKDAY_SCHOOL_NEIGHBOR_REQUIRED_SLOTS = set()
STUDENT_WEEKEND_OTHERS_CONTEXT_SLOTS = range(12, 16)
STUDENT_WEEKEND_OTHERS_SCHOOL_FILL_SLOTS = (11, 12, 13)
PRIVATE_SCHOOL_THURSDAY_SLOT10_HOME_SLOT = 10
PRIVATE_SCHOOL_THURSDAY_HOME_DAYS = {"Thu", "Thur"}
PRIVATE_SCHOOL_THURSDAY_HOME_LEVELS = {"Private school"}
PRIVATE_SCHOOL_THURSDAY_HOME_DWELLINGS = {"4 rooms"}
YOUNG_TEEN_LATE_SCHOOL_HOME_SLOTS = (17, 18)
YOUNG_TEEN_LATE_SCHOOL_HOME_AGES = {"10-14 yrs old"}
LATE_WORK_TAIL_EXTENSION_SLOTS = {18}
LATE_WORK_TAIL_EMPLOYMENTS = {"Employed Full-time"}
LATE_WORK_TAIL_FIXED_WORKPLACES = {"Yes"}
WEEKDAY_WORK_START_HOME_SLOT = 8
WEEKDAY_WORK_LATE_START_HOME_SLOT = 9
PROFESSIONAL_REFUSED_WORK_RECOVERY_SLOTS = (10, 11, 12, 13, 14, 15, 16)
PROFESSIONAL_REFUSED_SLOT10_WORK_OCCUPATIONS = {"Professional"}
PROFESSIONAL_REFUSED_SLOT10_WORK_INCOMES = {"Refused"}
WEEKDAY_WORK_RETURN_HOME_SLOT = 17
WEEKDAY_WORK_PREMATURE_RETURN_TRAVEL_SLOT = 17
LOW_INCOME_WEEKDAY_RETURN_HOME_VALUES = {"$1-$1000"}
LOW_INCOME_SLOT17_HOME_AGE_VALUES = {"45-49 yrs old", "55-59 yrs old"}
PARTTIME_MOBILE_LOW_INCOME_SLOT17_HOME_INCOMES = {"$1-$1000"}
PARTTIME_MOBILE_LOW_INCOME_SLOT17_HOME_WORKPLACES = {"No - No fixed place"}
PARTTIME_PROFESSIONAL_FIXED_SLOT18_HOME_SLOT = 18
PARTTIME_PROFESSIONAL_FIXED_SLOT18_HOME_OCCUPATIONS = {"Professional"}
PARTTIME_PROFESSIONAL_FIXED_SLOT18_HOME_WORKPLACES = {"Yes"}
PARTTIME_FEMALE_45_LATE_HOME_SLOTS = (17, 18)
PARTTIME_FEMALE_45_SLOT18_HOME_AGES = {"45-49 yrs old"}
PARTTIME_FEMALE_45_SLOT18_HOME_GENDERS = {"Female"}
FULLTIME_CLEANER_LOW_INCOME_SLOT18_HOME_SLOT = 18
FULLTIME_CLEANER_LOW_INCOME_SLOT18_HOME_OCCUPATIONS = {"Cleaner, labourer & related worker"}
FULLTIME_CLEANER_LOW_INCOME_SLOT18_HOME_INCOMES = {"$1-$1000"}
FULLTIME_CLEANER_SATURDAY_SLOT18_HOME_DAYS = {"Sat"}
FULLTIME_COMMUNITY_SUNDAY_45_SLOT18_HOME_AGES = {"45-49 yrs old"}
FULLTIME_COMMUNITY_SUNDAY_45_SLOT18_HOME_DAYS = {"Sun"}
FULLTIME_COMMUNITY_SUNDAY_45_SLOT18_HOME_INDUSTRIES = {
    "Community, Social and Personal Services (e.g. public adminis"
}
SENIOR_PLANT_OPERATOR_SLOT17_TRAVEL_AGES = {"60-64 yrs old"}
SENIOR_PLANT_OPERATOR_SLOT17_TRAVEL_OCCUPATIONS = {"Plant & machine operator & assembler"}
YOUNG_PLANT_OPERATOR_SLOT17_TRAVEL_AGES = {"25-29 yrs old"}
MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_AGES = {"40-44 yrs old", "45-49 yrs old"}
MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_WORKPLACES = {"No - No fixed place"}
MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_LATE_AGES = {"50-54 yrs old"}
MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_WORK_HOURS = {"Fixed hours"}
OLDER_MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_AGES = {"55-59 yrs old"}
OLDER_MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_DAYS = {"Tue"}
OLDER_MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_INCOMES = {"$1500-$1999"}
OLDER_MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_INDUSTRIES = {"Transport and Storage"}
OLDER_MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_GENDERS = {"Male"}
OLDER_MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_LICENSES = {"Yes"}
SENIOR_CLEANER_LOW_INCOME_SLOT17_TRAVEL_INCOMES = {"$1-$1000"}
SENIOR_CLEANER_SLOT17_TRAVEL_OCCUPATIONS = {"Cleaner, labourer & related worker"}
MID_LOW_INCOME_SLOT17_TRAVEL_AGES = {"35-39 yrs old"}
MID_LOW_INCOME_SLOT17_TRAVEL_INCOMES = {"$1-$1000"}
CLEANER_SATURDAY_SLOT17_TRAVEL_DAYS = {"Sat"}
CLEANER_THURSDAY_SLOT17_TRAVEL_DAYS = {"Thu", "Thur"}
CLEANER_THURSDAY_SLOT17_TRAVEL_INCOMES = {"$1001-$1499"}
BUKIT_BATOK_FIXED_HOURS_SLOT17_TRAVEL_INCOMES = {"$2000-$2499"}
BUKIT_BATOK_FIXED_HOURS_SLOT17_TRAVEL_HOME_AREAS = {"BUKIT BATOK"}
BUKIT_BATOK_FIXED_HOURS_SLOT17_TRAVEL_LICENSES = {"No"}
TRANSPORT_BUKIT_BATOK_MONDAY_SLOT17_TRAVEL_DAYS = {"Mon"}
TRANSPORT_BUKIT_BATOK_MONDAY_SLOT17_TRAVEL_INDUSTRIES = {"Transport and Storage"}
TRANSPORT_BUKIT_BATOK_MONDAY_SLOT17_TRAVEL_HOME_AREAS = {"BUKIT BATOK"}
TRANSPORT_MONDAY_MALAY_SLOT17_TRAVEL_DAYS = {"Mon"}
TRANSPORT_MONDAY_MALAY_SLOT17_TRAVEL_INDUSTRIES = {"Transport and Storage"}
TRANSPORT_MONDAY_MALAY_SLOT17_TRAVEL_DWELLINGS = {"5 rooms and larger"}
TRANSPORT_MONDAY_MALAY_SLOT17_TRAVEL_ETHNICS = {"Malay"}
PLANT_TRANSPORT_BUKIT_MERAH_SLOT17_TRAVEL_OCCUPATIONS = {"Plant & machine operator & assembler"}
PLANT_TRANSPORT_BUKIT_MERAH_SLOT17_TRAVEL_INDUSTRIES = {"Transport and Storage"}
PLANT_TRANSPORT_BUKIT_MERAH_SLOT17_TRAVEL_HOME_AREAS = {"BUKIT MERAH"}
MID_MOBILE_TRANSPORT_SLOT17_TRAVEL_AGES = {"35-39 yrs old", "40-44 yrs old", "45-49 yrs old"}
MID_MOBILE_TRANSPORT_SLOT17_TRAVEL_WORKPLACES = {"No - No fixed place"}
MID_MOBILE_TRANSPORT_SLOT17_TRAVEL_INDUSTRIES = {"Transport and Storage"}
FULLTIME_MOBILE_BUKIT_PANJANG_LICENSE_SLOT17_HOME_WORKPLACES = {"No - No fixed place"}
FULLTIME_MOBILE_BUKIT_PANJANG_LICENSE_SLOT17_HOME_AREAS = {"BUKIT PANJANG"}
FULLTIME_MOBILE_BUKIT_PANJANG_LICENSE_SLOT17_HOME_LICENSES = {"Yes"}
MOBILE_PLANT_OPERATOR_SLOT10_TRAVEL_SLOT = 10
MOBILE_PLANT_OPERATOR_SLOT10_TRAVEL_WORKPLACES = {"No - No fixed place"}
OLDER_SELFEMP_MOBILE_PLANT_LATE_WORK_SLOTS = (19, 20, 21, 22)
OLDER_SELFEMP_MOBILE_PLANT_SLOT22_WORK_AGES = {"50-54 yrs old", "55-59 yrs old"}
OLDER_SELFEMP_MOBILE_PLANT_SLOT22_WORK_OCCUPATIONS = {"Plant & machine operator & assembler"}
OLDER_SELFEMP_MOBILE_PLANT_SLOT22_WORKPLACES = {"No - No fixed place"}
OLDER_SELFEMP_MOBILE_PLANT_5ROOM_LATE_WORK_SLOTS = (18, 19, 20, 21, 22)
OLDER_SELFEMP_MOBILE_PLANT_5ROOM_LATE_WORK_DAYS = {"Sat", "Thur", "Thu"}
OLDER_SELFEMP_MOBILE_PLANT_5ROOM_LATE_WORK_INDUSTRIES = {"Transport and Storage"}
OLDER_SELFEMP_MOBILE_PLANT_5ROOM_LATE_WORK_DWELLINGS = {"5 rooms and larger"}
OLDER_SELFEMP_MOBILE_PLANT_5ROOM_LATE_WORK_LICENSES = {"Yes"}
OLDER_SELFEMP_MOBILE_PLANT_5ROOM_LATE_WORK_VEHICLES = {"Yes"}
SENIOR_WEEKEND_WORK_TAIL_SLOTS = (16, 19, 20, 22)
SENIOR_WEEKEND_FIXED_MIDDAY_WORK_SLOTS = (11, 12, 13, 14)
SENIOR_WEEKEND_SLOT18_WORK_SLOT = 18
SENIOR_WEEKEND_SLOT18_WORK_GENDERS = {"Male"}
SENIOR_WEEKEND_SLOT18_WORK_HOURS = {"Fixed hours"}
SENIOR_WEEKEND_SLOT18_WORK_LICENSES = {"Yes"}
SENIOR_WEEKEND_SLOT18_FINAL_WORKPLACES = {"Yes", "No - No fixed place"}
SENIOR_WEEKEND_SLOT19_WORK_SLOT = 19
SENIOR_WEEKEND_RETAIL_SLOT19_WORK_GENDERS = {"Female"}
SENIOR_WEEKEND_RETAIL_SLOT19_WORK_WORKPLACES = {"Yes"}
SENIOR_WEEKEND_RETAIL_SLOT19_WORK_OCCUPATIONS = {"Service & sales worker"}
SENIOR_WEEKEND_RETAIL_SLOT19_WORK_INDUSTRIES = {"Wholesale and Retail Trade"}
SENIOR_REPORT_WE_RETAIL_SLOT18_WORK_SLOT = 18
SENIOR_REPORT_WE_RETAIL_SLOT18_WORK_DAYS = {"Sat", "Sun", "Thur", "Thu"}
SENIOR_REPORT_WE_FOOD_SERVICE_LATE_WORK_SLOTS = (20, 21)
SENIOR_REPORT_WE_FOOD_SERVICE_LATE_WORK_DAYS = {"Sun", "Thur", "Thu"}
SENIOR_REPORT_WE_FOOD_SERVICE_LATE_WORK_OCCUPATIONS = {"Service & sales worker"}
SENIOR_REPORT_WE_FOOD_SERVICE_LATE_WORK_INDUSTRIES = {
    "Accomodation and Food Services (e.g. hotels, restaurants etc"
}
SENIOR_REPORT_WE_FOOD_SERVICE_LATE_WORK_VEHICLES = {"Yes"}
SENIOR_MOBILE_PLANT_LATE_WORK_SLOTS = (19, 20, 21, 22)
SENIOR_MOBILE_PLANT_LATE_WORK_AGES = {"60-64 yrs old"}
SENIOR_MOBILE_PLANT_LATE_WORK_DAYS = {"Sat"}
SENIOR_MOBILE_PLANT_LATE_WORK_WORKPLACES = {"No - No fixed place"}
SENIOR_MOBILE_PLANT_LATE_WORK_OCCUPATIONS = {"Plant & machine operator & assembler"}
SENIOR_MOBILE_PLANT_LATE_WORK_INDUSTRIES = {"Transport and Storage"}
SENIOR_WEEKEND_PREMATURE_RETURN_SLOT = 17
SENIOR_WEEKEND_EARLY_TRAVEL_HOME_SLOT = 6
NONSENIOR_WEEKEND_WORK_HOME_SLOTS = (20, 21)
SENIOR_WEEKDAY_WORK_HOME_SLOTS = (18, 19)
WEEKEND_FIXED_WORK_LATE_OTHERS_HOME_SLOTS = (20, 21, 22, 23)
SELFEMP_WEEKEND_LATE_NONHOME_HOME_SLOTS = (21, 22, 23)
OLDER_SELFEMP_FIXED_SERVICE_LATE_WORK_SLOTS = (20, 21)
OLDER_SELFEMP_FIXED_SERVICE_LATE_WORK_AGES = {"55-59 yrs old"}
OLDER_SELFEMP_FIXED_SERVICE_LATE_WORK_DAYS = {"Sat", "Sun", "Thur", "Thu"}
OLDER_SELFEMP_FIXED_SERVICE_LATE_WORK_OCCUPATIONS = {"Service & sales worker"}
OLDER_SELFEMP_FIXED_SERVICE_LATE_WORK_INCOMES = {"$2000-$2499"}
OLDER_SELFEMP_FIXED_SERVICE_LATE_WORK_LICENSES = {"No"}
SENIOR_AGE_VALUES = {
    "60-64 yrs old",
    "65-69 yrs old",
    "70-74 yrs old",
    "75-79 yrs old",
    "80-84 yrs old",
    "85 yrs & above",
}
WEEKEND_DAYS = {"Sat", "Sun"}
WEEKDAY_DAYS = {"Mon", "Tue", "Wed", "Thu", "Thur", "Fri"}
YOUNG_ADULT_AGE_VALUES = {
    "25-29 yrs old",
    "30-34 yrs old",
}
YOUNG_HOMEMAKER_TRAVEL_HOME_SLOTS = {8, 17}
YOUNG_HOMEMAKER_LATE_OTHERS_HOME_SLOTS = {16}
WORK_GAP_EMPLOYMENTS = {
    "Employed Full-time",
    "Employed Part-time",
    "Self-employed",
}
SCHOOL_GAP_EMPLOYMENTS = {
    "Full time student",
    "Student",
}
NON_WORK_EMPLOYMENTS = {
    "Homemaker",
    "Retired",
    "Unemployed",
    "Domestic worker",
}
WORK_FROM_HOME_VALUES = {"Yes, work from home"}


def _employment_to_default_act(employment: str | None) -> str:
    if employment in ("Employed Full-time", "Employed Part-time"):
        return "Work"
    if employment in ("Student", "Full time student"):
        return "School"
    return "Others"


def repair(diary: list[str], persona: dict[str, Any], traveled: bool) -> list[str]:
    d = list(diary)
    raw = list(diary)

    for h in DEEP_NIGHT_HOME_SLOTS:
        d[h] = "Home"
        left_work = h > 0 and raw[h - 1] == "Work"
        right_work = h + 1 < len(raw) and raw[h + 1] == "Work"
        if traveled and raw[h] == "Work" and (left_work or right_work):
            d[h] = "Work"
    for h in MIDNIGHT_RARE_TAIL_SLOTS:
        if d[h] == "School":
            d[h] = "Home"
    if d[EARLY_MORNING_HOME_SLOT] == "School":
        d[EARLY_MORNING_HOME_SLOT] = "Home"
    if d[PREDAWN_HOME_SLOT] in ("School", "Others"):
        d[PREDAWN_HOME_SLOT] = "Home"

    if persona.get("employment") in WORK_GAP_EMPLOYMENTS:
        i = 0
        while i < len(d):
            if d[i] == "Home" and i in WORK_GAP_FILL_SLOTS:
                j = i
                while j < len(d) and d[j] == "Home" and j in WORK_GAP_FILL_SLOTS:
                    j += 1
                if (
                    j - i <= MAX_HOME_GAP_IN_WORK_RUN
                    and i > 0
                    and j < len(d)
                    and d[i - 1] == "Work"
                    and d[j] == "Work"
                ):
                    for k in range(i, j):
                        d[k] = "Work"
                i = j
            else:
                i += 1

        i = 0
        while i < len(d):
            if d[i] == "Travel" and i in WORK_GAP_FILL_SLOTS:
                j = i
                while j < len(d) and d[j] == "Travel" and j in WORK_GAP_FILL_SLOTS:
                    j += 1
                if (
                    j - i <= MAX_TRAVEL_GAP_IN_WORK_RUN
                    and i > 0
                    and j < len(d)
                    and d[i - 1] == "Work"
                    and d[j] == "Work"
                ):
                    for k in range(i, j):
                        d[k] = "Work"
                i = j
            else:
                i += 1

        for h in LATE_WORK_TAIL_EXTENSION_SLOTS:
            if (
                persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
                and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
                and h >= 2
                and d[h] == "Home"
                and d[h - 1] == "Work"
                and d[h - 2] == "Work"
            ):
                d[h] = "Work"

        h = WEEKDAY_WORK_START_HOME_SLOT
        if (
            persona.get("day_of_week") in WEEKDAY_DAYS
            and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
            and d[h] == "Home"
            and d[h - 1] == "Home"
            and d[h + 1] == "Work"
        ):
            d[h] = "Work"

        h = WEEKDAY_WORK_LATE_START_HOME_SLOT
        if (
            persona.get("day_of_week") in WEEKDAY_DAYS
            and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
            and d[h] == "Home"
            and d[h - 1] == "Home"
            and d[h + 1] == "Work"
        ):
            d[h] = "Work"

        for h in PROFESSIONAL_REFUSED_WORK_RECOVERY_SLOTS:
            if (
                persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
                and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
                and persona.get("occupation") in PROFESSIONAL_REFUSED_SLOT10_WORK_OCCUPATIONS
                and persona.get("income") in PROFESSIONAL_REFUSED_SLOT10_WORK_INCOMES
                and d[h] == "Home"
            ):
                d[h] = "Work"

        h = WEEKDAY_WORK_RETURN_HOME_SLOT
        if (
            persona.get("day_of_week") in WEEKDAY_DAYS
            and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
            and d[h] == "Home"
            and d[h - 1] == "Work"
            and d[h - 2] == "Work"
            and d[h + 1] == "Home"
        ):
            d[h] = "Work"

        h = WEEKDAY_WORK_PREMATURE_RETURN_TRAVEL_SLOT
        if (
            persona.get("day_of_week") in WEEKDAY_DAYS
            and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
            and d[h] == "Travel"
            and d[h - 1] == "Work"
            and d[h - 2] == "Work"
            and d[h + 1] == "Home"
        ):
            d[h] = "Work"

        if (
            persona.get("day_of_week") in WEEKDAY_DAYS
            and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
            and persona.get("income") in LOW_INCOME_WEEKDAY_RETURN_HOME_VALUES
            and d[h] == "Work"
            and d[h - 1] == "Work"
            and d[h - 2] == "Work"
            and d[h + 1] == "Home"
        ):
            d[h] = "Home"

        if (
            persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
            and persona.get("income") in LOW_INCOME_WEEKDAY_RETURN_HOME_VALUES
            and persona.get("age") in LOW_INCOME_SLOT17_HOME_AGE_VALUES
            and d[h] == "Work"
        ):
            d[h] = "Home"

        if (
            persona.get("employment") == "Employed Part-time"
            and persona.get("fixed_workplace") in PARTTIME_MOBILE_LOW_INCOME_SLOT17_HOME_WORKPLACES
            and persona.get("income") in PARTTIME_MOBILE_LOW_INCOME_SLOT17_HOME_INCOMES
            and d[h] == "Work"
        ):
            d[h] = "Home"

        h = PARTTIME_PROFESSIONAL_FIXED_SLOT18_HOME_SLOT
        if (
            persona.get("employment") == "Employed Part-time"
            and persona.get("fixed_workplace")
            in PARTTIME_PROFESSIONAL_FIXED_SLOT18_HOME_WORKPLACES
            and persona.get("occupation") in PARTTIME_PROFESSIONAL_FIXED_SLOT18_HOME_OCCUPATIONS
            and d[h] == "Work"
        ):
            d[h] = "Home"

        for h in PARTTIME_FEMALE_45_LATE_HOME_SLOTS:
            if (
                persona.get("employment") == "Employed Part-time"
                and persona.get("age") in PARTTIME_FEMALE_45_SLOT18_HOME_AGES
                and persona.get("gender") in PARTTIME_FEMALE_45_SLOT18_HOME_GENDERS
                and d[h] == "Work"
            ):
                d[h] = "Home"

        h = FULLTIME_CLEANER_LOW_INCOME_SLOT18_HOME_SLOT
        if (
            persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("occupation") in FULLTIME_CLEANER_LOW_INCOME_SLOT18_HOME_OCCUPATIONS
            and persona.get("income") in FULLTIME_CLEANER_LOW_INCOME_SLOT18_HOME_INCOMES
            and d[h] == "Work"
        ):
            d[h] = "Home"

        if (
            persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("age") in FULLTIME_COMMUNITY_SUNDAY_45_SLOT18_HOME_AGES
            and persona.get("day_of_week") in FULLTIME_COMMUNITY_SUNDAY_45_SLOT18_HOME_DAYS
            and persona.get("industry") in FULLTIME_COMMUNITY_SUNDAY_45_SLOT18_HOME_INDUSTRIES
            and d[h] == "Work"
        ):
            d[h] = "Home"

        h = WEEKDAY_WORK_PREMATURE_RETURN_TRAVEL_SLOT
        if (
            persona.get("occupation") in SENIOR_PLANT_OPERATOR_SLOT17_TRAVEL_OCCUPATIONS
            and (
                persona.get("age") in SENIOR_PLANT_OPERATOR_SLOT17_TRAVEL_AGES
                or persona.get("age") in YOUNG_PLANT_OPERATOR_SLOT17_TRAVEL_AGES
                or (
                    persona.get("age") in MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_AGES
                    and persona.get("fixed_workplace")
                    in MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_WORKPLACES
                )
                or (
                    persona.get("age") in MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_LATE_AGES
                    and persona.get("fixed_workplace")
                    in MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_WORKPLACES
                    and persona.get("work_hours_type")
                    in MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_WORK_HOURS
                )
            )
            and d[h] == "Work"
        ):
            d[h] = "Travel"

        if (
            persona.get("occupation") in SENIOR_PLANT_OPERATOR_SLOT17_TRAVEL_OCCUPATIONS
            and persona.get("age") in OLDER_MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_AGES
            and persona.get("fixed_workplace") in MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_WORKPLACES
            and persona.get("work_hours_type") in MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_WORK_HOURS
            and persona.get("day_of_week") in OLDER_MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_DAYS
            and persona.get("income") in OLDER_MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_INCOMES
            and persona.get("industry") in OLDER_MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_INDUSTRIES
            and persona.get("gender") in OLDER_MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_GENDERS
            and persona.get("has_car_license")
            in OLDER_MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_LICENSES
            and d[h] == "Work"
        ):
            d[h] = "Travel"

        if (
            persona.get("age") in SENIOR_AGE_VALUES
            and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
            and persona.get("occupation") in SENIOR_CLEANER_SLOT17_TRAVEL_OCCUPATIONS
            and persona.get("income") in SENIOR_CLEANER_LOW_INCOME_SLOT17_TRAVEL_INCOMES
            and d[h] == "Work"
        ):
            d[h] = "Travel"

        if (
            persona.get("age") in MID_LOW_INCOME_SLOT17_TRAVEL_AGES
            and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
            and persona.get("income") in MID_LOW_INCOME_SLOT17_TRAVEL_INCOMES
            and d[h] == "Work"
        ):
            d[h] = "Travel"

        for h in SENIOR_WEEKEND_WORK_TAIL_SLOTS:
            if (
                persona.get("age") in SENIOR_AGE_VALUES
                and persona.get("day_of_week") in WEEKEND_DAYS
                and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
                and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
                and h >= 2
                and d[h] == "Home"
                and d[h - 1] == "Work"
                and d[h - 2] == "Work"
            ):
                d[h] = "Work"

        h = SENIOR_WEEKEND_SLOT18_WORK_SLOT
        if (
            persona.get("age") in SENIOR_AGE_VALUES
            and persona.get("day_of_week") in WEEKEND_DAYS
            and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
            and persona.get("gender") in SENIOR_WEEKEND_SLOT18_WORK_GENDERS
            and persona.get("work_hours_type") in SENIOR_WEEKEND_SLOT18_WORK_HOURS
            and persona.get("has_car_license") in SENIOR_WEEKEND_SLOT18_WORK_LICENSES
            and d[h] == "Home"
        ):
            d[h] = "Work"

        h = SENIOR_WEEKEND_PREMATURE_RETURN_SLOT
        if (
            persona.get("age") in SENIOR_AGE_VALUES
            and persona.get("day_of_week") in WEEKEND_DAYS
            and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
            and d[h] == "Travel"
            and d[h - 1] == "Work"
            and d[h - 2] == "Work"
            and d[h + 1] == "Home"
        ):
            d[h] = "Work"

        if (
            persona.get("age") in SENIOR_AGE_VALUES
            and persona.get("day_of_week") in WEEKEND_DAYS
            and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
            and persona.get("work_hours_type") in SENIOR_WEEKEND_SLOT18_WORK_HOURS
        ):
            for h in SENIOR_WEEKEND_FIXED_MIDDAY_WORK_SLOTS:
                if d[h] == "Home":
                    d[h] = "Work"

        h = SENIOR_WEEKEND_EARLY_TRAVEL_HOME_SLOT
        if (
            persona.get("age") in SENIOR_AGE_VALUES
            and persona.get("day_of_week") in WEEKEND_DAYS
            and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
            and d[h] == "Travel"
        ):
            d[h] = "Home"

        h = WEEKDAY_WORK_PREMATURE_RETURN_TRAVEL_SLOT
        if (
            persona.get("occupation") in SENIOR_CLEANER_SLOT17_TRAVEL_OCCUPATIONS
            and persona.get("day_of_week") in CLEANER_SATURDAY_SLOT17_TRAVEL_DAYS
            and d[h] == "Work"
        ):
            d[h] = "Travel"

        if (
            persona.get("occupation") in SENIOR_CLEANER_SLOT17_TRAVEL_OCCUPATIONS
            and persona.get("day_of_week") in CLEANER_THURSDAY_SLOT17_TRAVEL_DAYS
            and persona.get("income") in CLEANER_THURSDAY_SLOT17_TRAVEL_INCOMES
            and d[h] == "Work"
        ):
            d[h] = "Travel"

        if (
            persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
            and persona.get("work_hours_type") in MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_WORK_HOURS
            and persona.get("income") in BUKIT_BATOK_FIXED_HOURS_SLOT17_TRAVEL_INCOMES
            and persona.get("has_car_license") in BUKIT_BATOK_FIXED_HOURS_SLOT17_TRAVEL_LICENSES
            and persona.get("home_area") in BUKIT_BATOK_FIXED_HOURS_SLOT17_TRAVEL_HOME_AREAS
            and d[h] == "Work"
        ):
            d[h] = "Travel"

        if (
            persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
            and persona.get("work_hours_type") in MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_WORK_HOURS
            and persona.get("industry") in TRANSPORT_BUKIT_BATOK_MONDAY_SLOT17_TRAVEL_INDUSTRIES
            and persona.get("home_area") in TRANSPORT_BUKIT_BATOK_MONDAY_SLOT17_TRAVEL_HOME_AREAS
            and persona.get("day_of_week") in TRANSPORT_BUKIT_BATOK_MONDAY_SLOT17_TRAVEL_DAYS
            and d[h] == "Work"
        ):
            d[h] = "Travel"

        if (
            persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
            and persona.get("work_hours_type") in MOBILE_PLANT_OPERATOR_SLOT17_TRAVEL_WORK_HOURS
            and persona.get("industry") in TRANSPORT_MONDAY_MALAY_SLOT17_TRAVEL_INDUSTRIES
            and persona.get("day_of_week") in TRANSPORT_MONDAY_MALAY_SLOT17_TRAVEL_DAYS
            and persona.get("dwelling") in TRANSPORT_MONDAY_MALAY_SLOT17_TRAVEL_DWELLINGS
            and persona.get("ethnic") in TRANSPORT_MONDAY_MALAY_SLOT17_TRAVEL_ETHNICS
            and d[h] == "Work"
        ):
            d[h] = "Travel"

        if (
            persona.get("occupation") in PLANT_TRANSPORT_BUKIT_MERAH_SLOT17_TRAVEL_OCCUPATIONS
            and persona.get("industry") in PLANT_TRANSPORT_BUKIT_MERAH_SLOT17_TRAVEL_INDUSTRIES
            and persona.get("home_area") in PLANT_TRANSPORT_BUKIT_MERAH_SLOT17_TRAVEL_HOME_AREAS
            and d[h] == "Work"
        ):
            d[h] = "Travel"

        if (
            persona.get("age") in MID_MOBILE_TRANSPORT_SLOT17_TRAVEL_AGES
            and persona.get("fixed_workplace") in MID_MOBILE_TRANSPORT_SLOT17_TRAVEL_WORKPLACES
            and persona.get("industry") in MID_MOBILE_TRANSPORT_SLOT17_TRAVEL_INDUSTRIES
            and d[h] == "Work"
        ):
            d[h] = "Travel"

        if (
            persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace")
            in FULLTIME_MOBILE_BUKIT_PANJANG_LICENSE_SLOT17_HOME_WORKPLACES
            and persona.get("home_area") in FULLTIME_MOBILE_BUKIT_PANJANG_LICENSE_SLOT17_HOME_AREAS
            and persona.get("has_car_license")
            in FULLTIME_MOBILE_BUKIT_PANJANG_LICENSE_SLOT17_HOME_LICENSES
            and d[h] == "Work"
        ):
            d[h] = "Home"

        h = MOBILE_PLANT_OPERATOR_SLOT10_TRAVEL_SLOT
        if (
            persona.get("occupation") in SENIOR_PLANT_OPERATOR_SLOT17_TRAVEL_OCCUPATIONS
            and persona.get("fixed_workplace") in MOBILE_PLANT_OPERATOR_SLOT10_TRAVEL_WORKPLACES
            and d[h] == "Work"
        ):
            d[h] = "Travel"

        if (
            persona.get("age") not in SENIOR_AGE_VALUES
            and persona.get("day_of_week") in WEEKEND_DAYS
            and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
        ):
            for h in NONSENIOR_WEEKEND_WORK_HOME_SLOTS:
                if d[h] == "Work":
                    d[h] = "Home"

        if (
            persona.get("age") in SENIOR_AGE_VALUES
            and persona.get("day_of_week") in WEEKDAY_DAYS
            and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
            and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
        ):
            for h in SENIOR_WEEKDAY_WORK_HOME_SLOTS:
                if d[h] == "Work":
                    d[h] = "Home"

    if persona.get("employment") in SCHOOL_GAP_EMPLOYMENTS:
        i = 0
        while i < len(d):
            if d[i] != "School" and i in SCHOOL_GAP_FILL_SLOTS:
                j = i
                while j < len(d) and d[j] != "School" and j in SCHOOL_GAP_FILL_SLOTS:
                    j += 1
                if (
                    j - i <= MAX_NON_SCHOOL_GAP_IN_SCHOOL_RUN
                    and i > 0
                    and j < len(d)
                    and d[i - 1] == "School"
                    and d[j] == "School"
                ):
                    for k in range(i, j):
                        d[k] = "School"
                i = j
            else:
                i += 1

        if persona.get("day_of_week") in WEEKDAY_DAYS and any(
            d[h] == "School" for h in STUDENT_WEEKDAY_SCHOOL_CONTEXT_SLOTS
        ):
            for h in STUDENT_WEEKDAY_SCHOOL_HOME_FILL_SLOTS:
                if (
                    h in STUDENT_WEEKDAY_SCHOOL_NEIGHBOR_REQUIRED_SLOTS
                    and d[h - 1] != "School"
                    and d[h + 1] != "School"
                ):
                    continue
                if d[h] == "Home":
                    d[h] = "School"

        if persona.get("day_of_week") in WEEKEND_DAYS and any(
            d[h] == "Others" for h in STUDENT_WEEKEND_OTHERS_CONTEXT_SLOTS
        ):
            for h in STUDENT_WEEKEND_OTHERS_SCHOOL_FILL_SLOTS:
                if d[h] in ("Home", "Others"):
                    d[h] = "School"

        h = PRIVATE_SCHOOL_THURSDAY_SLOT10_HOME_SLOT
        if (
            persona.get("day_of_week") in PRIVATE_SCHOOL_THURSDAY_HOME_DAYS
            and persona.get("student_level") in PRIVATE_SCHOOL_THURSDAY_HOME_LEVELS
            and persona.get("dwelling") in PRIVATE_SCHOOL_THURSDAY_HOME_DWELLINGS
            and d[h] == "School"
        ):
            d[h] = "Home"

        if (
            persona.get("employment") == "Full time student"
            and persona.get("age") in YOUNG_TEEN_LATE_SCHOOL_HOME_AGES
        ):
            for h in YOUNG_TEEN_LATE_SCHOOL_HOME_SLOTS:
                if d[h] == "School":
                    d[h] = "Home"

    i = 0
    while i < len(d):
        if d[i] == "Travel":
            j = i
            while j < len(d) and d[j] == "Travel":
                j += 1
            run_len = j - i
            if run_len > MAX_TRAVEL_RUN:
                left = d[i - 1] if i > 0 else "Home"
                right = d[j] if j < len(d) else "Home"
                infill = left if left != "Travel" else (right if right != "Travel" else "Home")
                for k in range(i + 1, j - 1):
                    d[k] = infill
                anchors = {i, j - 1, i + run_len // 2}
                if run_len >= 8:
                    anchors.add(i + run_len // 3)
                    anchors.add(i + (7 * run_len) // 16)
                    anchors.add(i + (5 * run_len) // 8)
                    anchors.add(i + (2 * run_len) // 3)
                    anchors.add(i + (3 * run_len) // 4)
                for k in anchors:
                    if i < k < j - 1:
                        d[k] = "Travel"
            i = j
        else:
            i += 1

    if MIDNIGHT_TRAVEL_BRIDGE_FROM_SLOT0 and d[0] == "Travel" and d[1] == "Home":
        d[1] = "Travel"

    if MIDNIGHT_RARE_BRIDGE_TO_SLOT3 and d[3] == "Home" and d[2] in ("Travel", "Others"):
        d[3] = d[2]

    if LATE_WORK_BRIDGE_TO_SLOT22 and d[21] == "Work" and d[22] == "Home":
        d[22] = "Work"

    if (
        MORNING_TRAVEL_BRIDGE_TO_SLOT9
        and d[6] == "Home"
        and d[7] == "Travel"
        and d[8] == "Travel"
        and d[9] == "Work"
        and d[10] == "Work"
    ):
        d[9] = "Travel"

    i = 0
    while i < len(d):
        if d[i] == "Others":
            j = i
            while j < len(d) and d[j] == "Others":
                j += 1
            run_len = j - i
            max_others_run = MAX_OTHERS_RUN
            if (
                persona.get("age") in YOUNG_ADULT_AGE_VALUES
                and persona.get("employment") == "Homemaker"
                and persona.get("day_of_week") in WEEKDAY_DAYS
            ):
                max_others_run = YOUNG_HOMEMAKER_MAX_OTHERS_RUN
            if run_len > max_others_run:
                left = d[i - 1] if i > 0 else "Home"
                right = d[j] if j < len(d) else "Home"
                if left in ("Home", "Work", "School"):
                    infill = left
                elif right in ("Home", "Work", "School"):
                    infill = right
                else:
                    infill = "Home"
                for k in range(i + 1, j - 1):
                    d[k] = infill
            i = j
        else:
            i += 1

    if (
        persona.get("employment") == "Employed Full-time"
        and persona.get("day_of_week") in WEEKEND_DAYS
        and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
    ):
        for h in WEEKEND_FIXED_WORK_LATE_OTHERS_HOME_SLOTS:
            if d[h] == "Others":
                d[h] = "Home"

    if (
        persona.get("employment") == "Self-employed"
        and persona.get("day_of_week") in WEEKEND_DAYS
        and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
    ):
        for h in SELFEMP_WEEKEND_LATE_NONHOME_HOME_SLOTS:
            if d[h] in ("Work", "Travel"):
                d[h] = "Home"

    if (
        persona.get("age") in OLDER_SELFEMP_FIXED_SERVICE_LATE_WORK_AGES
        and persona.get("employment") == "Self-employed"
        and persona.get("day_of_week") in OLDER_SELFEMP_FIXED_SERVICE_LATE_WORK_DAYS
        and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
        and persona.get("work_hours_type") in SENIOR_WEEKEND_SLOT18_WORK_HOURS
        and persona.get("occupation") in OLDER_SELFEMP_FIXED_SERVICE_LATE_WORK_OCCUPATIONS
        and persona.get("income") in OLDER_SELFEMP_FIXED_SERVICE_LATE_WORK_INCOMES
        and persona.get("has_car_license") in OLDER_SELFEMP_FIXED_SERVICE_LATE_WORK_LICENSES
    ):
        for h in OLDER_SELFEMP_FIXED_SERVICE_LATE_WORK_SLOTS:
            if d[h] == "Home":
                d[h] = "Work"

    if (
        persona.get("age") in OLDER_SELFEMP_MOBILE_PLANT_SLOT22_WORK_AGES
        and persona.get("employment") == "Self-employed"
        and persona.get("day_of_week") in OLDER_SELFEMP_MOBILE_PLANT_5ROOM_LATE_WORK_DAYS
        and persona.get("fixed_workplace") in OLDER_SELFEMP_MOBILE_PLANT_SLOT22_WORKPLACES
        and persona.get("occupation") in OLDER_SELFEMP_MOBILE_PLANT_SLOT22_WORK_OCCUPATIONS
        and persona.get("industry") in OLDER_SELFEMP_MOBILE_PLANT_5ROOM_LATE_WORK_INDUSTRIES
        and persona.get("dwelling") in OLDER_SELFEMP_MOBILE_PLANT_5ROOM_LATE_WORK_DWELLINGS
        and persona.get("has_car_license") in OLDER_SELFEMP_MOBILE_PLANT_5ROOM_LATE_WORK_LICENSES
        and persona.get("hh_has_vehicle") in OLDER_SELFEMP_MOBILE_PLANT_5ROOM_LATE_WORK_VEHICLES
    ):
        for h in OLDER_SELFEMP_MOBILE_PLANT_5ROOM_LATE_WORK_SLOTS:
            if d[h] == "Home":
                d[h] = "Work"

    if (
        persona.get("age") in OLDER_SELFEMP_MOBILE_PLANT_SLOT22_WORK_AGES
        and persona.get("employment") == "Self-employed"
        and persona.get("day_of_week") in WEEKEND_DAYS
        and persona.get("fixed_workplace") in OLDER_SELFEMP_MOBILE_PLANT_SLOT22_WORKPLACES
        and persona.get("occupation") in OLDER_SELFEMP_MOBILE_PLANT_SLOT22_WORK_OCCUPATIONS
    ):
        for h in OLDER_SELFEMP_MOBILE_PLANT_LATE_WORK_SLOTS:
            if d[h] == "Home":
                d[h] = "Work"

    if (
        persona.get("age") in YOUNG_ADULT_AGE_VALUES
        and persona.get("employment") == "Homemaker"
        and persona.get("day_of_week") in WEEKDAY_DAYS
    ):
        for h in YOUNG_HOMEMAKER_TRAVEL_HOME_SLOTS:
            if d[h] == "Travel":
                d[h] = "Home"

    if traveled and all(a == "Home" for a in d):
        default = _employment_to_default_act(persona.get("employment"))
        for h in range(9, 17):
            d[h] = default
        d[8] = "Travel"
        d[17] = "Travel"

    if (
        persona.get("age") in YOUNG_ADULT_AGE_VALUES
        and persona.get("employment") == "Homemaker"
        and persona.get("day_of_week") in WEEKDAY_DAYS
    ):
        for h in YOUNG_HOMEMAKER_TRAVEL_HOME_SLOTS:
            if d[h] == "Travel":
                d[h] = "Home"
        for h in YOUNG_HOMEMAKER_LATE_OTHERS_HOME_SLOTS:
            if d[h] == "Others":
                d[h] = "Home"

    if persona.get("employment") in NON_WORK_EMPLOYMENTS:
        for h, a in enumerate(d):
            if a in ("Work", "School"):
                d[h] = "Home"

    if persona.get("fixed_workplace") in WORK_FROM_HOME_VALUES:
        for h, a in enumerate(d):
            if a == "Work":
                d[h] = "Home"

    h = SENIOR_WEEKEND_SLOT18_WORK_SLOT
    if (
        persona.get("age") in SENIOR_AGE_VALUES
        and persona.get("day_of_week") in WEEKEND_DAYS
        and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
        and persona.get("fixed_workplace") in SENIOR_WEEKEND_SLOT18_FINAL_WORKPLACES
        and persona.get("gender") in SENIOR_WEEKEND_SLOT18_WORK_GENDERS
        and persona.get("work_hours_type") in SENIOR_WEEKEND_SLOT18_WORK_HOURS
        and persona.get("has_car_license") in SENIOR_WEEKEND_SLOT18_WORK_LICENSES
        and d[h] == "Home"
    ):
        d[h] = "Work"

    if (
        persona.get("age") in SENIOR_MOBILE_PLANT_LATE_WORK_AGES
        and persona.get("day_of_week") in SENIOR_MOBILE_PLANT_LATE_WORK_DAYS
        and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
        and persona.get("fixed_workplace") in SENIOR_MOBILE_PLANT_LATE_WORK_WORKPLACES
        and persona.get("occupation") in SENIOR_MOBILE_PLANT_LATE_WORK_OCCUPATIONS
        and persona.get("industry") in SENIOR_MOBILE_PLANT_LATE_WORK_INDUSTRIES
    ):
        for h in SENIOR_MOBILE_PLANT_LATE_WORK_SLOTS:
            if d[h] == "Home":
                d[h] = "Work"

    h = SENIOR_WEEKEND_SLOT19_WORK_SLOT
    if (
        persona.get("age") in SENIOR_AGE_VALUES
        and persona.get("day_of_week") in WEEKEND_DAYS
        and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
        and persona.get("fixed_workplace") in SENIOR_WEEKEND_RETAIL_SLOT19_WORK_WORKPLACES
        and persona.get("gender") in SENIOR_WEEKEND_RETAIL_SLOT19_WORK_GENDERS
        and persona.get("occupation") in SENIOR_WEEKEND_RETAIL_SLOT19_WORK_OCCUPATIONS
        and persona.get("industry") in SENIOR_WEEKEND_RETAIL_SLOT19_WORK_INDUSTRIES
        and d[h] == "Home"
    ):
        d[h] = "Work"

    h = SENIOR_REPORT_WE_RETAIL_SLOT18_WORK_SLOT
    if (
        persona.get("age") in SENIOR_AGE_VALUES
        and persona.get("day_of_week") in SENIOR_REPORT_WE_RETAIL_SLOT18_WORK_DAYS
        and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
        and persona.get("fixed_workplace") in SENIOR_WEEKEND_RETAIL_SLOT19_WORK_WORKPLACES
        and persona.get("gender") in SENIOR_WEEKEND_RETAIL_SLOT19_WORK_GENDERS
        and persona.get("occupation") in SENIOR_WEEKEND_RETAIL_SLOT19_WORK_OCCUPATIONS
        and persona.get("industry") in SENIOR_WEEKEND_RETAIL_SLOT19_WORK_INDUSTRIES
        and d[h] == "Home"
    ):
        d[h] = "Work"

    if (
        persona.get("age") in SENIOR_AGE_VALUES
        and persona.get("day_of_week") in SENIOR_REPORT_WE_FOOD_SERVICE_LATE_WORK_DAYS
        and persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
        and persona.get("fixed_workplace") in LATE_WORK_TAIL_FIXED_WORKPLACES
        and persona.get("work_hours_type") in SENIOR_WEEKEND_SLOT18_WORK_HOURS
        and persona.get("occupation") in SENIOR_REPORT_WE_FOOD_SERVICE_LATE_WORK_OCCUPATIONS
        and persona.get("industry") in SENIOR_REPORT_WE_FOOD_SERVICE_LATE_WORK_INDUSTRIES
        and persona.get("hh_has_vehicle") in SENIOR_REPORT_WE_FOOD_SERVICE_LATE_WORK_VEHICLES
    ):
        for h in SENIOR_REPORT_WE_FOOD_SERVICE_LATE_WORK_SLOTS:
            if d[h] == "Home":
                d[h] = "Work"

    h = FULLTIME_CLEANER_LOW_INCOME_SLOT18_HOME_SLOT
    if (
        persona.get("employment") in LATE_WORK_TAIL_EMPLOYMENTS
        and persona.get("day_of_week") in FULLTIME_CLEANER_SATURDAY_SLOT18_HOME_DAYS
        and persona.get("occupation") in FULLTIME_CLEANER_LOW_INCOME_SLOT18_HOME_OCCUPATIONS
        and d[h] == "Work"
    ):
        d[h] = "Home"

    if not traveled:
        d = ["Home"] * 24

    return d
