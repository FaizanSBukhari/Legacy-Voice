import streamlit as st

# Page configuration must be first
st.set_page_config(
    page_title="LegacyVoice — Talk to a Historical Figure",
    page_icon="🎙️",
    layout="wide"
)

# Import after page config
from src.config.settings import OPENAI_API_KEY
from src.ui.main_dashboard import main_dashboard

# Initialize session state with defaults
if "selected_figure" not in st.session_state:
    st.session_state.selected_figure = None

if "system_prompt" not in st.session_state:
    st.session_state.system_prompt = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "current_audio_response" not in st.session_state:
    st.session_state.current_audio_response = None

if "processing_status" not in st.session_state:
    st.session_state.processing_status = "idle"

# Render the main dashboard
main_dashboard()
