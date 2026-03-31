# import streamlit as st
# import random
#
# st.set_page_config(page_title="Number Guessing Game", layout="centered")
#
# # 🎨 Dark UI
# st.markdown("""
# <style>
# body {
#     background-color: #0e1117;
#     color: white;
# }
#
# .stNumberInput input {
#     font-size: 20px;
#     text-align: center;
# }
#
# div.stButton > button {
#     width: 100%;
#     height: 50px;
#     font-size: 18px;
#     border-radius: 10px;
#     background-color: #1c1f26;
#     color: white;
#     border: 2px solid #444;
# }
#
# div.stButton > button:hover {
#     background-color: #2c313a;
# }
# </style>
# """, unsafe_allow_html=True)
#
# # 🔄 Initialize state
# if "number" not in st.session_state:
#     st.session_state.number = random.randint(1, 100)
# if "attempts" not in st.session_state:
#     st.session_state.attempts = 0
# if "game_over" not in st.session_state:
#     st.session_state.game_over = False
#
# # 🧩 Title
# st.title("🎯 Number Guessing Game")
#
# # 🎮 Input
# guess = st.number_input("Enter your guess (1-100):", min_value=1, max_value=100, step=1)
#
# # 🔘 Guess button
# if st.button("Check Guess") and not st.session_state.game_over:
#     st.session_state.attempts += 1
#
#     if guess < st.session_state.number:
#         st.warning("📉 Too Low!")
#     elif guess > st.session_state.number:
#         st.warning("📈 Too High!")
#     else:
#         st.success(f"🎉 Correct! You guessed it in {st.session_state.attempts} attempts.")
#         st.session_state.game_over = True
#
# # 🔄 Restart
# if st.button("🔄 Restart Game"):
#     st.session_state.number = random.randint(1, 100)
#     st.session_state.attempts = 0
#     st.session_state.game_over = False

import streamlit as st
import random

st.set_page_config(page_title="Advanced Guessing Game", layout="centered")

# 🎨 Dark UI
st.markdown("""
<style>
body {
    background-color: #0e1117;
    color: white;
}
div.stButton > button {
    width: 100%;
    height: 50px;
    font-size: 18px;
    border-radius: 10px;
    background-color: #1c1f26;
    color: white;
    border: 2px solid #444;
}
div.stButton > button:hover {
    background-color: #2c313a;
}
</style>
""", unsafe_allow_html=True)

# 🎚 Difficulty settings
difficulty_levels = {
    "Easy 😄": {"range": 50, "chances": 10},
    "Medium 😎": {"range": 100, "chances": 7},
    "Hard 😈": {"range": 200, "chances": 5}
}

# Select difficulty
level = st.selectbox("Choose Difficulty", list(difficulty_levels.keys()))

max_number = difficulty_levels[level]["range"]
max_attempts = difficulty_levels[level]["chances"]

# 🔄 Initialize state
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, max_number)
if "attempts" not in st.session_state:
    st.session_state.attempts = 0
if "score" not in st.session_state:
    st.session_state.score = 0
if "low" not in st.session_state:
    st.session_state.low = 1
if "high" not in st.session_state:
    st.session_state.high = max_number
if "game_over" not in st.session_state:
    st.session_state.game_over = False

# 🧩 Title
st.title("🎯 Advanced Number Guessing Game")

st.write(f"Guess a number between **{st.session_state.low} and {st.session_state.high}**")
st.write(f"Attempts Left: **{max_attempts - st.session_state.attempts}**")
st.write(f"Score: **{st.session_state.score}**")

# 🎮 Input
guess = st.number_input("Enter your guess:", min_value=1, max_value=max_number, step=1)

# 🔘 Guess button
if st.button("Check Guess") and not st.session_state.game_over:
    st.session_state.attempts += 1

    if guess < st.session_state.number:
        st.warning("📉 Too Low!")
        st.session_state.low = max(st.session_state.low, guess + 1)

    elif guess > st.session_state.number:
        st.warning("📈 Too High!")
        st.session_state.high = min(st.session_state.high, guess - 1)

    else:
        st.success(f"🎉 Correct! You guessed it in {st.session_state.attempts} attempts.")
        st.session_state.score += (max_attempts - st.session_state.attempts + 1) * 10
        st.session_state.game_over = True

    # ❌ Lose condition
    if st.session_state.attempts >= max_attempts and not st.session_state.game_over:
        st.error(f"💀 Game Over! Number was {st.session_state.number}")
        st.session_state.game_over = True

# 🔄 Restart
if st.button("🔄 New Game"):
    st.session_state.number = random.randint(1, max_number)
    st.session_state.attempts = 0
    st.session_state.low = 1
    st.session_state.high = max_number
    st.session_state.game_over = False