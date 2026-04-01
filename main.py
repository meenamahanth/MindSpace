import streamlit as st
import json, requests, time
from streamlit_mic_recorder import mic_recorder

# ── Config ─────────────────────────────────────────────────────────────────────
GROQ_KEY    = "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"
GROQ_URL    = "https://api.groq.com/openai/v1/chat/completions"
WHISPER_URL = "https://api.groq.com/openai/v1/audio/transcriptions"
MODEL       = "llama-3.3-70b-versatile"
MAX_INPUT   = 500

SYSTEM = """You are MindSpace, a warm empathetic AI mental wellness companion.
Respond ONLY with valid JSON (no markdown fences):
{
  "emotion": "1-3 word emotion (lowercase)",
  "emoji": "one emoji",
  "empathy": "2-3 warm sentences validating their feelings",
  "insight": "2-3 sentences psychology-informed insight",
  "recommendations": ["rec1", "rec2", "rec3"]
}
Be genuine, avoid clinical jargon. If crisis, gently suggest professional help."""

EMOTION_ICONS = {
    "sad":"😔","sadness":"😔","anxious":"😰","anxiety":"😰","angry":"😤","anger":"😤",
    "stressed":"😫","stress":"😫","overwhelmed":"🤯","overwhelm":"🤯","lonely":"🥺",
    "loneliness":"🥺","exhausted":"😴","exhaustion":"😴","confused":"😕","confusion":"😕",
    "depressed":"😞","depression":"😞","fearful":"😨","fear":"😨","happy":"😊","joy":"😄",
    "peaceful":"😌","calm":"😌","hopeful":"🌟","hope":"🌟","grateful":"🙏","numb":"😶",
}

QUICK_PROMPTS = [
    ("😔", "I feel really sad"),
    ("😰", "I'm very anxious"),
    ("🤯", "I'm overwhelmed"),
    ("😴", "I feel exhausted"),
    ("🥺", "I'm feeling lonely"),
    ("😌", "I need peace"),
]

# ── Page setup ─────────────────────────────────────────────────────────────────
st.set_page_config(page_title="MindSpace", page_icon="🧠", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Playfair+Display:wght@400;500&display=swap');

*, html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background-color: #080b14;
    color: #e2e8f0;
}

#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 0.8rem !important; max-width: 900px; }

/* ── Animated gradient background ── */
[data-testid="stAppViewContainer"] {
    background: radial-gradient(ellipse at 20% 20%, rgba(139,92,246,0.12) 0%, transparent 50%),
                radial-gradient(ellipse at 80% 80%, rgba(59,130,246,0.10) 0%, transparent 50%),
                radial-gradient(ellipse at 50% 50%, rgba(16,185,129,0.05) 0%, transparent 60%),
                #080b14;
    animation: bgPulse 8s ease-in-out infinite alternate;
}
@keyframes bgPulse {
    0%   { background-position: 0% 0%; }
    100% { background-position: 100% 100%; }
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: rgba(13,17,28,0.95) !important;
    border-right: 1px solid rgba(139,92,246,0.15) !important;
    backdrop-filter: blur(20px);
}
[data-testid="stSidebar"] * { color: #e2e8f0 !important; }

/* ── Glassmorphism card ── */
.glass {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 20px 24px;
    backdrop-filter: blur(16px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    margin-bottom: 14px;
    animation: fadeSlideUp 0.5s ease forwards;
}
@keyframes fadeSlideUp {
    from { opacity: 0; transform: translateY(16px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* ── Emotion tag ── */
.etag {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: linear-gradient(135deg, rgba(139,92,246,0.2), rgba(59,130,246,0.15));
    border: 1px solid rgba(139,92,246,0.4);
    border-radius: 30px;
    padding: 5px 16px;
    font-size: 13px;
    font-weight: 500;
    color: #c4b5fd;
    margin-bottom: 12px;
    animation: tagPop 0.4s cubic-bezier(0.34,1.56,0.64,1) forwards;
}
@keyframes tagPop {
    from { transform: scale(0.7); opacity: 0; }
    to   { transform: scale(1);   opacity: 1; }
}

/* ── Pulse ring around emoji ── */
.pulse-wrap {
    display: inline-block;
    position: relative;
    margin-right: 6px;
}
.pulse-wrap::after {
    content: '';
    position: absolute;
    inset: -4px;
    border-radius: 50%;
    border: 2px solid rgba(139,92,246,0.5);
    animation: ringPulse 1.5s ease-out infinite;
}
@keyframes ringPulse {
    0%   { transform: scale(1);   opacity: 0.8; }
    100% { transform: scale(1.8); opacity: 0; }
}

/* ── Insight box ── */
.ibox {
    background: rgba(251,146,60,0.07);
    border-left: 3px solid #f97316;
    border-radius: 0 14px 14px 0;
    padding: 14px 18px;
    font-size: 14px;
    line-height: 1.75;
    color: #fed7aa;
    animation: fadeSlideUp 0.6s ease forwards;
}

/* ── Recommendation cards ── */
.rcard {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    background: rgba(59,130,246,0.07);
    border: 1px solid rgba(59,130,246,0.18);
    border-radius: 14px;
    padding: 12px 16px;
    margin: 8px 0;
    font-size: 14px;
    color: #bfdbfe;
    animation: fadeSlideUp 0.7s ease forwards;
    transition: border-color 0.2s, background 0.2s;
}
.rcard:hover {
    border-color: rgba(139,92,246,0.4);
    background: rgba(139,92,246,0.08);
}
.rnum {
    background: linear-gradient(135deg,#8b5cf6,#3b82f6);
    color: #fff;
    border-radius: 50%;
    width: 24px;
    height: 24px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 12px;
    font-weight: 600;
    flex-shrink: 0;
}

/* ── Welcome hero ── */
.hero {
    background: linear-gradient(135deg, rgba(139,92,246,0.1), rgba(59,130,246,0.07));
    border: 1px solid rgba(139,92,246,0.2);
    border-radius: 24px;
    padding: 40px 30px;
    text-align: center;
    margin-bottom: 20px;
    animation: fadeSlideUp 0.6s ease forwards;
}
.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 28px;
    font-weight: 500;
    background: linear-gradient(135deg, #c4b5fd, #93c5fd);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 10px;
}
.hero-sub {
    color: #94a3b8;
    font-size: 15px;
    line-height: 1.7;
    max-width: 480px;
    margin: 0 auto;
}

/* ── Voice box ── */
.voice-box {
    background: rgba(139,92,246,0.06);
    border: 1px solid rgba(139,92,246,0.2);
    border-radius: 18px;
    padding: 16px 20px;
    margin-bottom: 14px;
}

/* ── Transcript badge ── */
.transcript {
    background: rgba(16,185,129,0.08);
    border: 1px solid rgba(16,185,129,0.25);
    border-radius: 12px;
    padding: 10px 16px;
    font-size: 14px;
    color: #6ee7b7;
    margin-top: 8px;
    animation: fadeSlideUp 0.4s ease forwards;
}

/* ── Emotion history item ── */
.emo-item {
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 6px 0;
    border-bottom: 1px solid rgba(255,255,255,0.05);
    font-size: 13px;
    animation: fadeSlideUp 0.3s ease forwards;
}

/* ── Quick-start buttons ── */
.stButton > button {
    background: rgba(139,92,246,0.1) !important;
    color: #c4b5fd !important;
    border: 1px solid rgba(139,92,246,0.25) !important;
    border-radius: 12px !important;
    font-size: 13px !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    background: linear-gradient(135deg,rgba(139,92,246,0.3),rgba(59,130,246,0.2)) !important;
    border-color: rgba(139,92,246,0.5) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(139,92,246,0.25) !important;
}

/* ── Chat input ── */
[data-testid="stChatInput"] {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(139,92,246,0.3) !important;
    border-radius: 18px !important;
}
[data-testid="stChatInput"] textarea { color: #e2e8f0 !important; }
[data-testid="stChatMessage"] { background: transparent !important; border: none !important; }

/* ── Metrics ── */
.stMetric {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px;
    padding: 10px 14px;
}
[data-testid="stMetricValue"] { color: #a78bfa !important; }
[data-testid="stMetricLabel"] { color: #64748b !important; font-size: 11px !important; }

/* ── Expander ── */
.streamlit-expanderHeader {
    background: rgba(255,255,255,0.03) !important;
    border: 1px solid rgba(255,255,255,0.07) !important;
    border-radius: 12px !important;
    color: #e2e8f0 !important;
}
.streamlit-expanderContent {
    background: rgba(255,255,255,0.02) !important;
    border: 1px solid rgba(255,255,255,0.05) !important;
    border-radius: 0 0 12px 12px !important;
}

/* ── Divider ── */
hr { border-color: rgba(255,255,255,0.06) !important; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(139,92,246,0.3); border-radius: 4px; }

/* ── Mood bar chart ── */
.mood-bar-wrap { margin: 6px 0; }
.mood-bar-label { font-size: 12px; color: #94a3b8; margin-bottom: 3px; }
.mood-bar-track { background: rgba(255,255,255,0.06); border-radius: 6px; height: 8px; overflow: hidden; }
.mood-bar-fill {
    height: 100%;
    border-radius: 6px;
    background: linear-gradient(90deg, #8b5cf6, #3b82f6);
    animation: barGrow 0.8s cubic-bezier(0.34,1.56,0.64,1) forwards;
}
@keyframes barGrow {
    from { width: 0%; }
}

/* ── Typing dots ── */
.typing { display: flex; gap: 5px; align-items: center; padding: 8px 0; }
.typing span {
    width: 8px; height: 8px;
    background: #8b5cf6;
    border-radius: 50%;
    animation: bounce 1.2s infinite;
}
.typing span:nth-child(2) { animation-delay: 0.2s; }
.typing span:nth-child(3) { animation-delay: 0.4s; }
@keyframes bounce {
    0%,60%,100% { transform: translateY(0); }
    30%          { transform: translateY(-8px); }
}
</style>
""", unsafe_allow_html=True)

# ── Session state ──────────────────────────────────────────────────────────────
for k, v in [("messages",[]),("emotions",[]),("count",0),("last_emotion",""),("last_emoji","💜")]:
    if k not in st.session_state:
        st.session_state[k] = v

# ── Helpers ────────────────────────────────────────────────────────────────────
def emotion_icon(e):
    e = (e or "").lower()
    for k, v in EMOTION_ICONS.items():
        if k in e: return v
    return "💜"

def call_groq(user_msg, history):
    msgs = [{"role":"system","content":SYSTEM}]
    for m in history[-10:]:
        msgs.append({"role":m["role"],"content":m["content"]})
    msgs.append({"role":"user","content":user_msg})
    r = requests.post(GROQ_URL,
        headers={"Authorization":f"Bearer {GROQ_KEY}","Content-Type":"application/json"},
        json={"model":MODEL,"messages":msgs,"temperature":0.75,"max_tokens":800}, timeout=30)
    r.raise_for_status()
    raw = r.json()["choices"][0]["message"]["content"].strip()
    raw = raw.replace("```json","").replace("```","").strip().strip("\n")
    return json.loads(raw), raw

def transcribe_audio(audio_bytes):
    files = {"file": ("audio.wav", audio_bytes, "audio/wav")}
    data  = {"model": "whisper-large-v3-turbo", "language": "en"}
    r = requests.post(WHISPER_URL,
        headers={"Authorization": f"Bearer {GROQ_KEY}"},
        files=files, data=data, timeout=30)
    r.raise_for_status()
    return r.json().get("text", "").strip()

def render_ai(data):
    icon = data.get("emoji","💜")
    emo  = data.get("emotion","").title()
    st.markdown(f"""
    <div class='etag'>
        <span class='pulse-wrap'>{icon}</span>
        Detected Emotion: <strong>{emo}</strong>
    </div>""", unsafe_allow_html=True)
    st.markdown(f"<div class='glass'><p style='font-size:15px;line-height:1.8;margin:0;'>{data.get('empathy','')}</p></div>", unsafe_allow_html=True)
    with st.expander("💡 Mental Health Insight", expanded=True):
        st.markdown(f"<div class='ibox'>{data.get('insight','')}</div>", unsafe_allow_html=True)
    with st.expander("✨ Personalized Recommendations", expanded=True):
        for i, rec in enumerate(data.get("recommendations",[]), 1):
            st.markdown(f"<div class='rcard'><div class='rnum'>{i}</div><div>{rec}</div></div>", unsafe_allow_html=True)

def mood_chart():
    if len(st.session_state.emotions) < 2:
        return
    counts = {}
    for _, emo, _ in st.session_state.emotions:
        counts[emo] = counts.get(emo, 0) + 1
    top = sorted(counts.items(), key=lambda x: -x[1])[:5]
    mx  = max(c for _, c in top)
    st.markdown("**📊 Mood Frequency**")
    for emo, cnt in top:
        pct = int(cnt / mx * 100)
        st.markdown(f"""
        <div class='mood-bar-wrap'>
            <div class='mood-bar-label'>{emotion_icon(emo)} {emo.title()} ({cnt})</div>
            <div class='mood-bar-track'><div class='mood-bar-fill' style='width:{pct}%'></div></div>
        </div>""", unsafe_allow_html=True)

def process_input(text):
    text = text.strip()
    if not text: return
    if len(text) > MAX_INPUT:
        st.warning(f"⚠️ Keep your message under {MAX_INPUT} characters ({len(text)} entered).")
        return
    st.session_state.messages.append({"role":"user","content":text})
    st.session_state.count += 1
    with st.chat_message("user", avatar="🙂"):
        st.markdown(text)
    with st.chat_message("assistant", avatar="🧠"):
        placeholder = st.empty()
        placeholder.markdown("<div class='typing'><span></span><span></span><span></span></div>", unsafe_allow_html=True)
        try:
            hist = st.session_state.messages[:-1]
            data, raw = call_groq(text, hist)
            placeholder.empty()
            st.session_state.last_emotion = data.get("emotion","")
            st.session_state.last_emoji   = data.get("emoji","💜")
            st.session_state.emotions.append(
                (emotion_icon(data.get("emotion","")), data.get("emotion",""), time.strftime("%H:%M"))
            )
            if len(st.session_state.emotions) > 20:
                st.session_state.emotions = st.session_state.emotions[-20:]
            render_ai(data)
            st.session_state.messages.append({"role":"assistant","content":raw,"parsed":data})
        except Exception as e:
            placeholder.empty()
            st.error(f"⚠️ {e}")
    st.rerun()

# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center;padding:16px 0 20px;'>
        <div style='font-size:42px;animation:fadeSlideUp 0.5s ease forwards;'>🧠</div>
        <div style='font-family:Playfair Display,serif;font-size:22px;font-weight:500;
                    background:linear-gradient(135deg,#c4b5fd,#93c5fd);
                    -webkit-background-clip:text;-webkit-text-fill-color:transparent;
                    margin-top:6px;'>MindSpace</div>
        <div style='font-size:11px;color:#64748b;margin-top:4px;letter-spacing:0.5px;'>
            EMPATHETIC WELLNESS AI · GROQ
        </div>
    </div>""", unsafe_allow_html=True)
    st.markdown("---")

    c1, c2 = st.columns(2)
    c1.metric("Messages", len(st.session_state.messages))
    c2.metric("Check-ins", st.session_state.count)

    if st.session_state.last_emotion:
        ico = st.session_state.last_emoji
        st.markdown(f"""
        <div style='background:linear-gradient(135deg,rgba(139,92,246,0.1),rgba(59,130,246,0.07));
                    border:1px solid rgba(139,92,246,0.25);border-radius:16px;
                    padding:14px;text-align:center;margin:12px 0;
                    animation:fadeSlideUp 0.4s ease forwards;'>
            <div style='font-size:10px;color:#64748b;text-transform:uppercase;letter-spacing:1px;'>Current Mood</div>
            <div style='font-size:30px;margin:8px 0;'>{ico}</div>
            <div style='font-size:15px;color:#c4b5fd;font-weight:500;'>{st.session_state.last_emotion.title()}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("---")
    mood_chart()
    st.markdown("---")

    st.markdown("<div style='font-size:13px;font-weight:500;color:#94a3b8;margin-bottom:8px;'>📜 Emotion History</div>", unsafe_allow_html=True)
    if st.session_state.emotions:
        for ico, emo, ts in reversed(st.session_state.emotions[-6:]):
            st.markdown(f"""
            <div class='emo-item'>
                <span style='font-size:16px;'>{ico}</span>
                <span style='color:#c4b5fd;'>{emo.title()}</span>
                <span style='margin-left:auto;color:#475569;font-size:11px;'>{ts}</span>
            </div>""", unsafe_allow_html=True)
    else:
        st.markdown("<div style='color:#475569;font-size:13px;'>No emotions tracked yet</div>", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("<div style='font-size:13px;font-weight:500;color:#94a3b8;margin-bottom:8px;'>⚡ Quick Start</div>", unsafe_allow_html=True)
    for ico, prompt in QUICK_PROMPTS:
        if st.button(f"{ico}  {prompt}", key=prompt, use_container_width=True):
            st.session_state["_pending"] = prompt
            st.rerun()

    st.markdown("---")
    if st.button("🗑️  Clear Chat", use_container_width=True):
        for k in ["messages","emotions","count","last_emotion","last_emoji"]:
            st.session_state[k] = [] if k in ["messages","emotions"] else (0 if k=="count" else ("💜" if k=="last_emoji" else ""))
        st.rerun()

    st.markdown("""
    <div style='margin-top:16px;padding:12px;
                background:rgba(251,146,60,0.06);
                border:1px solid rgba(251,146,60,0.18);
                border-radius:12px;font-size:11px;
                color:#78716c;line-height:1.6;'>
        ⚠️ <b style='color:#fb923c;'>Disclaimer:</b> AI companion only — not a licensed therapist.
        Seek professional help for serious concerns.
    </div>""", unsafe_allow_html=True)

# ── Main header ────────────────────────────────────────────────────────────────
st.markdown("""
<div style='display:flex;align-items:center;gap:12px;margin-bottom:4px;'>
    <div style='font-family:Playfair Display,serif;font-size:28px;font-weight:500;
                background:linear-gradient(135deg,#c4b5fd,#93c5fd,#6ee7b7);
                -webkit-background-clip:text;-webkit-text-fill-color:transparent;'>
        🌿 MindSpace
    </div>
</div>
<div style='font-size:13px;color:#64748b;margin-bottom:18px;letter-spacing:0.2px;'>
    Speak or type how you feel — Groq AI listens with empathy
</div>
""", unsafe_allow_html=True)

# ── Voice Input ────────────────────────────────────────────────────────────────
st.markdown("<div class='voice-box'>", unsafe_allow_html=True)
st.markdown("<div style='font-size:14px;font-weight:500;color:#c4b5fd;margin-bottom:10px;'>🎙️ Voice Input — Record your feelings</div>", unsafe_allow_html=True)

audio = mic_recorder(
    start_prompt="🔴  Start Recording",
    stop_prompt="⏹️  Stop & Analyze",
    just_once=True,
    use_container_width=True,
    key="mic"
)

if audio and audio.get("bytes"):
    with st.spinner("🎙️ Transcribing with Whisper…"):
        try:
            transcript = transcribe_audio(audio["bytes"])
            if transcript:
                st.markdown(f"<div class='transcript'>📝 Transcribed: <em>\"{transcript}\"</em></div>", unsafe_allow_html=True)
                st.session_state["_pending"] = transcript
                st.rerun()
            else:
                st.warning("Could not transcribe. Please try again or type below.")
        except Exception as e:
            st.error(f"Transcription error: {e}")

st.markdown("</div>", unsafe_allow_html=True)

# ── Welcome hero ───────────────────────────────────────────────────────────────
if not st.session_state.messages:
    st.markdown("""
    <div class='hero'>
        <div style='font-size:40px;margin-bottom:12px;'>💜</div>
        <div class='hero-title'>Welcome to your safe space</div>
        <div class='hero-sub'>
            Share how you're feeling by <b style='color:#c4b5fd;'>speaking</b> (click the mic above)
            or <b style='color:#93c5fd;'>typing</b> below.<br>
            I'll detect your emotion and respond with empathy, insights, and personalized recommendations.
        </div>
        <div style='display:flex;justify-content:center;gap:20px;margin-top:20px;flex-wrap:wrap;'>
            <div style='font-size:12px;color:#64748b;'>🎭 Emotion Detection</div>
            <div style='font-size:12px;color:#64748b;'>💡 Psychology Insights</div>
            <div style='font-size:12px;color:#64748b;'>✨ Personalized Recs</div>
            <div style='font-size:12px;color:#64748b;'>📊 Mood Tracking</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ── Chat history ───────────────────────────────────────────────────────────────
for msg in st.session_state.messages:
    if msg["role"] == "user":
        with st.chat_message("user", avatar="🙂"):
            st.markdown(msg["content"])
    else:
        with st.chat_message("assistant", avatar="🧠"):
            if "parsed" in msg:
                render_ai(msg["parsed"])
            else:
                st.markdown(msg["content"])

# ── Handle pending (quick-start / voice) ──────────────────────────────────────
if "_pending" in st.session_state:
    text = st.session_state.pop("_pending")
    process_input(text)

# ── Text chat input ────────────────────────────────────────────────────────────
if typed := st.chat_input("Type how you feel… 💬"):
    process_input(typed)
