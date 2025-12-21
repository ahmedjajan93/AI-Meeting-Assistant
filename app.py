import os
from dotenv import load_dotenv
from openai import OpenAI
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
import streamlit as st
import tempfile

# ------------------ Page Configuration ------------------
st.set_page_config(
    page_title="AI Meeting Assistant",
    page_icon="🎙️",
    layout="wide"
)

# ------------------ Load API Key ------------------
@st.cache_resource
def initialize_llm():
    load_dotenv()
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        st.error("OPENROUTER_API_KEY not found in .env file!")
        st.stop()
    
    llm = ChatOpenAI(
        model="mistralai/mistral-7b-instruct:free",
        openai_api_key=api_key,
        openai_api_base="https://openrouter.ai/api/v1",
        temperature=0.2,
        top_p=0.6
    )
    return llm

llm = initialize_llm()

# ------------------ Financial Product Processing ------------------
def product_assistant(ascii_transcript):
    system_prompt = """You are an intelligent assistant specializing in financial products;
process transcripts of earnings calls, ensuring all references to financial products and
common financial terms are correctly formatted. Expand acronyms and convert spoken numbers
to numeric forms with full product names. Only adjust relevant financial terms."""
    
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=ascii_transcript)
    ]
    
    response = llm.invoke(messages)
    return response.content

# ------------------ Utility Function ------------------
def remove_non_ascii(text):
    return ''.join(i for i in text if ord(i) < 128)

# ------------------ Transcription + Minutes Generation ------------------
def transcript_audio(audio_file):
    try:
        # Save uploaded file to temporary location
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
            tmp_file.write(audio_file.read())
            tmp_path = tmp_file.name
        
        # 1. Transcribe audio using OpenAI Whisper-1
        client = OpenAI()
        with open(tmp_path, "rb") as audio:
            transcript = client.audio.transcriptions.create(
                file=audio,
                model="whisper-1"
            )
        ascii_transcript = remove_non_ascii(transcript.text)

        # 2. Fix product terms
        adjusted_transcript = product_assistant(ascii_transcript)

        # 3. Generate meeting minutes & task list
        prompt_text = f"""
Generate meeting minutes and a list of tasks based on the following context:

{adjusted_transcript}

Meeting Minutes:
- Key points discussed
- Decisions made

Task List:
- Actionable items with assignees and deadlines
"""
        messages = [HumanMessage(content=prompt_text)]
        result = llm.invoke(messages).content

        # Clean up temporary file
        os.unlink(tmp_path)

        return result, None
    
    except Exception as e:
        error_message = f"Error: {str(e)}"
        return None, error_message

# ------------------ Streamlit UI ------------------
st.title("🎙️ AI Meeting Assistant")
st.markdown("""
Upload an audio file of a meeting. This tool transcribes audio, normalizes financial product terms, 
and generates meeting minutes with a task list.
""")

# File uploader
audio_file = st.file_uploader(
    "Upload your audio file",
    type=["wav", "mp3", "m4a", "flac", "ogg"],
    help="Supported formats: WAV, MP3, M4A, FLAC, OGG"
)

# Process button
if st.button("Generate Meeting Minutes", type="primary", disabled=audio_file is None):
    if audio_file is not None:
        with st.spinner("Processing audio... This may take a few minutes."):
            result, error = transcript_audio(audio_file)
            
            if error:
                st.error(error)
            else:
                st.success("Meeting minutes generated successfully!")
                
                # Display results
                st.subheader("Meeting Minutes and Tasks")
                st.text_area(
                    "Results",
                    value=result,
                    height=400,
                    label_visibility="collapsed"
                )
                
                # Download button
                st.download_button(
                    label="📥 Download Meeting Minutes",
                    data=result,
                    file_name="meeting_minutes_and_tasks.txt",
                    mime="text/plain"
                )

# Instructions
with st.expander("ℹ️ How to use"):
    st.markdown("""
    1. Upload an audio file of your meeting
    2. Click "Generate Meeting Minutes"
    3. Wait for the AI to process the audio
    4. Review the generated minutes and tasks
    5. Download the results if needed
    
    **Note:** Processing time depends on the length of your audio file.
    """)