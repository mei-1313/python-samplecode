#スクレイピング

import requests
from bs4 import BeautifulSoup

URL = "https://python.hisakatano.com/?page=column"

def main():
    res = requests.get(URL)
    soup = BeautifulSoup(res.text, "html.parser")
    title_text = soup.find("title").get_text()
    print(title_text)
    return(0)

main()

'''
- pip install beautifulsoup4 でインストール。
- スクレイピングには多少のHTMLの知識が必要。ブラウザにもよるが、右クリックして「検証」や「要素を調査」をすることで必要な情報が手に入る。
- 通常のページのスクレイピングについては、利用規約などで禁止されていないか必ず確認しよう。また、サーバへの負荷を軽減させるために、高頻度のアクセスはやめよう。
- [参考サイト1](https://qiita.com/Chanmoro/items/db51658b073acddea4ac)


'''
