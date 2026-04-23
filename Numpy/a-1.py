#Numpy
import numpy as np


def main():
    a_arr = np.array([4, 6, 3, 1, 9])
    print(a_arr)
    print(a_arr.ndim)   # 次元
    print(a_arr.shape)  # 大きさ

    b_arr = np.zeros((4, 3))    # 4行3列の行列を作成(0埋め)
    print(b_arr)
    print(b_arr.ndim)   # 次元
    print(b_arr.shape)  # 大きさ

    c_arr = np.zeros((5, 8))    # 5行8列の行列を作成(0埋め)
    print(c_arr)        
    print(c_arr.ndim)   # 次元
    print(c_arr.shape)  # 大きさ

    return(0)


main()


'''

【ポイント】
- pip install numpyなどでライブラリのインストールが必要。
- numpyはいろいろな処理ができるが、まずはnumpy arrayが扱えればOK!!
- numpy arrayは通常の配列からパワーアップしたものだと考えればよい。特に二次元配列(行列)を得意としている。
- np.zeros((m, n))でm行n列の0埋めの行列を作成できる。(頻出!!)
- [参考サイト1](https://qiita.com/yut-nagase/items/94b4798eb88de16b36be)

'''
