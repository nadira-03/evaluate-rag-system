import json, pandas as pd

df = pd.read_csv("data/testset.csv", encoding="utf-8-sig")
df.columns = [c.strip().lower() for c in df.columns]

rows = []
for _, r in df.iterrows():
    d = json.load(open(f"data/cache/{r['id']}.json", encoding="utf-8"))
    rows.append({
        "id": r["id"],
        "type": r["type"],
        "user_input": r["question"],
        "response": d["choices"][0]["message"]["content"],
        "retrieved_contexts": [c["text"] for c in d["contexts"]],
        "reference": r["reference"],
        "retrieved_sources": [c.get("source") for c in d["contexts"]],
    })

json.dump(rows, open("data/eval_dataset.json", "w", encoding="utf-8"), indent=1)
print(len(rows), "rows saved")
print("empty responses:", sum(1 for x in rows if not x["response"].strip()))
print("rows with no contexts:", sum(1 for x in rows if not x["retrieved_contexts"]))