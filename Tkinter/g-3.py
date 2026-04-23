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


def tk_button_0(frame, text, command):
    fg = "black"
    bg = "white"
    font = ("MSゴシック", 12)
    return(tk.Button(frame, text=text, command=command, fg=fg, bg=bg, font=font))


def tk_frame_0(frame):
    bg = "white"
    return(tk.Frame(frame, bg=bg))


def tk_listbox_0(frame, width, height):
    fg = "black"
    bg = "white"
    font = ("MSゴシック", 12)
    return(tk.Listbox(frame, fg=fg, bg=bg, font=font, width=width, height=height))


# ---------------------------------------------------------
# フレーム上の要素を全て削除する関数
# ---------------------------------------------------------

def clear_frame(root):
    for w in root.winfo_children():
        w.destroy()
    return


# ---------------------------------------------------------
# タスクの追加処理
# task_entryの内容をtask_listboxに追加
# ---------------------------------------------------------

def add_task(task_entry, task_listbox):
    task = task_entry.get()                 # task_entryから値を取得
    if ( task!="" ):
        task_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)        # task_entryを空欄に
    return



# ---------------------------------------------------------
# タスクの削除処理
# task_listboxから値を削除
# ---------------------------------------------------------

def delete_task(task_listbox):
    sel_index = task_listbox.curselection()[0]
    task_listbox.delete(sel_index)
    return


# ---------------------------------------------------------
# TODOリスト
# ---------------------------------------------------------

def view_todo(root):

    # ---- ウィンドウ上の要素を全て削除 ----

    clear_frame(root)

    # ---- ウィンドウ上に要素を配置 ----

    input_frame = tk_frame_0(root)
    input_frame.grid(row=0, column=0, padx=10, pady=10)

    task_label = tk_label_0(input_frame, "新しいタスク:")
    task_label.grid(row=0, column=0, sticky="W")             # sticky="W"で左寄せ

    task_entry = tk_entry_0(input_frame)
    task_entry.grid(row=0, column=1, padx=5)

    add_button = tk_button_0(input_frame, "追加", lambda:add_task(task_entry, task_listbox))
    add_button.grid(row=0, column=2)

    task_listbox = tk_listbox_0(root, width=50, height=10)
    task_listbox.grid(row=1, column=0, padx=10, pady=5)

    delete_button = tk_button_0(root, "削除", lambda:delete_task(task_listbox))
    delete_button.grid(row=2, column=0, pady=5)

    return


# ---------------------------------------------------------
# メイン処理
# ---------------------------------------------------------

def main():

    # ---- ウィンドウの設定 ----

    root = tk.Tk()
    root.title("TO-DOリスト")
    root.geometry("550x350")
    root.config(bg="white")

    # ---- 最初の画面表示 ----

    view_todo(root)

    root.mainloop()

    return(0)

main()

'''

【ポイント】
- add_task(), delete_task()の引数は要素そのものを入れる。どの要素の値を、どの要素に反映させるかを考えて関数を設計する。
- 今回はrootに全ての要素を載せていくのではなく、input_frameにtask_labelとtask_entryを載せた後、input_frameをrootに載せている。こうすることでtask_labelとtask_entryが同一化されるので,レイアウトの調整が楽になる。(パワポのグループ化みたいなイメージ)
- g-1, g-2は画面の遷移を扱っていたが、今回は要素の更新する方法を採用しているため、画面を再度書き換える必要はない。

'''

