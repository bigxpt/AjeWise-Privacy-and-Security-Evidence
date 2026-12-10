from pathlib import Path
import hashlib
p=Path(__file__).resolve().parent
rows=(p/"SHA256SUMS.txt").read_text().splitlines()
for row in rows:
 h,n=row.split("  ",1)
 assert hashlib.sha256((p/n).read_bytes()).hexdigest()==h,n
assert {n for _,n in (r.split("  ",1) for r in rows)}=={x.relative_to(p).as_posix() for x in p.rglob("*") if x.is_file() and x.name!="SHA256SUMS.txt"}
print(f"{len(rows)}/{len(rows)} matched")
