# Audio Bot Project

Conversational audio bot built with Streamlit, OpenAI Whisper, GPT-4o, and gTTS.

![Audio Bot App](audio_bot_app.png)

## What It Does

The app lets you speak into the browser, transcribes your speech, generates a text response, converts that response to audio, and plays it back.

## Prerequisites

- Python 3.11 or newer
- `git`
- An OpenAI API key
- FFmpeg installed on your system

## Step 1 - Clone the Repository

```bash
git clone https://github.com/mrdavidlong/audio-bot-project.git
cd audio-bot-project
```

## Step 2 - Create a Virtual Environment

Run:

```bash
python -m venv venv
```

This creates a folder:

```bash
venv/
```

Activate it.

Mac / Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

Your terminal should now show:

```bash
(venv)
```

## Step 3 - Install the Project Dependencies

Install all required libraries:

```bash
pip install -r requirements.txt
```

This installs packages like:

- Streamlit
- OpenAI SDK
- LangChain
- audio libraries
- FastAPI
- utilities

It may take 3 to 6 minutes.

## Step 4 - Install FFmpeg

Some audio libraries need FFmpeg.

Mac:

```bash
brew install ffmpeg
```

Ubuntu:

```bash
sudo apt install ffmpeg
```

Windows:

- Download from: https://ffmpeg.org/download.html
- Add FFmpeg to your system `PATH`

## Step 5 - Set the API Key as an Environment Variable

The app reads the key using:

```python
openai.api_key = os.getenv("OPENAI_API_KEY")
```

So you must define it in your shell environment or load it from a `.env` file before starting the app:

```bash
export OPENAI_API_KEY=your_openai_api_key
```

If you use a `.env` file, make sure that environment variable is available to the process before running Streamlit.

## Step 6 - Run the Streamlit App

In the terminal run:

```bash
streamlit run audio_bot_app.py
```

Streamlit will start a local server.

You should see something like:

```bash
Local URL: http://localhost:8501
```

Open this in your browser.

## Step 7 - Test the Voice Bot

You should see the UI titled:

```text
Conversational Audio Bot
```

Now test the full pipeline:

1. Click `Speak to the AI Assistant`
2. Allow microphone access
3. Ask a question
4. Whisper converts speech to text
5. GPT generates a response
6. gTTS converts text to speech
7. Audio plays back

This entire pipeline is implemented in `audio_bot_app.py`.

## Notes

- `audio_bot_app.py` is the main entry point for the Streamlit app.
- Temporary files such as `temp_input.wav` and `ai_response.mp3` are created during runtime.
