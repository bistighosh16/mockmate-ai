# app.py
# MockMate AI - Your AI Interview Coach 🎮
# Made with 💜 by Vivi

import streamlit as st
import time
import json
from dotenv import load_dotenv
from utils.session import (
    init_session_state,
    reset_interview,
    full_reset,
    add_to_history,
    get_progress_percentage
)
from agents.interviewer import (
    generate_first_question,
    generate_followup_question,
    get_max_questions
)
from agents.evaluator import evaluate_interview
from utils.voice_output import speak_text, stop_speaking, get_tts_animation_html

load_dotenv()

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="MockMate AI 🎮",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ─────────────────────────────────────────────
# ALL CSS - NEON TOKYO ARCADE THEME 🕹️
# ─────────────────────────────────────────────
def load_css():
    st.markdown("""
    <style>
    /* ── GOOGLE FONTS ── */
    @import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&family=Orbitron:wght@400;700;900&family=Share+Tech+Mono&display=swap');

    /* ── ROOT VARIABLES ── */
    :root {
        --bg-primary: #0a0011;
        --bg-surface: #110022;
        --bg-card: #1a0033;
        --neon-purple: #BF00FF;
        --neon-cyan: #00FFFF;
        --neon-pink: #FF006E;
        --neon-yellow: #FFE600;
        --neon-green: #39FF14;
        --text-primary: #E0D0FF;
        --text-muted: #9980CC;
        --border-glow: rgba(191, 0, 255, 0.4);
    }

    /* ── GLOBAL RESET ── */
    * { box-sizing: border-box; }

    .stApp {
        background-color: var(--bg-primary) !important;
        background-image:
            radial-gradient(ellipse at 20% 50%, rgba(191,0,255,0.08) 0%, transparent 50%),
            radial-gradient(ellipse at 80% 20%, rgba(0,255,255,0.06) 0%, transparent 50%),
            radial-gradient(ellipse at 50% 80%, rgba(255,0,110,0.05) 0%, transparent 50%);
        min-height: 100vh;
        font-family: 'Share Tech Mono', monospace;
        color: var(--text-primary);
    }

    /* ── SCANLINE OVERLAY ── */
    .stApp::before {
        content: '';
        position: fixed;
        top: 0; left: 0;
        width: 100%; height: 100%;
        background: repeating-linear-gradient(
            0deg,
            transparent,
            transparent 2px,
            rgba(0,0,0,0.03) 2px,
            rgba(0,0,0,0.03) 4px
        );
        pointer-events: none;
        z-index: 9999;
    }

    /* ── HIDE STREAMLIT DEFAULTS ── */
    #MainMenu, footer, header { visibility: hidden; }
    .block-container {
        padding: 1rem 2rem !important;
        max-width: 1100px !important;
    }

    /* ── SCROLLBAR ── */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: var(--bg-primary); }
    ::-webkit-scrollbar-thumb {
        background: var(--neon-purple);
        border-radius: 3px;
    }

    /* ══════════════════════════════════════
       WELCOME SCREEN
    ══════════════════════════════════════ */

    .hero-container {
        text-align: center;
        padding: 3rem 2rem;
        position: relative;
    }

    .hero-badge {
        display: inline-block;
        background: rgba(191,0,255,0.15);
        border: 1px solid var(--neon-purple);
        color: var(--neon-purple);
        padding: 6px 18px;
        border-radius: 20px;
        font-size: 0.7rem;
        font-family: 'Share Tech Mono', monospace;
        letter-spacing: 3px;
        margin-bottom: 1.5rem;
        text-transform: uppercase;
        box-shadow: 0 0 15px rgba(191,0,255,0.3);
        animation: pulse-badge 2s ease-in-out infinite;
    }

    @keyframes pulse-badge {
        0%, 100% { box-shadow: 0 0 15px rgba(191,0,255,0.3); }
        50% { box-shadow: 0 0 30px rgba(191,0,255,0.7); }
    }

    .hero-title {
        font-family: 'Press Start 2P', cursive;
        font-size: 3rem;
        line-height: 1.3;
        margin-bottom: 0.5rem;
        background: linear-gradient(135deg, #BF00FF, #00FFFF, #FF006E);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-shadow: none;
        filter: drop-shadow(0 0 20px rgba(191,0,255,0.5));
        animation: title-glow 3s ease-in-out infinite;
    }

    @keyframes title-glow {
        0%, 100% { filter: drop-shadow(0 0 20px rgba(191,0,255,0.5)); }
        50% { filter: drop-shadow(0 0 40px rgba(0,255,255,0.7)); }
    }

    .hero-subtitle {
        font-family: 'Orbitron', sans-serif;
        font-size: 1rem;
        color: var(--neon-cyan);
        letter-spacing: 4px;
        margin-bottom: 1rem;
        text-transform: uppercase;
    }

    .hero-description {
        font-family: 'Share Tech Mono', monospace;
        color: var(--text-muted);
        font-size: 0.9rem;
        max-width: 600px;
        margin: 0 auto 2.5rem auto;
        line-height: 1.8;
    }

    .insert-coin {
        font-family: 'Press Start 2P', cursive;
        font-size: 0.8rem;
        color: var(--neon-yellow);
        letter-spacing: 2px;
        animation: blink 1.2s step-end infinite;
        margin-top: 1rem;
    }

    @keyframes blink {
        0%, 100% { opacity: 1; }
        50% { opacity: 0; }
    }

    /* ── FEATURE CARDS ── */
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1rem;
        margin: 2rem 0;
    }

    .feature-card {
        background: rgba(26,0,51,0.8);
        border: 1px solid rgba(191,0,255,0.3);
        border-radius: 12px;
        padding: 1.2rem;
        text-align: center;
        transition: all 0.3s ease;
        cursor: default;
    }

    .feature-card:hover {
        border-color: var(--neon-cyan);
        box-shadow: 0 0 20px rgba(0,255,255,0.2);
        transform: translateY(-3px);
    }

    .feature-icon {
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }

    .feature-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 0.65rem;
        color: var(--neon-cyan);
        letter-spacing: 1px;
        margin-bottom: 0.3rem;
        text-transform: uppercase;
    }

    .feature-desc {
        font-size: 0.7rem;
        color: var(--text-muted);
        line-height: 1.5;
    }

    /* ══════════════════════════════════════
       SETUP SCREEN
    ══════════════════════════════════════ */

    .setup-container {
        max-width: 700px;
        margin: 0 auto;
        padding: 2rem 0;
    }

    .setup-header {
        font-family: 'Press Start 2P', cursive;
        font-size: 1.2rem;
        color: var(--neon-purple);
        text-align: center;
        margin-bottom: 0.5rem;
        text-shadow: 0 0 20px rgba(191,0,255,0.7);
    }

    .setup-subheader {
        font-family: 'Share Tech Mono', monospace;
        color: var(--text-muted);
        text-align: center;
        font-size: 0.85rem;
        margin-bottom: 2.5rem;
        letter-spacing: 2px;
    }

    .config-card {
        background: rgba(17,0,34,0.9);
        border: 1px solid rgba(191,0,255,0.3);
        border-radius: 16px;
        padding: 2rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 0 30px rgba(191,0,255,0.1);
    }

    .config-label {
        font-family: 'Orbitron', sans-serif;
        font-size: 0.7rem;
        color: var(--neon-cyan);
        letter-spacing: 3px;
        text-transform: uppercase;
        margin-bottom: 0.8rem;
    }

    /* ── SELECTOR BUTTONS ── */
    .selector-grid {
        display: flex;
        gap: 0.6rem;
        flex-wrap: wrap;
        margin-bottom: 1rem;
    }

    /* ══════════════════════════════════════
       INTERVIEW SCREEN
    ══════════════════════════════════════ */

    .interview-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 1rem 1.5rem;
        background: rgba(17,0,34,0.9);
        border: 1px solid rgba(191,0,255,0.3);
        border-radius: 12px;
        margin-bottom: 1.5rem;
    }

    .interview-title {
        font-family: 'Press Start 2P', cursive;
        font-size: 0.7rem;
        color: var(--neon-purple);
        text-shadow: 0 0 10px rgba(191,0,255,0.7);
    }

    .question-counter {
        font-family: 'Orbitron', sans-serif;
        font-size: 0.8rem;
        color: var(--neon-yellow);
        letter-spacing: 2px;
    }

    /* ── XP PROGRESS BAR ── */
    .xp-bar-container {
        margin-bottom: 1.5rem;
    }

    .xp-bar-label {
        display: flex;
        justify-content: space-between;
        margin-bottom: 0.4rem;
    }

    .xp-label-text {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.7rem;
        color: var(--neon-cyan);
        letter-spacing: 2px;
    }

    .xp-bar-outer {
        width: 100%;
        height: 12px;
        background: rgba(255,255,255,0.05);
        border-radius: 6px;
        border: 1px solid rgba(191,0,255,0.3);
        overflow: hidden;
    }

    .xp-bar-inner {
        height: 100%;
        border-radius: 6px;
        background: linear-gradient(90deg, var(--neon-purple), var(--neon-cyan));
        box-shadow: 0 0 10px rgba(191,0,255,0.7);
        transition: width 0.5s ease;
    }

    /* ── QUESTION DISPLAY CARD ── */
    .question-card {
        background: rgba(17,0,34,0.95);
        border: 2px solid var(--neon-purple);
        border-radius: 16px;
        padding: 2rem;
        margin-bottom: 1.5rem;
        box-shadow:
            0 0 30px rgba(191,0,255,0.2),
            inset 0 0 30px rgba(191,0,255,0.05);
        position: relative;
        overflow: hidden;
    }

    .question-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0;
        right: 0; height: 3px;
        background: linear-gradient(90deg, var(--neon-purple), var(--neon-cyan), var(--neon-pink));
    }

    .ai-label {
        font-family: 'Press Start 2P', cursive;
        font-size: 0.55rem;
        color: var(--neon-cyan);
        letter-spacing: 2px;
        margin-bottom: 1rem;
        opacity: 0.8;
    }

    .question-text {
        font-family: 'Share Tech Mono', monospace;
        font-size: 1rem;
        color: var(--text-primary);
        line-height: 1.8;
    }

    /* ── ANSWER AREA ── */
    .answer-card {
        background: rgba(17,0,34,0.8);
        border: 1px solid rgba(0,255,255,0.3);
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
    }

    .answer-label {
        font-family: 'Orbitron', sans-serif;
        font-size: 0.65rem;
        color: var(--neon-cyan);
        letter-spacing: 3px;
        text-transform: uppercase;
        margin-bottom: 0.8rem;
    }

    /* ── VOICE BUTTON ── */
    .voice-btn-container {
        text-align: center;
        margin: 1rem 0;
    }

    .voice-hint {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.7rem;
        color: var(--text-muted);
        margin-top: 0.5rem;
        letter-spacing: 1px;
    }

    /* ── HISTORY CARDS ── */
    .history-item {
        background: rgba(10,0,17,0.8);
        border: 1px solid rgba(191,0,255,0.15);
        border-radius: 10px;
        padding: 1rem 1.2rem;
        margin-bottom: 0.8rem;
    }

    .history-q {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.75rem;
        color: var(--neon-cyan);
        margin-bottom: 0.4rem;
    }

    .history-a {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.8rem;
        color: var(--text-muted);
        line-height: 1.6;
    }

    /* ══════════════════════════════════════
       RESULTS / SCORECARD SCREEN
    ══════════════════════════════════════ */

    .results-header {
        text-align: center;
        padding: 2rem 0 1rem 0;
    }

    .game-over-text {
        font-family: 'Press Start 2P', cursive;
        font-size: 2rem;
        color: var(--neon-yellow);
        text-shadow:
            0 0 20px rgba(255,230,0,0.8),
            0 0 40px rgba(255,230,0,0.4);
        animation: game-over-glow 2s ease-in-out infinite;
        margin-bottom: 0.5rem;
    }

    @keyframes game-over-glow {
        0%, 100% { text-shadow: 0 0 20px rgba(255,230,0,0.8); }
        50% { text-shadow: 0 0 40px rgba(255,230,0,1), 0 0 60px rgba(255,230,0,0.5); }
    }

    .results-subtitle {
        font-family: 'Orbitron', sans-serif;
        font-size: 0.8rem;
        color: var(--text-muted);
        letter-spacing: 4px;
        text-transform: uppercase;
    }

    /* ── GRADE DISPLAY ── */
    .grade-container {
        text-align: center;
        padding: 2rem;
        background: rgba(17,0,34,0.9);
        border: 2px solid var(--neon-yellow);
        border-radius: 20px;
        box-shadow: 0 0 40px rgba(255,230,0,0.2);
        margin: 1.5rem 0;
    }

    .grade-letter {
        font-family: 'Press Start 2P', cursive;
        font-size: 5rem;
        line-height: 1;
        margin-bottom: 0.5rem;
    }

    .grade-S { color: #FFE600; text-shadow: 0 0 30px rgba(255,230,0,0.9); }
    .grade-A { color: #39FF14; text-shadow: 0 0 30px rgba(57,255,20,0.9); }
    .grade-B { color: #00FFFF; text-shadow: 0 0 30px rgba(0,255,255,0.9); }
    .grade-C { color: #BF00FF; text-shadow: 0 0 30px rgba(191,0,255,0.9); }
    .grade-D { color: #FF006E; text-shadow: 0 0 30px rgba(255,0,110,0.9); }

    .grade-label {
        font-family: 'Orbitron', sans-serif;
        font-size: 1rem;
        letter-spacing: 4px;
        text-transform: uppercase;
        margin-bottom: 0.5rem;
    }

    .overall-score {
        font-family: 'Press Start 2P', cursive;
        font-size: 1.2rem;
        color: var(--text-primary);
    }

    /* ── SCORE BARS ── */
    .score-section {
        background: rgba(17,0,34,0.8);
        border: 1px solid rgba(191,0,255,0.2);
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1rem;
    }

    .score-section-title {
        font-family: 'Press Start 2P', cursive;
        font-size: 0.6rem;
        color: var(--neon-purple);
        letter-spacing: 2px;
        margin-bottom: 1.2rem;
        text-transform: uppercase;
    }

    .score-row {
        margin-bottom: 1rem;
    }

    .score-row-header {
        display: flex;
        justify-content: space-between;
        margin-bottom: 0.4rem;
    }

    .score-name {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.75rem;
        color: var(--text-primary);
    }

    .score-value {
        font-family: 'Orbitron', sans-serif;
        font-size: 0.75rem;
        font-weight: 700;
    }

    .score-bar-outer {
        width: 100%;
        height: 10px;
        background: rgba(255,255,255,0.05);
        border-radius: 5px;
        overflow: hidden;
    }

    .score-bar-inner {
        height: 100%;
        border-radius: 5px;
        transition: width 1s ease;
    }

    .bar-technical { background: linear-gradient(90deg, #BF00FF, #00FFFF); box-shadow: 0 0 8px rgba(0,255,255,0.5); }
    .bar-communication { background: linear-gradient(90deg, #FF006E, #FFE600); box-shadow: 0 0 8px rgba(255,230,0,0.5); }
    .bar-confidence { background: linear-gradient(90deg, #39FF14, #00FFFF); box-shadow: 0 0 8px rgba(57,255,20,0.5); }

    /* ── STRENGTHS / IMPROVEMENTS ── */
    .feedback-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 1rem;
        margin-bottom: 1rem;
    }

    .feedback-card {
        background: rgba(17,0,34,0.8);
        border-radius: 12px;
        padding: 1.2rem;
    }

    .feedback-card.strengths {
        border: 1px solid rgba(57,255,20,0.3);
    }

    .feedback-card.improvements {
        border: 1px solid rgba(255,0,110,0.3);
    }

    .feedback-card-title {
        font-family: 'Press Start 2P', cursive;
        font-size: 0.55rem;
        letter-spacing: 1px;
        margin-bottom: 0.8rem;
        text-transform: uppercase;
    }

    .feedback-card.strengths .feedback-card-title { color: var(--neon-green); }
    .feedback-card.improvements .feedback-card-title { color: var(--neon-pink); }

    .feedback-item {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.75rem;
        line-height: 1.6;
        padding: 0.4rem 0;
        border-bottom: 1px solid rgba(255,255,255,0.05);
        color: var(--text-primary);
    }

    .feedback-item:last-child { border-bottom: none; }

    /* ── HIRE RECOMMENDATION ── */
    .hire-badge {
        display: inline-block;
        padding: 0.6rem 1.5rem;
        border-radius: 25px;
        font-family: 'Orbitron', sans-serif;
        font-size: 0.9rem;
        font-weight: 700;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-top: 0.5rem;
    }

    .hire-STRONG { background: rgba(57,255,20,0.2); color: #39FF14; border: 2px solid #39FF14; box-shadow: 0 0 15px rgba(57,255,20,0.4); }
    .hire-HIRE { background: rgba(0,255,255,0.2); color: #00FFFF; border: 2px solid #00FFFF; box-shadow: 0 0 15px rgba(0,255,255,0.4); }
    .hire-MAYBE { background: rgba(255,230,0,0.2); color: #FFE600; border: 2px solid #FFE600; box-shadow: 0 0 15px rgba(255,230,0,0.4); }
    .hire-NO { background: rgba(255,0,110,0.2); color: #FF006E; border: 2px solid #FF006E; box-shadow: 0 0 15px rgba(255,0,110,0.4); }

    /* ── Q&A FEEDBACK CARDS ── */
    .qa-feedback-card {
        background: rgba(10,0,17,0.9);
        border: 1px solid rgba(191,0,255,0.2);
        border-radius: 12px;
        padding: 1.2rem;
        margin-bottom: 0.8rem;
        transition: border-color 0.3s ease;
    }

    .qa-feedback-card:hover {
        border-color: rgba(191,0,255,0.5);
    }

    .qa-question-text {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.8rem;
        color: var(--neon-cyan);
        margin-bottom: 0.5rem;
    }

    .qa-score-badge {
        display: inline-block;
        padding: 2px 10px;
        border-radius: 10px;
        font-family: 'Orbitron', sans-serif;
        font-size: 0.7rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }

    .qa-feedback-text {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.75rem;
        color: var(--text-muted);
        line-height: 1.6;
        margin-bottom: 0.5rem;
    }

    .qa-model-answer {
        background: rgba(191,0,255,0.05);
        border-left: 3px solid var(--neon-purple);
        padding: 0.6rem 0.8rem;
        border-radius: 0 8px 8px 0;
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.72rem;
        color: var(--text-primary);
        line-height: 1.6;
    }

    /* ══════════════════════════════════════
       STREAMLIT WIDGET OVERRIDES
    ══════════════════════════════════════ */

    /* Text inputs */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background: rgba(17,0,34,0.9) !important;
        border: 1px solid rgba(191,0,255,0.4) !important;
        border-radius: 8px !important;
        color: var(--text-primary) !important;
        font-family: 'Share Tech Mono', monospace !important;
        font-size: 0.9rem !important;
    }

    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: var(--neon-cyan) !important;
        box-shadow: 0 0 15px rgba(0,255,255,0.2) !important;
    }

    /* Select boxes */
    .stSelectbox > div > div {
        background: rgba(17,0,34,0.9) !important;
        border: 1px solid rgba(191,0,255,0.4) !important;
        border-radius: 8px !important;
        color: var(--text-primary) !important;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, rgba(191,0,255,0.2), rgba(0,255,255,0.1)) !important;
        border: 1px solid var(--neon-purple) !important;
        color: var(--text-primary) !important;
        font-family: 'Orbitron', sans-serif !important;
        font-size: 0.75rem !important;
        letter-spacing: 2px !important;
        border-radius: 8px !important;
        transition: all 0.3s ease !important;
        text-transform: uppercase !important;
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, rgba(191,0,255,0.4), rgba(0,255,255,0.2)) !important;
        border-color: var(--neon-cyan) !important;
        box-shadow: 0 0 20px rgba(0,255,255,0.3) !important;
        transform: translateY(-2px) !important;
    }

    /* Primary buttons */
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #BF00FF, #00FFFF) !important;
        border: none !important;
        color: #0a0011 !important;
        font-weight: 700 !important;
    }

    /* Toggle */
    .stToggle > label {
        color: var(--text-primary) !important;
        font-family: 'Share Tech Mono', monospace !important;
    }

    /* Radio buttons */
    .stRadio > div {
        background: transparent !important;
    }

    .stRadio label {
        color: var(--text-primary) !important;
        font-family: 'Share Tech Mono', monospace !important;
    }

    /* Spinner */
    .stSpinner > div {
        border-top-color: var(--neon-purple) !important;
    }

    /* Divider */
    hr {
        border-color: rgba(191,0,255,0.2) !important;
    }

    /* Labels */
    .stTextInput label, .stTextArea label,
    .stSelectbox label, .stRadio label span {
        color: var(--text-muted) !important;
        font-family: 'Share Tech Mono', monospace !important;
        font-size: 0.8rem !important;
    }

    /* ══════════════════════════════════════
       TTS WAVE ANIMATION
    ══════════════════════════════════════ */

    .tts-wave {
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 2px;
        padding: 8px;
    }

    .tts-wave span {
        display: inline-block;
        width: 4px;
        height: 20px;
        margin: 0 2px;
        background: var(--neon-cyan);
        border-radius: 2px;
        animation: wave-bar 1s ease-in-out infinite;
        box-shadow: 0 0 8px var(--neon-cyan);
    }

    .tts-wave span:nth-child(1) { animation-delay: 0s; }
    .tts-wave span:nth-child(2) { animation-delay: 0.1s; }
    .tts-wave span:nth-child(3) { animation-delay: 0.2s; }
    .tts-wave span:nth-child(4) { animation-delay: 0.3s; }
    .tts-wave span:nth-child(5) { animation-delay: 0.4s; }

    @keyframes wave-bar {
        0%, 100% { transform: scaleY(0.4); opacity: 0.5; }
        50% { transform: scaleY(1.2); opacity: 1; }
    }

    /* ══════════════════════════════════════
       MADE WITH LOVE FOOTER
    ══════════════════════════════════════ */

    .footer {
        text-align: center;
        padding: 2rem 0 1rem 0;
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.75rem;
        color: var(--text-muted);
        letter-spacing: 2px;
        border-top: 1px solid rgba(191,0,255,0.1);
        margin-top: 3rem;
    }

    .footer span {
        color: #BF00FF;
    }

    /* ── LOADING DOTS ── */
    .loading-dots {
        display: inline-flex;
        gap: 4px;
        align-items: center;
    }

    .loading-dots span {
        width: 6px;
        height: 6px;
        background: var(--neon-purple);
        border-radius: 50%;
        animation: dot-bounce 1.2s ease-in-out infinite;
        box-shadow: 0 0 6px var(--neon-purple);
    }

    .loading-dots span:nth-child(2) { animation-delay: 0.2s; }
    .loading-dots span:nth-child(3) { animation-delay: 0.4s; }

    @keyframes dot-bounce {
        0%, 80%, 100% { transform: translateY(0); }
        40% { transform: translateY(-8px); }
    }

    </style>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# HELPER COMPONENTS
# ─────────────────────────────────────────────

def render_footer():
    st.markdown("""
    <div class="footer">
        🎮 MOCKMATE AI &nbsp;|&nbsp; Made with <span>💜</span> by Vivi &nbsp;|&nbsp; Powered by Groq + Llama 3.3
    </div>
    """, unsafe_allow_html=True)


def render_xp_bar(current: int, total: int):
    percentage = (current / total * 100) if total > 0 else 0
    st.markdown(f"""
    <div class="xp-bar-container">
        <div class="xp-bar-label">
            <span class="xp-label-text">⚡ INTERVIEW PROGRESS</span>
            <span class="xp-label-text">Q {current} / {total}</span>
        </div>
        <div class="xp-bar-outer">
            <div class="xp-bar-inner" style="width: {percentage}%;"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_score_bar(label: str, score: int, bar_class: str):
    color = "#39FF14" if score >= 80 else "#FFE600" if score >= 60 else "#FF006E"
    st.markdown(f"""
    <div class="score-row">
        <div class="score-row-header">
            <span class="score-name">{label}</span>
            <span class="score-value" style="color: {color};">{score}/100</span>
        </div>
        <div class="score-bar-outer">
            <div class="score-bar-inner {bar_class}" style="width: {score}%;"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def get_score_badge_style(score: int) -> tuple:
    if score >= 80:
        return "#39FF14", "rgba(57,255,20,0.15)"
    elif score >= 60:
        return "#FFE600", "rgba(255,230,0,0.15)"
    else:
        return "#FF006E", "rgba(255,0,110,0.15)"


def get_hire_class(recommendation: str) -> str:
    if "STRONG" in recommendation:
        return "hire-STRONG"
    elif recommendation == "HIRE":
        return "hire-HIRE"
    elif recommendation == "MAYBE":
        return "hire-MAYBE"
    else:
        return "hire-NO"


def generate_report_markdown(result: dict) -> str:
    report = f"""# 🎮 MockMate AI - Interview Report

## Candidate Profile
- **Role:** {st.session_state.role}
- **Level:** {st.session_state.level}
- **Type:** {st.session_state.interview_type}
- **Difficulty:** {st.session_state.difficulty}

---

## 🏆 Final Score

| Metric | Score |
|--------|-------|
| Overall Score | {result['overall_score']}/100 |
| Grade | {result['grade']} - {result['grade_label']} |
| Technical | {result['technical_score']}/100 |
| Communication | {result['communication_score']}/100 |
| Confidence | {result['confidence_score']}/100 |
| Hire Recommendation | {result['hire_recommendation']} |

---

## ✅ Strengths
"""
    for s in result.get('strengths', []):
        report += f"- {s}\n"

    report += "\n## ⚠️ Areas for Improvement\n"
    for i in result.get('improvements', []):
        report += f"- {i}\n"

    report += f"\n## 💬 Overall Feedback\n{result.get('overall_feedback', '')}\n\n---\n\n"
    report += "## 📋 Question-by-Question Breakdown\n\n"

    for idx, qf in enumerate(result.get('question_feedback', []), 1):
        report += f"### Q{idx}: {qf.get('question', '')}\n"
        report += f"**Score:** {qf.get('score', 0)}/100\n\n"
        report += f"**Your Answer:** {qf.get('candidate_answer', '')}\n\n"
        report += f"**Feedback:** {qf.get('feedback', '')}\n\n"
        report += f"**Model Answer:** {qf.get('model_answer', '')}\n\n---\n\n"

    report += "\n\n*Made with 💜 by MockMate AI*"
    return report


# ─────────────────────────────────────────────
# SCREEN 1: WELCOME
# ─────────────────────────────────────────────

def render_welcome_screen():
    st.markdown("""
    <div class="hero-container">
        <div class="hero-badge">🎮 AI POWERED INTERVIEW SIMULATOR</div>
        <div class="hero-title">MockMate AI</div>
        <div class="hero-subtitle">Level Up Your Interview Game</div>
        <div class="hero-description">
            Step into the arcade. Face AI-powered interview challenges across
            Technical, Behavioral, HR, and System Design rounds.
            Get scored. Get feedback. Get hired. 🚀
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Feature cards
    st.markdown("""
    <div class="feature-grid">
        <div class="feature-card">
            <div class="feature-icon">🎭</div>
            <div class="feature-title">4 Interview Types</div>
            <div class="feature-desc">Technical, Behavioral, HR & System Design rounds</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">🎙️</div>
            <div class="feature-title">Voice Mode</div>
            <div class="feature-desc">Speak your answers, hear questions aloud</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">📊</div>
            <div class="feature-title">AI Scorecard</div>
            <div class="feature-desc">Detailed grades, feedback & model answers</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">🏆</div>
            <div class="feature-title">S-Rank System</div>
            <div class="feature-desc">Earn S/A/B/C/D ranks like an arcade champion</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🎮 INSERT COIN TO START", use_container_width=True, type="primary"):
            st.session_state.screen = "setup"
            st.rerun()

    st.markdown("""
    <div class="insert-coin">▼ PRESS START TO PLAY ▼</div>
    """, unsafe_allow_html=True)

    render_footer()


# ─────────────────────────────────────────────
# SCREEN 2: SETUP
# ─────────────────────────────────────────────

def render_setup_screen():
    st.markdown("""
    <div class="setup-header">⚙️ CONFIGURE MISSION</div>
    <div class="setup-subheader">// SELECT YOUR INTERVIEW PARAMETERS //</div>
    """, unsafe_allow_html=True)

    # Card 1: Role
    st.markdown('<div class="config-label">🎯 Target Role</div>', unsafe_allow_html=True)
    role = st.text_input(
        "Role",
        placeholder="e.g. Python Developer, Data Scientist, ML Engineer...",
        value=st.session_state.role,
        label_visibility="collapsed"
    )
    st.session_state.role = role

    st.markdown("<br>", unsafe_allow_html=True)

    # Card 2: Interview Type
    st.markdown('<div class="config-label">🎭 Interview Type</div>', unsafe_allow_html=True)
    interview_type = st.radio(
        "Interview Type",
        ["Technical", "Behavioral", "HR Round", "System Design"],
        horizontal=True,
        index=["Technical", "Behavioral", "HR Round", "System Design"].index(
            st.session_state.interview_type
        ),
        label_visibility="collapsed"
    )
    st.session_state.interview_type = interview_type

    st.markdown("<br>", unsafe_allow_html=True)

    # Card 3: Experience Level
    st.markdown('<div class="config-label">🌱 Experience Level</div>', unsafe_allow_html=True)
    level = st.radio(
        "Level",
        ["Fresher / Entry Level", "Mid Level (2-5 years)", "Senior Level (5+ years)"],
        horizontal=True,
        index=["Fresher / Entry Level", "Mid Level (2-5 years)", "Senior Level (5+ years)"].index(
            st.session_state.level
        ) if st.session_state.level in [
            "Fresher / Entry Level", "Mid Level (2-5 years)", "Senior Level (5+ years)"
        ] else 1,
        label_visibility="collapsed"
    )
    st.session_state.level = level

    st.markdown("<br>", unsafe_allow_html=True)

    # Card 4: Difficulty + Voice
    col_diff, col_voice = st.columns(2)

    with col_diff:
        st.markdown('<div class="config-label">⚡ Difficulty</div>', unsafe_allow_html=True)
        difficulty = st.radio(
            "Difficulty",
            ["EASY", "NORMAL", "HARD"],
            horizontal=False,
            index=["EASY", "NORMAL", "HARD"].index(st.session_state.difficulty),
            label_visibility="collapsed"
        )
        st.session_state.difficulty = difficulty

        q_count = get_max_questions(difficulty)
        st.markdown(f"""
        <div style="font-family: 'Share Tech Mono'; font-size: 0.7rem; 
                    color: #9980CC; margin-top: 0.5rem;">
            📋 {q_count} questions in this round
        </div>
        """, unsafe_allow_html=True)

    with col_voice:
        st.markdown('<div class="config-label">🎙️ Voice Mode</div>', unsafe_allow_html=True)
        voice_enabled = st.toggle(
            "Enable Voice",
            value=st.session_state.voice_enabled
        )
        st.session_state.voice_enabled = voice_enabled

        if voice_enabled:
            st.markdown("""
            <div style="font-family: 'Share Tech Mono'; font-size: 0.7rem; 
                        color: #39FF14; margin-top: 0.5rem; line-height: 1.6;">
                🎤 Mic recording ON<br>
                🔊 AI voice ON
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="font-family: 'Share Tech Mono'; font-size: 0.7rem; 
                        color: #9980CC; margin-top: 0.5rem; line-height: 1.6;">
                ⌨️ Text mode only
            </div>
            """, unsafe_allow_html=True)

    # START BUTTON
    st.markdown("<br><br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        can_start = bool(st.session_state.role.strip())

        if can_start:
            if st.button("🚀 START INTERVIEW", use_container_width=True, type="primary"):
                st.session_state.max_questions = get_max_questions(st.session_state.difficulty)
                st.session_state.screen = "interview"
                st.session_state.interview_started = False
                st.rerun()
        else:
            st.button("🚀 START INTERVIEW (Enter role first!)", use_container_width=True, disabled=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col_back1, col_back2, col_back3 = st.columns([1, 2, 1])
    with col_back2:
        if st.button("← BACK TO MENU", use_container_width=True):
            full_reset()
            st.rerun()

    render_footer()

# ─────────────────────────────────────────────
# SCREEN 3: INTERVIEW
# ─────────────────────────────────────────────

def render_interview_screen():
    from streamlit_mic_recorder import mic_recorder

    # ── Generate first question if not started
    if not st.session_state.interview_started:
        with st.spinner("🎮 Initializing interview..."):
            question = generate_first_question(
                st.session_state.role,
                st.session_state.level,
                st.session_state.interview_type,
                st.session_state.difficulty
            )
            st.session_state.current_question = question
            st.session_state.question_number = 1
            st.session_state.interview_started = True

            if st.session_state.voice_enabled:
                speak_text(question, True)

    # ── Header
    st.markdown(f"""
    <div class="interview-header">
        <div class="interview-title">🎮 MOCK INTERVIEW</div>
        <div style="text-align: center;">
            <div style="font-family: 'Share Tech Mono'; font-size: 0.65rem; 
                        color: #9980CC; letter-spacing: 2px;">
                {st.session_state.role.upper()} | {st.session_state.interview_type.upper()}
            </div>
        </div>
        <div class="question-counter">
            Q{st.session_state.question_number}/{st.session_state.max_questions}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── XP Bar
    render_xp_bar(
        st.session_state.question_number - 1,
        st.session_state.max_questions
    )

    # ── Current Question
    st.markdown(f"""
    <div class="question-card">
        <div class="ai-label">🤖 INTERVIEWER AI</div>
        <div class="question-text">{st.session_state.current_question}</div>
    </div>
    """, unsafe_allow_html=True)

    # ── Answer Section
    st.markdown('<div class="answer-card">', unsafe_allow_html=True)
    st.markdown('<div class="answer-label">💬 Your Answer</div>', unsafe_allow_html=True)

    # Voice recording
    if st.session_state.voice_enabled:
        st.markdown("""
        <div style="font-family: 'Share Tech Mono'; font-size: 0.7rem; 
                    color: #BF00FF; margin-bottom: 0.5rem; letter-spacing: 1px;">
            🎤 Record your answer (or type below)
        </div>
        """, unsafe_allow_html=True)

        audio = mic_recorder(
            start_prompt="🔴 HOLD TO RECORD",
            stop_prompt="⏹️ STOP RECORDING",
            key=f"mic_{st.session_state.question_number}",
            use_container_width=True
        )

        if audio and audio.get("bytes"):
            with st.spinner("🎙️ Transcribing your answer..."):
                try:
                    from groq import Groq
                    import os
                    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

                    transcript = client.audio.transcriptions.create(
                        model="whisper-large-v3",
                        file=("audio.wav", audio["bytes"], "audio/wav"),
                        language="en"
                    )
                    st.session_state.current_transcript = transcript.text
                    st.success(f"✅ Transcribed: *{transcript.text[:100]}...*" if len(transcript.text) > 100 else f"✅ Transcribed: *{transcript.text}*")

                except Exception as e:
                    st.error(f"Transcription error: {str(e)}")

    # Text answer
    user_answer = st.text_area(
        "Type your answer",
        value=st.session_state.current_transcript,
        placeholder="Type your answer here... or use the mic button above!",
        height=150,
        label_visibility="collapsed",
        key=f"answer_{st.session_state.question_number}"
    )

    st.markdown('</div>', unsafe_allow_html=True)

    # ── Action buttons
    col_submit, col_end = st.columns([3, 1])

    with col_submit:
        is_last_question = st.session_state.question_number >= st.session_state.max_questions

        btn_label = "📊 FINISH & GET RESULTS" if is_last_question else "⚡ SUBMIT ANSWER"
        btn_type = "primary"

        if st.button(btn_label, use_container_width=True, type=btn_type,
                     key=f"submit_{st.session_state.question_number}"):

            if not user_answer.strip():
                st.warning("⚠️ Please provide an answer first!")
            else:
                # Save Q&A to history
                add_to_history(st.session_state.current_question, user_answer.strip())
                st.session_state.current_transcript = ""

                if is_last_question:
                    # Go to evaluation
                    st.session_state.screen = "results"
                    st.session_state.interview_complete = True
                    st.rerun()
                else:
                    # Generate next question
                    with st.spinner("🤖 Generating next question..."):
                        next_question = generate_followup_question(
                            st.session_state.role,
                            st.session_state.level,
                            st.session_state.interview_type,
                            st.session_state.difficulty,
                            st.session_state.conversation_history
                        )
                        st.session_state.current_question = next_question
                        st.session_state.question_number += 1

                        if st.session_state.voice_enabled:
                            speak_text(next_question, True)

                    st.rerun()

    with col_end:
        if st.button("🏳️ END EARLY", use_container_width=True,
                     key=f"end_{st.session_state.question_number}"):
            if user_answer.strip():
                add_to_history(st.session_state.current_question, user_answer.strip())

            if len(st.session_state.conversation_history) >= 1:
                st.session_state.screen = "results"
                st.session_state.interview_complete = True
                st.rerun()
            else:
                st.warning("⚠️ Answer at least one question first!")

    # ── Previous Q&A History
    if st.session_state.conversation_history:
        st.markdown("<br>", unsafe_allow_html=True)
        with st.expander("📋 View Previous Q&A", expanded=False):
            for idx, item in enumerate(st.session_state.conversation_history, 1):
                st.markdown(f"""
                <div class="history-item">
                    <div class="history-q">Q{idx}: {item['question']}</div>
                    <div class="history-a">► {item['answer']}</div>
                </div>
                """, unsafe_allow_html=True)

    render_footer()


# ─────────────────────────────────────────────
# SCREEN 4: RESULTS
# ─────────────────────────────────────────────

def render_results_screen():

    # ── Run evaluation if not done yet
    if st.session_state.evaluation_result is None:
        with st.spinner("🤖 AI is analyzing your performance..."):
            result = evaluate_interview(
                st.session_state.role,
                st.session_state.level,
                st.session_state.interview_type,
                st.session_state.difficulty,
                st.session_state.conversation_history
            )
            st.session_state.evaluation_result = result

    result = st.session_state.evaluation_result

    if result is None:
        st.error("❌ Could not generate evaluation. Please try again.")
        if st.button("← Try Again"):
            st.session_state.evaluation_result = None
            st.rerun()
        return

    grade = result.get("grade", "B")
    hire_rec = result.get("hire_recommendation", "MAYBE")
    hire_class = get_hire_class(hire_rec)

    # ── Game Over Header
    st.markdown("""
    <div class="results-header">
        <div class="game-over-text">GAME OVER</div>
        <div class="results-subtitle">// PERFORMANCE ANALYSIS COMPLETE //</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Grade + Scores side by side
    col_grade, col_scores = st.columns([1, 2])

    with col_grade:
        st.markdown(f"""
        <div class="grade-container">
            <div style="font-family: 'Share Tech Mono'; font-size: 0.7rem; 
                        color: #9980CC; letter-spacing: 3px; margin-bottom: 0.5rem;">
                FINAL GRADE
            </div>
            <div class="grade-letter grade-{grade}">{grade}</div>
            <div class="grade-label" style="color: {'#FFE600' if grade == 'S' else '#39FF14' if grade == 'A' else '#00FFFF' if grade == 'B' else '#BF00FF' if grade == 'C' else '#FF006E'};">
                {result.get('grade_label', 'GOOD')}
            </div>
            <div class="overall-score">{result.get('overall_score', 0)}<span style="font-size: 0.6rem; color: #9980CC;">/100</span></div>
            <br>
            <div style="font-family: 'Share Tech Mono'; font-size: 0.65rem; 
                        color: #9980CC; margin-bottom: 0.3rem; letter-spacing: 2px;">
                HIRE VERDICT
            </div>
            <div class="hire-badge {hire_class}">{hire_rec}</div>
        </div>
        """, unsafe_allow_html=True)

    with col_scores:
        st.markdown('<div class="score-section">', unsafe_allow_html=True)
        st.markdown('<div class="score-section-title">📊 Category Breakdown</div>', unsafe_allow_html=True)

        render_score_bar("⚡ Technical", result.get("technical_score", 0), "bar-technical")
        render_score_bar("💬 Communication", result.get("communication_score", 0), "bar-communication")
        render_score_bar("🔥 Confidence", result.get("confidence_score", 0), "bar-confidence")

        st.markdown('</div>', unsafe_allow_html=True)

        # Overall feedback
        st.markdown(f"""
        <div style="background: rgba(17,0,34,0.8); border: 1px solid rgba(191,0,255,0.2);
                    border-radius: 12px; padding: 1rem; margin-top: 0.5rem;">
            <div style="font-family: 'Press Start 2P'; font-size: 0.55rem; 
                        color: #BF00FF; letter-spacing: 1px; margin-bottom: 0.6rem;">
                💭 OVERALL ASSESSMENT
            </div>
            <div style="font-family: 'Share Tech Mono'; font-size: 0.8rem; 
                        color: #E0D0FF; line-height: 1.7;">
                {result.get('overall_feedback', '')}
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Strengths + Improvements
    strengths = result.get("strengths", [])
    improvements = result.get("improvements", [])

    strengths_html = "".join([f'<div class="feedback-item">✅ {s}</div>' for s in strengths])
    improvements_html = "".join([f'<div class="feedback-item">⚠️ {i}</div>' for i in improvements])

    st.markdown(f"""
    <div class="feedback-grid">
        <div class="feedback-card strengths">
            <div class="feedback-card-title">✅ Strengths</div>
            {strengths_html}
        </div>
        <div class="feedback-card improvements">
            <div class="feedback-card-title">⚠️ Areas to Improve</div>
            {improvements_html}
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Q&A Feedback Breakdown
    st.markdown("""
    <div style="font-family: 'Press Start 2P'; font-size: 0.7rem; color: #BF00FF;
                letter-spacing: 2px; margin-bottom: 1rem; text-transform: uppercase;">
        📋 Question-by-Question Breakdown
    </div>
    """, unsafe_allow_html=True)

    for idx, qf in enumerate(result.get("question_feedback", []), 1):
        score = qf.get("score", 0)
        color, bg = get_score_badge_style(score)

        st.markdown(f"""
        <div class="qa-feedback-card">
            <div class="qa-question-text">Q{idx}: {qf.get('question', '')}</div>
            <span class="qa-score-badge" style="color: {color}; background: {bg};">
                Score: {score}/100
            </span>
            <div class="qa-feedback-text">📝 {qf.get('feedback', '')}</div>
            <div class="qa-model-answer">
                💡 <strong style="color: #BF00FF;">Model Answer includes:</strong> {qf.get('model_answer', '')}
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Action buttons
    col1, col2, col3 = st.columns(3)

    with col1:
        report_md = generate_report_markdown(result)
        st.download_button(
            label="📥 DOWNLOAD REPORT",
            data=report_md,
            file_name=f"mockmate_report_{st.session_state.role.replace(' ', '_')}.md",
            mime="text/markdown",
            use_container_width=True
        )

    with col2:
        if st.button("🔄 NEW INTERVIEW", use_container_width=True, type="primary"):
            reset_interview()
            st.rerun()

    with col3:
        if st.button("🏠 MAIN MENU", use_container_width=True):
            full_reset()
            st.rerun()

    render_footer()


# ─────────────────────────────────────────────
# MAIN APP ROUTER
# ─────────────────────────────────────────────

def main():
    load_css()
    init_session_state()

    screen = st.session_state.screen

    if screen == "welcome":
        render_welcome_screen()
    elif screen == "setup":
        render_setup_screen()
    elif screen == "interview":
        render_interview_screen()
    elif screen == "results":
        render_results_screen()


if __name__ == "__main__":
    main()