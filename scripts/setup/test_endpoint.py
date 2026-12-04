from dotenv import load_dotenv
import os

load_dotenv()                          
api_key = os.getenv("ENDPOINT_KEY")    

from openai import OpenAI
client = OpenAI(base_url=os.getenv("LEHMUS_URL"), api_key=os.getenv("LEHMUS_KEY"))
r = client.chat.completions.create(
    model=os.getenv("JUDGE_MODEL"),
    messages=[{"role": "user", "content": "Say hello"}],
)
print(r.choices[0].message.content)

from openai import OpenAI
client = OpenAI(base_url=os.getenv("LEHMUS_URL"), api_key=os.getenv("LEHMUS_KEY"))
e = client.embeddings.create(
    model=os.getenv("EMBED_MODEL"),
    input="Bananas are yellow.",
)
print(len(e.data[0].embedding))