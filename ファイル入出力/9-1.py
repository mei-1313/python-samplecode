#ファイル入出力
import random

# ---- Config ----

FILE_NAME = "9-1_output.txt"
ROWS = 3
COLUMNS = 5


def make_rand_table(rows, cols):
    datalist = []
    for i in range(0, rows):
        d = []
        for j in range(0, cols):
            d.append(str(random.randint(1, 100)))
        datalist.append(d)

    return(datalist)


def write_file(datalist, fname):

    table_str = ""

    rows = len(datalist)
    for i in range(0, rows):
        table_str += " ".join(datalist[i]) + "\n"

    f = open(fname, mode="w")
    f.write(table_str)
    f.close()

    return(0)


def main():
    rows = ROWS
    cols = COLUMNS
    datalist = make_rand_table(rows, cols)
    print(datalist)

    fname = FILE_NAME
    write_file(datalist, fname)

    return(0)


main()


'''

【ポイント】
- [グローバル変数](https://python.hisakatano.com/?page=column&no=104)は目立つように、全て大文字にする。
- [join()](https://python.hisakatano.com/?page=column&no=105)は[split()](https://python.hisakatano.com/?page=column&no=106)と対になる関数。(頻出!!)
- len(配列)とすることで、配列の大きさを取得することができる。
- 今回の配列は二次元配列といい、配列の要素の一つ一つが配列になっている。
- [参考サイト1](https://qiita.com/conf8o/items/d57f74b4bcb67882be37) [参考サイト2](https://www.sejuku.net/blog/67215)


'''
