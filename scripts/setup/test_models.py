import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.getenv("LEHMUS_URL"),
    api_key=os.getenv("LEHMUS_KEY"),
)

# 1) Small chat model (Gemma)
r = client.chat.completions.create(
    model=os.getenv("SMALL_MODEL"),
    messages=[{"role": "user", "content": "Say hello"}],
)
print("Small model says:", r.choices[0].message.content)

# 2) Embedding model
e = client.embeddings.create(
    model=os.getenv("EMBED_MODEL"),
    input="Bananas are yellow.",
)
print("Embedding vector size:", len(e.data[0].embedding))