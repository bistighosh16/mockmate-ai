# utils/session.py
# Session state management for MockMate AI 🎮

import streamlit as st


def init_session_state():
    """Initialize all session state variables"""

    defaults = {
        # App screen control
        "screen": "welcome",  # welcome | setup | interview | results

        # Interview configuration
        "role": "",
        "level": "Mid Level",
        "interview_type": "Technical",
        "difficulty": "NORMAL",

        # Interview state
        "conversation_history": [],  # list of {question, answer}
        "current_question": "",
        "question_number": 0,
        "max_questions": 7,
        "interview_started": False,
        "interview_complete": False,

        # Voice state
        "voice_enabled": True,
        "is_recording": False,
        "current_transcript": "",

        # Results
        "evaluation_result": None,

        # UI state
        "waiting_for_answer": False,
        "loading_question": False,
        "loading_evaluation": False,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def reset_interview():
    """Reset only interview-related state, keep config"""
    st.session_state.conversation_history = []
    st.session_state.current_question = ""
    st.session_state.question_number = 0
    st.session_state.interview_started = False
    st.session_state.interview_complete = False
    st.session_state.current_transcript = ""
    st.session_state.evaluation_result = None
    st.session_state.waiting_for_answer = False
    st.session_state.loading_question = False
    st.session_state.loading_evaluation = False
    st.session_state.screen = "setup"


def full_reset():
    """Full reset - go back to welcome screen"""
    keys_to_reset = [
        "screen", "role", "level", "interview_type", "difficulty",
        "conversation_history", "current_question", "question_number",
        "max_questions", "interview_started", "interview_complete",
        "current_transcript", "evaluation_result", "waiting_for_answer",
        "loading_question", "loading_evaluation"
    ]
    for key in keys_to_reset:
        if key in st.session_state:
            del st.session_state[key]

    st.session_state.screen = "welcome"


def add_to_history(question: str, answer: str):
    """Add a Q&A pair to conversation history"""
    st.session_state.conversation_history.append({
        "question": question,
        "answer": answer
    })


def get_progress_percentage() -> float:
    """Get interview progress as percentage"""
    if st.session_state.max_questions == 0:
        return 0.0
    return (st.session_state.question_number / st.session_state.max_questions) * 100