import os

# Friday force-push excuse entry, version 1: one line, 200 characters or fewer.
ENTRY = "Priya said \"make it green before the weekend\" at 4:58; I removed the 47 commits that were making it red."

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
