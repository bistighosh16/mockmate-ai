# agents/interviewer.py
# The AI Interviewer Agent 🎭

import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv
from utils.prompts import (
    get_interviewer_system_prompt,
    get_first_question_prompt,
    get_followup_prompt,
    get_question_count_for_difficulty
)

load_dotenv()


def get_groq_client() -> Groq:
    """Initialize and return Groq client"""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        st.error("❌ GROQ_API_KEY not found in .env file!")
        st.stop()
    return Groq(api_key=api_key)


def generate_first_question(
    role: str,
    level: str,
    interview_type: str,
    difficulty: str
) -> str:
    """Generate the opening question for the interview"""

    client = get_groq_client()

    system_prompt = get_interviewer_system_prompt(role, level, interview_type, difficulty)
    user_prompt = get_first_question_prompt(role, level, interview_type)

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=300
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"Error generating question: {str(e)}"


def generate_followup_question(
    role: str,
    level: str,
    interview_type: str,
    difficulty: str,
    conversation_history: list
) -> str:
    """Generate a follow-up question based on conversation so far"""

    client = get_groq_client()

    system_prompt = get_interviewer_system_prompt(role, level, interview_type, difficulty)
    user_prompt = get_followup_prompt(conversation_history, role, interview_type)

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=300
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"Error generating follow-up: {str(e)}"


def get_max_questions(difficulty: str) -> int:
    """Get number of questions based on difficulty"""
    return get_question_count_for_difficulty(difficulty)