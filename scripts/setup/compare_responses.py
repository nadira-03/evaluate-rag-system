import json

with open("data/test_chat.json", encoding="utf-8") as f:
    chat = json.load(f)
with open("data/test_context.json", encoding="utf-8") as f:
    ctx = json.load(f)

chat_chunks = [c["text"] for c in chat["contexts"]]
ctx_chunks = [c["text"] for c in ctx["contexts"]]

print("chunks in chat response:", len(chat_chunks))
print("chunks in context response:", len(ctx_chunks))
print("identical:", chat_chunks == ctx_chunks)

print("\nChunks from the chat response:")
for c in chat["contexts"]:
    print(c["source"], "| page", c["page"])

print("\nChunks from the context response:")
for c in ctx["contexts"]:
    print(c["source"], "| page", c["page"])