# 📧 Email Reply Agent (Agentic AI)

An AI-powered **Email Reply Assistant** that understands incoming emails, detects intent, and generates smart replies using **Google Gemini API**.

---

## 🚀 Features

* 🧠 Detects email intent (request, complaint, meeting, casual)
* ✉️ Generates context-aware replies
* 🎯 Supports multiple tones (professional, friendly, formal, casual)
* 💬 Editable response before sending
* 🌙 Modern UI with dark mode (Streamlit)

---

## 🤖 How It Works

1. User inputs an email
2. AI classifies intent
3. AI generates a reply based on tone
4. User can edit and send

---

## 🧩 Agentic Flow

```id="tq1r2v"
Email Input
   ↓
Intent Detection (LLM)
   ↓
Reply Generation (LLM)
   ↓
User Interaction (Edit/Send)
```

👉 The system demonstrates **multi-step reasoning**:

* Understanding → Classification → Response Generation

---

## 📁 Project Structure

```id="fw2bpo"
email-agent/
│── agent/
│   │── email_agent.py
│   │── prompt.py
│
│── utils/
│   │── helpers.py
│
│── app.py
│── .env
│── requirements.txt
```

---

## ⚙️ Tech Stack

* Python
* Streamlit
* Google Gemini API
* dotenv

---

## 🛠️ Setup Instructions

### 1. Clone Repository

```bash id="g8u2rx"
git clone https://github.com/your-username/email-agent.git
cd email-agent
```

---

### 2. Install Dependencies

```bash id="xk4i0t"
pip install -r requirements.txt
```

---

### 3. Add API Key

Create a `.env` file:

```id="s6z3mj"
GEMINI_API_KEY=your_api_key_here
```

---

### 4. Run the App

```bash id="tx8y3v"
streamlit run app.py
```

---

## 🧪 Example

### Input:

```id="h0r1y7"
Hi, I wanted to check if we can reschedule our meeting to tomorrow.
```

### Output:

* 🧠 Intent: meeting
* ✉️ Reply:

> Sure, we can reschedule the meeting to tomorrow. Please let me know your preferred time.

---

## 💡 Why This Project is Agentic

* ✅ Multi-step reasoning (classify → generate reply)
* ✅ Context-aware response generation
* ✅ Dynamic tone control
* ✅ AI-driven decision making

---

## 📈 Future Improvements

* 📬 Gmail integration (auto-read/send emails)
* 🧠 Memory for conversation threads
* 💬 Chat-style interface
* 📊 Analytics dashboard

---

## 👨‍💻 Author

Kshitij Chitransh

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
