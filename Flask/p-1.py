#Flask
import os
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    profile = {
        "name": "山田太郎",
        "role": "学生",
        "greeting": "よろしくお願いします!"
        }
    return(render_template("index.html", profile=profile))

if __name__=="__main__":
    app.run(debug=False)


'''
- ディレクトリ構成が重要。以下のディレクトリ構成を守ること。
```planetext
my_project/
├── app.py          (本ファイル)
├── templates/      (HTMLテンプレート)
│   └── index.html
└── static/         (CSS/画像)
    └── style.css
```
- [index.html](https://python.hisakatano.com/data/templates/index.html), [style.css](https://python.hisakatano.com/data/static/style.css)をそれぞれ参照。【右クリック -> 名前を付けてリンク先を保存】
- Githubへのデプロイの方法は[こちら](https://zenn.dev/uruluu/articles/6b4590e44709d3)を参照。
'''
