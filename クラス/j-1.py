#クラス
class Task:
    def __init__(self, title):
        self.title = title
        self.is_done = False

    def complete(self):
        self.is_done = True
        print(f"{self.title}を完了にしました!")

    def show_status(self):
        status = "完了";
        if ( self.is_done==False ):
            status = "未完了"
        print(f"【状況】{status}: {self.title}")


def main():
    work1 = Task("仕事A")
    work1.show_status()
    work1.complete()
    work1.show_status()
    return(0)


main()


'''
- 「クラス」とは、一つの変数の中に、更に「メンバ変数」と「メソッド(関数)」を持つという構造のこと。
- クラスそのものが、一種の「モノ」と捉えることもできる。
- 記述は一見複雑だが、これも何回か書いて慣れていこう。
- [Pythonのクラスについて - Qiita](https://qiita.com/eric50905/items/3030cfa03f849fec04dd)
- 【重要】クラスを使わないと表現できないコードというのがあるわけではありません。基本的には関数で十分なのですが、大規模なコードではクラスを導入したほうがスッキリと書けることも多いと言えます。
'''
