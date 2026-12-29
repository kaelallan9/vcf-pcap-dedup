import csv, difflib, os, sys, tempfile
rows = list(csv.reader(sys.stdin))
seen, unique = set(), []
for r in rows:
    key = tuple(r)
    if key not in seen:
        seen.add(key); unique.append(r)
old = [",".join(r) + "\n" for r in rows]
new = [",".join(r) + "\n" for r in unique]
with tempfile.NamedTemporaryFile("w", delete=False, dir=".") as tf:
    tf.writelines(new); tmp = tf.name
os.replace(tmp, sys.argv[1]); sys.stdout.writelines(difflib.unified_diff(old, new))