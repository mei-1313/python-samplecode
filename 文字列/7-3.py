#文字列
def jpg2png(jpgname):
    if ( not(".jpg" in jpgname) ):
        print("Error: 拡張子が.jpgではありません")
        return("")
    else:
        pngname = jpgname.replace(".jpg", ".png")
        return(pngname)

fname = "sample.jpg"
pngname = jpg2png(fname)
print(pngname)


'''

【ポイント】
- "in"を使うことで、特定の文字列が含まれているかどうかを確かめることができる。
- 文字列の関数(メソッド)の中でも[replace()](https://python.hisakatano.com/?page=column&no=102)は頻出!

'''
