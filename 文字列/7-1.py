#文字列
def print_myinfo(first, last, age):
    print("私の名前は%s%sです。" % (first, last))
    print("私の年齢は%d歳です。" % (age))
    return

firstname = "山田"
lastname = "太郎"
age = 39

print_myinfo(firstname, lastname, age)


'''

【ポイント】
- この%記法([sprintfスタイル](https://python.hisakatano.com/?page=column&no=99))の他にも[f文字列](https://python.hisakatano.com/?page=column&no=100)や[format()メソッド](https://python.hisakatano.com/?page=column&no=101)がある。
文字列は%s, 整数は%dだけは覚えておこう。
- [参考サイト1](https://www.javadrive.jp/python/string/index23.html)

'''
