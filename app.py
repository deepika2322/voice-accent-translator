import whisper
import gradio as gr
from gtts import gTTS
import os

# Load Whisper model
model = whisper.load_model("base")

def process_audio(audio, accent):
    if audio is None:
        return "Please record or upload an audio file.", None

    # audio is already a file path
    input_path = audio

    # Transcribe
    result = model.transcribe(input_path)
    text = result["text"]

    # Convert accent
    tts = gTTS(text=text, lang='en', tld=accent)
    output_path = "converted.mp3"
    tts.save(output_path)

    return text, output_path


accent_options = {
    "🇺🇸 US": "com",
    "🇬🇧 UK": "co.uk",
    "🇮🇳 Indian": "co.in",
    "🇦🇺 Australian": "com.au",
    "🇿🇦 South African": "co.za"
}

ui = gr.Interface(
    fn=process_audio,
    inputs=[
        gr.Audio(
            sources=["microphone", "upload"],
            type="filepath",
            label="🎙️ Speak or Upload Audio"
        ),
        gr.Dropdown(
            choices=list(accent_options.values()),
            label="🌍 Choose Accent",
            value="co.uk"
        ),
    ],
    outputs=[
        gr.Textbox(label="📝 Transcribed Text"),
        gr.Audio(label="🔊 Accent Converted Audio")
    ],
    title="Accent Translator",
    description="Speak → Transcribe → Convert to any accent 🎧",
)

ui.launch()