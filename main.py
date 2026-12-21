"""It Rang in the Dream: one-line entry for make.fun.

The program writes exactly one line - the funniest excuse for sleeping through an alarm - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 126 UTF-8 characters, inside the 1-140 gate.
"""
import os

LINE = 'My alarm did go off — I just incorporated it into a dream where I was a firefighter, and I heroically slept through the blaze.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
