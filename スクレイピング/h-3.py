#スクレイピング
import requests
from bs4 import BeautifulSoup
import re

URL = "https://python.hisakatano.com/?page=column"

def main():
    headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/69.0.3497.100',
            'Accept-Language': 'ja,en;q=0.9,en-GB;q=0.8,en-US;q=0.7'
            }
    res = requests.get(URL, headers=headers)
    soup = BeautifulSoup(res.text, "html.parser")
    lists = soup.find_all("li", class_="column_title")
    
    titles = []
    for li in lists:
        a = li.find("a")
        pattern = r'【(.*?)】'
        word = re.findall(pattern, a.text)[0]
        titles.append(word)

    print(titles)
    return(0)

main()

'''
- ヘッダー情報を付与することで、ボット対策されているサイトにもアクセスが可能となる。
- headersの記述はわからないところもあると思うが、まずはそのままコピペで使ってOK。
- 正規表現を用いて、【】で囲まれた単語を取得している。
- [参考サイト1](https://supilog.supisupi.com/blog/j9w9h7yle2m5/)
'''
