import os

ENTRY = "2 AM: you swing me open, ignore the leftovers and a pickle jar older than your last relationship, sigh 'nothing,' and slam me like I lied."

assert "\n" not in ENTRY and len(ENTRY) <= 139, "one line, at most 139 characters"
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
print(f"fridge complaint ready: {len(ENTRY)} chars written to {path}")
