import streamlit as st # streamlit이라는 이름이 너무 길어 이거 st로 줄여서 부를게

with st.chat_message("user"):
    st.write("hello 👋")
prompt = st.chat_input("궁금한게 있으면 물어봐")
