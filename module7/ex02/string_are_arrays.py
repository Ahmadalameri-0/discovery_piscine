#!/usr/bin/env python3
import sys

if len(sys.argv) != 2:
    print("none")
else:
    z_char = [c for c in sys.argv[1] if c == "z"]
    if not z_char:
        print("none")
    else:
        print("".join(z_char))
