from __future__ import annotations

from pathlib import Path


def train_demo_model(epochs: int = 3) -> dict[str, float]:
    """Run a tiny fake training loop for starter wiring checks."""
    loss = 1.0
    for _ in range(max(1, epochs)):
        loss *= 0.8
    return {"final_loss": round(loss, 4), "accuracy": round(1.0 - loss / 2, 4)}


def save_metrics(metrics: dict[str, float], path: str | Path) -> Path:
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    lines = [f"{k}: {v}" for k, v in metrics.items()]
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return output_path


def main() -> None:
    metrics = train_demo_model()
    saved = save_metrics(metrics, "models/demo_metrics.txt")
    print(f"Saved metrics to {saved}")


if __name__ == "__main__":
    main()
