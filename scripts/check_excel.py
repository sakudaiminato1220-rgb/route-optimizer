from openpyxl import load_workbook

file_path = "data/output/optimized_route.xlsx"

workbook = load_workbook(
    file_path,
    data_only=True,
)

print("Sheet names:", workbook.sheetnames)

for sheet in workbook.worksheets:

    print()
    print(f"=== {sheet.title} ===")

    for row in sheet.iter_rows(values_only=True):
        print(row)

workbook.close()