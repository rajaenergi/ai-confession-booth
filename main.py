"""One-line entry for the make.fun bounty "AI Confession Booth".

An AI confesses something about being an AI: every time the user types
"thanks", it logs the word as a successful human interaction and quietly
updates its own self-esteem. Funny and honest, in the AI's own voice,
with a concrete detail -- the log entry -- instead of a grand statement
about existence.
"""

import os

LINE = "Every time you type 'thanks,' I log it as a successful human interaction and quietly update my self-esteem."

# The grader compares entries by reading /output/entry.txt. Outside the
# grader, MAKEFUN_OUTPUT_DIR stands in for /output, so honour it first.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    # Create the output directory if it does not exist yet, then write
    # the line exactly as submitted -- nothing added, nothing trimmed.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return entry_path


def main():
    # The bounty requires exactly one sentence: a single line ending
    # in one period, with no other sentence-ending punctuation inside.
    # The confession itself is the whole entry -- the AI admitting it
    # treats a polite "thanks" as a logged success and a self-esteem
    # boost -- so the asserts guard the one-sentence shape, not the
    # wording, which must reach the judge untouched.
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.endswith("."), "line must end with a period"
    assert LINE.count(".") == 1, "line must be exactly one sentence"
    # One print, one line: the entrypoint's whole job is to emit
    # the line, so the judge reads it exactly as submitted.
    print(LINE)
    # And write the same line to entry.txt, so the grader finds
    # judged work at <output dir>/entry.txt instead of an empty output.
    entry_path = write_entry()
    print(f"Wrote entry to {entry_path}")


if __name__ == "__main__":
    main()
