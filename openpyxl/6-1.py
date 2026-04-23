#openpyxl
import openpyxl as px

OUTPUT_FILE = "6-1_test.xlsx"

def main():
    wb = px.Workbook()
    ws = wb.active

    ws.cell(column=1, row=1).value = 3
    ws.cell(column=2, row=1).value = 5
    ws.cell(column=1, row=2).value = 9
    ws.cell(column=2, row=2).value = 2

    wb.save(OUTPUT_FILE)

main()

'''

【ポイント】
- pip install openpyxlが必要!
- ws.cell()にてセルの値の取得と書き換えができる。
- ws["A1"]のようにセルを参照してもよいが、基本的にはws.cell()の方が拡張性が高くおすすめ。
- [参考サイト1](https://note.nkmk.me/python-openpyxl-usage/)
- [生成ファイル1](https://python.hisakatano.com/data/6-1_test.xlsx)

'''
