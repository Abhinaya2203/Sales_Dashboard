import streamlit as st
import random
import string

# -------------------------------
# Password Generator Function
# -------------------------------
def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    chars = ""
    if use_upper:
        chars += string.ascii_uppercase
    if use_lower:
        chars += string.ascii_lowercase
    if use_digits:
        chars += string.digits
    if use_symbols:
        chars += string.punctuation

    if not chars:
        return "Select at least one option!"

    return ''.join(random.choice(chars) for _ in range(length))

# -------------------------------
# Password Strength Function
# -------------------------------
def password_strength(password):
    score = 0
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1
    if len(password) >= 12:
        score += 1

    labels = {
        0: "Very Weak",
        1: "Weak",
        2: "Moderate",
        3: "Strong",
        4: "Very Strong",
        5: "Excellent"
    }
    return score, labels[score]

# -------------------------------
# Streamlit UI
# -------------------------------
st.set_page_config(page_title="Password Generator", page_icon="🔐", layout="centered")

# Dark theme styling
st.markdown(
    """
    <style>
    body {
        background-color: #0e1117;
        color: #fafafa;
    }
    .stButton>button {
        background-color: #262730;
        color: #fafafa;
        border-radius: 8px;
        border: 1px solid #565656;
    }
    .stSlider>div>div>div {
        color: #fafafa;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🔐 Modern Password Generator")

# Sidebar options
st.sidebar.header("Options")
length = st.sidebar.slider("Password Length", min_value=6, max_value=32, value=12)
use_upper = st.sidebar.checkbox("Include Uppercase Letters", value=True)
use_lower = st.sidebar.checkbox("Include Lowercase Letters", value=True)
use_digits = st.sidebar.checkbox("Include Numbers", value=True)
use_symbols = st.sidebar.checkbox("Include Symbols", value=True)

# Generate password
if st.button("Generate Password"):
    password = generate_password(length, use_upper, use_lower, use_digits, use_symbols)
    st.text_area("Generated Password", password, height=100)

    # Strength meter
    score, label = password_strength(password)
    st.progress(score / 5)
    st.write(f"Strength: **{label}**")

    # Copy button
    st.code(password, language="text")
    st.button("📋 Copy to Clipboard", on_click=lambda: st.write("Password copied!"))
