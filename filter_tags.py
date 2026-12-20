import pandas as pd

file_path = r"C:\Users\ASUS\Desktop\Spreadsheets\TA2028 - Instrument Master Worklist_Rev 0_external_00.xlsx"

# Load with header at row 6
df = pd.read_excel(file_path, sheet_name='WR Registration', header=6)

print("Columns found:", [c for c in df.columns if "tag" in str(c).lower()])

# Find exact column name for Equipment Tag No
tag_col = None
for col in df.columns:
    if "equipment" in str(col).lower() and "tag" in str(col).lower():
        tag_col = col
        break

if not tag_col:
    for col in df.columns:
        if "tag" in str(col).lower():
            tag_col = col
            break

print(f"Using Tag Column: {tag_col}")

tags_to_filter = [
    "81-245KBS-561 CV",
    "81-245KBS-571 CV",
    "81-245KBS-572 CV",
    "81-245KBS-573 CV",
    "81-245KBS-574 CV",
    "81-245KBS-581 CV",
    "81-245PCV-501 CV",
    "81-245PCV-502 CV"
]

filtered_df = df[df[tag_col].astype(str).str.strip().isin([t.strip() for t in tags_to_filter])]
print(f"\nMatched {len(filtered_df)} rows:")
print(filtered_df[[tag_col]].to_string())

# Save filtered rows
filtered_df.to_excel("filtered_result.xlsx", index=False)
print("\nSaved filtered_result.xlsx successfully.")
