import streamlit as st, os
from google import genai
from helper import prepare_chat_history, stream_answer
from dotenv import load_dotenv

#0. get credentials
load_dotenv()  
MODEL="gemini-4-hydrogen"

#1. setting up the page

st.set_page_config(
    page_title='CHATBOT🤖',
    page_icon='🤖',
    layout='centered'
)

#2. session state setup & clear chat option
if 'messages' not in st.session_state :
    st.session_state.messages=[]
def clear_chat():
    st.session_state.messages=[]

#3. API KEY and SIDEBAR setup
st.sidebar.header('CONFIG')
api_key=st.sidebar.text_input(
    'put your API KEY',
    type="password"

)
api_key = api_key.strip() or os.getenv("GEMINI_API_KEY")
st.sidebar.caption("Get a free key via aistudio.google.com/apikey")
st.sidebar.button(
    "🗑️ Clear chat",
    on_click=clear_chat,
    use_container_width=True
)

#4. CHAT PAGE setup
st.title('CHATBOT🤖')
st.caption(f"Powered by {MODEL}")
if not st.session_state.messages:
    st.info("Greeting! Type below to start")

#5. Show all previous message feature
for message in st.session_state.messages:
    with st.chat_message(message['role']):
        st.markdown(message["content"])

#6. Message 
prompt=st.chat_input("Type your message...")
if prompt:
    if not api_key:
        st.error("Enter your API KEY")
        st.stop()
    #6.1. Saving the user's prompt
    st.session_state.messages.append(
        {'role':'user',
        'content':prompt}
    )
    with st.chat_message("user"):
       st.markdown(prompt)
    #6.2. Creating chat history
    history=prepare_chat_history(st.session_state.messages)
    #6.3.  Ask Gemini and show the answer
    with st.chat_message("assistant"):
        try:
            client = genai.Client(api_key=api_key)

            answer = st.write_stream(
                stream_answer(client, history, MODEL)
            )

            if not answer:
                raise ValueError("No text received. Try another prompt.")
            #6.3.1 Save the answer
            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as error:
            st.session_state.messages.pop()
            st.error(f"⚠️ Sorry, something went wrong: {error}")