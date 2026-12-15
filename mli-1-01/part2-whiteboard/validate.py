#!/usr/bin/env python3
"""Validate the MLI 1.01 Part 2 companion material: re-run verify_numbers.py
and check its headline numbers against the recorded artefact output."""
import subprocess, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
r = subprocess.run([sys.executable, os.path.join(HERE, "verify_numbers.py")],
                   capture_output=True, text=True)
if r.returncode != 0:
    print("FAIL: verify_numbers.py did not run clean"); print(r.stderr[-1000:]); sys.exit(1)
out = r.stdout
recorded = open(os.path.join(HERE, "artefact_output.txt")).read()
checks = ["0.5000", "0.6000", "0.2500", "0.6667", "0.1000", "-0.1500",
          "0.1667", "0.3333", "0.7500", "0.5500", "1.0000", "0.0000"]
missing = [c for c in checks if c not in out or c not in recorded]
if missing:
    print("FAIL: headline numbers missing:", missing); sys.exit(1)
print("PASS: verify_numbers.py runs clean and all headline numbers match the recorded artefact output")
