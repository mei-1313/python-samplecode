#Matplotlib
import numpy as np
import matplotlib.pyplot as plt


# ---- Config ----

FILE_NAME = "a-4_output.png"


# y = ax^3 + bx^2 + cx + d
def cubic_equation(a, b, c, d, x):
    y = a * x**3 + b * x**2 + c * x + d
    return(y)


def main():
    a = 1
    b = -5
    c = -2
    d = 5
    fname = FILE_NAME

    x_arr = np.linspace(-10, 10, 1000)
    y_arr = cubic_equation(a, b, c, d, x_arr)

    plt.plot(x_arr, y_arr)
    plt.savefig(fname)

    return(0)


main()

'''

【ポイント】
- a-3のsin()とは異なり、今回は自作の関数(三次関数)を使用。
- a_4-output.pngというファイルが作成されるのでチェック!!
- [生成ファイル1](https://python.hisakatano.com/data/a-4_output.png)

'''
