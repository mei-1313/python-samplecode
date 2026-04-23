#Tkinter
import tkinter as tk


def tk_label_0(frame, text):
    fg = "black"
    bg = "white"
    font = ("MSゴシック", 12)
    return(tk.Label(frame, text=text, fg=fg, bg=bg, font=font))


def tk_entry_0(frame):
    fg = "black"
    bg = "white"
    font = ("MSゴシック", 12)
    return(tk.Entry(frame, fg=fg, bg=bg, font=font))


def tk_button_0(frame, text, command):  # commandを新たに追加
    fg = "black"
    bg = "white"
    font = ("MSゴシック", 12)
    return(tk.Button(frame, text=text, command=command, fg=fg, bg=bg, font=font))


# ---------------------------------------------------------
# フレーム上の要素を全て削除する関数
# ---------------------------------------------------------

def clear_frame(root):
    for w in root.winfo_children():
        w.destroy()
    return


# ---------------------------------------------------------
# ログインボタンクリック後の画面
# ---------------------------------------------------------

def view_logined(root, id0, pass0):

    # ---- ウィンドウ上の要素を全て削除 ----

    clear_frame(root)

    # ---- ウィンドウ上に要素を配置 ----

    id_label = tk_label_0(root, "ID")
    id_label.grid(row=0, column=0, padx=10, pady=10)

    id_label_2 = tk_label_0(root, id0)
    id_label_2.grid(row=0, column=1)

    pass_label = tk_label_0(root, "Password")
    pass_label.grid(row=1, column=0, pady=10)

    pass_label_2 = tk_label_0(root, pass0)
    pass_label_2.grid(row=1, column=1)

    return


# ---------------------------------------------------------
# ログインボタンクリック前の画面
# ---------------------------------------------------------

def view_login(root):

    # ---- ウィンドウ上の要素を全て削除 ----

    clear_frame(root)

    # ---- ウィンドウ上に要素を配置 ----

    id_label = tk_label_0(root, "ID")
    id_label.grid(row=0, column=0, padx=10, pady=10)

    id_entry = tk_entry_0(root)
    id_entry.grid(row=0, column=1)

    pass_label = tk_label_0(root, "Password")
    pass_label.grid(row=1, column=0, pady=10)

    pass_entry = tk_entry_0(root)
    pass_entry.grid(row=1, column=1)

    login_button = tk_button_0(root, "Login", lambda:view_logined(root, id_entry.get(), pass_entry.get()))
    login_button.grid(row=2, column=0, pady=10)

    return


# ---------------------------------------------------------
# メイン処理
# ---------------------------------------------------------

def main():

    # ---- ウィンドウの設定 ----

    root = tk.Tk()
    root.title("Login")
    root.geometry("400x300")
    root.config(bg="white")

    # ---- 最初の画面表示 ----

    view_login(root)

    root.mainloop()

    return(0)

main()

'''

【ポイント】
- 一つの画面に一つの関数と考えよう。
- 画面の関数名は"view_"を付けるとわかりやすい。
- buttonが押されたときの動作はcommandにて関数で定義する。lambda:がついているのは、こういうものだと思っておけばOK ([lambda式](https://python.hisakatano.com/?page=column&no=40))。
- 「次の画面に何の値を渡すか」を考えて関数を作成する。(今回はIDとPass)

'''
