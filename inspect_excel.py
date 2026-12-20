import pandas as pd

file_path = r"C:\Users\ASUS\Desktop\Spreadsheets\TA2028 - Instrument Master Worklist_Rev 0_external_00.xlsx"

# Read all sheet names first
xls = pd.ExcelFile(file_path)
print("Sheets:", xls.sheet_names)

# Read the first sheet (or active sheet)
df = pd.read_excel(file_path, sheet_name=0)
print("Columns:", df.columns.tolist())

# Find the Equipment Tag No column (case-insensitive or exact)
tag_col = None
for col in df.columns:
    if "equipment" in str(col).lower() and "tag" in str(col).lower():
        tag_col = col
        break

if not tag_col:
    # Fallback search
    for col in df.columns:
        if "tag" in str(col).lower():
            tag_col = col
            break

print(f"Identified Tag Column: {tag_col}")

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

if tag_col:
    filtered_df = df[df[tag_col].astype(str).str.strip().isin([t.strip() for t in tags_to_filter])]
    print(f"Found {len(filtered_df)} matching rows.")
    print(filtered_df.head(10))
    
    # Save filtered output
    filtered_df.to_excel("filtered_instrument_worklist.xlsx", index=False)
    print("Saved filtered results to filtered_instrument_worklist.xlsx")
else:
    print("Could not find Equipment Tag No column.")
