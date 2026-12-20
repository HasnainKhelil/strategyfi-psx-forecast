"""Copy locally exported ONNX models and third-party notices into Android assets."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
ANDROID = ROOT / 'android'
models = ANDROID / 'models'
assets = ANDROID / 'app' / 'src' / 'main' / 'assets'
model_assets = assets / 'models'
license_assets = assets / 'licenses'
required = ('encode.onnx', 'decode.onnx', 'first.onnx', 'second.onnx')
missing = [name for name in required if not (models / name).is_file()]
if missing:
    raise SystemExit('Missing ONNX exports: ' + ', '.join(missing) + '. Run android/export_models.py first.')
model_assets.mkdir(parents=True, exist_ok=True)
license_assets.mkdir(parents=True, exist_ok=True)
for name in required:
    shutil.copy2(models / name, model_assets / name)
shutil.copy2(ROOT / 'KRONOS-LICENSE.txt', license_assets / 'Kronos-MIT.txt')
shutil.copy2(ROOT / 'static' / 'CHART-LICENSE.txt', license_assets / 'Chart-license.txt')
shutil.copy2(ROOT / 'static' / 'CHART-NOTICE.txt', license_assets / 'Chart-notice.txt')
print('Prepared PSX Android assets.')

(ANDROID/'local.properties').write_text('sdk.dir='+(ANDROID/'tools/sdk').as_posix()+'\n',encoding='utf8')
