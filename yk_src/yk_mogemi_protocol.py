import json
from pathlib import Path

def load_manifest(base_dir: str = ".") -> dict:
    root = Path(base_dir)
    purpose_path = root / "yk_charter" / "yk_purpose.json"
    version_path = root / "VERSION"
    return {
        "version": version_path.read_text(encoding="utf-8").strip() if version_path.exists() else "unknown",
        "purpose": json.loads(purpose_path.read_text(encoding="utf-8")) if purpose_path.exists() else {},
    }

if __name__ == "__main__":
    print(json.dumps(load_manifest(), indent=2))
