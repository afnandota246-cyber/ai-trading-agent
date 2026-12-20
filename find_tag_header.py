import pandas as pd

file_path = r"C:\Users\ASUS\Desktop\Spreadsheets\TA2028 - Instrument Master Worklist_Rev 0_external_00.xlsx"
df_raw = pd.read_excel(file_path, sheet_name='WR Registration', header=None)

for r in range(len(df_raw)):
    for c in range(len(df_raw.columns)):
        val = str(df_raw.iloc[r, c])
        if "tag" in val.lower():
            print(f"Header keyword 'tag' at row {r}, col {c}: {val}")
