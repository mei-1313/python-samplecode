#Matplotlib
import numpy as np
import matplotlib.pyplot as plt


# ---- Config ----

FILE_NAME = "a-3_output.png"


def main():
    fname = FILE_NAME

    x_arr = np.linspace(0, 10, 1000)
    y_arr = np.sin(x_arr)

    plt.plot(x_arr, y_arr)
    plt.savefig(fname)

    return(0)


main()

'''

【ポイント】
- pip install matplotlibを実行してインストールしておこう。
- np.linspace(x1, x2, n)で、「x1からx2の範囲で、1000個分割した配列を作成する」という意味になる。
- a_3-output.pngというファイルが作成されるのでチェック!!
- [参考サイト1](https://deepage.net/features/numpy-matplotlib.html)
- [生成ファイル1](https://python.hisakatano.com/data/a-3_output.png)

'''
