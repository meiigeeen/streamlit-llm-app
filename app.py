import os
from dotenv import load_dotenv
import streamlit as st
from langchain import OpenAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain.chat_models import ChatOpenAI
from langchain import LLMChain

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def answer_user_question(input_message, selected_expert):

    template=f"あなたは{selected_expert}です。以下の質問に答えてください。\n\n質問: {{input_message}}\n\n回答:"

    prompt = PromptTemplate(
        input_variables=["input_message"],
        template=template,
    )
    llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.5)
    chain = LLMChain(llm=llm, prompt=prompt)
    response = chain.run(input_message)
    return response

st.title("LLM問い合わせアプリ")

st.write("##### 動作モード1: 法律の専門家")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことで「法律」に関する質問を行うことができます。")
st.write("##### 動作モード2: 医学の専門家")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことで「医学」に関する質問を行うことができます。")
st.write("##### 動作モード3: 金融の専門家")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことで「金融」に関する質問を行うことができます。")
st.write("##### 動作モード4: 心理学の専門家")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことで「心理学」に関する質問を行うことができます。")

selected_item = st.radio(
    "動作モードを選択してください。",
    ["法律の専門家", "医学の専門家", "金融の専門家", "心理学の専門家"]
)

if selected_item == "法律の専門家":
    input_message = st.text_input(label="法律に関する質問を入力してください。")
    if st.button("実行"):
        st.divider()
    answer = answer_user_question(input_message, selected_item)
    st.write("##### 回答")
    st.write(answer)

elif selected_item == "医学の専門家":
    input_message = st.text_input(label="医学に関する質問を入力してください。")
    if st.button("実行"):
        st.divider()
    answer = answer_user_question(input_message, selected_item)
    st.write("##### 回答")
    st.write(answer)

elif selected_item == "金融の専門家":
    input_message = st.text_input(label="金融に関する質問を入力してください。")
    if st.button("実行"):
        st.divider()
    answer = answer_user_question(input_message, selected_item)
    st.write("##### 回答")
    st.write(answer)

elif selected_item == "心理学の専門家":
    input_message = st.text_input(label="心理学に関する質問を入力してください。")
    if st.button("実行"):
        st.divider()
    answer = answer_user_question(input_message, selected_item)
    st.write("##### 回答")
    st.write(answer)

else:
    if st.button("実行"):
        st.divider()
    st.error("動作モードを選択し、テキストを入力してから「実行」ボタンを押してください。")


