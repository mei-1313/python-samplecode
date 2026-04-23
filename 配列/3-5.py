#配列
def calc_tax(a):
    r = 1.1
    x = a * r
    return(x)

goods = [1000, 2000, 3000]
total = 0

for i in range(0, len(goods)):
    total += goods[i]

total = calc_tax(total)
print(int(total))

'''

【ポイント】
- calc_tax()は「商品の値段を入れて」「消費税込みの値段が返ってくる」関数。
- 関数が出てきたら「何を入れて」「何が出てくるか」を考えよう!!

'''
