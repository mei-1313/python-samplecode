#Tkinter
import tkinter as tk
from PIL import Image, ImageTk
import os
import glob


IMAGE_DIR = "images/"
IMAGE_SIZE = 600


def tk_label_1(frame, width, height):
    fg = "black"
    bg = "white"
    font = ("MSゴシック", 12)
    return(tk.Label(frame, fg=fg, bg=bg, font=font, width=width, height=height))


def tk_button_0(frame, text, command):
    fg = "black"
    bg = "white"
    font = ("MSゴシック", 12)
    return(tk.Button(frame, text=text, command=command, fg=fg, bg=bg, font=font))


def tk_frame_0(frame):
    bg = "white"
    return(tk.Frame(frame, bg=bg))


# ---------------------------------------------------------
# フレーム上の要素を全て削除する関数
# ---------------------------------------------------------

def clear_frame(root):
    for w in root.winfo_children():
        w.destroy()
    return


# ---------------------------------------------------------
# 画像の表示処理
# "image_label"に"path"の画像を表示させる、という設計イメージ
# ---------------------------------------------------------

def show_image(image_label, path):
    pil_image = Image.open(path)
    pil_image.thumbnail((IMAGE_SIZE, IMAGE_SIZE))
    tk_image = ImageTk.PhotoImage(pil_image)
    image_label.config(image=tk_image)
    image_label.image = tk_image

    return


# ---------------------------------------------------------
# 「前へ」ボタンの処理
# ---------------------------------------------------------

def push_prev_button(image_label, image_paths, index):
    index[0] -= 1
    if ( index[0]==-1 ):
        index[0] = len(image_paths) - 1
    show_image(image_label, image_paths[index[0]])
    return


# ---------------------------------------------------------
# 「次へ」ボタンの処理
# ---------------------------------------------------------

def push_next_button(image_label, image_paths, index):
    index[0] += 1
    if ( index[0]==len(image_paths) ):
        index[0] = 0
    show_image(image_label, image_paths[index[0]])
    return


# ---------------------------------------------------------
# 画像の表示ビュー
# ---------------------------------------------------------

def view_image(root):

    # ---- ウィンドウ上の要素を全て削除 ----

    clear_frame(root)

    # ---- 画像のパス一覧取得 ----

    index = [0]
    image_paths = glob.glob(os.path.join(IMAGE_DIR, "*"))
    if ( len(image_paths)==0 ):
        print("Error: 画像が見つかりません。")
        exit(1)

    # ---- ウィンドウ上に要素を配置 ----

    image_label = tk_label_1(root, IMAGE_SIZE, IMAGE_SIZE)
    image_label.grid(row=0, column=0)

    btm_frame = tk_frame_0(root)        # ボタンをまとめるフレーム
    btm_frame.grid(row=1, column=0)

    prev_button = tk_button_0(btm_frame, "前へ", lambda:push_prev_button(image_label, image_paths, index))
    prev_button.grid(row=0, column=0, padx=5, pady=5)

    next_button = tk_button_0(btm_frame, "次へ", lambda:push_next_button(image_label, image_paths, index))
    next_button.grid(row=0, column=1, padx=5, pady=5)

    show_image(image_label, image_paths[index[0]])

    return


# ---------------------------------------------------------
# メイン処理
# ---------------------------------------------------------

def main():

    # ---- ウィンドウの設定 ----

    root = tk.Tk()
    root.title("画像ビューワー")
    root.geometry("600x700")    # 画像サイズ600x600より高さを大きく
    root.config(bg="white")

    view_image(root)

    root.mainloop()

    return(0)

main()

'''

- pip install pillowが必要。
- indexを配列にすることで「[参照渡し](https://python.hisakatano.com/?page=column&no=34)」が可能になる。関数内で引数の値を変更したいときのテクニックの一つ。
- 画像をtkinterに表示させるには、[pillow](https://python.hisakatano.com/?page=column&no=97)経由で画像を読み込み加工する。
- ボタン部分はフレームにまとめておくと、今後の設計が楽になる。
- image_labelに画像サイズの幅と高さを設定することで、レイアウトが安定する。
- pil_image.thumbnail((SIZE, SIZE))で、SIZExSIZEの枠内に収まるように画像をリサイズできるので便利。

'''
