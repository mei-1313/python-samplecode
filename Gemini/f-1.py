#Gemini
from dotenv import load_dotenv
from google import genai


GEMINI_MODEL = "gemini-2.5-flash-lite"


def main():
    load_dotenv()
    client = genai.Client()

    prompt = "博多の名物を教えて!"
    config = {
            "temperature": 0.5,
            }

    response = client.models.generate_content(model=GEMINI_MODEL, \
            contents=prompt, config=config)

    print(response.text)

    return(0)


main()

'''

【ポイント】
- pip install google-genai dotenv でインストール。
- GeminiのAPI Keyを[Google公式サイト](https://ai.google.dev/gemini-api/docs/api-key?hl=ja)から取得しよう。
- "GEMINI_API_KEY"は環境変数で各自設定する。実行ディレクトリに.envファイルを置いておくとよい。
- [envファイルってなんだ? - Qiita](https://qiita.com/thule/items/043cf69204cf2425c776)
- .envファイルはload_dotenv()にて読み込む。
- モデル名は実装時期によって変化するため、[公式サンプル](https://ai.google.dev/gemini-api/docs?hl=ja)を参考にする。
- 使い方はかなり簡単なので、promptを色々変化させて試してみよう。
- "temperature"は1.0に近づくにつれ、創造的な出力をするようになっていく。ここも色々変化させて試してみよう。

'''
