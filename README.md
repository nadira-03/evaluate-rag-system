# LiteratureExplorer RAG evaluation (Ragas)

Evaluation of XYZ Inc.'s LiteratureExplorer RAG endpoint for the course AI Engineering. The findings are in the report.

## Setup

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in the values. Never commit `.env`. The judge models only work from the university network or VPN.

## Run (from the project root)

```
python scripts/pick_papers.py
python scripts/collect.py
python scripts/build_dataset.py
python scripts/run_ragas.py
python scripts/run_unanswerable.py
python scripts/analyze.py
```

- `data/testset.csv` (83 questions) was written by hand and is already included.
- `collect.py` skips questions already saved in `data/cache/`.
- Results are written to `data/ragas_results.csv` and `data/unanswerable_results.csv`.
- The paper PDFs are not included.