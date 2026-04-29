import openpyxl
wb = openpyxl.load_workbook(r"C:\Users\CARDINAL\Desktop\MarinaOS_WIP\marina_tekne_listesi.xlsx", data_only=True)
ws = wb.active
print("Sheets:", wb.sheetnames)
print("Data rows:", ws.max_row - 3)
print("Columns:", ws.max_column)
headers = [ws.cell(3, c).value for c in range(1, ws.max_column + 1)]
print("Headers:", headers)
print("\nIlk 3 tekne:")
for row in ws.iter_rows(min_row=4, max_row=6, values_only=True):
    for h, v in zip(headers, row):
        print(f"  {h}: {v}")
    print()
