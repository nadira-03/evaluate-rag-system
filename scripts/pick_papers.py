import pandas as pd

df = pd.read_csv("data/papers.csv", header=1, encoding="utf-8-sig")
df.columns = df.columns.str.strip().str.lower()
df = df.dropna(subset=["title"])

def to_group(cat):
    if cat.startswith("Applications"):
        return "Applications"
    if cat.startswith("Challenges"):
        return "Challenges"
    if cat in ["Building Agents", "Evaluating Agents",
               "Fundamentals", "Retrieval-Augmented Generation"]:
        return cat
    return "Other"

df["group"] = df["category"].apply(to_group)

N = 12      # target number of papers
SEED = 42   # write this in your report

share = (df["group"].value_counts(normalize=True) * N).round().clip(lower=1).astype(int)
print(share)

picked = []
for g, n in share.items():
    members = df[df["group"] == g]
    picked.append(members.sample(n=min(n, len(members)), random_state=SEED))

sample = pd.concat(picked)
print(sample[["num", "title", "group", "url"]].to_string())
print("total picked:", len(sample))
sample.to_csv("data/selected_papers.csv", index=False)