import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

base = os.getenv("ENDPOINT_URL")
headers = {
    "Authorization": "Bearer " + os.getenv("ENDPOINT_KEY"),
    "Content-Type": "application/json",
}

question = "What is WOLF?"

os.makedirs("data", exist_ok=True)

# 1) Retrieval only
r1 = requests.post(
    base + "/v1/context",
    headers=headers,
    json={"query": question},
    timeout=120,
)
print("context status:", r1.status_code)
with open("data/test_context.json", "w", encoding="utf-8") as f:
    json.dump(r1.json(), f, indent=2, ensure_ascii=False)

# 2) Retrieval + generation
r2 = requests.post(
    base + "/v1/chat/completions",
    headers=headers,
    json={"messages": [{"role": "user", "content": question}]},
    timeout=120,
)
print("chat status:", r2.status_code)
with open("data/test_chat.json", "w", encoding="utf-8") as f:
    json.dump(r2.json(), f, indent=2, ensure_ascii=False)

print("Saved to data/test_context.json and data/test_chat.json")