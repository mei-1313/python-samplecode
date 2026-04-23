#ファイル入出力
# ---- Config ----

FILE_NAME = "8-1_output.txt"


def main():
    s = "40 92 20 44 91"

    fname = FILE_NAME
    f = open(fname, mode="w")
    f.write(s)
    f.close()

    return(0)


main()

'''

【ポイント】
- open()は必ずmodeを指定しよう。(読み込みは"r", 書き込みは"w")
- open()の後はclose()で必ず閉じること!
- with open()を使ってもよい。
- [参考サイト1](https://note.nkmk.me/python-file-io-open-with/)
- [生成ファイル1](https://python.hisakatano.com/data/8-1_output.txt)

'''
