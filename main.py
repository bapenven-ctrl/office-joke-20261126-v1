"""One-line office joke for make.fun: writes the entry to /output/entry.txt."""

import os

JOKE = "The Wi-Fi password is on a sticky note on the router, and the router is in a locked cupboard whose key is in an email nobody can open without Wi-Fi."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(JOKE)
