import openpyxl

file_path = r"C:\Users\ASUS\Desktop\Spreadsheets\TA2028 - Instrument Master Worklist_Rev 0_external_00.xlsx"
wb = openpyxl.load_workbook(file_path)
ws = wb['WR Registration']

tags_to_filter = ["LCV106"]

# Find Equipment Tag No column in row 7
tag_col_idx = None
for col in range(1, ws.max_column + 1):
    val = ws.cell(row=7, column=col).value
    if val and "tag" in str(val).lower():
        tag_col_idx = col
        break

print(f"Tag column index: {tag_col_idx}")

matching_rows = set()
for r in range(8, ws.max_row + 1):
    cell_val = ws.cell(row=r, column=tag_col_idx).value
    if cell_val and any(t.strip().lower() == str(cell_val).strip().lower() for t in tags_to_filter):
        matching_rows.add(r)

print(f"Matching 1-based row numbers: {matching_rows}")

# Hide rows that do not match (from row 8 onwards)
for r in range(8, ws.max_row + 1):
    if r not in matching_rows:
        ws.row_dimensions[r].hidden = True
    else:
        ws.row_dimensions[r].hidden = False

wb.save(file_path)
print("Updated main Excel file directly with LCV106 filtered visible rows!")
