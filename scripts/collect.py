import os, json, time
import pandas as pd, requests
from dotenv import load_dotenv
from concurrent.futures import ThreadPoolExecutor

load_dotenv()
URL = os.getenv("ENDPOINT_URL").rstrip("/")
KEY = os.getenv("ENDPOINT_KEY")
H = {"Authorization": f"Bearer {KEY}"}
os.makedirs("data/cache", exist_ok=True)

def ask(row):
    path = f"data/cache/{row['id']}.json"
    if os.path.exists(path):
        return
    body = {"messages": [{"role": "user", "content": row["question"]}]}
    for attempt in range(5):
        try:
            r = requests.post(f"{URL}/v1/chat/completions", headers=H, json=body, timeout=120)
            if r.status_code in (429, 502):
                time.sleep(2 ** attempt); continue
            r.raise_for_status()
            json.dump(r.json(), open(path, "w", encoding="utf-8"))
            return
        except Exception as e:
            print(row["id"], "error:", e); time.sleep(2 ** attempt)

df = pd.read_csv("data/testset.csv", encoding="utf-8-sig")
df.columns = [c.strip().lower() for c in df.columns]
with ThreadPoolExecutor(max_workers=2) as ex:
    list(ex.map(ask, [r for _, r in df.iterrows()]))
print("done:", len(os.listdir("data/cache")), "cached")