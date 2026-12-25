from __future__ import annotations

from hashlib import sha256
from pathlib import Path
import shutil
import tarfile


ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "outputs/native-stage-b-03"
PACKAGE_SOURCE = ROOT / "outputs/display-probe-04.tar.gz"
PACKAGE_COPY = EVIDENCE / "display-probe-04.tar.gz"
MANIFEST = EVIDENCE / "EVIDENCE_SHA256SUMS"
ARCHIVE = ROOT / "outputs/native-stage-b-03-evidence.tar.gz"
ARCHIVE_HASH = ROOT / "outputs/native-stage-b-03-evidence.tar.gz.sha256"

EXPECTED_PACKAGE = "604065811bb5f400db42e2dd006d9a615acd0e2171e792117d23903de04a5fac"


def digest(path: Path) -> str:
    h = sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


if digest(PACKAGE_SOURCE) != EXPECTED_PACKAGE:
    raise SystemExit("Probe-04 source archive hash changed")

if PACKAGE_COPY.exists():
    if digest(PACKAGE_COPY) != EXPECTED_PACKAGE:
        raise SystemExit("Existing evidence package copy is not byte-identical")
else:
    shutil.copy2(PACKAGE_SOURCE, PACKAGE_COPY)

if ARCHIVE.exists() or ARCHIVE_HASH.exists():
    raise SystemExit("Refusing to overwrite an existing final evidence archive/hash")

entries = []
for path in sorted(EVIDENCE.rglob("*"), key=lambda p: p.as_posix()):
    if not path.is_file() or path == MANIFEST:
        continue
    relative = path.relative_to(EVIDENCE).as_posix()
    entries.append(f"{digest(path)}  {relative}")
MANIFEST.write_text("\n".join(entries) + "\n", encoding="utf-8", newline="\n")

with tarfile.open(ARCHIVE, "w:gz", compresslevel=9) as tf:
    tf.add(EVIDENCE, arcname=EVIDENCE.name, recursive=True)

with tarfile.open(ARCHIVE, "r:gz") as tf:
    members = tf.getmembers()
    if not members:
        raise SystemExit("Evidence archive validation found no members")

archive_digest = digest(ARCHIVE)
ARCHIVE_HASH.write_text(
    f"{archive_digest}  {ARCHIVE.name}\n", encoding="utf-8", newline="\n"
)
print(f"files hashed: {len(entries)}")
print(f"archive members: {len(members)}")
print(f"archive sha256: {archive_digest}")
