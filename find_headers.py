import pandas as pd

file_path = r"C:\Users\ASUS\Desktop\Spreadsheets\TA2028 - Instrument Master Worklist_Rev 0_external_00.xlsx"
xls = pd.ExcelFile(file_path)

for sheet in xls.sheet_names[:5]: # check first 5 sheets
    df_raw = pd.read_excel(file_path, sheet_name=sheet, nrows=5)
    print(f"\n--- Sheet: {sheet} ---")
    for r in range(len(df_raw)):
        row_vals = [str(val) for val in df_raw.iloc[r].values if pd.notna(val)]
        if any("tag" in v.lower() for v in row_vals):
            print(f"Row {r} has tag keywords:", row_vals[:5])
