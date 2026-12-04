# 🖤 Mochi — Your AI Desktop Companion

<p align="center">
  <img src="mochi.png" width="250" alt="Mochi character">
</p>

<p align="center">
  <b>A little companion, a little assistant, and a whole lot of personality.</b>
</p>

---

## 🌸 About Mochi

Mochi is a Python-based AI desktop companion designed to make everyday computer interactions more engaging and enjoyable.

With an animated character, AI-powered conversations, voice interaction and productivity assistance, Mochi brings a friendly companion directly to your desktop.

The project combines artificial intelligence, speech technologies and character animation to create an interactive desktop experience.
## 🖥️ Platform Compatibility

**Mochi is currently designed for macOS only.**

- Supported platform: macOS
- Designed and developed on a MacBook Air (Apple Silicon)
- Windows and Linux are not currently supported or tested.

## ✨ Features

- 🤖 **AI Conversations** — Powered by Google's Gemini API.
- 🎙️ **Voice Recognition** — Interact with Mochi using your voice.
- 🔊 **Text-to-Speech** — Mochi can respond aloud.
- 🎨 **Animated Character** — A custom-designed anime-style desktop companion.
- 🌍 **Language Support** — Designed for English and Tamil conversations.
- 📚 **Study Assistance** — Support for study-related tasks.
- ⏰ **Reminders** — Productivity and study reminder functionality.

*Some features may require additional configuration or testing.*

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PySide6 | Desktop interface |
| Google Gemini API | AI conversations |
| SpeechRecognition | Voice input |
| PyAudio | Microphone access |
| Edge TTS | Speech generation |
| Python-dotenv | Environment configuration |

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Anushree-023/Mochi-DESKTOP-COMPANION.git
cd Mochi-DESKTOP-COMPANION
cd Mochi-AI

### 2. Install dependencies

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

### 3. Configure the API key

Create a file named `.env` in the project folder and add:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your own Gemini API key. Keep this file private and never upload it to GitHub.

### 4. Run Mochi

```bash
python mochi.py
```

## 📁 Project Structure

- `mochi.py` — Main desktop application
- `mochi_brain.py` — AI conversation logic
- `mochi_voice.py` — Text-to-speech
- `mochi_listen.py` — Voice recognition
- `mochi_animation.py` — Character animation
- `transparent_frames/` — Walking animation frames
- `transparent_poses/` — Character poses
- `study_reminder.py` — Study reminders
- `requirements.txt` — Project dependencies

## 🌱 Future Improvements

- More character animations
- Improved voice interaction
- Additional productivity features

## 💗 Credits

Created as a personal Python AI desktop companion project.