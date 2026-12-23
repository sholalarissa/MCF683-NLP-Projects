from pathlib import Path
import pandas as pd
from sklearn.metrics import cohen_kappa_score, f1_score, accuracy_score



groups = ["English", "French", "Pidgin or mixed"]
labels = ["negative", "neutral", "positive"]
ids = [f"R{i:03}" for i in range(1, 121)]

def read_sheet(name):
    sheet = pd.read_csv(name, dtype=str, keep_default_na=False,
                        encoding="utf-8-sig")
    if sorted(sheet["id"]) != ids:
        raise ValueError(f"Check the review IDs in {name}")
    return sheet.set_index("id").loc[ids].apply(
        lambda column: column.str.strip()
    )

data = read_sheet("reviews.csv")

print("Dataset loaded successfully")
print("Total reviews:", len(data))
assert data.language.value_counts().to_dict() == {g:40 for g in groups}
assert data.ne("").all().all() and data.review.is_unique
for reader in ["A", "B"]:
    values = read_sheet(f"labels_{reader}.csv")["label"].str.lower()
    if not values.isin(labels).all():
        raise ValueError(f"Reader {reader} needs to complete all 120 labels.")
    data[reader] = values

same = data["A"] == data["B"]
print(f"Agreement: {same.sum()}/120 ({same.mean():.1%})")
if len(set(data["A"]) | set(data["B"])) > 1:
    print("Cohen's kappa", round(cohen_kappa_score(data["A"], data["B"]), 3))
else:
    print("Kappa is undefined because both readers used one label.")
decisions = read_sheet("decisions.csv")["final_label"].str.lower()
data["reference"] = data["A"].where(same, decisions)
if not data["reference"].isin(labels).all():
    raise ValueError("Resolve all disputed labels in decisions.csv first.")
print(pd.crosstab(data["language"], data["reference"]))
from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-xlm-roberta-base-sentiment",
    revision="f2f1202b1bdeb07342385c3f807f9c07cd8f5cf8",
    framework="pt",
    device=-1,
    use_fast=False
)
answers = classifier(data["review"].tolist(), batch_size=4, truncation=True, max_length=128)
data["prediction"] = [answer["label"].lower() for answer in answers]
if not data["prediction"].isin(labels).all():
    raise ValueError("Check the model labels.")
out = Path("local_run")
out.mkdir(exist_ok=True)
pd.crosstab(data.A, data.B).to_csv(out / "agreement.csv")
pd.crosstab([data.language, data.reference], data.prediction).to_csv(out / "counts.csv")
errors = data.loc[data.reference != data.prediction, ["language","review","reference","prediction"]].copy()
errors["category"] = ""
errors["explanation"] = ""
if not (out / "private_errors.csv").exists():
    errors.to_csv(out / "private_errors.csv", encoding="utf-8-sig")
print("Errors by language")
print(errors.groupby("language").size())
rows = []
for group in groups:
    part = data[data["language"] == group]
    actual = part["reference"]
    predicted = part["prediction"]
    rows.append([group, len(part), (actual == predicted).sum(),
                 accuracy_score(actual, predicted),
                 f1_score(actual, predicted, labels=labels, average="macro", zero_division=0)])
results = pd.DataFrame(rows, columns=["Language", "Reviews", "Correct", "Accuracy", "Macro F1"])
results.to_csv(out / "results.csv", index=False)
print(results.round(4).to_string(index=False))
gap = results["Accuracy"].max() - results["Accuracy"].min()
print(f"Accuracy gap between the highest and lowest groups: {100 * gap:.1f} percentage points")