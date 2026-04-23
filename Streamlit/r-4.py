#Streamlit
import streamlit as st

def show_tab1():
    st.subheader("ユーザープロフィール")
    name = st.text_input("表示名", value="山田 太郎")
    bio = st.text_area("自己紹介", placeholder="ここに自己紹介を書いてください")
    st.info("これらは公開プロフィールに表示されます。")
    return(name, bio)
 
 
def show_tab2(name, bio):
    st.subheader("現在の設定内容")
    st.write(f"**名前:** {name}")
    st.write(f"**紹介文:** {bio}")
    return
 
 
def main():
    st.title("マイページ設定")
 
    (tab1, tab2) = st.tabs(["基本情報", "プレビュー"])
 
    with tab1:
        (name, bio) = show_tab1()
    with tab2:
        show_tab2(name, bio)
 
    return(0)

if __name__ == "__main__":
    main()

'''
- st.tabs()でタブ画面を簡単に実装できる。
- タブ画面も関数で管理するとわかりやすい。
- 画面について、「何の値を渡して」「何を取得するか」を考えて関数を作成しよう。
- タブ以外にも、横分割のst.columns()など様々な関数が実装されている。st.columns()はスマホ画面で見づらくなることがあるので、まずはタブ画面をマスターしよう。
'''

