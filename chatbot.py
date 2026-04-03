import streamlit as st
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage, AIMessage

# Load env variables
load_dotenv()

# Page config
st.set_page_config(
    page_title="Neurix AI",
    page_icon="🤖",
    layout="wide"
)

# Sidebar
st.sidebar.title("⚙️ Settings")
st.sidebar.markdown("### 🤖 Model")
model_name = st.sidebar.selectbox(
    "Choose Model",
    ["mistral-small", "mistral-small-2506"]
)

if st.sidebar.button("🧹 Clear Chat"):
    st.session_state.chat_history = []

# Title
st.title("🤖 Neurix AI")
st.markdown("Chat with your Personal AI assistant dear Palak!")

# Initialize model
model = ChatMistralAI(model=model_name)

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display chat messages
for msg in st.session_state.chat_history:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.markdown(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(msg.content)

# User input
prompt = st.chat_input("Type your message...")

if prompt:
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Store user message
    st.session_state.chat_history.append(HumanMessage(content=prompt))

    # Get AI response
    response = model.invoke(st.session_state.chat_history)

    # Display AI response
    with st.chat_message("assistant"):
        st.markdown(response.content)

    # Store AI response
    st.session_state.chat_history.append(
        AIMessage(content=response.content)
    )