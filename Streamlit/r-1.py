#Streamlit
import streamlit as st

def main():
    st.set_page_config(page_title="はじめてのStreamlit")

    st.title("はじめてのStreamlit")
    
    name = st.text_input("あなたのお名前を教えてください")
    
    if ( st.button("実行する") ):
        st.write(f"こんにちは、{name}さん！")

    return(0)
        

if __name__ == "__main__":
    main()

'''
- Streamlitは、簡単にWebサイトを作れるライブラリ。
- st.title()でタイトル設定、st.text_input()でテキストボックス作成、st.button()でボタン作成など...
- st.write()でページの書き換えを行う。
- 作成されたページで名前を入れてみて、"こんにちは、〇〇さん!"と表示されるかを確かめよう。
'''
