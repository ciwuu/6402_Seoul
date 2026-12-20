from hashlib import md5
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

import yaml

target = Path(__file__).resolve().parent / 'data/raw_dataset.csv'
meta = yaml.safe_load(target.with_suffix('.csv.dvc').read_text(encoding='utf8'))
url = 'https://archive.ics.uci.edu/static/public/560/seoul+bike+sharing+demand.zip'
with urlopen(url, timeout=60) as response, ZipFile(BytesIO(response.read())) as archive:
    data = archive.read('SeoulBikeData.csv')
if md5(data).hexdigest() != meta['outs'][0]['md5']:
    raise ValueError('Версия UCI отличается от зафиксированной в DVC')
if target.exists() and target.read_bytes() != data:
    raise FileExistsError(target)
if not target.exists():
    target.write_bytes(data)
print(target.name, len(data))
