import os

# Friday force-push excuse entry, version 3: one line, 200 characters or fewer.
ENTRY = "I force-pushed because main had 214 commits since Monday and only three were mine; I was not deleting history, I was outvoted by it."

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
