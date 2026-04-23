#スクレイピング

import requests
from bs4 import BeautifulSoup

URL = "https://python.hisakatano.com/?page=column"

def main():
    res = requests.get(URL)
    soup = BeautifulSoup(res.text, "html.parser")
    lists = soup.find_all("li", class_="column_title")
    
    titles = []
    for li in lists:
        a = li.find("a")
        titles.append(a.text)

    print(titles)
    return(0)

main()

'''

- URLのサイトにブラウザでアクセスして、取得したいデータの箇所 (商品名) の上で右クリック->「検証」or「要素を調査」すると、以下のような情報が出てくるはず。

<li class="column_title"><a href="?page=column&amp;no=0">【if文】 Pythonの「もしも」を操る魔法：if文を徹底解説！</a></li>


- 上記の情報を元に、find_all()の引数を決めていく。


'''

