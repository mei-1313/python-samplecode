#Pandas
import pandas as pd


# ---- Config ----

FILE_NAME = "http://python.hisakatano.com/data/weight1.xlsx"


def main():
    fname = FILE_NAME
    df = pd.read_excel(fname, index_col=0, header=0)
    print("読み込んだデータ:")
    print(df)
    print()

    # "一日目"の列を抜き出す
    col1 = df[1]
    print("一日目の列:")
    print(col1)
    print()

    # "体重[kg]"の行を抜き出す
    weight_row = df[0:1]
    print("体重[kg]の行:")
    print(weight_row)
    print()

    # numpy arrayへ変換
    weight_arr = weight_row.to_numpy()
    print("numpy arrayへ変換された体重[kg]の行:")
    print(weight_arr)
    return(0)


main()


'''

【ポイント】
- pandasのread_excel, read_csvはオプションが大事! header=〇〇, 
index_col=〇〇を必ず明記する。
- データ構造が複雑なので、なるべくprint()で確認しながら進める癖をつける。
- 列の抜き出しはインデックスそのまま、行の抜き出しはスライス表記を用いる。
- pandasのData Frameはわかりづらいため、最終的にnumpyに変換して用いることが多い。
- [読み込み元ファイル](http://python.hisakatano.com/data/weight1.xlsx)
- [参考サイト1](https://note.nkmk.me/python-pandas-read-excel/)

'''
