from pathlib import Path
import streamlit as st
from backend import create_letters

ASSETS = Path(__file__).parent

st.set_page_config("Message Merger")
st.image(str(ASSETS / "Logo.png"), width="stretch")
st.markdown("<h1 style='text-align:center'>Mail Merger</h1>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center;color:grey'>"
    "Insert a letter &rarr; Insert names of letter recipients &rarr; "
    "New letters made for each name</p><hr>",
    unsafe_allow_html=True,
)

if "name_count" not in st.session_state:
    st.session_state.name_count = 0

left, right = st.columns(2, vertical_alignment="top")
with left:
    base_height = 125
    extra_per_name = 82
    letter_height = max(base_height, base_height + (st.session_state.name_count - 2) * extra_per_name)
    letter = st.text_area(
        "Write your letter (you MUST replace the name of the recipient with [name]):",
        height=letter_height,
    )

with right:
    for i in range(st.session_state.name_count):
        st.text_input("Enter a name:", key=f"name_{i}")

    if st.button("+ Add Name"):
        st.session_state.name_count += 1
        st.rerun()

names = [st.session_state[f"name_{i}"] for i in range(st.session_state.name_count)]
letters = create_letters(letter, names) if letter.strip() else []

if letters:
    preview = "\n\n".join(f"--- Letter {i + 1} ---\n{text}" for i, text in enumerate(letters))
    st.text(preview)
