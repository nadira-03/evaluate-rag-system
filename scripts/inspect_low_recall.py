import json
data = {r["id"]: r for r in json.load(open("data/eval_dataset.json", encoding="utf-8"))}
for i in ["q005", "q007", "q011", "q025"]:
    r = data[i]
    print("\n==", i, "|", r["user_input"])
    print("REF:", r["reference"])
    print("ANS:", r["response"][:300])
    print("SRC:", sorted(set(map(str, r["retrieved_sources"]))))