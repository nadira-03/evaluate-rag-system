import json, re
import pandas as pd

res = pd.read_csv("data/ragas_results.csv")
data = {r["id"]: r for r in json.load(open("data/eval_dataset.json", encoding="utf-8"))}
cols = ["faithfulness", "answer_relevancy", "llm_context_precision_with_reference",
        "context_recall", "factual_correctness(mode=f1)"]

pat = re.compile(r"i don'?t know|cannot (find|answer)|not (available|provided|mentioned)", re.I)
res["refused"] = [bool(pat.search(data[i]["response"])) and len(data[i]["response"]) < 200
                  for i in res["id"]]

print("rows:", len(res), "| NaN scores:\n", res[cols].isna().sum(), "\n")
print("OVERALL\n", res[cols].mean().round(3), "\n")
print("BY TYPE\n", res.groupby("type")[cols].mean().round(3), "\n")
print("REFUSALS PER TYPE\n", res.groupby("type")["refused"].agg(["sum", "count"]), "\n")
print("EXCLUDING REFUSALS\n", res[~res["refused"]][cols].mean().round(3), "\n")

for c in ["faithfulness", "context_recall", "factual_correctness(mode=f1)"]:
    print(f"LOWEST 5 by {c}")
    print(res.nsmallest(5, c)[["id", "type", c]].to_string(index=False), "\n")