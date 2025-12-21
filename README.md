# AI Meeting Assistant 🎙️

An intelligent meeting transcription and summarization tool built with Streamlit, OpenAI Whisper, and LangChain. This application automatically transcribes audio recordings, normalizes financial terminology, and generates comprehensive meeting minutes with actionable task lists.

## Features

- 🎤 **Audio Transcription**: Converts meeting audio to text using OpenAI's Whisper-1 model
- 💼 **Financial Product Processing**: Automatically expands acronyms and normalizes financial terminology
- 📝 **Meeting Minutes Generation**: Creates structured summaries of key discussion points and decisions
- ✅ **Task List Extraction**: Identifies actionable items with assignees and deadlines
- 📥 **Export Functionality**: Download meeting minutes as text files

## Tech Stack

- **Streamlit**: Web interface
- **OpenAI Whisper**: Audio transcription
- **LangChain**: LLM integration and processing
- **OpenRouter API**: LLM provider (Mistral-7B)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/ahmedjajan93/AI-Meeting-Assistant.git
cd AI-Meeting-Assistant
```

2. Create and activate virtual environment:
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Mac/Linux
source .venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file with your API keys:
```
OPENROUTER_API_KEY=your_openrouter_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
```

## Usage

1. Run the Streamlit app:
```bash
streamlit run app.py
```

2. Upload an audio file (supported formats: WAV, MP3, M4A, FLAC, OGG)

3. Click "Generate Meeting Minutes"

4. Review and download the generated minutes and task list

## Requirements
```
streamlit
openai
langchain-openai
python-dotenv
```

## API Keys Required

- **OpenAI API Key**: For Whisper transcription
- **OpenRouter API Key**: For LLM processing (Mistral-7B)

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
