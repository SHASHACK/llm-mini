from llm_mini.training import save_metrics, train_demo_model


def test_train_demo_model_outputs_metrics(tmp_path):
    metrics = train_demo_model(epochs=2)
    assert "final_loss" in metrics
    assert "accuracy" in metrics

    output = save_metrics(metrics, tmp_path / "metrics.txt")
    content = output.read_text(encoding="utf-8")
    assert "final_loss" in content
