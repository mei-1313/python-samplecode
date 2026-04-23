#openpyxl
import openpyxl as px

OUTPUT_FILE = "6-2_test.xlsx"

def main():
    wb = px.Workbook()
    ws = wb.active

    for i in range(1, 10):
        for j in range(1, 10):
            ws.cell(column=i, row=j).value = i * j

    wb.save(OUTPUT_FILE)


main()
    
'''

【ポイント】
- [生成ファイル1](https://python.hisakatano.com/data/6-2_test.xlsx)

'''
