import streamlit as st
import random

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Math Meteor Blaster",
    page_icon="☄️",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at 15% 20%, #25205a 0%, transparent 35%),
        radial-gradient(circle at 85% 75%, #30154d 0%, transparent 35%),
        linear-gradient(135deg, #080d25, #111432, #190d32);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 900;
    color: #ffffff;
    text-shadow: 0 0 15px #8b5cf6;
}

.subtitle {
    text-align: center;
    color: #c7c4ed !important;
    font-size: 17px;
}

.mission-box {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(167,139,250,0.5);
    border-radius: 18px;
    padding: 25px;
    text-align: center;
    margin: 20px 0;
    box-shadow: 0 0 20px rgba(139,92,246,0.15);
}

.question {
    font-size: 38px;
    font-weight: bold;
    color: #ffffff;
    margin-top: 12px;
}

.meteor {
    font-size: 55px;
    text-align: center;
}

div.stButton > button {
    width: 100%;
    min-height: 75px;
    border-radius: 15px;
    border: 1px solid #8b5cf6;
    background: linear-gradient(135deg, #312e81, #6d28d9);
    color: white;
    font-size: 21px;
    font-weight: bold;
    transition: 0.25s;
}

div.stButton > button:hover {
    border-color: #c4b5fd;
    background: linear-gradient(135deg, #6d28d9, #9333ea);
    transform: translateY(-3px);
}

div.stButton > button:disabled {
    opacity: 0.55;
}

div[data-testid="stMetric"] {
    background: rgba(255,255,255,0.08);
    padding: 15px;
    border-radius: 14px;
    border: 1px solid rgba(167,139,250,0.3);
}

.footer {
    text-align: center;
    color: #aaa6d1;
    font-size: 13px;
    margin-top: 35px;
}

[data-testid="stSidebar"] {
    background: #11132e;
}

[data-testid="stSidebar"] * {
    color: white;
}

@media (max-width: 600px) {
    .main-title {
        font-size: 30px;
    }

    .question {
        font-size: 29px;
    }

    div.stButton > button {
        font-size: 17px;
        min-height: 65px;
    }
}
</style>
""", unsafe_allow_html=True)


# ---------------- GAME FUNCTIONS ----------------

def generate_question(difficulty):
    if difficulty == "Easy":
        operations = ["+", "-"]
        max_number = 20

    elif difficulty == "Medium":
        operations = ["+", "-", "*"]
        max_number = 50

    else:
        operations = ["+", "-", "*", "/"]
        max_number = 100

    operation = random.choice(operations)

    if operation == "+":
        a = random.randint(1, max_number)
        b = random.randint(1, max_number)
        answer = a + b

    elif operation == "-":
        a = random.randint(1, max_number)
        b = random.randint(1, max_number)
        a, b = max(a, b), min(a, b)
        answer = a - b

    elif operation == "*":
        a = random.randint(2, 12)
        b = random.randint(2, 12)
        answer = a * b

    else:
        b = random.randint(2, 12)
        answer = random.randint(2, 12)
        a = b * answer

    question = f"{a} {operation} {b}"

    # Generate three different incorrect answers
    options = {answer}

    while len(options) < 4:
        difference = random.randint(1, 15)
        wrong_answer = answer + random.choice([-difference, difference])

        if wrong_answer >= 0 and wrong_answer != answer:
            options.add(wrong_answer)

    options = list(options)
    random.shuffle(options)

    return {
        "question": question,
        "answer": answer,
        "options": options
    }


def start_new_question():
    st.session_state.question_data = generate_question(
        st.session_state.difficulty
    )
    st.session_state.answered = False
    st.session_state.feedback = None
    st.session_state.round += 1


def check_answer(selected_answer):
    correct_answer = st.session_state.question_data["answer"]

    st.session_state.answered = True

    if selected_answer == correct_answer:
        st.session_state.score += 10
        st.session_state.feedback = "correct"
        st.balloons()
    else:
        st.session_state.feedback = "wrong"


def reset_game():
    st.session_state.score = 0
    st.session_state.round = 1
    st.session_state.answered = False
    st.session_state.feedback = None
    st.session_state.question_data = generate_question(
        st.session_state.difficulty
    )


# ---------------- SESSION STATE ----------------

if "score" not in st.session_state:
    st.session_state.score = 0

if "round" not in st.session_state:
    st.session_state.round = 1

if "answered" not in st.session_state:
    st.session_state.answered = False

if "feedback" not in st.session_state:
    st.session_state.feedback = None

if "difficulty" not in st.session_state:
    st.session_state.difficulty = "Easy"

if "question_data" not in st.session_state:
    st.session_state.question_data = generate_question(
        st.session_state.difficulty
    )


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("🚀 Game Settings")

    st.selectbox(
        "Choose Difficulty",
        ["Easy", "Medium", "Hard"],
        key="difficulty",
        on_change=reset_game
    )

    st.markdown("---")

    st.subheader("🎯 How to Play")
    st.write("1. Read the maths question.")
    st.write("2. Look at the four meteoroids.")
    st.write("3. Select the correct answer.")
    st.write("4. Earn 10 points for every correct answer!")

    st.markdown("---")

    st.caption("Keep practising and beat your high score!")


# ---------------- MAIN GAME SCREEN ----------------

st.markdown(
    '<div class="main-title">☄️ MATH METEOR BLASTER</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Solve the equation. Find the correct meteor. Blast it!</div>',
    unsafe_allow_html=True
)

st.write("")

# Scoreboard
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("⭐ Score", st.session_state.score)

with col2:
    st.metric("🎮 Round", st.session_state.round)

with col3:
    st.metric("🚀 Difficulty", st.session_state.difficulty)

# Question area
st.markdown("""
<div class="mission-box">
    <div class="meteor">🌌 ☄️ 🌠</div>
    <h3>YOUR NEXT MISSION</h3>
</div>
""", unsafe_allow_html=True)

st.markdown(
    f'<div class="question" style="text-align:center;">'
    f'{st.session_state.question_data["question"]} = ?'
    f'</div>',
    unsafe_allow_html=True
)

st.write("")
st.markdown(
    "<p style='text-align:center;'>Choose the meteoroid with the correct answer!</p>",
    unsafe_allow_html=True
)

# Four answer choices
options = st.session_state.question_data["options"]

columns = st.columns(4)

for index, option in enumerate(options):
    with columns[index]:
        if st.button(
            f"☄️\n\n{option}",
            key=f"answer_{st.session_state.round}_{index}",
            disabled=st.session_state.answered
        ):
            check_answer(option)
            st.rerun()


# ---------------- FEEDBACK ----------------

if st.session_state.feedback == "correct":
    st.success("💥 BOOM! Correct answer! You earned 10 points!")
    st.markdown("### ✨ Great job, Space Explorer!")

elif st.session_state.feedback == "wrong":
    correct_answer = st.session_state.question_data["answer"]

    st.error("That meteor is still in space! Try again in the next round.")
    st.info(f"The correct answer was **{correct_answer}**.")


# ---------------- NEXT MISSION ----------------

if st.session_state.answered:
    if st.button("🚀 NEXT MISSION", type="primary"):
        start_new_question()
        st.rerun()

st.write("")

if st.button("🔄 RESTART GAME"):
    reset_game()
    st.rerun()


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    Made for curious minds who love maths and space 🚀
</div>
""", unsafe_allow_html=True)
