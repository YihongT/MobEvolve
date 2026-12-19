import argparse
import json
import random
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from frozen.common import load_jsonl, save_jsonl

ROOT = Path(__file__).resolve().parent


def synthetic_records(split, seed, count=240):

    rng = random.Random(seed)
    for i in range(count):
        group = i % 3
        mobile = i % 20 != 19
        persona = {
            "age": ["35-39 yrs old", "15-19 yrs old", "65-69 yrs old"][group],
            "employment": [
                "Employed Full-time",
                "Full time student",
                "Retired (not employed and not looking)",
            ][group],
            "fixed_workplace": "Yes" if group == 0 else None,
            "day_of_week": rng.choice(["Mon", "Tue", "Wed", "Thu", "Fri"]),
            "mobility": "Yes" if mobile else "No",
        }
        diary = ["Home"] * 24
        if mobile:
            start = rng.choice([[8, 9, 10], [8, 9], [10, 11, 13, 15, 17]][group])
            end = start + rng.choice([[7, 8, 9], [6, 7, 8], [1, 2, 3]][group])
            diary[start - 1] = diary[end] = "Travel"
            diary[start:end] = [["Work", "School", "Others"][group]] * (end - start)
            if group != 2 and rng.random() < 0.32:
                diary[end + 1 : end + 3] = ["Others", "Travel"]
        yield {
            "person_id": f"demo-{split}-{i}",
            "persona": persona,
            "makes_trip": mobile,
            "diary": diary,
        }


def prepare(folder):

    for package in ("hs", "frozen", "tests"):
        (folder / package).mkdir()
        for path in (ROOT / package).glob("*.py"):
            shutil.copyfile(path, folder / package / path.name)
    (folder / "prompts").mkdir()
    for name in (
        "demo.py",
        "evolve.py",
        "report.py",
        "prompts/constraints.md",
        "prompts/round.md",
        "run_loop.sh",
        "run_one.sh",
    ):
        shutil.copy(ROOT / name, folder / name)
    data = folder / "frozen" / "data"
    data.mkdir()
    for seed, split in enumerate(("train", "val", "test"), start=41):
        save_jsonl(synthetic_records(split, seed), data / f"{split}.jsonl")


def run(folder):
    prepare(folder)
    subprocess.run([sys.executable, "evolve.py", "--run-id", "000_demo"], cwd=folder, check=True)
    output = folder / "runs" / "000_demo"
    if not json.loads((output / "regression.json").read_text())["all_passed"]:
        raise SystemExit("Synthetic regression checks failed")
    prediction = load_jsonl(output / "val_predictions.jsonl")[0]
    print("Example synthetic day (00–23)")
    print(" ".join(prediction["diary"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate and evaluate a synthetic population")
    parser.add_argument("--output", type=Path, help="Keep the demo in a new directory")
    args = parser.parse_args()
    if args.output is None:
        with tempfile.TemporaryDirectory() as temp:
            run(Path(temp))
    else:
        if args.output.exists():
            parser.error("Choose a new output directory to avoid mixing datasets.")
        args.output.mkdir(parents=True)
        run(args.output)
