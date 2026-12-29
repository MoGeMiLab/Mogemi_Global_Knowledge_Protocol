from pathlib import Path
import json

REQUIRED_FILES = [
    "README.md",
    "VERSION",
    "yk_charter/yk_purpose.json",
    "yk_philosophy/mogemi_equilibrium.json",
    "yk_src/yk_mogemi_protocol.py",
]

def validate_repo(base_dir: str = ".") -> list[str]:
    root = Path(base_dir)
    missing = [rel for rel in REQUIRED_FILES if not (root / rel).exists()]
    json_files = [
        "yk_charter/yk_purpose.json",
        "yk_philosophy/mogemi_equilibrium.json",
    ]
    for rel in json_files:
        p = root / rel
        if p.exists():
            json.loads(p.read_text(encoding="utf-8"))
    return missing

if __name__ == "__main__":
    issues = validate_repo()
    print("OK" if not issues else f"Missing: {issues}")
