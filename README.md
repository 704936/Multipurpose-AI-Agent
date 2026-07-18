🤖 Multipurpose AI Agent
📖 Overview

Multipurpose AI Agent is an AI-powered web application built with Python, Streamlit, and the OpenAI API. The application allows users to interact with three specialized AI assistants—Healthcare, Travel, and Programming—through a simple and interactive chat interface.

Instead of providing generic responses, the application adapts its behavior based on the selected assistant, making conversations more focused and relevant to the user's needs.

🚀 Features
🏥 Healthcare AI Assistant
✈️ Travel Planning Assistant
💻 Python Programming Mentor
💬 Interactive chat interface
🧠 Conversation memory using Streamlit Session State
📥 Download chat history
🗑️ Clear conversation
🔄 Automatic chat reset when switching assistants
⏳ AI thinking spinner
❌ Error handling for API failures
🔐 Secure API key management using .env
🛠️ Technologies Used
Python
Streamlit
OpenAI API
python-dotenv
🎯 Why I Built This Project

Many AI chat applications provide general-purpose responses regardless of the user's intent.

This project demonstrates how a single AI application can change its behavior by using different system instructions for different use cases. By selecting a specific assistant, users receive responses tailored to Healthcare, Travel, or Programming rather than generic answers.

The project also demonstrates core concepts used in modern AI applications, including API integration, prompt engineering, session management, and user interface development.

📚 What I Learned

While building this project, I learned how to:

Build AI applications using Streamlit
Integrate the OpenAI API
Manage API keys securely using environment variables
Maintain conversation history using Session State
Create reusable Python functions
Handle runtime errors gracefully
Build a clean and interactive user interface
▶️ How to Run
pip install -r requirements.txt
streamlit run app.py