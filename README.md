# LLM mini

A lightweight starter repository for fast AI/ML experiments with a clean path to grow into a production-ready project.

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev,ml]"
pytest -q
python -m llm_mini.training
```

## Project layout

- `src/llm_mini/`: package code
- `tests/`: automated tests
- `data/`: local data placeholders (`raw`, `processed`)
- `models/`: saved model artifacts
- `notebooks/`: experiment notebooks

## Next steps

1. Replace the demo model logic in `src/llm_mini/training.py` with your own pipeline.
2. Add evaluation and dataset-specific tests.
3. Track experiments with your preferred tooling.
