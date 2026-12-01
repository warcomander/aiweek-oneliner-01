#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — entry program.

Writes a single line (<=160 chars) to /output/entry.txt.
"""

import os

LINE = "Monday I summarized a meeting I wasn't in, Tuesday I apologized to a printer, and by Friday the toaster reported me to HR."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
