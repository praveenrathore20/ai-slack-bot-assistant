# AI Slack Bot Assistant 🤖

An AI-powered Slack Assistant Bot built using FastAPI, Slack API, and Groq LLM integration.

## 🚀 Features

- Slack channel integration
- AI-generated responses
- FastAPI backend
- Real-time Slack event handling
- Groq LLM support
- Modular project structure
- Easy deployment using ngrok

---

## 🛠️ Tech Stack

- Python
- FastAPI
- Slack SDK
- Groq API
- Uvicorn
- Ngrok

---

## 📂 Project Structure

```bash
ai-slack-fastapi/
│
├── main.py
├── config.py
├── .env
│
├── routes/
│   ├── slack.py
│   └── ai.py
│
├── services/
│   └── ai_service.py
│
├── models/
│   └── request_models.py
│
└── README.md
```

---

## ⚙️ Installation

### 1 Clone Repository

```bash
git clone https://github.com/praveenrathore20/ai-slack-bot-assistant.git
```

### 2 Move to Project Folder

```bash
cd ai-slack-bot-assistant
```

### 3 Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file and add:

```env
SLACK_BOT_TOKEN=your_slack_token
SLACK_SIGNING_SECRET=your_signing_secret
GROQ_API_KEY=your_groq_api_key
```

---

## ▶️ Run the Project

```bash
uvicorn main:app --reload
```

Server will start at:

```bash
http://127.0.0.1:8000
```

---

## 🌐 Ngrok Setup

```bash
ngrok http 8000
```

Copy the HTTPS forwarding URL and paste it into Slack Event Subscriptions.

Example:

```bash
https://your-ngrok-url.ngrok-free.app/slack/events
```

---

## 🤖 Slack Bot Functionality

The bot can:
- Reply to messages
- Handle Slack events
- Generate AI responses
- Work in real-time channels

---

## 📸 Screenshots

Add screenshots here:
- Slack bot reply
- Terminal running server
- Slack app configuration

---

## 👩‍💻 Author

Praveen Rathor

---

## 📜 License

This project is for educational and learning purposes.