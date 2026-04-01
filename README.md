<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Inter&weight=900&size=42&pause=1000&color=A78BFA&center=true&vCenter=true&width=700&lines=MindSpace+%F0%9F%A7%A0;Empathetic+Wellness+AI;Powered+by+LLaMA+3.3+%C2%B7+Groq+Whisper" alt="Typing SVG" />

<br/>

[![Live App](https://img.shields.io/badge/🚀_Live_App-MindSpace-6d28d9?style=for-the-badge&logoColor=white)](http://localhost:8501)
[![Groq API](https://img.shields.io/badge/⚡_Groq-LLaMA_3.3_70B-7c3aed?style=for-the-badge)](https://groq.com)
[![Whisper](https://img.shields.io/badge/🎙️_Whisper-large--v3--turbo-5b21b6?style=for-the-badge)](https://groq.com)
[![Made with Streamlit](https://img.shields.io/badge/Made_with-Streamlit-4c1d95?style=for-the-badge)](https://streamlit.io)

<br/>

> **A next-generation mental wellness companion** — speaks your language, understands your emotions, and responds with genuine empathy. Powered by LLaMA 3.3 70B and Groq's ultra-fast inference, wrapped in a stunning glassmorphism UI.

<br/>

![-----](https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png)

</div>

## ✨ Features

| Feature | Description |
|---|---|
| 🎙️ **Voice Input** | Speak freely — Groq Whisper transcribes in real-time |
| 💬 **Text Input** | Type how you feel via an elegant chat interface |
| 🎭 **Emotion Detection** | LLaMA 3.3 identifies your emotion with emoji tags |
| 💜 **Empathetic Responses** | Warm, non-clinical, human-like empathy every time |
| 💡 **Psychology Insights** | Evidence-backed mental health insights per session |
| ✨ **3 Personalized Recs** | Actionable recommendations tailored to your mood |
| 📊 **Mood Tracker** | Sidebar emotion history with animated frequency chart |
| ⚡ **Quick-Start Buttons** | One-click prompts for common feelings |
| 🌙 **Dark Glassmorphism UI** | Animated gradient background with frosted glass cards |

<br/>

## 🖼️ Preview

<div align="center">

```
┌──────────────────────────────────────────────────────────────────┐
│  🌌 Animated Gradient  +  💜 Glassmorphism Cards                 │
│                                                                  │
│  ┌─────────────────────┐    ┌───────────────────────────────┐   │
│  │  🧠 MindSpace       │    │  🎙️ Voice Input               │   │
│  │  ─────────────────  │    │  ───────────────────────────  │   │
│  │  📊 Mood Chart      │    │  🎭 Emotion Tag  ← animated   │   │
│  │  📜 Emotion History │    │  💜 Empathy Card              │   │
│  │  ⚡ Quick Start     │    │  💡 Insight Expander          │   │
│  │  🗑️ Clear Chat      │    │  ✨ Recommendations (3)       │   │
│  │                     │    │                               │   │
│  │  ⚠️ Disclaimer      │    │  💬 Chat Input Box            │   │
│  └─────────────────────┘    └───────────────────────────────┘   │
└──────────────────────────────────────────────────────────────────┘
```

</div>

<br/>

## 🔄 How It Works

```mermaid
graph LR
    A[👤 User] -->|🎙️ Voice| B[Groq Whisper]
    A -->|💬 Text| C[Chat Input]
    B -->|transcript| D[LLaMA 3.3 70B]
    C -->|message| D
    D -->|JSON response| E[Emotion + Empathy + Insight + Recs]
    E -->|renders| F[🧠 MindSpace UI]
    F -->|tracks| G[📊 Emotion History]
```

<br/>

## 🛠️ Tech Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-6d28d9?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-7c3aed?style=for-the-badge&logo=streamlit&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-5b21b6?style=for-the-badge&logoColor=white)
![LLaMA](https://img.shields.io/badge/LLaMA_3.3_70B-4c1d95?style=for-the-badge&logoColor=white)
![Whisper](https://img.shields.io/badge/Whisper_v3_Turbo-6d28d9?style=for-the-badge&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3_Animations-7c3aed?style=for-the-badge&logo=css3&logoColor=white)

</div>

<br/>

## 📁 Project Structure

```
MindSpace/
├── 🐍 main.py            # Full Streamlit app — UI + logic + API calls
├── 📦 requirements.txt   # Python dependencies
└── 📖 README.md          # You are here
```

<br/>

## 🚀 Setup & Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Launch the app
streamlit run main.py
```

Opens at → **http://localhost:8501**

<br/>

## 🎙️ Voice Flow

```
Click "Start Recording"  →  Speak your feelings  →  Click "Stop & Analyze"
            ↓
   Groq Whisper (whisper-large-v3-turbo) transcribes audio
            ↓
   LLaMA 3.3 70B detects emotion → Empathy · Insight · Recommendations
```

## ⌨️ Text Flow

```
Type in chat box  →  Press Enter
            ↓
   LLaMA 3.3 70B detects emotion → Empathy · Insight · Recommendations
```

<br/>

## 📦 Dependencies

| Package | Purpose |
|---|---|
| `streamlit` | Web UI framework |
| `requests` | Groq API HTTP calls |
| `streamlit-mic-recorder` | Browser microphone recording |

<br/>

## 🎨 UI Highlights

- **Animated Gradient Background** — radial gradients pulsing with `@keyframes bgPulse`
- **Glassmorphism Cards** — frosted glass panels with `backdrop-filter: blur`
- **Emotion Tag Animation** — spring-pop scale effect on every detection
- **Pulse Ring** — glowing ring around emotion emoji
- **Typing Indicator** — 3-dot bounce animation while AI processes
- **Mood Bar Chart** — animated width bars showing emotion frequency
- **Staggered Fade-ins** — every card slides up with `fadeSlideUp`

<br/>

## 🧠 AI Response Structure

Every message returns a structured JSON from LLaMA 3.3:

```json
{
  "emotion": "anxious",
  "emoji": "😰",
  "empathy": "2-3 warm validating sentences",
  "insight": "2-3 psychology-informed sentences",
  "recommendations": ["rec 1", "rec 2", "rec 3"]
}
```

<br/>

<div align="center">

![-----](https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png)

<p>Built with 💜 using LLaMA 3.3, Groq Whisper & Streamlit</p>

> ⚠️ **Disclaimer:** MindSpace is an AI companion only — not a licensed therapist. Please seek professional help for serious mental health concerns.

[![Try MindSpace](https://img.shields.io/badge/Try_MindSpace-→-6d28d9?style=for-the-badge)](http://localhost:8501)

</div>
