#Graphviz
import graphviz


DOT_FILE = "e-2_input.dot"
OUTPUT_FILE = "e-2_output"


def main():
    graph = graphviz.Source.from_file(DOT_FILE, format="png")
    print(graph)
    graph.render(filename=OUTPUT_FILE, cleanup=True)

    return(0)


main()

'''

【ポイント】
- pip install graphvizが必要。
- DOT言語を用いて、別ファイルにグラフを記述。
- DOTファイルは生成AIを使って出力してもOK。
- なぜかgraph.render()のfilenameに拡張子を付けてはいけないきまりがある。
- [入力ファイル](https://python.hisakatano.com/data/e-2_input.dot)
- [出力ファイル](https://python.hisakatano.com/data/e-2_output.png)
- [参考サイト1](https://uepon.hatenadiary.com/entry/2024/10/15/001325)

'''
