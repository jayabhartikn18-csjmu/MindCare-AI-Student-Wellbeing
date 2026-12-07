"""Reproduce the cleaned synthetic dataset; no third-party packages required."""
import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "MindCare_AI_Raw_Synthetic_Data.csv"
REFERENCE = ROOT / "MindCare_AI_Cleaned_Synthetic_Data.csv"
OUTPUT = ROOT / "MindCare_AI_Reproduced_Data.csv"
YEARS = {"UG Year 1", "UG Year 2", "UG Year 3", "PG"}
STREAMS = {"Arts", "Science", "Commerce"}
COPING = {"Study planning", "Breathing exercise", "Walking", "Peer support", "Other"}
NUM = ["Workload", "Time_Pressure", "Sleep_Interference", "Support"]
with SOURCE.open(newline="", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    fields = reader.fieldnames
    raw = list(reader)
clean = []
seen = set()
rejected = {"invalid": 0, "duplicate": 0}
for original in raw:
    row = {k: (v or "").strip() for k, v in original.items()}
    row["Study_Stream"] = row["Study_Stream"].title()
    try:
        assert row["Record_ID"] and row["Study_Year"] in YEARS
        assert row["Study_Stream"] in STREAMS and row["Coping_Preference"] in COPING
        assert all(1 <= int(row[k]) <= 5 for k in NUM)
    except (AssertionError, ValueError):
        rejected["invalid"] += 1
        continue
    if row["Record_ID"] in seen:
        rejected["duplicate"] += 1
        continue
    seen.add(row["Record_ID"])
    clean.append(row)
with OUTPUT.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(clean)
with REFERENCE.open(newline="", encoding="utf-8-sig") as f:
    expected = list(csv.DictReader(f))
print(f"Raw: {len(raw)}; retained: {len(clean)}; rejected: {rejected}")
print("Matches reference exactly (record values and order):", clean == expected)
if clean != expected:
    raise SystemExit("Reference comparison failed")
