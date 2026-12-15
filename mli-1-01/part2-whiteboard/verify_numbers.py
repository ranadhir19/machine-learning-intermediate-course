"""MLI 1.01 Part 2 (Whiteboard) - verify every number quoted in the script.

The small table is the lesson's hand-worked table: 12 docking rows,
3 districts, binary outcome (unscheduled maintenance within 7 days).
No randomness: the table is fixed in this file, so every printed
number is reproducible exactly.

Run with the course venv:
    ~/workspace/.venvs/ml8/bin/python verify_numbers.py
"""
import pandas as pd

# Row, district, outcome (1 = unscheduled maintenance within 7 days), fold
ROWS = [
    (1, "Riverside", 1, 1),
    (2, "Riverside", 1, 2),
    (3, "Riverside", 0, 3),
    (4, "Riverside", 1, 1),
    (5, "Riverside", 0, 2),
    (6, "Midtown", 0, 3),
    (7, "Midtown", 0, 1),
    (8, "Midtown", 1, 2),
    (9, "Midtown", 0, 3),
    (10, "Hillcrest", 1, 1),
    (11, "Hillcrest", 1, 2),
    (12, "Hillcrest", 0, 3),
]

df = pd.DataFrame(ROWS, columns=["row", "district", "outcome", "fold"])

print("Table: 12 docking rows, 3 districts")
print(df.to_string(index=False))
print()
print(f"Overall outcome rate: {df['outcome'].sum()} of {len(df)} = "
      f"{df['outcome'].mean():.4f}")
print()

print("Naive whole-data target encoding (mean outcome per district):")
naive = {}
for district, group in df.groupby("district"):
    naive[district] = group["outcome"].mean()
    print(f"  {district}: {int(group['outcome'].sum())} of {len(group)} "
          f"= {naive[district]:.4f}")
print()

print("Leave-one-out encoding for the detailed rows:")
for row_id in (1, 3, 10):
    row = df.loc[df["row"] == row_id].iloc[0]
    district_rows = df[df["district"] == row["district"]]
    loo = (district_rows["outcome"].sum() - row["outcome"]) / (len(district_rows) - 1)
    own_share = naive[row["district"]] - loo
    print(f"  Row {row_id} ({row['district']}, outcome {int(row['outcome'])}): "
          f"naive {naive[row['district']]:.4f}, leave-one-out {loo:.4f}, "
          f"difference (naive minus leave-one-out) {own_share:+.4f}")
print()

print("Leave-one-out encoding for every row:")
for _, row in df.iterrows():
    district_rows = df[df["district"] == row["district"]]
    loo = (district_rows["outcome"].sum() - row["outcome"]) / (len(district_rows) - 1)
    print(f"  Row {int(row['row'])} {row['district']} outcome {int(row['outcome'])}: "
          f"leave-one-out {loo:.4f}")
print()

print("Out-of-fold encoding (3 folds; a row is encoded only from rows "
      "in the other folds, same district):")
oof_values = []
for _, row in df.iterrows():
    others = df[(df["district"] == row["district"]) & (df["fold"] != row["fold"])]
    oof = others["outcome"].mean()
    oof_values.append(oof)
    print(f"  Row {int(row['row'])} {row['district']} outcome {int(row['outcome'])} "
          f"fold {int(row['fold'])}: out-of-fold {oof:.4f} "
          f"(from {len(others)} rows in other folds)")
df["oof"] = oof_values
print()
print("Out-of-fold encoding summary by district (mean of the row encodings):")
for district, group in df.groupby("district"):
    print(f"  {district}: {group['oof'].mean():.4f} "
          f"(naive was {naive[district]:.4f})")
