# 📋 SOP Generator for Business Workflows

The Standard Operating Procedure (SOP) generator built with **Groq + Llama 3.1**, **multi-step LLM chaining**, and **Streamlit**.

Describe any business process in 2–3 sentences, answer 5 clarifying questions, and get a fully structured, downloadable SOP document instantly.

## 🚀 Features
- 5-question guided interview using LLM context chaining
- Generates structured 8-section SOP
- Download as Word (.docx)
- Powered by Groq's ultra-fast inference

## 🛠️ Tech Stack
| Layer | Technology |
|-------|------------|
| LLM | Llama 3.1 8B via Groq API |
| Frontend | Streamlit |
| Export | python-docx |
| Hosting | Streamlit Community Cloud |

## 🚀 Live Demo

👉 [Test the App](https://sop-generator-uq87bphsngdpeqovdlhezi.streamlit.app/)

## ⚙️ Run Locally

```bash
git clone https://github.com/Charithat6505/sop-generator.git
cd sop-generator
python -m venv venv
```
## SOP Generator
Turns a two-line description of any business process into a complete, ready-to-share Standard Operating Procedure — no templates, no formatting headaches.

This tool runs a short guided interview to understand your process, then uses an LLM to draft a full SOP document you can download as a Word file.

## How it works

1. **Describe the process-** Type a short summary of what the process does (2–3 sentences is enough).
2. **Answer a quick interview-** The app asks five follow-up questions covering who's involved, what tools/systems are used, expected timelines, edge cases, and compliance needs. Each answer feeds into the next question, so the interview adapts as it goes.
3. **Get your SOP-** The model pulls everything from the conversation together into a structured document.
4. **Download it-** Export straight to `.docx`, formatted and ready to drop into your company wiki, onboarding folder, or compliance binder.

## What's in the final document

- Title & Purpose
- Scope
- Roles & Responsibilities
- Prerequisites / Tools Needed
- Step-by-Step Procedure
- Decision Points
- Exception Handling
- Review & Sign-off

## Built with

- **Streamlit** for the interface and conversation flow
- **Groq (Llama 3.1 8B)** for fast inference on the interview and drafting steps
- **python-docx** for generating the downloadable Word file

## Getting it running locally

```bash
git clone https://github.com/Charithat6505/sop-generator.git
cd sop-generator
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
pip install -r requirements.txt
```
Configure Environment Variables

Create a `.env` file in the project root directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

You can get a free API key from Groq Console:
https://console.groq.com<br>
Then launch:

```bash
streamlit run app.py
```

## Project layout

```
sop-generator/
├── app.py              # Streamlit app + interview flow
├── chain.py            # Interview logic and SOP drafting
├── prompts.py          # Prompt templates
├── requirements.txt
├── .env.example
├── .gitignore
└── sample_sops/        # Example outputs from testing
```

## Notes on the approach

The interview isn't a fixed checklist — each question is generated with the prior answers in context, so the follow-up questions stay relevant to the specific process being documented rather than feeling generic.

Conversation state (answers so far, which question you're on, the generated draft) is held in Streamlit's session state, since the whole script re-runs on every interaction.

## Key Concepts

AI-Guided Interview Workflow — The system collects process information through a structured interview, where each question is generated based on previous user responses to ensure comprehensive and relevant data gathering.

Context-Aware SOP Generation — Instead of generating an SOP from a single prompt, the application maintains conversation history and uses it as context to create detailed, accurate, and process-specific SOP documents.

Session State Management — Streamlit's st.session_state is used to preserve interview progress, user responses, current questions, and generated SOPs across application reruns, ensuring a seamless user experience.

Automated Document Creation — The generated SOP is automatically formatted into a professional structure and can be exported as a Microsoft Word (.docx) document for easy sharing and editing.

## 📄 License
MIT License — free to use and modify.

## 👤 Author
**Charitha.T** — [Charithat6505](https://github.com/Charithat6505)
