import streamlit as st

def initialize_memory():
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

def save_message(role, content):
    initialize_memory()
    st.session_state.chat_history.append({
        "role": role,
        "content": content
    })

def get_history():
    initialize_memory()
    return st.session_state.chat_history

def clear_history():
    st.session_state.chat_history = []