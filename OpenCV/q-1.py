#OpenCV
import os
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'

import cv2


INPUT_FILE = "q-1_input.jpg"
OUTPUT_FILE = "q-1_output.jpg"


def process_image(input_path, output_path):
    img = cv2.imread(input_path)
    if ( img is None ):
        print("Error: 画像が読み込めません。")
        return

    # ---- グレースケール化 ----

    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # ---- ガウシアンフィルタ (平滑化) ----

    img = cv2.GaussianBlur(img, (5, 5), 0)

    # ---- リサイズ ----

    h, w = img.shape[:2]
    img = cv2.resize(img, (w // 2, h // 2))

    # ---- フリップ ----

    img = cv2.flip(img, 1)

    cv2.imwrite(output_path, img)
    print(f"処理完了! {output_path}に保存しました。")
    return


def main():
    process_image(INPUT_FILE, OUTPUT_FILE)
    return(0)


main()

'''
- pip install opencv-python が必要。
- 最初のimport osから3行は、無くても大丈夫な場合がほとんど。エラーが出たら付けておこう。
- [入力ファイル](https://python.hisakatano.com/data/q-1_input.jpg), [出力ファイル](https://python.hisakatano.com/data/q-1_output.jpg)
'''
