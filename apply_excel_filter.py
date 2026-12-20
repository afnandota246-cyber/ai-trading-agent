import openpyxl

file_path = r"C:\Users\ASUS\Desktop\Spreadsheets\TA2028 - Instrument Master Worklist_Rev 0_external_00.xlsx"
wb = openpyxl.load_workbook(file_path)
ws = wb['WR Registration']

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

# Find Equipment Tag No column in row 7 (1-based index 7)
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
    if cell_val and any(t.strip() == str(cell_val).strip() for t in tags_to_filter):
        matching_rows.add(r)

print(f"Matching 1-based row numbers: {matching_rows}")

# Hide rows that do not match (from row 8 onwards)
for r in range(8, ws.max_row + 1):
    if r not in matching_rows:
        ws.row_dimensions[r].hidden = True
    else:
        ws.row_dimensions[r].hidden = False

wb.save(file_path)
print("Updated main Excel file directly with filtered visible rows!")
