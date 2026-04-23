#API
import requests
import json


URL = "https://www.jma.go.jp/bosai/forecast/data/forecast/130000.json"


def main():
    jsondata = requests.get(URL).json()
    date = jsondata[0]["timeSeries"][0]["timeDefines"][0]
    area = jsondata[0]["timeSeries"][0]["areas"][0]["area"]["name"]
    weather = jsondata[0]["timeSeries"][0]["areas"][0]["weathers"][0]

    print(date, area, weather)

    return(0)


main()

'''
- 気象庁の天気予報をAPI経由で取得することができる。
- まずはブラウザでJSONを見られるようにしよう。
- [JSONをChromeブラウザで見る](https://atmarkit.itmedia.co.jp/ait/articles/1611/09/news036.html)
- 指定したURLをブラウザで開いてみて、JSON形式が整形されて閲覧できていたらOK。
- ソースコードとJSONを見比べて、どのようにデータを取得しているか確認しよう。
- [【Python】気象庁API から天気予報を取得してみた - Qiita](https://qiita.com/Tatsuki_Yo/items/121afaecad59a7e11c61)
'''
