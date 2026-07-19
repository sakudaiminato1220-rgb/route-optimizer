import csv

from openpyxl import Workbook

csv_path = "data/input/sample_spots.csv"
excel_path = "data/input/sample_spots.xlsx"

with open(
    csv_path,
    mode="r",
    encoding="utf-8-sig",
    newline=""
) as csv_file:
    
    reader = csv.reader(csv_file)

    rows = list(reader)


workbook = Workbook()

worksheet = workbook.active

worksheet.title = "spots"

for row in rows:
    worksheet.append(row)

workbook.save(excel_path)

print(f"Created Excel file: {excel_path}")
print(f"Number of rows: {len(rows)}")