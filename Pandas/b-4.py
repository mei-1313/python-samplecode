#Pandas
import pandas as pd
import numpy as np


# ---- Config ----

FILE_NAME = "https://python.hisakatano.com/data/exams.csv"
OUTPUT_FILE = "b-4_output.csv"


# ---------------------------------------------------------
# 平均からの差を求める
# ---------------------------------------------------------

def calc_mean_diff(arr):
    r = arr - np.mean(arr)
    return(r)


# ---------------------------------------------------------
# 偏差値を求める
# ---------------------------------------------------------

def calc_t_score(arr):
    std = np.std(arr)
    md_arr = calc_mean_diff(arr)
    t_score_arr = (md_arr / std) * 10 + 50
    return(t_score_arr)


def main():
    fname = FILE_NAME
    df = pd.read_csv(fname, index_col=None, header=0, skip_blank_lines=True)

    # "math"の列を抜き出す
    math_arr = df["math"].to_numpy()
    math_arr = math_arr.astype(np.float32)

    # 平均からの差
    md_arr = calc_mean_diff(math_arr)

    # 偏差値
    ts_arr = calc_t_score(math_arr)

    # 出力データ
    df_out = pd.DataFrame()
    df_out["score"] = math_arr
    df_out["mean_diff"] = md_arr
    df_out["t_score"] = ts_arr
    print(df_out)

    df_out.to_csv(OUTPUT_FILE, index=False)
    return(0)


main()


'''

- Tスコア(偏差値)はNumpyで直接求める関数がないため、自作している。
- arr - np.mean(arr) は、配列からスカラー値を引いているので数学的にはおかしいが、「ブロードキャスト」という書き方で、Numpyでは正しく実行される。
- [出力ファイル](https://python.hisakatano.com/data/b-4_output.csv)


'''


