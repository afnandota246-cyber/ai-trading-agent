import pandas as pd

file_path = r"C:\Users\ASUS\Desktop\Spreadsheets\TA2028 - Instrument Master Worklist_Rev 0_external_00.xlsx"
xls = pd.ExcelFile(file_path)

tags_to_find = [
    "81-245KBS-561 CV",
    "81-245KBS-571 CV",
    "81-245KBS-572 CV",
    "81-245KBS-573 CV",
    "81-245KBS-574 CV",
    "81-245KBS-581 CV",
    "81-245PCV-501 CV",
    "81-245PCV-502 CV"
]

for sheet in xls.sheet_names:
    df = pd.read_excel(file_path, sheet_name=sheet, header=None)
    for r in range(len(df)):
        for c in range(len(df.columns)):
            val = str(df.iloc[r, c])
            if any(t in val for t in tags_to_find):
                print(f"Found match in Sheet '{sheet}' at row {r}, col {c}: {val}")
