from collections import Counter, defaultdict
from itertools import groupby

from frozen.common import ACTIVITIES

NIGHT = (0, 1, 2, 3, 4, 5, 22, 23)
CHANGES = [(a, b) for a in ACTIVITIES for b in ACTIVITIES if a != b]


def features(records, personas):
    hist = defaultdict(Counter)
    for r in records:
        d = r["diary"]
        emp = personas[r["person_id"]].get("employment")
        if emp == "Full time student":
            group = "student"
        elif emp in ("Employed Full-time", "Employed Part-time"):
            group = "employed"
        else:
            group = "nonwork"
        hist["first_slot"][d[0]] += 1
        hist["last_slot"][d[-1]] += 1
        hist["night_nonhome"][sum(d[h] != "Home" for h in NIGHT)] += 1
        for activity in ("Work", "Others"):
            hist["night_" + activity.lower()][sum(d[h] == activity for h in NIGHT)] += 1
        hist["travel_count"][d.count("Travel")] += 1
        hist["first_nonhome"][next((i for i, a in enumerate(d) if a != "Home"), 24)] += 1
        pairs = [(a, b) for a, b in zip(d, d[1:]) if a != b]
        hist["changed_pairs"].update(pairs)
        hist[group + "_changed_pairs"].update(pairs)
        activity = "School" if group == "student" else "Others"
        hist[group + "_" + activity.lower()][d.count(activity)] += 1
        if group == "nonwork":
            longest = max((len(list(run)) for a, run in groupby(d) if a == "Others"), default=0)
            hist["nonwork_max_others_run"][longest] += 1
        else:
            hist[group + "_travel"][d.count("Travel")] += 1
    return hist


def diagnostics(real, pred, normalize, jsd):
    personas = {r["person_id"]: r["persona"] for r in real}
    lhs, rhs = features(real, personas), features(pred, personas)
    terms = {}
    for key, p in lhs.items():
        q = rhs[key]
        keys = CHANGES if key.endswith("changed_pairs") else sorted(p.keys() | q.keys())
        terms[key] = jsd(normalize(p, keys), normalize(q, keys), keys)
    return terms
