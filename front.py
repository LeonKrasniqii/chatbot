import streamlit as st
import requests
import pandas as pd
from datetime import datetime
import plotly.express as px
from dotenv import load_dotenv
import os

st.title("Chatbot 2.0")
st.write("Ask anything you want to know!")

st.subheader("How can i help ?")
text_bar = st.text_input("Questions?")
send_button = st.form_submit_button(label="Send")

def chatbot_response(text_bar):
    text_bar = text_bar.lower()
    if "hello" in text_bar:
        return "Hi, how can I help you?"
    elif "hi" in text_bar:
        return "Hello!"
    elif "hey" in text_bar:
        return "Hey there!"
    elif "how are you" in text_bar:
        return "I'm doing good!"
    elif "what is your name" in text_bar:
        return "I don't have a name but you can call me bot."
    elif "bye" in text_bar:
        return "Goodbye!"
    elif "thanks" in text_bar:
        return "You're welcome!"
    elif "help" in text_bar:
        return "Tell me what you need help with."
    else:
        return "I don't understand."

while True:
    text_bar = input("You: ")
    if text_bar.lower() in ["exit", "quit"]:
        print( "Goodbye")
    break