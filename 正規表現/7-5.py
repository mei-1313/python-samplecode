#正規表現
import re

def main():
    text = "イベントは2023年5月15日から2023年5月17日まで開催されます。"
    pattern = r'(\d{4})年(\d{1,2})月(\d{1,2})日'

    dates = re.findall(pattern, text)
    for year, month, day in dates:
        print("%04d/%02d/%02d" % (int(year), int(month), int(day)))
    return(0)


main()


'''

【ポイント】
- 数値4桁のマッチは\d{4}, 数値1or2桁のマッチは\d{1,2}で表現できる。


'''

