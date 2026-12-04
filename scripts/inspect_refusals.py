import json, re

rows = json.load(open("data/eval_dataset.json", encoding="utf-8"))
pat = re.compile(r"i don'?t know|cannot (find|answer)|not (available|provided|mentioned)", re.I)

for r in rows:
    if r["type"] == "unanswerable":
        continue
    if pat.search(r["response"]) and len(r["response"]) < 200:
        print(r["id"], r["type"], "|", r["user_input"][:70])
        print("   sources:", sorted(set(map(str, r["retrieved_sources"]))))