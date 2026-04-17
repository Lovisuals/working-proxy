import yaml
from pathlib import Path
from typing import Dict, Any

PHISHLET_DIR = Path(__file__).parent

def load_phishlet(name: str) -> Dict[str, Any]:
    path = PHISHLET_DIR / f"{name}.yaml"
    if not path.exists():
        raise FileNotFoundError(f"Phishlet {name} not found")
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)

def list_phishlets() -> list:
    return [p.stem for p in PHISHLET_DIR.glob("*.yaml")]
