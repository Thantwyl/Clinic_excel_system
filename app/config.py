from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
MASTER_DIR = DATA_DIR / "master"
DAILY_DIR = DATA_DIR / "daily_records"
PRICE_FILE = MASTER_DIR / "price_list.xlsx"

MASTER_DIR.mkdir(parents=True, exist_ok=True)
DAILY_DIR.mkdir(parents=True, exist_ok=True)