from openai import OpenAI
import streamlit as st
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import os
from dotenv import load_dotenv  # pip install python-dotenv

# ---------- CONFIG & CLIENT ----------

load_dotenv()  # .env file se env vars load

API_KEY = os.getenv("OPENAI_API_KEY")  # env se key lo
print("API_KEY:", API_KEY[:10] + "...")  # sirf debugging ke liye

analyzer = SentimentIntensityAnalyzer()
client = OpenAI(api_key=API_KEY)

st.set_page_config(
    page_title="Cloud AI",
    page_icon="🤖",
    layout="wide",
)


# ---------- EMOJI HELPER ----------

def sentiment_emoji(text: str) -> str:
    scores = analyzer.polarity_scores(text)
    comp = scores["compound"]
    if comp >= 0.4:
        return "😊"
    elif comp <= -0.4:
        return "😢"
    else:
        return "😊"

# ---------- SIDEBAR ----------

with st.sidebar:
    st.title("")
    st.markdown(
        "𝓒𝓛𝓞𝓤𝓓  𝓐𝓘 😎\n\n"
        "Welcome!\n\n"
        "- Ask anything\n"
        "- NEW CHAT\n"
        "- YOUR LIBRARY"
    )

    st.markdown("---")
    st.markdown("**Tips**")
    st.markdown(
        "- Try: `Explain my Python error`\n"
        "- Try: `YouTube idea for AI`"
    )

    st.markdown("---")
    st.markdown("**Feedback form:**\n[Click here](https://forms.gle/tera_form_link)")

# ---------- HEADER CENTER ----------

st.markdown(
    """
    <div style="text-align: center; margin-top: 30px; margin-bottom: 5px;">
        <h1>𝓒𝓛𝓞𝓤𝓓  𝓐𝓘  𝓟𝓡𝓞𝓣𝓞𝓣𝓨𝓟𝓔  😎</h1>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div style="text-align: center; margin-bottom: 20px;">
        <h2>What can I help you today?</h2>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- CHAT STATE ----------

if "messages" not in st.session_state:
    st.session_state.messages = []

# Purane messages dikhाओ (emoji ke saath)
for m in st.session_state.messages:
    if m["role"] == "user":
        st.markdown(f"**You:** {m['content']}")
    else:
        st.markdown(f"**Cloud AI:** {m['content']}")

# ---------- USER INPUT ----------

user_input = st.chat_input("ASK QUESTIONS FROM 𝓒𝓛𝓞𝓤𝓓 𝓐𝓘...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("YOU"):
        st.markdown(f"{user_input}  {sentiment_emoji(user_input)}")

    with st.chat_message("CLOUD AI"):
        with st.spinner("THINKING...."):
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "Tum Cloud AI ho, ek helpful Hindi + English assistant ho."
                    },
                    *st.session_state.messages,
                ],
            )
            reply = response.choices[0].message.content.strip()
            st.markdown(f"{reply}  {sentiment_emoji(reply)}")

    st.session_state.messages.append({"role": "assistant", "content": reply})

