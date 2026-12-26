# Jarvis – Voice Assistant using Python

Jarvis is a small voice assistant I built using Python. The idea was to make a program that can listen to voice commands and perform simple tasks instead of having to type everything.

I built it using speech recognition and text-to-speech libraries. It listens for the wake word **"Drishti"**, waits for a command, and responds accordingly.

## What can it do?

- Listens for the wake word "Drishti".
- Responds using voice.
- Opens websites like Google, YouTube, Facebook and Instagram.
- Plays songs through their YouTube links.
- Responds when it doesn't recognise a command or find a song.
- Stops running when I say "Exit" or "Quit".

## Built With

- Python
- SpeechRecognition – to recognise voice commands.
- gTTS – to convert text into speech.
- Playsound – to play the voice response.
- Webbrowser – to open websites and music links.

## Project Files

```text
drishti_jarvis/
│
├── pyttsxtest.py       # Main assistant program
├── musicLibrary.py     # Stores song names and YouTube links
├── pro.py              # Alternative implementation
├── requirements.txt    # Required Python packages
├── .gitignore
└── README.md
```

## Getting Started

To run the project on your computer:

**1. Clone the repository**

```bash
git clone https://github.com/Drishtijain22/drishti_jarvis.git
```

**2. Open the project folder**

```bash
cd drishti_jarvis
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate it (Windows)**

```bash
.venv\Scripts\activate
```

**5. Install the required packages**

```bash
pip install -r requirements.txt
```

**6. Run Jarvis**

```bash
python pyttsxtest.py
```

A working microphone and internet connection are required. Microphone support also requires a compatible PyAudio installation.

## Some commands to try

| Say this | What happens |
|---|---|
| Drishti | Jarvis starts listening |
| Open Google | Opens Google |
| Open YouTube | Opens YouTube |
| Open Instagram | Opens Instagram |
| Play Baby | Opens the saved song link |
| Play Cherry | Opens the saved song link |
| Exit | Shuts down the assistant |

You can also add more songs by updating `musicLibrary.py`.

## A little about the project

This was one of my attempts at exploring Python beyond basic programs. While building it, I got to work with speech recognition, handling voice input, converting text into speech and using Python to automate simple tasks.

There is still room to improve it. I'd like to add more commands, make the voice recognition more reliable and eventually explore integrating a conversational AI feature.

---

**Note:** `pyttsxtest.py` is the main version to run.