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


def tk_button_0(frame, text):
    fg = "black"
    bg = "white"
    font = ("MSゴシック", 12)
    return(tk.Button(frame, text=text, fg=fg, bg=bg, font=font))


def main():
    root = tk.Tk()
    root.title("Sample")
    root.geometry("400x300")
    root.config(bg="white")

    id_label = tk_label_0(root, "ID")
    id_label.grid(row=0, column=0, padx=10, pady=10)

    id_entry = tk_entry_0(root)
    id_entry.grid(row=0, column=1, padx=10, pady=10)

    pass_label = tk_label_0(root, "Password")
    pass_label.grid(row=1, column=0, padx=10, pady=10)

    pass_entry = tk_entry_0(root)
    pass_entry.grid(row=1, column=1, padx=10, pady=10)

    login_button = tk_button_0(root, "Login")
    login_button.grid(row=2, column=0, padx=10, pady=10)

    root.mainloop()
    return(0)


main()


'''

【ポイント】
- 毎回fg, bg, fontを指定するのが面倒なので、ラッパー関数を作ると便利。
- 要素が多くなってくると変数名に混乱が起きやすくなるため、変数の命名を統一しよう。今回のサンプルコードのように命名するとわかりやすい。
- 要素の指定はpack(), grid(), place()があるが、まずはgrid()をマスターしよう。
- grid()はエクセルと同じような感覚で要素を位置を指定できる。
- padx, padyは「その行・列自体の空白を作る」イメージ。他の要素にも影響が及ぶところに注意!!
面倒ではあるが、今回のように全て一様に設定しておいたほうがわかりやすくはある。
- [参考サイト1](https://youta-blog.com/tkinter-grid/#grid_rowconfigure-grid_columnconfigure)

'''
