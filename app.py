import streamlit as st
from io import BytesIO
from docx import Document
from chain import get_interview_question, generate_sop

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title=" SOP Generator",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded"
)

TOTAL_QUESTIONS = 5

# ─── Session State Init ─────────────────────────────────────────────────────────
def init_state():
    defaults = {
        "stage": "describe",          # describe → interview → generating → result
        "process_description": "",
        "conversation_history": [],
        "current_question": 0,
        "current_q_text": "",
        "generated_sop": "",
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val

init_state()

# ─── Custom Styling ───────────────────────────────────────
st.markdown("""
<style>
.hero-box {
    background: linear-gradient(135deg,#1E3A8A,#2563EB);
    padding: 2rem;
    border-radius: 15px;
    color: white;
    text-align: center;
    margin-bottom: 1rem;
}
.stButton > button {
    border-radius: 10px;
    height: 3rem;
    font-weight: 600;
}
.stDownloadButton > button {
    border-radius: 10px;
    height: 3rem;
    font-weight: 600;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("📋 SOP Generator")

    st.markdown("""
### Workflow

1️⃣ Describe Process

2️⃣ Answer 5 Questions

3️⃣ Generate SOP

4️⃣ Download SOP

---

### Tech Stack

- Groq API
- Llama 3.1
- Streamlit
- python-docx
""")

    st.divider()

    st.info(
        "Generate professional Standard Operating Procedures using AI."
    )


# ─── Helper: build .docx from SOP text ─────────────────────────────────────────
def build_docx(sop_text: str) -> BytesIO:
    doc = Document()
    doc.add_heading("Standard Operating Procedure", 0)
    for line in sop_text.split("\n"):
        line = line.strip()
        if not line:
            continue
        if line.startswith("##"):
            doc.add_heading(line.replace("##", "").strip(), level=2)
        elif line.startswith("#"):
            doc.add_heading(line.replace("#", "").strip(), level=1)
        else:
            doc.add_paragraph(line)
    buf = BytesIO()
    doc.save(buf)
    buf.seek(0)
    return buf


# ─── UI ────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-box">
<h1>📋 SOP Generator</h1>
<p>
Generate professional Standard Operating Procedures
through an AI-guided interview process powered by Groq.
</p>
</div>
""", unsafe_allow_html=True)

st.divider()


# ══════════════════════════════════════════════════════════
# STAGE 1: Process Description
# ══════════════════════════════════════════════════════════
if st.session_state.stage == "describe":
    st.subheader("Step 1 — Describe your process")
    st.markdown("Write 2–3 sentences about the business process you want to document.")

    process_input = st.text_area(
        label="Process Description",
        placeholder="e.g. Our employee onboarding process starts when HR receives a signed offer letter. It involves IT setup, orientation sessions, and manager introductions over the first two weeks.",
        height=150,
        label_visibility="collapsed"
    )

    if st.button("Start Interview →", type="primary", use_container_width=True):
        if not process_input.strip():
            st.warning("Please describe your process before continuing.")
        else:
            st.session_state.process_description = process_input.strip()
            # Seed conversation history with the process description
            st.session_state.conversation_history = [
                {"role": "user", "content": f"I need to document this business process:\n\n{process_input.strip()}"}
            ]
            # Get first question
            q_text = get_interview_question(0, st.session_state.conversation_history)
            st.session_state.current_q_text = q_text
            st.session_state.conversation_history.append(
                {"role": "assistant", "content": q_text}
            )
            st.session_state.stage = "interview"
            st.rerun()


# ══════════════════════════════════════════════════════════
# STAGE 2: Interview
# ══════════════════════════════════════════════════════════
elif st.session_state.stage == "interview":
    q_num = st.session_state.current_question + 1
    st.subheader(f"Step 2 — Interview ({q_num} of {TOTAL_QUESTIONS})")

    # Progress bar
    st.progress(q_num / TOTAL_QUESTIONS)

    # NOTE: Previous questions/answers are intentionally NOT displayed here.
    # They're still kept in st.session_state.conversation_history and passed
    # to the AI for context — just not rendered, so only the current
    # question is visible on screen (no scrolling through old Q&As).

    # Current question + answer input
    with st.chat_message("assistant"):
        st.markdown(st.session_state.current_q_text)

    answer = st.text_area("Your answer:", height=120, key=f"answer_{q_num}")

    if st.button("Next →", type="primary", use_container_width=True):
        if not answer.strip():
            st.warning("Please answer the question before continuing.")
        else:
            # Save answer to history
            st.session_state.conversation_history.append(
                {"role": "user", "content": answer.strip()}
            )
            next_q_index = st.session_state.current_question + 1

            if next_q_index < TOTAL_QUESTIONS:
                # Get next question
                q_text = get_interview_question(next_q_index, st.session_state.conversation_history)
                st.session_state.current_q_text = q_text
                st.session_state.conversation_history.append(
                    {"role": "assistant", "content": q_text}
                )
                st.session_state.current_question = next_q_index
                st.rerun()
            else:
                # All questions answered → generate SOP
                st.session_state.stage = "generating"
                st.rerun()


# ══════════════════════════════════════════════════════════
# INTERMEDIATE: Generating
# ══════════════════════════════════════════════════════════
elif st.session_state.stage == "generating":
    with st.spinner("Generating your SOP... this takes about 10 seconds ⏳"):
        sop = generate_sop(
            st.session_state.process_description,
            st.session_state.conversation_history
        )
        st.session_state.generated_sop = sop
        st.session_state.stage = "result"
        st.rerun()


# ══════════════════════════════════════════════════════════
# STAGE 3: Result
# ══════════════════════════════════════════════════════════
elif st.session_state.stage == "result":
    st.success("SOP Generated Successfully!")

    st.markdown("""
# 📄 Generated Standard Operating Procedure

Review the generated SOP below and download it as a Word document.
""")
    st.markdown("---")
    st.markdown(st.session_state.generated_sop)
    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        docx_file = build_docx(st.session_state.generated_sop)
        st.download_button(
            label="⬇️ Download as Word (.docx)",
            data=docx_file,
            file_name="generated_sop.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            use_container_width=True
        )

    with col2:
        if st.button("🔄 Generate Another SOP", use_container_width=True):
            # Reset everything
            for key in ["stage", "process_description", "conversation_history",
                        "current_question", "current_q_text", "generated_sop"]:
                del st.session_state[key]
            st.rerun()