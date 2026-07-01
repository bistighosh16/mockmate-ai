# 🎮 MockMate AI - Your AI Interview Coach

> Step into the arcade. Face AI-powered interview challenges. Level up your interview game. 🕹️✨

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-Llama_3.3-purple?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

## 🌟 Live Demo
🔗 **[Try MockMate AI Live!](https://mockmate-ai.streamlit.app/)**

---

## 🎯 What is MockMate AI?

MockMate AI is a **Neon Tokyo Arcade-themed** AI interview simulator that helps you prepare for real interviews with an AI-powered interviewer that asks intelligent follow-up questions, then grades your performance with a full scorecard!

Think of it as your personal 24/7 interview coach with **voice mode**, arcade-style scoring, and brutally honest feedback! 🎮

---

## ✨ Features

- 🎭 **4 Interview Types** - Technical, Behavioral, HR Round, System Design
- 🌱 **3 Experience Levels** - Fresher, Mid Level, Senior
- ⚡ **3 Difficulty Modes** - Easy (5Q), Normal (7Q), Hard (10Q)
- 🎙️ **Voice Mode** - Speak your answers, hear questions aloud
- 🤖 **Smart AI Interviewer** - Asks intelligent follow-ups based on your answers
- 📊 **Arcade-Style Scorecard** - S/A/B/C/D grades like a real arcade game
- 💡 **Model Answers** - See what a great answer looks like for each question
- 📥 **Downloadable Reports** - Get your full interview breakdown as markdown
- 🏆 **Hire Recommendation** - STRONG HIRE / HIRE / MAYBE / NO HIRE verdict

---

## 🎨 The Vibe

**Neon Tokyo Arcade** - Think Akihabara at night! Electric purples, neon cyans, hot pinks, CRT scanlines, pixel fonts, and glowing everything. It's an interview prep tool that actually looks like FUN! 🌃

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.11 | Backend |
| Streamlit | Web UI framework |
| Groq API | LLM (Llama 3.3 70B) - interviewer + evaluator |
| Groq Whisper | Speech-to-text transcription |
| Web Speech API | Text-to-speech (browser native) |
| streamlit-mic-recorder | Browser mic recording |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.11
- Free Groq API key from [console.groq.com](https://console.groq.com)

### Installation

Clone the repo:
git clone https://github.com/bistighosh16/mockmate-ai.git
cd mockmate-ai

text


Create virtual environment:
py -3.11 -m venv venv
venv\Scripts\activate

text


Install dependencies:
pip install -r requirements.txt

text


Create `.env` file:
GROQ_API_KEY=your_groq_api_key_here

text


Run the app:
streamlit run app.py

text


Open http://localhost:8501 in your browser! 🎉

---

## 📁 Project Structure
mockmate-ai/
├── app.py # Main Streamlit app
├── requirements.txt # Dependencies
├── .env # API keys (not committed)
├── agents/
│ ├── interviewer.py # AI interviewer agent
│ └── evaluator.py # AI evaluator agent
└── utils/
├── session.py # Session state management
├── voice_output.py # TTS via Web Speech API
└── prompts.py # All prompt templates

text


---

## 🎮 How It Works

1. **Configure Your Mission** - Pick your role, interview type, level, and difficulty
2. **Enter The Arcade** - The AI interviewer greets you and asks the first question
3. **Answer With Voice or Text** - Speak or type your response
4. **Face Follow-Ups** - The AI adapts based on your answers
5. **Get Your Score** - Full scorecard with grades, feedback, and model answers
6. **Download Report** - Save your interview breakdown for later review

---

## 🎯 Use Cases

- 🎓 **Students** preparing for campus placements
- 💼 **Job seekers** practicing for real interviews
- 🔄 **Career switchers** exploring new roles
- 📈 **Anyone** who wants to sharpen their interview skills

---

## 🌟 Why MockMate AI?

- ✅ **100% Free** - No signup, no paywall, no limits
- ✅ **Private** - Your answers never leave the session
- ✅ **Fast** - Powered by Groq's blazing-fast inference
- ✅ **Realistic** - AI acts like a real tough interviewer
- ✅ **Beautiful** - Actually fun to use with the arcade theme

---

## 📜 License

MIT License - Free to use, modify, and share!

---

## 🎨 Made With 💜

Built with love by **Vivi** ([@bistighosh16](https://github.com/bistighosh16))

⭐ **Star this repo if you found it helpful!** ⭐

*Level up your interview game. Insert coin to start.* 🎮
