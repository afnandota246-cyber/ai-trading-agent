import pandas as pd

file_path = r"C:\Users\ASUS\Desktop\Spreadsheets\TA2028 - Instrument Master Worklist_Rev 0_external_00.xlsx"

# Let's inspect 'WR Registration' with proper header row (let's find header row)
df_raw = pd.read_excel(file_path, sheet_name='WR Registration', header=None)

# Find header row (usually contains 'Tag' or 'Equipment')
header_row = 0
for r in range(10):
    row_vals = [str(val).lower() for val in df_raw.iloc[r].values]
    if any("tag" in v for v in row_vals):
        header_row = r
        break

print(f"Header row is at index {header_row}")

# Load with correct header
df = pd.read_excel(file_path, sheet_name='WR Registration', header=header_row)
print("Columns:", df.columns.tolist())

# Find tag column
tag_col = None
for col in df.columns:
    if "tag" in str(col).lower():
        tag_col = col
        break

print(f"Tag column: {tag_col}")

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

filtered = df[df[tag_col].astype(str).str.strip().isin([t.strip() for t in tags_to_filter])]
print(f"Filtered count: {len(filtered)}")

# Save to CSV for officecli
filtered.to_csv("filtered_tags.csv", index=False)
print("Saved filtered_tags.csv")
