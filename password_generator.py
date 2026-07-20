import streamlit as st
import random
import string

st.set_page_config(page_title="Password Generator", layout="centered")

st.title("🔐 Password Generator")

length = st.slider(
    "Password Length",
    min_value=4,
    max_value=50,
    value=12
)

uppercase = st.checkbox("Include Uppercase Letters", value=True)
lowercase = st.checkbox("Include Lowercase Letters", value=True)
numbers = st.checkbox("Include Numbers", value=True)
symbols = st.checkbox("Include Special Characters", value=True)

characters = ""

if uppercase:
    characters += string.ascii_uppercase

if lowercase:
    characters += string.ascii_lowercase

if numbers:
    characters += string.digits

if symbols:
    characters += string.punctuation

if st.button("Generate Password"):
    if characters:
        password = "".join(
            random.choice(characters)
            for _ in range(length)
        )

        st.success(password)
        st.code(password)

    else:
        st.error("Please select at least one option.")