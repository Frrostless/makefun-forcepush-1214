import os

# Friday force-push excuse entry, version 4 (champion): one line, 200 characters or fewer.
ENTRY = "Marcus left a TODO in 2019 saying \"clean this up\"; I cleaned up everything after it, including Marcus's commits."

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
