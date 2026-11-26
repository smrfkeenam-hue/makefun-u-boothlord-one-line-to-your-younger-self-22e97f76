import os

# One line, one sentence, to my younger self: concrete years, concrete advice.
ENTRY = "Don't marry him in 2019, buy the dip in 2020, and stop apologizing for taking up space \u2014 you were right all along."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)  # no trailing newline: the entry is exactly one line
