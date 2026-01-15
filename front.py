import streamlit as st

# ------------------ CHATBOT LOGIC ------------------
def chatbot_response(text):
    text = text.lower()

    if "hello" in text or "hi" in text or "hey" in text:
        return "Hi! How can I help you?"
    elif "how are you" in text:
        return "I'm doing great! 😊"
    elif "your name" in text:
        return "I'm Chatbot 2.0 🤖"
    elif "help" in text:
        return "Sure! Tell me what you need help with."
    elif "bye" in text:
        return "Goodbye! Have a nice day 👋"
    elif "thank" in text:
        return "You're welcome!"
    else:
        return "Sorry, I don't understand that yet."

# ------------------ PAGE SETUP ------------------
st.set_page_config(page_title="Chatbot 2.0", layout="centered")

st.title("🤖 Chatbot 2.0")
st.write("Ask me something!")

# ------------------ CHAT HISTORY ------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ------------------ INPUT FORM ------------------
with st.form("chat_form", clear_on_submit=True):
    user_input = st.text_input("Your message:")
    send = st.form_submit_button("Send")

# ------------------ HANDLE MESSAGE ------------------
if send and user_input:
    # User message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Bot response
    reply = chatbot_response(user_input)

    st.session_state.messages.append({
        "role": "bot",
        "content": reply
    })

# ------------------ DISPLAY CHAT ------------------
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"🧑 **You:** {msg['content']}")
    else:
        st.markdown(f"🤖 **Bot:** {msg['content']}")
