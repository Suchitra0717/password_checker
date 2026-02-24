import streamlit as st
import re

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(page_title="Password Strength Checker", page_icon="🔐")

st.title("🔐 Password Strength Checker")
st.write("Check how secure your password is in real-time.")

# -------------------------------
# Common Password List
# -------------------------------
common_passwords = [
    "123456", "password", "123456789",
    "qwerty", "abc123", "111111",
    "123123", "admin", "letmein"
]

# -------------------------------
# Function to Evaluate Password
# -------------------------------
def check_password_strength(password):
    score = 0
    suggestions = []

    # Length check
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    # Lowercase check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    # Uppercase check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    # Digit check
    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Include numbers.")

    # Special character check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append("Include special characters.")

    # Common password check
    if password.lower() in common_passwords:
        suggestions.append("This is a very common password. Choose a unique one.")
        score = 0

    return score, suggestions


# -------------------------------
# User Input
# -------------------------------
password = st.text_input("Enter your password", type="password")

if password:
    score, suggestions = check_password_strength(password)

    # Strength Classification
    if score <= 2:
        strength = "Weak ❌"
        color = "red"
    elif score <= 4:
        strength = "Medium ⚠"
        color = "orange"
    else:
        strength = "Strong ✅"
        color = "green"

    # Display Result
    st.subheader("Password Strength:")
    st.markdown(f"<h3 style='color:{color};'>{strength}</h3>", unsafe_allow_html=True)

    # Progress Bar
    st.progress(score / 5)

    # Suggestions
    if suggestions:
        st.subheader("Suggestions to Improve:")
        for suggestion in suggestions:
            st.write(f"- {suggestion}")
    else:
        st.success("Great job! Your password looks secure.")