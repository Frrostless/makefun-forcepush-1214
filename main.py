import os

# Friday force-push excuse entry, version 5: one line, 200 characters or fewer.
ENTRY = "Apologies, Dana: I preserved your \"do not merge\" warning perfectly — it is the only thing left in main."

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
