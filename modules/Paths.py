from pathlib import Path

ROOT = Path(__file__).parent.parent
data = ROOT / "data"
config = ROOT / "config"

data.mkdir(parents=True, exist_ok=True)
config.mkdir(parents=True, exist_ok=True)