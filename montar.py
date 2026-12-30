from pathlib import Path
from hashlib import sha256
root = Path(__file__).resolve().parent
for line in (root / "SHA256SUMS").read_text().splitlines():
    expected, name = line.split()
    prefix = "apk" if name.endswith(".apk") else "src"
    data = b"".join(p.read_bytes() for p in sorted((root/"v1.53"/"parts").glob(prefix+".??")))
    if sha256(data).hexdigest() != expected:
        raise SystemExit("Arquivo incompleto ou alterado: " + name)
    (root/name).write_bytes(data)
    print("Verificado", name)
