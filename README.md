# LegacyVoice - Talk to a Historical Figure

A Streamlit application that enables voice conversations with historical figures using OpenAI's GPT models and speech capabilities.

## Setup Instructions

### 1. Install Requirements
```bash
pip install -r requirements.txt
```

### 2. Configure OpenAI API Key
Create a `.env` file in the project root and add your OpenAI API key:
```
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Run the Application
```bash
streamlit run app.py
```

## Features
- Voice interaction with historical figures
- Speech recognition (Whisper)
- Text-to-speech responses
- Vector memory system for conversation context
- Customizable persona settings

## Project Structure
- `app.py`: Main application entry point
- `src/config/`: Configuration management
- `src/memory/`: Vector store and memory management
- `src/audio/`: Audio processing (Whisper, TTS)
- `src/persona/`: GPT persona management
- `src/ui/`: Streamlit UI components
