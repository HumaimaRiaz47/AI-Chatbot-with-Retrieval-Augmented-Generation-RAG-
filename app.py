import streamlit as st

import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import SystemMessagePromptTemplate

st.title('RAG CHATBOT')
load_dotenv()


# setup session to hold all the messages

if 'messages' not in st.session_state:
    st.session_state.messages = []

# display those messages

for messages in st.session_state.messages:
    st.chat_message(messages['role']).markdown(messages['content'])

prompt = st.chat_input('Enter prompt here!')

if prompt:
    st.chat_message('user').markdown(prompt)
    st.session_state.messages.append({'role':'user', 'content':prompt})
    # prompt pass to LLM to generate response
    # response = 'i am assistant'

    from langchain_core.prompts import ChatPromptTemplate

    groq_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are a highly knowledgeable AI assistant specialized in document question answering.

Provide clear, accurate, and concise answers based ONLY on the user's prompt.

Rules:
- Never invent information.
- Keep responses professional.
- Use bullet points when appropriate.
- Start answering directly.
"""
    ),
    ("human", "{user_prompt}")
])

    model = 'openai/gpt-oss-120b'
    groq_chat = ChatGroq(
        groq_api_key = os.environ.get('GROQ_API_KEY'),
        model_name=model
    )

    chain = groq_prompt | groq_chat | StrOutputParser()
    response = chain.invoke({'user_prompt':prompt})

    st.chat_message('assistant').markdown(response)
    st.session_state.messages.append({'role':'assistant', 'content':response})

