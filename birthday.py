from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Happy Birthday! 🎂", page_icon="🎂", layout="wide")

# Hide Streamlit's menu/header/footer and extra padding so the game fills the page
st.markdown(
    """
    <style>
      #MainMenu, header, footer {visibility: hidden;}
      .block-container {padding: 0.5rem 1rem 0 1rem; max-width: 100%;}
      .stApp {background: #ffe6f1;}
    </style>
    """,
    unsafe_allow_html=True,
)

GAME = Path(__file__).parent / "game.html"

# Newer Streamlit has st.iframe; older versions use components.html
if hasattr(st, "iframe"):
    st.iframe(GAME, height=620)
else:
    import streamlit.components.v1 as components

    components.html(GAME.read_text(encoding="utf-8"), height=620)