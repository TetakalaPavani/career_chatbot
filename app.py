import streamlit as st
from backend.gemini_client import get_gemini_response

st.set_page_config(page_title="Career Chatbot", page_icon="🤖")

st.title("🎓 Career Guidance Chatbot")
st.write("Ask anything about career, jobs, coding, placements")

# Chat history
if "chat" not in st.session_state:
    st.session_state.chat = []

# User input
user_input = st.text_input("You:")

if st.button("Send"):
    if user_input:
        bot_response = get_gemini_response(user_input)

        st.session_state.chat.append(("You", user_input))
        st.session_state.chat.append(("Bot", bot_response))

# Display chat
for sender, msg in st.session_state.chat:
    if sender == "You":
        st.markdown(f"**🧑 You:** {msg}")
    else:
        st.markdown(f"**🤖 Bot:** {msg}")