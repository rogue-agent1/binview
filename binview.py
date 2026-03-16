#!/usr/bin/env python3
"""Hex dump and binary file viewer."""
import sys, argparse
def main():
    p = argparse.ArgumentParser(); p.add_argument("file"); p.add_argument("-n", type=int, default=0); p.add_argument("-s", "--skip", type=int, default=0)
    a = p.parse_args()
    with open(a.file, "rb") as f:
        if a.skip: f.seek(a.skip)
        data = f.read(a.n or -1)
    for i in range(0, len(data), 16):
        c = data[i:i+16]
        h = " ".join(f"{b:02x}" for b in c)
        t = "".join(chr(b) if 32 <= b < 127 else "." for b in c)
        print(f"{a.skip+i:08x}  {h:<48}  |{t}|")
if __name__ == "__main__": main()
