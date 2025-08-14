import streamlit as st #웹 인터페이스를 만들기 위한 라이브러리
import ollama #LLM(대형 언어 모델)을 불러와서 챗봇 기능을 구현하는 라이브러리

def init_session_state(keys: dict):
    for key, value in keys.items():
        if key not in st.session_state:
            st.session_state[key] = value

def chat_message_user(prompt: str) -> dict:
    with st.chat_message("user"):
        st.markdown(prompt)
    return dict(role="user",content=prompt)

def chat_message_llm(role:str, model:str, messages:list) -> dict:
    with st.chat_message(role):
        with st.spinner("답변을 준비중입니다."):
            print(role, model, messages)
            response = ollama.chat(model=model, messages=messages)
            msg_llm = response.get("message", {})
            st.markdown(msg_llm["content"])
    return msg_llm


if __name__ == "__main__": #현재 실행하는 파일일 경우에만 파이썬이 __name__ 변수에 __main__값을 자동으로 넣어줍니다.
    st.set_page_config(layout="wide")
    st.title("🥹 제발.. 그만 좀 물어봐.. 차라리 날 죽여")
    
    init_session_state(dict(msgs=[])) #함수명 : init_session_state
    msgs = st.session_state["msgs"]

    for row in msgs:
        with st.chat_message(row["role"]):
            st.markdown(row["content"])
    
    if prompt := st.chat_input("여기에 대화를 입력하세요!"):
        msg_user = chat_message_user(prompt)
        msgs.append(msg_user)

        msg_llm = chat_message_llm("assistant", "gemma2:9b", msgs)
        msgs.append(msg_llm)