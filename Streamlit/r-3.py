#Streamlit
import streamlit as st

def show_page1():
    st.title("問い合わせフォーム")
    with st.form("contact_form"):
        name = st.text_input("お名前")
        message = st.text_input("内容")
        submitted = st.form_submit_button("送信")

        if ( submitted ):
            if ( name and message ):
                st.session_state.name = name
                st.session_state.message = message
                st.session_state.page = "page2"
                st.rerun()
            else:
                st.error("すべての項目に入力してください。")
    return


def show_page2():
    st.title("送信完了!")
    st.write("送信内容")
    name = st.session_state.get("name")
    message = st.session_state.get("message")
    st.write(f"名前: {name}")
    st.write(f"内容: {message}")

    if ( st.button("フォームに戻る") ):
        st.session_state.page = "page1"
        st.rerun()
    return


def main():
    st.set_page_config(page_title="問い合わせフォーム")

    if ( "page" not in st.session_state ):
        st.session_state.page = "page1"

    if ( st.session_state.page=="page1" ):
        show_page1()
    elif ( st.session_state.page=="page2" ):
        show_page2()

    return(0)
        

if __name__ == "__main__":
    main()

'''
- 「一つの画面に一つの関数」という考え方を大事にしよう!
- どこからどの画面(関数)に遷移するのかをチェック!
- st.session_stateにて入力内容を保存する。
- st.rerun()でmain()がもう一度呼び出されるイメージ。main()で画面を振り分けている。
- st.form()の引数は空欄でなければなんでも良いが、他のフォームと違うものにしよう。
- 【注意】st.session_state.{xxx} のxxxの部分は何を入れてもよい。適当な変数名にしよう。
'''

