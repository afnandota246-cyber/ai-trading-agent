import pandas as pd

file_path = r"C:\Users\ASUS\Desktop\Spreadsheets\TA2028 - Instrument Master Worklist_Rev 0_external_00.xlsx"
df_raw = pd.read_excel(file_path, sheet_name='WR Registration', header=None)

for r in range(15):
    row_vals = [str(val) for val in df_raw.iloc[r].values if pd.notna(val)]
    print(f"Row {r}: {row_vals[:6]}")
