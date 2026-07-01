# utils/voice_output.py
# Text-to-Speech via Web Speech API (browser built-in!) 🎙️

import streamlit as st
import json


def speak_text(text: str, voice_enabled: bool = True):
    """Inject JavaScript to speak text using Web Speech API"""

    if not voice_enabled or not text:
        return

    # Clean text for JS injection - remove special chars that break JS strings
    clean_text = text.replace("'", " ").replace('"', " ").replace("\n", " ").replace("\\", " ")
    clean_text = clean_text[:500]  # Limit length for TTS

    js_code = f"""
    <script>
    (function() {{
        // Stop any currently speaking
        window.speechSynthesis.cancel();
        
        var utterance = new SpeechSynthesisUtterance('{clean_text}');
        
        // Try to find a good robotic/futuristic voice
        var voices = window.speechSynthesis.getVoices();
        var preferredVoice = null;
        
        // Look for a clear English voice
        for (var i = 0; i < voices.length; i++) {{
            if (voices[i].lang === 'en-US' || voices[i].lang === 'en-GB') {{
                preferredVoice = voices[i];
                break;
            }}
        }}
        
        if (preferredVoice) {{
            utterance.voice = preferredVoice;
        }}
        
        // Slightly robotic settings
        utterance.rate = 0.9;    // Slightly slower
        utterance.pitch = 0.85;  // Slightly lower pitch  
        utterance.volume = 1.0;  // Full volume
        
        window.speechSynthesis.speak(utterance);
    }})();
    </script>
    """

    st.components.v1.html(js_code, height=0)


def stop_speaking():
    """Stop any current TTS"""
    js_code = """
    <script>
        window.speechSynthesis.cancel();
    </script>
    """
    st.components.v1.html(js_code, height=0)


def get_tts_animation_html() -> str:
    """Returns HTML for a speaking/waveform animation"""
    return """
    <div class="tts-wave">
        <span></span><span></span><span></span>
        <span></span><span></span>
        <p style="color: #00FFFF; font-size: 0.75rem; margin-top: 8px; 
                  font-family: 'Share Tech Mono', monospace;">
            🔊 AI SPEAKING...
        </p>
    </div>
    """