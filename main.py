#!/usr/bin/env python3
# One Line, No Mercy: Roast Your Wi-Fi — one-liner entry for make.fun (program/v1).
# Deterministic: writes the exact entry text to /output/entry.txt.
# Stdlib only, no network, no clock, no randomness, no file reads.
# Entry text is the approved answer, written verbatim (no trailing newline).
import os

ENTRY = "My Wi-Fi has full bars and zero courage — it only works when I'm standing next to the router, like a needy houseplant."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
