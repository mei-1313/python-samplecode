#Pandas
import pandas as pd
import numpy as np


# ---- Config ----

FILE_NAME = "https://python.hisakatano.com/data/exams.csv"


def main():
    fname = FILE_NAME
    df = pd.read_csv(fname, index_col=None, header=0, skip_blank_lines=True)

    # "math"の列を抜き出す
    math_arr = df["math"].to_numpy()
    math_arr = math_arr.astype(np.float32)

    # 平均値
    mean = np.mean(math_arr)
    print("平均値: %.1f" % (mean))

    # 中央値
    median = np.median(math_arr)
    print("中央値: %.1f" % (median))

    # 分散
    var = np.var(math_arr)
    print("分散: %.1f" % (var))

    # 標準偏差
    std = np.std(math_arr)
    print("標準偏差: %.1f" % (std))

    # 最小値
    min0 = np.min(math_arr)
    print("最小値: %.1f" % (min0))

    # 最大値
    max0 = np.max(math_arr)
    print("最大値: %.1f" % (max0))


    return(0)


main()


'''

- 平均値、中央値、分散などはNumpyを使って簡単に求まる。
- [元データ](https://python.hisakatano.com/data/exams.csv)

'''

