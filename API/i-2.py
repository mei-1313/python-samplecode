#API
import requests
import json


URL = "http://www.jma.go.jp/bosai/common/const/area.json"
OUTPUT_FILE = "i-2_output.json"


def main():
    jsondata = requests.get(URL).json()
    offices = jsondata["offices"]
    code_list = list(offices.keys())
    
    area_dict = {}
    for code in code_list:
        area_dict[offices[code]["name"]] = code

    with open(OUTPUT_FILE, mode="w") as f:
        json.dump(area_dict, f, ensure_ascii=False, indent=4)

    return(0)


main()

'''
- JSON形式は、Python上で「辞書(連想配列)」として扱われる。
- [Pythonにおける辞書とは?](https://python.hisakatano.com/?page=column&no=111)
- 辞書のキーをkeys()により取得できる。
- json.dump()で、辞書変数をJSON形式でファイルに書き込むことができる。
- [URL](http://www.jma.go.jp/bosai/common/const/area.json)をブラウザで開いて、どのようにJSON形式が辞書に変換されているか見比べてみよう。
- [出力ファイル](https://python.hisakatano.com/data/i-2_output.json)
'''

