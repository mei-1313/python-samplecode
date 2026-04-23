#Gemini
from dotenv import load_dotenv
from google import genai


# ---- Config ----

OUTPUT_MD = "f-2_output.md"
GEMINI_MODEL = "gemini-2.5-flash-lite"


# ---------------------------------------------------------
# MDファイルへの書き込み
# ---------------------------------------------------------

def write_md(md, mdfile):
    with open(mdfile, mode="w") as f:
        f.write(md)
    return


def main():
    load_dotenv()
    client = genai.Client()
    config = {
            "temperature": 0.2,
            }

    prompt = """
## 役割
あなたは一流の旅行雑誌ライターである。

## 任務
東京の観光地に関するレポートを作成せよ。

## 条件
- 文字数: 1,000文字程度。
- 返答などは含めず、レポートのみ書き出せ。
- 文体は敬体とする。
- マークダウン形式で出力せよ。
    """

    response = client.models.generate_content(model=GEMINI_MODEL, \
            contents=prompt, config=config)

    print(response.text)
    write_md(response.text, OUTPUT_MD)

    return(0)


main()

'''

【ポイント】
- プロンプトはマークダウン形式とすると、Gemini側が理解しやすい。
- 出力フォーマットもマークダウン形式であることに注意!
- ヒアドキュメントを駆使しよう。
- VSCodeが使える場合はmdファイルを直接PDFにすることもできる。
- [参考サイト](https://qiita.com/P-man_Brown/items/93b156d47ee1887fb2b6)
- [こちら](https://md.hisakatano.com)にてmdファイルをPDFに変更することもできる。

'''

