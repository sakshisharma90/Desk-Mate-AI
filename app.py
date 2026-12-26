import os
import json
import tempfile
import streamlit as st
import time
import streamlit.components.v1 as components
from dotenv import load_dotenv
from google import genai
import base64

def get_base64_image(image_path: str) -> str:
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

# Load API key from .env file
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

st.set_page_config(
    page_title="Desk-Mate",
    page_icon="📖",
    layout="wide",
)
st.markdown(
    """
    <style>
    /* Personalized Welcome Banner + Animation */
@keyframes welcomeSlideDown {
    0% {
        opacity: 0;
        transform: translateY(-14px) scale(0.98);
    }
    100% {
        opacity: 1;
        transform: translateY(0) scale(1);
    }
}

@keyframes waveHand {
    0%, 100% { transform: rotate(0deg); }
    20% { transform: rotate(16deg); }
    40% { transform: rotate(-10deg); }
    60% { transform: rotate(14deg); }
    80% { transform: rotate(-4deg); }
}

.welcome-banner {
    background: rgba(255, 253, 249, 0.85);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(230, 221, 208, 0.9);
    border-radius: 16px;
    padding: 14px 20px;
    margin-bottom: 18px;
    box-shadow: 0 10px 26px -10px rgba(44, 38, 33, 0.14);
    display: flex;
    align-items: center;
    justify-content: space-between;
    animation: welcomeSlideDown 0.65s cubic-bezier(0.22, 1, 0.36, 1) forwards;
}

.welcome-banner-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.35rem;
    font-weight: 700;
    color: #2C2621;
    margin: 0;
}

.welcome-wave {
    display: inline-block;
    transform-origin: 70% 70%;
    animation: waveHand 1.4s ease-in-out 0.35s 2;
}

.welcome-course-badge {
    background: rgba(217, 119, 6, 0.12);
    color: #B45309;
    border: 1px solid rgba(217, 119, 6, 0.25);
    border-radius: 999px;
    padding: 5px 14px;
    font-size: 0.82rem;
    font-weight: 600;
    white-space: nowrap;
}
    .stApp {
        background-image:
            linear-gradient(rgba(250, 247, 242, 0.45), rgba(250, 247, 242, 0.45)),
            url("https://png.pngtree.com/thumb_back/fh260/background/20240725/pngtree-working-space-or-office-desk-concept-of-study-white-wall-background-image_15918184.jpg") !important;
        background-size: cover !important;
        background-position: center !important;
        background-attachment: fixed !important;
    }

    /* Frosted glass styling so your text stays crisp and readable */
    div[data-testid="stForm"],
    div[data-testid="stVerticalBlockBorderWrapper"]
     /* 1. Match sidebar to the frosted-glass theme */
section[data-testid="stSidebar"] {
    background: rgba(255, 253, 249, 0.78) !important;
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border-right: 1px solid rgba(230, 221, 208, 0.8) !important;
}

/* 2. Hide Streamlit's top bar & Deploy button */
header[data-testid="stHeader"] {
    background: transparent !important;
}
.stDeployButton {
    display: none !important;
}

/* 3. Subtle 3D lift on buttons */
.stButton > button {
    transition: transform 0.15s ease, box-shadow 0.15s ease !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 18px -4px rgba(44, 38, 33, 0.2) !important;
} {
        background: rgba(255, 253, 249, 0.90) !important;
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(230, 221, 208, 0.9) !important;
        border-radius: 18px !important;
        box-shadow: 0 18px 38px -12px rgba(44, 38, 33, 0.16) !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)
import base64
import os

def get_base64_image(image_path: str) -> str:
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

# Apply full-screen 3D desk background + frosted glass card styling
bg_css = ""
if os.path.exists("desk_bg.jpg"):
    bg_b64 = get_base64_image("desk_bg.jpg")
    bg_css = f"""
    .stApp {{
        background-image:
            linear-gradient(rgba(250, 247, 242, 0.38), rgba(250, 247, 242, 0.38)),
            url("data:image/jpeg;base64,{bg_b64}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    """
else:
    bg_css = """
    .stApp {
        background-color: #FAF7F2;
        background-image: radial-gradient(#D6CCC2 0.85px, transparent 0.85px);
        background-size: 24px 24px;
    }
    """

st.markdown(
    f"""
    <style>
    {bg_css}

    /* Frosted glass styling for forms & upload containers */
    div[data-testid="stForm"],
    div[data-testid="stVerticalBlockBorderWrapper"] {{
        background: rgba(255, 253, 249, 0.88) !important;
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(230, 221, 208, 0.9) !important;
        border-radius: 18px !important;
        box-shadow: 0 18px 38px -12px rgba(44, 38, 33, 0.16) !important;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)
# --- FRONT PAGE: USER REGISTRATION ---
if "registered" not in st.session_state:
    st.session_state.registered = False
    st.session_state.user_name = ""
    st.session_state.user_course = ""

if not st.session_state.registered:
    bg_style = ""

    with st.form("register_form"):
        st.markdown('<h1 class="welcome-title">Desk-Mate AI</h1>', unsafe_allow_html=True)
        st.markdown('<p class="welcome-sub">FROM MESSY NOTES TO EXAM-READY RECALL.</p>', unsafe_allow_html=True)
        name_input = st.text_input("Your Name", placeholder="e.g., Sakshi Sharma")
        course_input = st.text_input("Current Class / Course", placeholder="e.g., B.Tech ECE - Sem 5")
        submitted = st.form_submit_button("Start Studying →", type="primary", use_container_width=True)

        if submitted:
            if not name_input.strip() or not course_input.strip():
                st.warning("Please enter both your name and current class/course.")
            else:
                st.session_state.user_name = name_input.strip()
                st.session_state.user_course = course_input.strip()
                st.session_state.registered = True
                st.rerun()

    st.stop()
    user_name = st.session_state.get("user_name") or "Student"
user_course = st.session_state.get("user_course") or "Study Workspace"
user_name = st.session_state.get("user_name") or "Student"
user_course = st.session_state.get("user_course") or "Study Workspace"
st.markdown(
    f"""
    <div class="welcome-banner">
        <div class="welcome-banner-title">
            <span class="welcome-wave">👋</span> Welcome back, {user_name}!
        </div>
        <div class="welcome-course-badge">{user_course}</div>
    </div>
    """,
    unsafe_allow_html=True,
)

   
# Sidebar settings
with st.sidebar:
    st.markdown("### ⚙️ Quiz Settings")
    num_questions = st.slider("Number of questions", min_value=3, max_value=10, value=5)
    difficulty = st.selectbox("Difficulty", ["Easy", "Medium", "Hard"])
    st.markdown("### 🎯 Study Mode")
    study_mode = st.selectbox(
        "What do you want to generate?",
        [
            "Practice MCQs",
            "Flashcards",
            "Quick Summary",
            "14-Mark Exam Notes",
        ],
    )
    st.divider()
    st.markdown("### ⏱️ Exam Timer")
    timer_enabled = st.toggle("Enable Timer Mode", value=False)
    timer_minutes = st.slider(
        "Time limit (minutes)",
        min_value=1,
        max_value=15,
        value=5,
        disabled=not timer_enabled,
    )
    st.divider()
    st.caption("Supports **typed PDFs**, **scanned/handwritten PDFs**, **images (.png/.jpg)**, and **pasted text**.")
    
# Input options inside a clean card
with st.container(border=True):
    tab1, tab2 = st.tabs(["📄 Upload PDF or Photo", "✍️ Paste Notes"])
    uploaded_pdf = None
    pasted_notes = ""

    with tab1:
        uploaded_pdf = st.file_uploader(
            "Drop your study material here",
            type=["pdf", "png", "jpg", "jpeg"],
        )
        if uploaded_pdf is not None:
            st.success(f"Ready to analyze: **{uploaded_pdf.name}**")

    with tab2:
        pasted_notes = st.text_area(
            "Paste your lecture notes here",
            height=180,
            placeholder="Paste a paragraph, topic summary, or formulas...",
        )
    def generate_study_content(mode: str, count: int, level: str, pdf_file=None, text_notes: str = ""):
        if mode == "Practice MCQs":
            prompt = f"""
Create {count} {level}-level multiple-choice questions based ONLY on the provided study material.
Read all written text, scanned pages, diagrams, and images carefully.
Return strictly valid JSON as a list of objects, with no extra text or markdown fences.
Each object must have:
- "question": string
- "options": list of 4 strings
- "answer": exact matching string from options
- "explanation": clear 2-3 sentence explanation of why the correct answer is right
- "option_feedback": an object (dictionary) mapping EACH of the 4 option strings to a concise 1-sentence explanation of why that specific option is correct or incorrect.
"""
        elif mode == "Flashcards":
            prompt = f"""
Create {count} study flashcards covering the most important concepts, definitions, and formulas from the provided study material.
Read all written text, scanned pages, diagrams, and images carefully.
Return strictly valid JSON as a list of objects, with no extra text or markdown fences.
Each object must have:
- "front": short question, term, or prompt
- "back": clear, simplified answer or formula
"""
        elif mode == "Quick Summary":
            prompt = (
                "Create a clean, well-structured summary of the provided study material in easy language.\n"
                "Include:\n"
                "- **Key Overview** (3-4 bullet points)\n"
                "- **Important Terms & Definitions**\n"
                "- **Key Formulas / Rules** (if any appear in the material)\n"
                "- **Quick Exam Revision Tips**\n"
                "Use Markdown headings and bullet points. Do not wrap the response in JSON."
            )
        else:  # 14-Mark Exam Notes
            prompt = (
                "Convert the provided study material into structured, simplified study notes tailored for a **14-mark university exam question**.\n"
                "Use easy, student-friendly language and cover all important topics from the material.\n"
                "Format with clear Markdown headings:\n"
                "1. **Introduction / Definition**\n"
                "2. **Core Concept & Detailed Explanation** (broken into clear subheadings and bullet points)\n"
                "3. **Architecture / Flowchart / Diagram** (using clean ASCII/text art flowcharts or block diagrams)\n"
                "4. **Formulas / Key Parameters** (if applicable)\n"
                "5. **Advantages, Disadvantages & Applications** (if applicable)\n"
                "6. **Conclusion / Exam Tip**\n"
                "Do not wrap the response in JSON."
            )

        uploaded_to_gemini = None
        tmp_path = None
        try:
            if pdf_file is not None:
                ext = os.path.splitext(pdf_file.name)[1] or ".pdf"
                with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
                    tmp.write(pdf_file.getvalue())
                    tmp_path = tmp.name

                uploaded_to_gemini = client.files.upload(file=tmp_path)
                contents = [uploaded_to_gemini, prompt]
            else:
                contents = f"{prompt}\n\nStudy Notes:\n{text_notes[:12000]}"

            response = None
            for attempt in range(3):
                try:
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=contents,
                    )
                    break
                except Exception as e:
                    if "503" in str(e) and attempt < 2:
                        time.sleep(2)
                        continue
                    raise e

            raw = response.text.strip()
            if mode in ("Practice MCQs", "Flashcards"):
                if raw.startswith("```"):
                    raw = raw.split("```")[1]
                    if raw.startswith("json"):
                        raw = raw[4:]
                    raw = raw.strip()
                return json.loads(raw)
            return raw
        finally:
            if tmp_path and os.path.exists(tmp_path):
                os.remove(tmp_path)
            if uploaded_to_gemini is not None:
                try:
                    client.files.delete(name=uploaded_to_gemini.name)
                except Exception:
                    pass

# Generate button
# Generate button
button_label = f"✨ Generate {study_mode}"
if st.button(button_label, type="primary", use_container_width=True):
    if uploaded_pdf is None and not pasted_notes.strip():
        st.warning("Please upload a PDF/photo or paste some notes first.")
    else:
        with st.spinner(f"Reading your notes and creating {study_mode}..."):
            try:
                result = generate_study_content(
                    study_mode,
                    num_questions,
                    difficulty,
                    pdf_file=uploaded_pdf,
                    text_notes=pasted_notes,
                )
                st.session_state.generated_content = result
                st.session_state.output_mode = study_mode
                st.session_state.user_answers = {}
                st.session_state.submitted = False
                st.session_state.start_time = time.time()
                st.session_state.timer_enabled = timer_enabled
                st.session_state.timer_seconds = timer_minutes * 60
                st.session_state.elapsed_seconds = None
            except Exception as e:
                st.error(f"Something went wrong: {e}")

# Display generated output based on selected mode
mode_out = st.session_state.get("output_mode")
content_out = st.session_state.get("generated_content")

if content_out:
    st.markdown("---")

    # --- MODE 1: PRACTICE MCQS ---
    if mode_out == "Practice MCQs":
        st.subheader("📝 Practice Quiz")

        if st.session_state.get("timer_enabled") and not st.session_state.get("submitted"):
            elapsed = int(time.time() - st.session_state.get("start_time", time.time()))
            remaining = max(0, st.session_state.get("timer_seconds", 300) - elapsed)
            components.html(
                f"""<div id="timer-box" style="
                    font-family: 'Plus Jakarta Sans', sans-serif;
                    background: #FEF3C7;
                    color: #B45309;
                    border: 1px solid #FDE68A;
                    border-radius: 12px;
                    padding: 10px 16px;
                    font-size: 16px;
                    font-weight: 700;
                    display: inline-flex;
                    align-items: center;
                    gap: 8px;
                    box-shadow: 0 4px 10px rgba(180, 83, 9, 0.12);
                ">
                    ⏱️ Time Remaining: <span id="countdown">--:--</span>
                </div>
                <script>
                    let remaining = {remaining};
                    const el = document.getElementById("countdown");
                    const box = document.getElementById("timer-box");
                    function update() {{
                        const m = String(Math.floor(remaining / 60)).padStart(2, '0');
                        const s = String(remaining % 60).padStart(2, '0');
                        el.textContent = m + ":" + s;
                        if (remaining <= 0) {{
                            box.style.background = "#FEE2E2";
                            box.style.color = "#B91C1C";
                            box.style.borderColor = "#FECACA";
                            el.textContent = "00:00 (Time's up!)";
                            return;
                        }}
                        if (remaining <= 30) {{
                            box.style.background = "#FFEDD5";
                            box.style.color = "#C2410C";
                        }}
                        remaining--;
                        setTimeout(update, 1000);
                    }}
                    update();
                </script>""",
                height=60,
            )

        for i, q in enumerate(content_out):
            with st.container(border=True):
                st.markdown(f"**Q{i + 1}. {q['question']}**")
                st.session_state.user_answers[i] = st.radio(
                    label=f"Select answer for Q{i + 1}",
                    options=q["options"],
                    key=f"q_{i}",
                    label_visibility="collapsed",
                )

        if st.button("Submit Answers", type="primary", use_container_width=True):
            if st.session_state.get("elapsed_seconds") is None and st.session_state.get("start_time"):
                st.session_state.elapsed_seconds = int(time.time() - st.session_state.start_time)
            st.session_state.submitted = True

        if st.session_state.get("submitted"):
            total = len(content_out)
            score = sum(
                1
                for i, q in enumerate(content_out)
                if st.session_state.user_answers.get(i) == q["answer"]
            )
            pct = int((score / total) * 100)

            elapsed_sec = st.session_state.get("elapsed_seconds")
            if elapsed_sec is not None:
                mins, secs = divmod(elapsed_sec, 60)
                time_str = f"{mins}m {secs:02d}s"
            else:
                time_str = "—"

            st.markdown("---")
            st.subheader("📊 Results & Detailed Explanations")

            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Score", f"{score} / {total}")
            if pct >= 80:
                if not st.session_state.get("celebrated"):
                    st.balloons()
                    st.session_state.celebrated = True
                st.success(f"🎉 Awesome job! You scored **{pct}%** — you're exam ready!")
            elif pct >= 50:
                st.info(f"👍 Solid effort (**{pct}%**)! Review the wrong answers below to lock it in.")
            else:
                st.warning(f"💪 Keep going (**{pct}%**)! Try switching to **Flashcards** or **Quick Summary** for a quick revision.") 
            col2.metric("Accuracy", f"{pct}%")
            col3.metric("Difficulty", difficulty)
            col4.metric("Time Taken", time_str)
            st.progress(score / total)

            if st.session_state.get("timer_enabled") and elapsed_sec and elapsed_sec > st.session_state.get("timer_seconds", 300):
                st.warning("⏰ You finished after the timer ran out — great practice! Try again to beat the clock.")

            for i, q in enumerate(content_out):
                chosen = st.session_state.user_answers.get(i)
                correct = q["answer"]
                opt_feedback = q.get("option_feedback", {})

                with st.container(border=True):
                    if chosen == correct:
                        st.success(f"**Q{i + 1}: Correct!**")
                        st.markdown(f"**Your answer:** {chosen}")
                        st.markdown(f"**Why it's right:** {q['explanation']}")
                    else:
                        st.error(f"**Q{i + 1}: Incorrect**")
                        why_wrong = opt_feedback.get(
                            chosen,
                            "This option doesn't match the concept described in your study notes.",
                        )
                        st.markdown(f"**Your answer:** {chosen}")
                        st.markdown(f"**Why your answer is wrong:** {why_wrong}")
                        st.markdown(f"**Correct answer:** {correct}")
                        st.markdown(f"**Explanation:** {q['explanation']}")

    # --- MODE 2: FLASHCARDS (3D Flip Cards) ---
    elif mode_out == "Flashcards":
        st.subheader("🗂️ 3D Study Flashcards")
        st.caption("Click any card to flip it in 3D and reveal the answer.")

        cards_html = ""
        for i, card in enumerate(content_out):
            front = str(card.get("front", "")).replace("`", "\\`").replace("<", "&lt;").replace(">", "&gt;")
            back = str(card.get("back", "")).replace("`", "\\`").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br>")
            cards_html += f"""
            <div class="flip-card" onclick="this.classList.toggle('flipped')">
                <div class="flip-card-inner">
                    <div class="flip-card-front">
                        <span class="card-num">Card {i + 1}</span>
                        <div class="card-text">{front}</div>
                        <span class="tap-hint">Tap to flip ↻</span>
                    </div>
                    <div class="flip-card-back">
                        <span class="card-num">Answer</span>
                        <div class="card-text">{back}</div>
                        <span class="tap-hint">Tap to flip back ↺</span>
                    </div>
                </div>
            </div>
            """

        components.html(
            f"""
            <style>
                @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700&display=swap');
                body {{
                    margin: 0;
                    padding: 4px;
                    font-family: 'Plus Jakarta Sans', sans-serif;
                    background: transparent;
                }}
                .grid {{
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
                    gap: 18px;
                }}
                .flip-card {{
                    background-color: transparent;
                    height: 190px;
                    perspective: 1000px;
                    cursor: pointer;
                }}
                .flip-card-inner {{
                    position: relative;
                    width: 100%;
                    height: 100%;
                    text-align: center;
                    transition: transform 0.65s cubic-bezier(0.4, 0.2, 0.2, 1);
                    transform-style: preserve-3d;
                }}
                .flip-card.flipped .flip-card-inner {{
                    transform: rotateY(180deg);
                }}
                .flip-card-front, .flip-card-back {{
                    position: absolute;
                    width: 100%;
                    height: 100%;
                    backface-visibility: hidden;
                    -webkit-backface-visibility: hidden;
                    border-radius: 16px;
                    padding: 18px;
                    box-sizing: border-box;
                    display: flex;
                    flex-direction: column;
                    justify-content: space-between;
                    align-items: center;
                    box-shadow: 0 12px 24px -8px rgba(44, 38, 33, 0.14);
                }}
                .flip-card-front {{
                    background: linear-gradient(145deg, #FFFFFF, #F4EFE6);
                    border: 1px solid #E2D9CC;
                    color: #2C2621;
                }}
                .flip-card-back {{
                    background: linear-gradient(145deg, #FEF3C7, #FDE68A);
                    border: 1px solid #F59E0B;
                    color: #451A03;
                    transform: rotateY(180deg);
                }}
                .card-num {{
                    font-size: 11px;
                    font-weight: 700;
                    letter-spacing: 0.08em;
                    text-transform: uppercase;
                    color: #B45309;
                }}
                .card-text {{
                    font-size: 14.5px;
                    font-weight: 600;
                    line-height: 1.45;
                    overflow-y: auto;
                    max-height: 115px;
                }}
                .tap-hint {{
                    font-size: 11px;
                    color: #78716C;
                }}
            </style>
            <div class="grid">{cards_html}</div>
            """,
            height=max(240, ((len(content_out) + 1) // 2) * 220),
            scrolling=True,
        )

    # --- MODE 3 & 4: QUICK SUMMARY / 14-MARK EXAM NOTES ---
    else:
        st.subheader(f"📄 {mode_out}")
        with st.container(border=True):
            st.markdown(content_out)