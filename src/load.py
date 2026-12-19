import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"

def load(filename):
    path = DATA_DIR / filename
    
    with path.open(encoding="utf-8") as file: 
        data = json.load(file)
        
    return data