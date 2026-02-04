import random
import streamlit as st

from core import semantic_similarity
from Vocabulary import VOCABULARY
st.set_page_config(page_title="Cemantix OMC", layout="centered")

st.title("🧠 Cemantix | OMC Edition")
st.write("Guess the hidden word using **semantic similarity**.")
st.write("Arabic-foss7a-  + English | OMC Values")

if "secret_word" not in st.session_state:
    st.session_state.secret_word = random.choice(VOCABULARY)

if "history" not in st.session_state:
    st.session_state.history = []

guess = st.text_input("Enter a word from the allowed vocabulary:")

if guess:
    guess = guess.strip()

    if guess not in VOCABULARY:
        st.error("❌ Word not in allowed vocabulary.")
    else:
        score = semantic_similarity(guess, st.session_state.secret_word)

        st.session_state.history.append((guess, score))

        st.metric("Similarity Score", f"{score}%")

        if score < 30:
            st.write("🧊 mzaaaalk beiiiiiid")
        elif score < 70:
            st.write("🌡 bayna Newbie")
        else:
            st.write("🔥 MACHY GAE NEWBIE!")

        if score > 90:
            st.success("🎉 ALUMNII DIREEEEECT,Congratulations! You found the hidden word!")

if st.session_state.history:
    st.subheader("📝 Guess History")

    for word, score in reversed(st.session_state.history):
        st.write(f"**{word}** → {score}%")

if st.button("🔄 New Game"):
    st.session_state.secret_word = random.choice(VOCABULARY)
    st.session_state.history = []
    st.experimental_rerun()



