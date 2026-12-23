"""Build a local review sheet from manually screened and anonymised inputs."""
from pathlib import Path
import pandas as pd

groups = ["English", "French", "Pidgin or mixed"]
columns = ["language", "review", "source"]
parts = []
for path, size in [("online.csv", 81), ("consented.csv", 39)]:
    frame = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig")[columns]
    if len(frame) != size or frame.apply(lambda x: x.str.strip().eq("")).any().any():
        raise ValueError(f"Check fields and row count in {path}")
    parts.append(frame)
data = pd.concat(parts, ignore_index=True)
if data.language.value_counts().to_dict() != dict.fromkeys(groups, 40):
    raise ValueError("Check language names and counts")
if data.review.str.strip().duplicated().any():
    raise ValueError("Check duplicate reviews")
data = pd.concat([data[data.language == g] for g in groups], ignore_index=True)
data.insert(0, "id", [f"R{i:03}" for i in range(1,121)])
data.to_csv("reviews.csv", index=False, mode="x", encoding="utf-8-sig")
for name, label in [("labels_A", "label"), ("labels_B", "label"), ("decisions", "final_label")]:
    if not Path(name + ".csv").exists():
        sheet = data[["id"]].copy()
        sheet[label] = ""
        sheet.to_csv(name + ".csv", index=False, mode="x")
