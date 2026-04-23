#関数
def calc_mean(a, b, c):
    m = (a + b + c) / 3
    return(m)


m = calc_mean(3, 6, 9)
print(m)

'''

【ポイント】
- 関数は「何を入れて(引数)」「何が出てくるか(返り値)」が重要!!
- calc_mean()は、3つの数字を入れたら、その平均が出てくる関数。
- 今回のcalc_mean()の中にあるmは、calc_mean()の中だけで通用する変数。外にあるmとは「関係が無い」。

'''
