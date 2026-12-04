import pandas as pd

df = pd.read_csv("data/testset.csv", encoding="utf-8-sig")
df.columns = [c.strip().lower() for c in df.columns]

print("rows:", len(df))
print(df["type"].value_counts(), "\n")

print("duplicate ids:", df["id"].duplicated().sum())
print("duplicate questions:", df["question"].duplicated().sum())
print("empty questions:", df["question"].isna().sum())
print("empty references:", df["reference"].isna().sum())

left = df[df["reference"].astype(str).str.contains(r"\[fill|\[verify|\*\*", regex=True)]
print("references with leftover [fill]/[verify]/**:", len(left))
print(left[["id"]].to_string(index=False))

noscr = df[(df["type"] != "unanswerable") & df["source_files"].isna()]
print("answerable rows with no source_files:", len(noscr))