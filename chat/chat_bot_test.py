import ollama

msg = [{"role":"user", "content":"내 이름 한손!! 답변은 한글로 해라"},]

#첫번째 질문
response_1 = ollama.chat(
    model="gemma2:9b",
    messages = msg
)
msg.append(response_1["message"])

#두번째 질문
msg.append({"role":"user", "content":"내 이름이 뭐라고???"})
response_2 = ollama.chat(
    model="gemma2:9b",
    messages = msg
)
msg.append(response_2["message"])
print(msg)
