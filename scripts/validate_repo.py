import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
failures: list[str] = []


def fail(message: str) -> None:
    failures.append(message)


secret_patterns = [
    re.compile(r"hf_[A-Za-z0-9]{10,}"),
    re.compile(r"sk-[A-Za-z0-9_-]{10,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{10,}"),
]

for notebook_path in sorted(ROOT.glob("*.ipynb")):
    try:
        notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"{notebook_path.name}: invalid notebook JSON: {exc}")
        continue

    if notebook.get("nbformat", 0) < 4:
        fail(f"{notebook_path.name}: expected nbformat 4 or newer")

    for index, cell in enumerate(notebook.get("cells", [])):
        if cell.get("cell_type") != "code":
            continue
        if cell.get("execution_count") is None:
            fail(f"{notebook_path.name}: code cell {index} is not executed")
        for output in cell.get("outputs", []):
            if output.get("output_type") == "error":
                fail(f"{notebook_path.name}: code cell {index} contains an error output")

    raw = notebook_path.read_text(encoding="utf-8")
    source = "\n".join(
        "".join(cell.get("source", [])) for cell in notebook.get("cells", [])
    )
    if re.search(r"[A-Za-z]:\\Users\\", source, flags=re.IGNORECASE):
        fail(f"{notebook_path.name}: contains a machine-specific user path")
    for pattern in secret_patterns:
        if pattern.search(raw):
            fail(f"{notebook_path.name}: contains a token-shaped string")

slam_v3 = (ROOT / "AAP-SLAM-v3.ipynb").read_text(encoding="utf-8")
for literal in ("{0.0305:.4f}", "{0.1085:.4f}"):
    if literal in slam_v3:
        fail(f"AAP-SLAM-v3.ipynb: stale hard-coded result {literal}")

readme = (ROOT / "README.md").read_text(encoding="utf-8")
for target in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", readme):
    if "://" not in target and not (ROOT / target).exists():
        fail(f"README.md: missing image {target}")

for required in ("requirements-lock-slam-v3.txt", "DATASET.md"):
    if not (ROOT / required).exists():
        fail(f"missing reproduction artifact: {required}")

if failures:
    raise SystemExit("\n".join(f"ERROR: {item}" for item in failures))

print("Validated notebook execution state, paths, secrets, figures, and reproduction files.")
