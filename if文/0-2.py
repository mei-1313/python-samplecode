#if文
wake_up_time = 7

is_hungry = True

if ( wake_up_time==7 ):
    if ( is_hungry==True ):
        print("朝ごはんを食べる")
    else:
        print("朝ごはんを食べない")
else:
    print("何も食べない")

'''

【ポイント】
- インデント(字下げ)が重要!! インデントでどこまでがそのifの中身かを判断する。
- 今回のようにifが入れ子構造になっているとわかりづらいが、一つずつ分解して考えていこう。

'''

