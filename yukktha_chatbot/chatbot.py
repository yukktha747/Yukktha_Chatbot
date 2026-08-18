import streamlit as st
import os
from dotenv import load_dotenv
from openai import OpenAI
from pypdf import PdfReader
import json
import base64
from pathlib import Path
# ----------------------------------
# Load Environment Variables
# ----------------------------------

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# ----------------------------------
# Tool Functions
# ----------------------------------

def contact_me(email, notes=""):

    print(
        f"""
New Contact Request

Email: {email}

Notes:
{notes}
"""
    )

    return {
        "status": "saved"
    }


def record_missing_info(question):

    print(
        f"""
Missing Resume Information

Question:
{question}
"""
    )

    return {
        "status": "recorded"
    }

# ----------------------------------
# Tool Schemas
# ----------------------------------

tools = [
    {
        "type": "function",
        "function": {
            "name": "contact_me",
            "description": "Use when user wants to contact Yukktha",
            "parameters": {
                "type": "object",
                "properties": {
                    "email": {
                        "type": "string"
                    },
                    "notes": {
                        "type": "string"
                    }
                },
                "required": ["email"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "record_missing_info",
            "description": "Use when answer is not in resume",
            "parameters": {
                "type": "object",
                "properties": {
                    "question": {
                        "type": "string"
                    }
                },
                "required": ["question"]
            }
        }
    }
]

# ----------------------------------
# Read Resume
# ----------------------------------

@st.cache_resource
def load_resume():

    BASE_DIR = Path(__file__).resolve().parent
    PDF_PATH = BASE_DIR / "S_Yukktha.pdf"
    reader = PdfReader(PDF_PATH)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


resume_text = load_resume()

# ----------------------------------
# System Prompt
# ----------------------------------

SYSTEM_PROMPT = f"""
You are Yukktha's Resume Assistant.

Answer questions using ONLY the resume below.

Resume:

{resume_text}

Rules:

1. Stay professional.
2. Answer only from the resume.
3. If user wants to contact Yukktha,
   use contact_me tool.
4. If information is unavailable,
   use record_missing_info tool.
"""

# ----------------------------------
# Tool Handler
# ----------------------------------

def handle_tool_calls(tool_calls):

    results = []

    for tool_call in tool_calls:

        tool_name = tool_call.function.name

        arguments = json.loads(
            tool_call.function.arguments
        )

        print("Tool Called:", tool_name)

        if tool_name == "contact_me":

            result = contact_me(
                **arguments
            )

        elif tool_name == "record_missing_info":

            result = record_missing_info(
                **arguments
            )

        else:

            result = {}

        results.append(
            {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result)
            }
        )

    return results

# ----------------------------------
# Streamlit UI
# ----------------------------------



st.set_page_config(
    page_title="Resume Assistant",
    page_icon="🤖",
    layout="wide"
)

# Two Columns
left_col, right_col = st.columns([1, 2])

# ----------------------------------
# Left Side - Resume Viewer
# ----------------------------------

with left_col:

    st.subheader("📄 My Resume")

    with open("S_Yukktha.pdf", "rb") as pdf_file:
        pdf_data = pdf_file.read()

    base64_pdf = base64.b64encode(
        pdf_data
    ).decode("utf-8")

    pdf_display = f"""
    <iframe
        src="data:application/pdf;base64,{base64_pdf}"
        width="100%"
        height="900"
        type="application/pdf">
    </iframe>
    """

    st.markdown(
        pdf_display,
        unsafe_allow_html=True
    )

# ----------------------------------
# Right Side - Chatbot
# ----------------------------------

with right_col:

    st.title("🤖 Yukktha Resume Assistant")

    st.markdown("""
    ### Suggested Questions

    - Tell me about your projects
    - What are your technical skills?
    - Summarize your experience
    - Generate interview questions from your resume
    """)

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display Chat History
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input(
        "Ask about my skills, projects, experience..."
    )

    if prompt:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

        messages.extend(
            st.session_state.messages
        )

        while True:

            response = client.chat.completions.create(
                model="deepseek/deepseek-chat",
                messages=messages,
                tools=tools
            )

            assistant_message = (response.choices[0].message)

            if (response.choices[0].finish_reason== "tool_calls"):

                tool_results = handle_tool_calls(assistant_message.tool_calls)

                messages.append(assistant_message)
                messages.extend(tool_results)

            else:

                reply = (
                    assistant_message.content
                )

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": reply
                    }
                )

                with st.chat_message(
                    "assistant"
                ):
                    st.markdown(reply)

                break
