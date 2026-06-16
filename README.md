# ⚡ AI Chatbot with Memory — Web Version

A web-based AI chatbot with memory, powered by **Groq API** (free & ultra-fast).
Deployed on **Vercel** — accessible from any browser!

## 🌐 Live Demo
[your-project.vercel.app](https://your-project.vercel.app)

## What I Learned
- **API calls** — Groq AI API integration
- **Chat history** — Full conversation memory
- **Lists & Dictionaries** — Storing messages as structured data
- **Web deployment** — GitHub + Vercel deployment

## Project Structure
```
groq-chatbot-web/
├── index.html          # Frontend (chat UI)
├── api/
│   └── chat.py         # Backend (Vercel serverless function)
├── vercel.json         # Vercel configuration
├── requirements.txt    # Python dependencies
├── .gitignore          # Protects secrets
└── README.md           # This file
```

## Local Setup
```bash
pip install groq
# Set GROQ_API_KEY in environment
```

## Deploy on Vercel
1. Push to GitHub
2. Import on vercel.com
3. Add GROQ_API_KEY in Environment Variables
4. Deploy!

## Tech Stack
- Frontend: HTML, CSS, JavaScript
- Backend: Python (Vercel Serverless)
- AI: Groq API (LLaMA 3, Gemma, Mixtral)
- Hosting: Vercel (free)
