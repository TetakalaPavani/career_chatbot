# Career Advisor Chatbot using Gemini API (Production-Level Project)

## 📌 Project Overview
This project is a production-ready Career Advisor Chatbot built using Google Gemini API.  
The chatbot provides structured career guidance, learning roadmaps, and interview preparation tips.  
It follows clean architecture principles and is deployed on AWS EC2 for public access.

---

## 🏗 System Architecture

User → Streamlit UI → Backend Layer → Prompt Manager → Gemini API → Response Processing → UI Rendering

Modules:
- UI Layer: Streamlit frontend
- Backend Layer: Gemini API client and chat memory
- Prompt Engineering Layer: Configurable system and domain prompts
- Configuration Layer: Environment variables and settings

---

## ⚙️ Tech Stack
- Python  
- Google Gemini API  
- Streamlit  
- AWS EC2  
- Prompt Engineering  
- dotenv  

---

## 📂 Project Structure
career_chatbot/
│
├── app.py
├── backend/
│ ├── gemini_client.py
│ ├── prompt_manager.py
│ ├── chat_memory.py
├── prompts/
│ ├── system_prompt.txt
│ ├── career_prompt.txt
├── config/
│ └── settings.py
├── requirements.txt
├── .env
└── README.md