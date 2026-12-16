"""Index existing probe reports without importing a model or loading checkpoint files."""
from pathlib import Path

root = Path("output")
for run in sorted(root.iterdir()):
    if not run.is_dir():
        continue
    plots = sorted(run.glob("*accuracy_plots*.png"))
    matrices = list(run.glob("confusion_matrix_*.png"))
    print(run.name, "accuracy plots", len(plots), "confusion matrices", len(matrices))
