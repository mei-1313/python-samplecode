#Streamlit
import streamlit as st

def main():
    st.title("計算チャットボット")

    if ( "messages" not in st.session_state ):
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    prompt = st.chat_input("計算式を入力してください (例: 10 + 5)")

    if ( prompt ):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)

        try:
            result = eval(prompt)
            response = f"計算結果は {result} です。"
        except Exception:
            response = "計算できませんでした。正しい数式を入力してください。"

        with st.chat_message("assistant"):
            st.write(response)

        st.session_state.messages.append({"role": "assistant", "content": response})

    return(0)


if __name__ == "__main__":
    main()

'''
- st.chat_message(), st.chat_input()の2つだけで、チャットボットの画面を作成することができる。
- try - exceptにて、例外処理を行っている。[Pythonでの「例外処理」の基本](https://python.hisakatano.com/column/27/)
- st.session_state.messagesにメッセージのやりとりを保存しておき、最初に表示する。
- st.chat_message()でroleを入力し、st.write()でメッセージの内容を出力。
- roleは"user"と"assistant"の他に"system"や、ユーザで設定したものを使用することもできる。
- eval()は文字列で与えられた式を実行する組み込み関数。ここの部分を自作のものに変えることで、好きなチャットボットを作ることができる。
'''
