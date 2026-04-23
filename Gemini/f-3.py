#Gemini
from dotenv import load_dotenv
from google import genai
from PIL import Image


# ---- Config ----

INPUT_IMG = "f-3_input.jpg"
GEMINI_MODEL = "gemini-2.5-flash-lite"


def main():
    load_dotenv()
    client = genai.Client()
    img = Image.open(INPUT_IMG)
    config = {
            "temperature": 0.8,
            }

    prompt = """
## 役割
あなたは一流の写真評論家です。

## 指示内容
添付の画像ファイルの風景写真について、簡潔な説明と評論をしてください。

## 条件
- 文字数: 200文字程度。
- 返答などは含めず、レポートのみ書き出してください。
- 文体は常体としてください。
    """

    response = client.models.generate_content(model=GEMINI_MODEL, \
            contents=[prompt, img], config=config)

    print(response.text)
    return(0)


main()

'''
【ポイント】
- [入力画像をダウンロード](https://python.hisakatano.com/data/f-3_input.jpg)
- pip install pillow が必要。
- 画像を扱う時はPillowのImageクラスを使う。from PIL import Imageを忘れずに!
- generate_content()の引数のcontentsにプロンプトだけでなく取得した画像も含める。
- [Pillowの解説](https://python.hisakatano.com/?page=column&no=97)
'''


