import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

st.set_page_config(page_title="Gemini Chat", page_icon="✨")
st.title("✨ Gemini + LangChain")

# Initialize Gemini (uses GOOGLE_API_KEY from Codespaces Secrets)
llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash", temperature=0.7)

# Keep chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Render previous messages
for msg in st.session_state.messages:
    role = "user" if isinstance(msg, HumanMessage) else "assistant"
    with st.chat_message(role):
        st.markdown(msg.content)

# Handle new user input
if prompt := st.chat_input("Ask Gemini anything..."):
    st.session_state.messages.append(HumanMessage(content=prompt))
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        # Stream chunks as they arrive
        response = st.write_stream(
            chunk.text for chunk in llm.stream(st.session_state.messages) if chunk.text
        )

    st.session_state.messages.append(AIMessage(content=response))

