import streamlit as st

st.title('RAG CHATBOT')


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
    response = 'i am assistant'
    st.chat_message('assistant').markdown(response)
    st.session_state.messages.append({'role':'assistant', 'content':response})

