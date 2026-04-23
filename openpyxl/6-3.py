#openpyxl
import openpyxl as px

INPUT_FILE = "6-2_test.xlsx"

def main():
    wb = px.load_workbook(INPUT_FILE)
    ws = wb.active

    cell25 = ws.cell(column=2, row=5).value
    print(cell25)

    cell38 = ws.cell(column=3, row=8).value
    print(cell38)

    return(0)



main()

'''

【ポイント】
- エクセルファイルの読み込みはpx.load_workbook(ファイル名)とする。

'''
