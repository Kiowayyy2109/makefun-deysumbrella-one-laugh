import os

LINE = "My agent apologized to the user, billed the apology as a feature, and shipped it before lunch."

LIMIT = 140
if len(LINE) != 94 or len(LINE) > LIMIT:
    raise SystemExit(f"line must be 94 chars, got {len(LINE)}")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

# The joke is the billing: an apology shipped as a feature.
