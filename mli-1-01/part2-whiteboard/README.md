# MLI 1.01 Part 2 (Whiteboard) — Target Encoding, Computed by Hand

Companion material for the video "MLI 1.01 Feature Engineering I | Part 2: Target Encoding, Computed by Hand" in Machine Learning — The Intermediate Course.

- `verify_numbers.py` — reproduces every number quoted in the video: the twelve-row bicycle-share table (a fictional composite built for this course), the naive whole-data target encoding per district, the leave-one-out encodings, and the out-of-fold encodings with their district summary. The table is fixed in the file, so every printed number is reproducible exactly. Run it with pandas installed: `python3 verify_numbers.py`
- `artefact_output.txt` — the recorded output of `verify_numbers.py`, so the video's numbers can be checked without running anything.
- `validate.py` — run `python3 validate.py` in this folder to check this material: it re-runs the verification and compares the headline numbers against the recorded artefact output.
