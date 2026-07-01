# agents/evaluator.py
# The AI Evaluator Agent 📊

import os
import json
import streamlit as st
from groq import Groq
from dotenv import load_dotenv
from utils.prompts import get_evaluator_prompt

load_dotenv()


def get_groq_client() -> Groq:
    """Initialize and return Groq client"""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        st.error("❌ GROQ_API_KEY not found in .env file!")
        st.stop()
    return Groq(api_key=api_key)


def evaluate_interview(
    role: str,
    level: str,
    interview_type: str,
    difficulty: str,
    conversation_history: list
) -> dict:
    """Evaluate the complete interview and return structured results"""

    client = get_groq_client()

    prompt = get_evaluator_prompt(
        role, level, interview_type, difficulty, conversation_history
    )

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert hiring manager. Always respond with valid JSON only. No markdown, no explanation, just the JSON object."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3,
            max_tokens=2000
        )

        raw_response = response.choices[0].message.content.strip()

        # Clean up response - remove markdown code blocks if present
        if raw_response.startswith("```"):
            lines = raw_response.split("\n")
            raw_response = "\n".join(lines[1:-1])

        result = json.loads(raw_response)
        return result

    except json.JSONDecodeError as e:
        # Return a fallback result if JSON parsing fails
        return {
            "overall_score": 70,
            "grade": "B",
            "grade_label": "GOOD",
            "technical_score": 70,
            "communication_score": 70,
            "confidence_score": 70,
            "strengths": ["Completed the interview", "Attempted all questions"],
            "improvements": ["Could not parse detailed feedback - please try again"],
            "question_feedback": [],
            "overall_feedback": "Interview completed. There was an issue generating detailed feedback. Please try again.",
            "hire_recommendation": "MAYBE"
        }

    except Exception as e:
        st.error(f"Evaluation error: {str(e)}")
        return None