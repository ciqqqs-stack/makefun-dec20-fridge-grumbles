import os

# Runner-up drafts considered before picking ENTRY (kept for the record):
# - "You open me at 2 AM, stare past the leftovers like they owe you money, and close me for having exactly what you put in me."
# - "2 AM again: you check if the food changed since midnight, sigh at the same leftovers, and slam me for telling the truth."
# ENTRY won for the pickle-jar detail and the "slam me like I lied" punchline.
ENTRY = "2 AM: you swing me open, ignore the leftovers and a pickle jar older than your last relationship, sigh 'nothing,' and slam me like I lied."

assert "\n" not in ENTRY and len(ENTRY) <= 139, "one line, at most 139 characters"
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
print(f"fridge complaint ready: {len(ENTRY)} chars written to {path}")
