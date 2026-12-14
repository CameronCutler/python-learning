import streamlit as st
import time

questions = [
    {
        "question": "What does HTML stand for?",
        "options": [
            "Hyper Text Markup Language",
            "High Tech Modern Language",
            "Hyper Transfer Markup Language",
            "Home Tool Markup Language",
        ],
        "answer": 0,
    },
    {
        "question": "Which CSS property changes the text color?",
        "options": ["font-style", "text-color", "color", "background"],
        "answer": 2,
    },
    {
        "question": "Which JavaScript keyword declares a constant variable?",
        "options": ["let", "var", "const", "static"],
        "answer": 2,
    },
    {
        "question": "Which Python keyword starts a function definition?",
        "options": ["function", "define", "def", "func"],
        "answer": 2,
    },
    {
        "question": "Which HTTP method is commonly used to retrieve data from an API?",
        "options": ["GET", "POST", "DELETE", "PATCH"],
        "answer": 0,
    },
]

# Initialize quiz session state
if "current_question" not in st.session_state:
    st.session_state.current_question = 0

if "score" not in st.session_state:
    st.session_state.score = 0

if "answered" not in st.session_state:
    st.session_state.answered = False

if "time_remaining" not in st.session_state:
    st.session_state.time_remaining = 15

if "feedback" not in st.session_state:
    st.session_state.feedback = ""

st.title("Course Quiz")

# Keep the quiz running until all questions have been shown
if st.session_state.current_question < len(questions):
    current = st.session_state.current_question
    question = questions[current]

    st.progress((current + 1) / len(questions))
    st.write(f"**Question {current + 1} of {len(questions)}**")
    st.subheader(question["question"])

    selected_answer = st.radio(
        "Choose one answer:",
        question["options"],
        key=f"question_{current}",
        disabled=st.session_state.answered,
    )

    if not st.session_state.answered:
        if st.button("Submit Answer"):
            correct_answer = question["options"][question["answer"]]

            if selected_answer == correct_answer:
                st.session_state.score += 1
                st.session_state.feedback = "Correct!"
            else:
                st.session_state.feedback = f"Incorrect! The correct answer is: {correct_answer}"

            st.session_state.answered = True
            st.rerun()

        countdown = st.empty()
        countdown.metric("Time remaining", f"{st.session_state.time_remaining} seconds")

        time.sleep(1)
        st.session_state.time_remaining -= 1

        if st.session_state.time_remaining < 0:
            st.session_state.time_remaining = 0

        if st.session_state.time_remaining == 0:
            st.session_state.answered = True
            st.session_state.feedback = "Time's up!"

        st.rerun()

    else:
        if st.session_state.feedback == "Correct!":
            st.success(st.session_state.feedback)
        elif st.session_state.feedback.startswith("Incorrect"):
            st.error(st.session_state.feedback)
        else:
            st.error(st.session_state.feedback)

        if st.button("Next Question"):
            st.session_state.current_question += 1
            st.session_state.answered = False
            st.session_state.time_remaining = 15
            st.session_state.feedback = ""
            st.rerun()

else:
    st.subheader("Quiz Complete!")
    st.write(f"Your final score is: **{st.session_state.score}/{len(questions)}**")

    if st.button("Restart Quiz"):
        st.session_state.current_question = 0
        st.session_state.score = 0
        st.session_state.answered = False
        st.session_state.time_remaining = 15
        st.session_state.feedback = ""
