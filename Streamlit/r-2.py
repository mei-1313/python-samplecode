#Streamlit
import streamlit as st

def main():
    title = "Streamlitでセレクトボックス!"
    st.set_page_config(page_title=title)

    st.title(title)
    fruits_list = ["りんご", "バナナ", "みかん", "いちご"]
    
    name = st.text_input("あなたのお名前を教えてください")
    selected_fruits = st.selectbox("好きな果物を教えて!", fruits_list)
    
    if ( st.button("実行する") ):
        st.write(f"こんにちは、{name}さん！")
        st.write(f"選択したフルーツ: {selected_fruits}")

    return(0)
        

if __name__ == "__main__":
    main()

'''
- Streamlitではセレクトボックスやラジオボタンなど、Webサイトに必要な要素が一通り使える。
- セレクトボックスは"配列"を作成し、st.selectbox()で設定するだけ! 
- st.selectbox()で取得した値は、選択された要素となる。
'''

