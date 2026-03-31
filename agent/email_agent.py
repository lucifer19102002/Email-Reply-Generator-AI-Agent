'''import os
import google.generativeai as genai
from dotenv import load_dotenv
from agent.prompt import build_prompt

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-pro")


def classify_email(email):
    prompt = f"""
    Classify this email into:
    [request, complaint, meeting, casual]

    Email:
    {email}
    """
    response = model.generate_content(prompt)
    return response.text.strip()


def generate_reply(email, tone="professional"):
    prompt = build_prompt(email, tone)
    response = model.generate_content(prompt)
    return response.text


def run_agent(email, tone):
    intent = classify_email(email)
    reply = generate_reply(email, tone)

    return {
        "intent": intent,
        "reply": reply
    }'''



'''
import os
from dotenv import load_dotenv
import google.generativeai as genai

# LangChain base class
#from langchain_core.llms.base import LLM

# Your prompt builder
from agent.prompt import build_prompt

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load Gemini model
model = genai.GenerativeModel("gemini-pro")


# -----------------------------
# 🔗 LangChain Wrapper for Gemini
# -----------------------------
class GeminiLLM:
    """
    Minimal wrapper around Gemini API
    """
    def __init__(self, model):
        self.model = model

    def __call__(self, prompt):
        response = self.model.generate_content(prompt)
        return response.text


# Create LLM instance
llm = GeminiLLM(model)


# -----------------------------
# 🧠 Classify Email Intent
# -----------------------------
def classify_email(email):
    prompt = f"""
    Classify this email into one of the following categories:
    [request, complaint, meeting, casual]

    Email:
    {email}

    فقط give one word answer.
    """
    response = model.generate_content(prompt)
    return response.text.strip()


# -----------------------------
# ✉️ Generate Reply (via LangChain)
# -----------------------------
def generate_reply(email, tone="professional"):
    prompt = build_prompt(email, tone)
    return llm(prompt)

# -----------------------------
# 🤖 Main Agent Function
# -----------------------------
def run_agent(email, tone="professional"):
    intent = classify_email(email)
    reply = generate_reply(email, tone)

    return {
        "intent": intent,
        "reply": reply
    }    '''







import os
from dotenv import load_dotenv
import google.generativeai as genai

from agent.prompt import build_prompt

# Load env
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Model config
model = genai.GenerativeModel(
    "gemini-2.5-flash",
    generation_config={"temperature": 0.7}
)


# -----------------------------
# 🔗 Gemini Wrapper
# -----------------------------
class GeminiLLM:
    def __init__(self, model):
        self.model = model

    def __call__(self, prompt):
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error: {str(e)}"


llm = GeminiLLM(model)


# -----------------------------
# 🤖 Agent (Single-call)
# -----------------------------
def run_agent(email, tone="professional"):
    prompt = build_prompt(email, tone)

    response = llm(prompt)

    # Safe parsing
    intent = "unknown"
    reply = response

    try:
        if "Intent:" in response and "Reply:" in response:
            intent = response.split("Intent:")[1].split("Reply:")[0].strip()
            reply = response.split("Reply:")[1].strip()
    except:
        pass

    return {
        "intent": intent,
        "reply": reply
    }