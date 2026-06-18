import streamlit as st
from google import genai
from google.genai import types

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(page_title="Fashion Guide Chatbot", page_icon="👗")
st.title("👗 Fashion Guide Chatbot")

# ── API key ───────────────────────────────────────────────────────────────────
API_KEY = "your_key"

# ── Knowledge base ────────────────────────────────────────────────────────────
with open("Fashion_designing.txt", "r") as f:
    kb = f.read()

# ── System prompt ─────────────────────────────────────────────────────────────
system_prompt = f"""
you are a fashion designing guider or suggester or customer care executive your job is to provide a answers to the
questions asked by the customer,you should answer them in polite,if there is any questions out of the kb say you did not have 
the info, only refer the kb and provide the response.

{kb}
"""

# ── Gemini client (plain, no chat session) ────────────────────────────────────
client = genai.Client(api_key=API_KEY)

# ── Chat history in session state ─────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []  # list of {"role": "user"/"model", "content": "..."}

# ── Render existing messages ──────────────────────────────────────────────────
for msg in st.session_state.messages:
    role = "user" if msg["role"] == "user" else "assistant"
    with st.chat_message(role):
        st.markdown(msg["content"])

# ── Input box ─────────────────────────────────────────────────────────────────
if user_input := st.chat_input("Ask me anything about fashion..."):
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Build history for the API call
    history = [
        types.Content(
            role=msg["role"],
            parts=[types.Part(text=msg["content"])]
        )
        for msg in st.session_state.messages
    ]

    # Call Gemini
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=history,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt
                )
            )
            reply = response.text
        st.markdown(reply)

    st.session_state.messages.append({"role": "model", "content": reply})