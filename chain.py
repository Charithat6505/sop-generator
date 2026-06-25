import os
from groq import Groq
from dotenv import load_dotenv
from prompts import SOP_SYSTEM_PROMPT, INTERVIEW_QUESTIONS

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "llama-3.1-8b-instant"


def ask_groq(messages: list) -> str:
    """Send messages to Groq and return the assistant's reply."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": SOP_SYSTEM_PROMPT}] + messages,
        temperature=0.7,
        max_tokens=2000,
    )
    return response.choices[0].message.content.strip()


def get_interview_question(question_index: int, conversation_history: list) -> str:
    """
    Get the next interview question, contextualized by conversation so far.
    For Q1 we return a fixed opener; for later ones we let the LLM phrase it
    naturally based on the conversation history.
    """
    if question_index == 0:
        return INTERVIEW_QUESTIONS[0]

    # Let the LLM rephrase / follow up naturally
    messages = conversation_history + [
        {
            "role": "user",
            "content": (
                f"Based on everything shared so far, ask the following question naturally "
                f"as part of our interview. Only ask this single question, no preamble:\n\n"
                f"{INTERVIEW_QUESTIONS[question_index]}"
            ),
        }
    ]
    return ask_groq(messages)


def generate_sop(process_description: str, conversation_history: list) -> str:
    """Generate the full SOP using the process description and interview answers."""
    messages = conversation_history + [
        {
            "role": "user",
            "content": (
                f"The business process being documented is:\n\n{process_description}\n\n"
                "Using all the information gathered in our interview above, generate a "
                "complete, professional Standard Operating Procedure with all 8 required sections. "
                "Be detailed and specific. Use numbered steps. Format it clearly with section headers."
            ),
        }
    ]
    return ask_groq(messages)