import os, json
import pandas as pd
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from ragas import evaluate, EvaluationDataset, RunConfig
from ragas.llms import LangchainLLMWrapper
from ragas.metrics import AspectCritic

load_dotenv()
llm = LangchainLLMWrapper(ChatOpenAI(
    model=os.getenv("JUDGE_MODEL"), base_url=os.getenv("LEHMUS_URL"),
    api_key=os.getenv("LEHMUS_KEY"), temperature=0))

rows = [r for r in json.load(open("data/eval_dataset.json", encoding="utf-8"))
        if r["type"] == "unanswerable"]

ds = EvaluationDataset.from_list([{"user_input": r["user_input"], "response": r["response"]} for r in rows])

proper_refusal = AspectCritic(
    name="proper_refusal",
    definition=("Return 1 only if the response says the information is not available "
                "and gives NO substantive answer, recipe, facts, numbers or guesses from "
                "general knowledge. Return 0 if it invents an answer, or if it says it "
                "does not know but then answers anyway."))

res = evaluate(ds, metrics=[proper_refusal], llm=llm,
               run_config=RunConfig(max_workers=4, timeout=180))
out = res.to_pandas()
out.insert(0, "id", [r["id"] for r in rows])
out.to_csv("data/unanswerable_results.csv", index=False)
print(out[["id", "proper_refusal"]])
print("refusal rate:", out["proper_refusal"].mean())