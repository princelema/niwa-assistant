```
   Niwa - Your Personal Voice Assistant
```

Niwa is a **local, offline, AI-powered voice assistant** built in Python.  
She listens, talks, and helps you get stuff done — without relying on paid APIs or the cloud.  
From opening apps to setting reminders, Niwa’s got you covered.

---

##  Features

- 🎙️ **Voice Recognition** – Powered by [Vosk](https://alphacephei.com/vosk/) for **offline** speech-to-text.
- 🔊 **Text-to-Speech (TTS)** – Uses [pyttsx3](https://pypi.org/project/pyttsx3/) to speak naturally.
- 🧠 **Local AI Brain** – Integrated with [GPT4All](https://gpt4all.io/) or LLaMA-style models for offline conversations.
- 📅 **Reminders** – Set time-based reminders that Niwa will remember and announce.
- 📝 **Note Taking** – Dictate notes and access them later.
- 🔍 **Web Search** – Search Google directly from voice commands.
- 🎵 **YouTube Control** – Play your favorite songs with just your voice.
- 📂 **App Launcher** – Open programs and files instantly.

---

##  Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/yourusername/niwa-assistant.git
cd niwa-assistant
```

### 2️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Download Offline Models
- **Speech Recognition (Vosk)**  
  Download a model from: https://alphacephei.com/vosk/models  
  Example:
  ```bash
  wget https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip
  unzip vosk-model-small-en-us-0.15.zip
  ```
- **Local AI Model (GPT4All / LLaMA)**  
  Download from: https://gpt4all.io/models/  
  Place the model in the `/models` folder.

---

##  Usage

```bash
python niwa.py
```

Example commands you can say:
- "Niwa, set a reminder for 5 PM to call Rose"
- "Niwa, take a note: Finish the project by Friday"
- "Niwa, open Chrome"
- "Niwa, play Shape of You on YouTube"
- "Niwa, what's the time?"

---

##  Project Structure

```
niwa-assistant/
│
├── models/               # AI + Vosk speech recognition models
├── notes/                # Saved notes
├── requirements.txt      # Python dependencies
├── niwa.py               # Main assistant script
├── utils/                # Helper functions & modules
└── README.md             # This file
```

---

##  Tech Stack

- **Python 3.10+**
- [Vosk](https://alphacephei.com/vosk/) – Offline Speech Recognition
- [pyttsx3](https://pypi.org/project/pyttsx3/) – Text-to-Speech
- [GPT4All](https://gpt4all.io/) – Local LLM Conversations
- [YouTube Search Python](https://pypi.org/project/youtube-search-python/) – Music search
- Native Python libraries (os, datetime, etc.)

---

##  Future Plans
- Multi-personality mode (choose Niwa’s vibe: professional, casual, Gen Z baddie)
- Advanced scheduling (calendar integration)
- Smart home control
- Wake-word activation without pressing a key

---

##  License
This project is licensed under the MIT License – feel free to use, modify, and share.

---

> 🐨 *"Koala would be proud."* – Niwa
