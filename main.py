import os

# Friday force-push excuse entry, version 2: one line, 200 characters or fewer.
ENTRY = "Standup ended with \"any blockers?\" and nobody said \"the entire history of the project,\" so I took that as consent."

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
