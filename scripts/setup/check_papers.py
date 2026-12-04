import os
from pypdf import PdfReader

folder = "data/papers"
for name in sorted(os.listdir(folder)):
    if not name.lower().endswith(".pdf"):
        continue
    reader = PdfReader(os.path.join(folder, name))
    pages = len(reader.pages)
    text = "".join((reader.pages[i].extract_text() or "") for i in range(min(3, pages)))
    print(f"{name[:50]:50} | pages: {pages:3} | text chars (first 3 pages): {len(text)}")