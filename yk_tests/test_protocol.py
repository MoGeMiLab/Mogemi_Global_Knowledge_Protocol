import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "yk_src"))
from yk_mogemi_protocol import load_manifest
from yk_validator import validate_repo

assert validate_repo(Path(__file__).resolve().parents[1]) == []
data = load_manifest(Path(__file__).resolve().parents[1])
assert data["version"] == "0.1.0"
print("All checks passed.")
