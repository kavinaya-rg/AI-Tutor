
# AI Tutor

An interactive AI-powered learning assistant designed to help students understand academic concepts through natural language conversations.

## Overview

AI Tutor is a Python-based application powered by Google's Gemini API. It allows users to ask academic questions and receive explanations through an interactive conversational interface.

The application integrates an LLM with persistent database storage to provide a conversational learning experience.

## Features

- **AI-Powered Learning:** Generates explanations and answers using Google's Gemini API.
- **Interactive Conversations:** Allows users to ask questions and continue conversations naturally.
- **Persistent Chat History:** Stores conversations in a database.
- **Conversation Management:** Maintains separate conversations for organized learning.
- **Database Integration:** Uses SQLite for storing conversation data.
- **Modular Architecture:** Separates application logic, database operations, and LLM integration.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Google Gemini API | AI-powered responses |
| SQLite | Database management |
| SQL | Data storage and retrieval |
| python-dotenv | Environment variable management |

## Project Structure

```text
AI-Tutor/
│
├── src/
│   └── llm.py
│
├── app.py
├── main.py
├── chat_cli.py
├── config.py
├── database.py
├── test_database.py
├── requirements.txt
├── .gitignore
└── README.md
```

## System Architecture

The following diagram illustrates the workflow of AI Tutor.

```mermaid
flowchart TD
    A[User] --> B[Application Interface]
    B --> C[LLM Integration]
    C --> D[Google Gemini API]
    D --> E[AI Generated Response]
    E --> B
    B --> F[Database Layer]
    F --> G[SQLite Database]
```

## Application Screenshots

### Home Page

![AI Tutor Home Page](screenshots/home.png)

### AI Conversation Interface

![AI Tutor Conversation](screenshots/conversation.png)

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/kavinaya-rg/AI-Tutor.git
cd AI-Tutor
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API credentials

Create a `.env` file in the project root and add your Gemini API key using the environment variable name expected by `config.py`.

```env
GEMINI_API_KEY=your_api_key_here
```

Never commit your API key to GitHub.

### 6. Run the application

Use the appropriate entry point for the interface you want to run:

```bash
python main.py
```

## Learning Objectives

This project explores practical implementation of:

- Large Language Model (LLM) integration
- API-based AI application development
- Database design and persistence
- Python modular programming
- Conversational application architecture

## Future Improvements

- Enhanced conversation management
- Improved user interface
- Retrieval-Augmented Generation (RAG)
- Document-based question answering
- Personalized learning experiences

## Author

**Kavinaya R G**

B.Tech Information Technology

[GitHub](https://github.com/kavinaya-rg)

---

*Built as a hands-on project to explore AI application development and Large Language Models.*
