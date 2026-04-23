#正規表現
import re

def main():
    text = "イベントは2023年5月15日から2023年5月17日まで開催されます。"
    pattern = r'(\d{4})年'

    text_sub = re.sub(pattern, "2025年", text)
    print(text_sub)
    return(0)


main()


'''

【ポイント】
- 正規表現を利用した置換は[re.sub()](https://python.hisakatano.com/?page=column&no=103)を用いる。
- ただし正直[replace()](https://python.hisakatano.com/?page=column&no=102)で十分なときが多い。
- [参考サイト1](https://note.nkmk.me/python-str-replace-translate-re-sub/#resub-resubn)


'''


