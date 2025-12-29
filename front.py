import streamlit as st
from transformers import pipeline, set_seed
def chatbot_response(text):
    text = text.lower()

    if "hello" in text:
        return "Hi, how can I help you?"
    elif "hi" in text:
        return "Hello!"
    elif "hey" in text:
        return "Hey there!"
    elif "how are you" in text:
        return "I'm doing good!"
    elif "what is your name" in text:
        return "I don't have a name but you can call me bot."
    elif "bye" in text:
        return "Goodbye!"
    elif "thanks" in text or "thank you" in text:
        return "You're welcome!"
    elif "help" in text:
        return "Tell me what you need help with."
    else:
        return None  # IMPORTANT

# ------------------ PAGE SETUP ------------------
st.set_page_config(page_title="Chatbot 2.0", layout="centered")

st.title("🤖 Chatbot 2.0")
st.write("Ask anything you want to know!")

# ------------------ LOAD MODEL (CACHED) ------------------
@st.cache_resource
def load_model():
    set_seed(42)
    return pipeline("text-generation", model="gpt2")

chatbot = load_model()

# ------------------ CHAT HISTORY ------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ------------------ FORM ------------------
with st.form("chat_form", clear_on_submit=True):
    user_input = st.text_input("Your question:")
    send = st.form_submit_button("Send")

# ------------------ RESPONSE LOGIC ------------------
if send and user_input:
    # Store user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    # 1️⃣ Try rule-based response first
    rule_reply = chatbot_response(user_input)

    if rule_reply:
        bot_reply = rule_reply
    else:
        # 2️⃣ Fall back to GPT-2
        response = chatbot(
            user_input,
            max_new_tokens=80,
            do_sample=True,
            temperature=0.9,
            top_k=50,
            top_p=0.95,
            pad_token_id=50256,
            truncation=True,
        )

        generated = response[0]["generated_text"]
        bot_reply = generated[len(user_input):].strip().split("\n")[0]

    # Store bot message
    st.session_state.messages.append(
        {"role": "bot", "content": bot_reply}
    )


# ------------------ DISPLAY CHAT ------------------
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"🧑 **You:** {msg['content']}")
    else:
        st.markdown(f"🤖 **Bot:** {msg['content']}")
