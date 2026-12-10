from pathlib import Path

ROOT = Path(__file__).parent.parent.parent
RAW_DATA_PATH = ROOT / 'dane/raw'

for file in RAW_DATA_PATH.glob('*.csv'):
  print(file.name)


