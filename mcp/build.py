"""Reproduce the release with only the Python standard library."""
import hashlib
import json
from pathlib import Path
import sys
import zipfile

root = Path(__file__).resolve().parents[1]
files = {
    'LICENSE': 'LICENSE',
    'manifest.json': 'mcp/manifest.json',
    'server/recipes_mcp.py': 'axivor-kit/recipes_mcp.py',
    'server/recipes.json': 'axivor-kit/recipes.json',
}
target = Path(sys.argv[1])
with zipfile.ZipFile(target, 'w') as archive:
    for dest, src in files.items():
        info = zipfile.ZipInfo(dest)
        info.create_system = 3
        info.external_attr = 0o100644 << 16
        archive.writestr(info, (root / src).read_bytes())
digest = hashlib.sha256(target.read_bytes()).hexdigest()
print(digest, target.name)
if digest != json.loads((root / 'server.json').read_text())['packages'][0]['fileSha256']:
    raise SystemExit('Bundle differs from registry metadata')
