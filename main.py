"""Fastest run-length decoder in Python 3.13.

Contract from RULES.txt: read the single input file in /input
(<id>.in, one line of letter+count pairs, up to 100,000 pairs,
decoding to at most 1,000,000 letters, counts of 1 or more with
no leading zeros, neighbouring pairs may share a letter) and
write the decoded lowercase string plus one LF to /output/<id>.out,
byte for byte. Scoring is total CPU time net of a do-nothing
control, so imports and per-pair work both count.

Candidates measured locally on the kit's practice and large
examples (72,000 and 100,000 pairs), all byte-exact:
1. Regex split at the counts (the reference approach): importing
   re alone costs more than decoding, per the rules' own timings.
2. A Python loop over the input bytes building each count digit
   by digit: correct, but every byte pays Python-level work.
3. Translate the letters to spaces and split out the counts,
   translate the digits away to keep the letters, then multiply
   each one-byte letter by its count and join: the parsing is
   done by C-level translate/split/int, leaving one list
   comprehension over the pairs.
4. Candidate 3 plus a precomputed table of short runs (each
   letter repeated 0..16 times): most counts in every described
   test family are small (ones, 1-9, 10-13), so most pairs become
   a table lookup instead of allocating a fresh bytes object;
   longer counts still multiply. Building the 26x17 table costs
   well under the time it saves on a large test, and larger
   tables (64, 128) measured no better once build time counted.
5. Filling a preallocated bytearray by slice assignment: the
   sum, the position bookkeeping and the slice copies made it
   the slowest of the non-regex options locally.

Chosen: candidate 4. The newline is appended to the parts list
before joining, so the megabyte answer is copied once by join
and never again by concatenation. No module beyond os (for
listing /input) is imported.
"""

import os

# Short runs for every letter: RUNS[letter - 97][count] for
# count <= 16, covering the dominant small counts.
RUNS = [[bytes([letter]) * count for count in range(17)]
        for letter in range(97, 123)]
SINGLE = [row[1] for row in RUNS]
TO_SPACE = bytes.maketrans(
    b"abcdefghijklmnopqrstuvwxyz", b" " * 26)


def main() -> None:
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as handle:
        data = handle.read()
    letters = data.translate(None, b"0123456789\n")
    counts = map(int, data.translate(TO_SPACE).split())
    parts = [
        RUNS[letter - 97][count] if count < 17
        else SINGLE[letter - 97] * count
        for letter, count in zip(letters, counts)
    ]
    parts.append(b"\n")
    with open("/output/" + name[:-3] + ".out", "wb") as handle:
        handle.write(b"".join(parts))


if __name__ == "__main__":
    main()
