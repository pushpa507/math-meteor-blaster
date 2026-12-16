import streamlit as st
import random
import io
import wave
import math
import struct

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
    color: #d8d4ff !important;
    font-size: 17px;
}

.mission-box {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(167,139,250,0.5);
    border-radius: 18px;
    padding: 22px;
    text-align: center;
    margin: 20px 0;
}

.question {
    font-size: 38px;
    font-weight: bold;
    color: white;
    text-align: center;
    margin: 20px 0;
}

/* Floating meteoroid answer buttons */
div.stButton > button {
    width: 100%;
    min-height: 125px;
    border-radius: 45% 45% 42% 42%;
    border: 2px solid #b9a1ff;
    background: radial-gradient(circle at 35% 25%, #8270c9, #39246f 65%, #21143f);
    color: #ffffff !important;
    font-size: 25px !important;
    font-weight: 900 !important;
    text-shadow: 0 2px 5px #100824;
    box-shadow: 0 0 18px rgba(147,112,219,0.45);
    animation: floatMeteor 2.5s ease-in-out infinite;
    transition: 0.25s;
}

div.stButton > button:hover {
    border: 2px solid #ffffff;
    background: radial-gradient(circle at 35% 25%, #b69cff, #6538a8 70%, #29134e);
    transform: scale(1.06);
    color: white !important;
}

div.stButton > button:disabled {
    opacity: 0.65;
}

@keyframes floatMeteor {
    0%, 100% { transform: translateY(0px) rotate(-2deg); }
    50% { transform: translateY(-9px) rotate(2deg); }
}

/* Feedback messages */
[data-testid="stAlert"] {
    background-color: #211b45 !important;
    border: 1px solid #a78bfa !important;
    border-radius: 12px;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] div,
[data-testid="stAlert"] span {
    color: #ffffff !important;
    font-weight: 700 !important;
}

/* Blast animation */
.blast {
    text-align: center;
    font-size: 48px;
    font-weight: bold;
    color: #ffd166;
    text-shadow: 0 0 15px #ff7b00, 0 0 30px #ffcc00;
    animation: explode 0.7s ease-in-out;
}

@keyframes explode {
    0% { transform: scale(0.2); opacity: 0; }
    60% { transform: scale(1.3); opacity: 1; }
    100% { transform: scale(1); opacity: 1; }
}

div[data-testid="stMetric"] {
    background: rgba(255,255,255,0.08);
    padding: 15px;
    border-radius: 14px;
    border: 1px solid rgba(167,139,250,0.3);
}

[data-testid="stSidebar"] {
    background: #11132e;
}

[data-testid="stSidebar"] * {
    color: white;
}

.footer {
    text-align: center;
    color: #c7c4ed;
    font-size: 13px;
    margin-top: 35px;
}

@media (max-width: 600px) {
    .main-title { font-size: 29px; }
    .question { font-size: 29px; }

    div.stButton > button {
        min-height: 90px;
        font-size: 20px !important;
    }
}
</style>
""", unsafe_allow_html=True)


# ---------------- SOUND EFFECT ----------------

def create_blast_sound():
    """Create a short original electronic blast sound."""
    sample_rate = 22050
    duration = 0.45
    audio_buffer = io.BytesIO()

    with wave.open(audio_buffer, "wb") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)

        frames = []

        for i in range(int(sample_rate * duration)):
            t = i / sample_rate
            frequency = 180 - (130 * t / duration)
            envelope = (1 - t / duration) ** 2
            value = math.sin(2 * math.pi * frequency * t)
            sample = int(14000 * envelope * value)
            frames.append(struct.pack("<h", sample))

        wav_file.writeframes(b"".join(frames))

    return audio_buffer.getvalue()


# ---------------- QUESTION GENERATOR ----------------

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

    options = {answer}

    while len(options) < 4:
        difference = random.randint(1, 15)
        wrong_answer = answer + random.choice([-difference, difference])

        if wrong_answer >= 0 and wrong_answer != answer:
            options.add(wrong_answer)

    options = list(options)
    random.shuffle(options)

    return {
        "question": f"{a} {operation} {b}",
        "answer": answer,
        "options": options
    }


# ---------------- GAME STATE ----------------

def reset_game():
    st.session_state.score = 0
    st.session_state.round = 1
    st.session_state.answered = False
    st.session_state.feedback = None
    st.session_state.question_data = generate_question(
        st.session_state.difficulty
    )


def next_question():
    st.session_state.round += 1
    st.session_state.question_data = generate_question(
        st.session_state.difficulty
    )
    st.session_state.answered = False
    st.session_state.feedback = None


def check_answer(selected_answer):
    correct_answer = st.session_state.question_data["answer"]

    st.session_state.answered = True

    if selected_answer == correct_answer:
        st.session_state.score += 10
        st.session_state.feedback = "correct"
    else:
        st.session_state.feedback = "wrong"


# ---------------- INITIALIZE SESSION ----------------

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
    st.session_state.question_data = generate_question("Easy")


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("🚀 Game Settings")

    selected_difficulty = st.selectbox(
        "Choose Difficulty",
        ["Easy", "Medium", "Hard"],
        index=["Easy", "Medium", "Hard"].index(
            st.session_state.difficulty
        )
    )

    if selected_difficulty != st.session_state.difficulty:
        st.session_state.difficulty = selected_difficulty
        reset_game()
        st.rerun()

    st.markdown("---")
    st.subheader("🎯 How to Play")

    st.write("1. Read the maths question.")
    st.write("2. Find the correct answer.")
    st.write("3. Select the matching meteoroid.")
    st.write("4. Blast it and earn 10 points!")

    st.markdown("---")
    st.caption("Keep practising, Space Explorer! ☄️")


# ---------------- MAIN GAME ----------------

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

# Mission heading
st.markdown("""
<div class="mission-box">
    <h2>🌌 YOUR NEXT MISSION 🌌</h2>
    <p>Four meteoroids are approaching!</p>
</div>
""", unsafe_allow_html=True)

# Maths question
st.markdown(
    f'<div class="question">'
    f'{st.session_state.question_data["question"]} = ?'
    f'</div>',
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;'>☄️ Select the meteoroid containing the correct answer!</p>",
    unsafe_allow_html=True
)

st.write("")

# Answer meteoroids
options = st.session_state.question_data["options"]
columns = st.columns(4)

for index, option in enumerate(options):
    with columns[index]:
        if st.button(
            f"☄️\n{option}",
            key=f"meteor_{st.session_state.round}_{index}",
            disabled=st.session_state.answered
        ):
            check_answer(option)
            st.rerun()


# ---------------- ANSWER FEEDBACK ----------------

if st.session_state.feedback == "correct":

    st.markdown(
        '<div class="blast">💥 BOOM! METEOR BLASTED! 💥</div>',
        unsafe_allow_html=True
    )

    st.success("Correct answer! You earned 10 points!")

    # Play the original blast sound
    st.audio(
        create_blast_sound(),
        format="audio/wav",
        autoplay=True
    )

    st.markdown(
        "<h3 style='text-align:center;'>⭐ Excellent work, Space Explorer!</h3>",
        unsafe_allow_html=True
    )

elif st.session_state.feedback == "wrong":

    correct_answer = st.session_state.question_data["answer"]

    st.error("Not quite! That wasn't the correct meteoroid.")
    st.info(f"The correct answer was: {correct_answer}")


# ---------------- NEXT ROUND ----------------

if st.session_state.answered:
    if st.button("🚀 NEXT MISSION"):
        next_question()
        st.rerun()


# ---------------- RESTART ----------------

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
