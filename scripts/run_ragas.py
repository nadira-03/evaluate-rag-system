import os, json
import pandas as pd
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from ragas import evaluate, EvaluationDataset, RunConfig
from ragas.llms import LangchainLLMWrapper
from ragas.embeddings import LangchainEmbeddingsWrapper
from ragas.metrics import (Faithfulness, ResponseRelevancy,
    LLMContextPrecisionWithReference, LLMContextRecall, FactualCorrectness)

load_dotenv()
llm = LangchainLLMWrapper(ChatOpenAI(
    model=os.getenv("JUDGE_MODEL"), base_url=os.getenv("LEHMUS_URL"),
    api_key=os.getenv("LEHMUS_KEY"), temperature=0))
emb = LangchainEmbeddingsWrapper(OpenAIEmbeddings(
    model=os.getenv("EMBED_MODEL"), base_url=os.getenv("LEHMUS_URL"),
    api_key=os.getenv("LEHMUS_KEY"), check_embedding_ctx_length=False))

rows = [r for r in json.load(open("data/eval_dataset.json", encoding="utf-8"))
        if r["type"] != "unanswerable"]

BATCH = 12
parts = []
for i in range(0, len(rows), BATCH):
    chunk = rows[i:i+BATCH]
    ds = EvaluationDataset.from_list([{k: r[k] for k in
        ("user_input", "response", "retrieved_contexts", "reference")} for r in chunk])
    res = evaluate(ds,
        metrics=[Faithfulness(), ResponseRelevancy(),
                 LLMContextPrecisionWithReference(), LLMContextRecall(), FactualCorrectness()],
        llm=llm, embeddings=emb, run_config=RunConfig(max_workers=4, timeout=180))
    df = res.to_pandas()
    df.insert(0, "id", [r["id"] for r in chunk])
    df.insert(1, "type", [r["type"] for r in chunk])
    parts.append(df)
    pd.concat(parts).to_csv("data/ragas_results.csv", index=False)
    print(f"saved {i+len(chunk)}/{len(rows)}")