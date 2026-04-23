#if文
wake_up_time = 12

if ( wake_up_time==7 ):
    print("朝ごはんを食べる")
elif ( wake_up_time==12 ):
    print("昼ごはんを食べる")
else:
    print("何も食べない")

'''

【ポイント】
- elifで、「上のifの条件に当てはまらなかった時」という意味になる。
- elseは、「上の全てのifとelifの条件に当てはまらなかった時」という意味になる。
- ifに()をつけているが、つけなくてもOK。(個人的にはつけた方がわかりやすいと思っている。)
- [参考サイト1](https://www.kikagaku.co.jp/kikagaku-blog/python-if-else-elif/)

'''
