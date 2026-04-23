#正規表現
import re

def main():
    text = "名前：山田太郎、年齢：30歳、職業：エンジニア"
    pattern = r'名前：(.*)、年齢：(.*)歳、職業：(.*)'

    dates = re.findall(pattern, text)
    for name, age, job in dates:
        print("%s, %s, %s" % (name, age, job))
    return(0)


main()


'''

【ポイント】
- reモジュールにはいろいろな関数があるが、まずは[re.findall()](https://python.hisakatano.com/?page=column&no=98)を押さえておけばOK。
- 基本は()でくくって、そこの中に正規表現を入れる。
- 特に(.*)は頻出! これで数値/文字列関係なくマッチさせることができる。
- [参考サイト1](https://qiita.com/Tadataka_Takahashi/items/c687004c66a4b2b13f96) [参考サイト2](https://qiita.com/luohao0404/items/7135b2b96f9b0b196bf3)


'''

