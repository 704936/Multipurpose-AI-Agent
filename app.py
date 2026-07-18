import os

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI


# --------------------------------------------------
# Load variables from the .env file
# --------------------------------------------------

load_dotenv()


# --------------------------------------------------
# Check the API key and create the OpenAI client
# --------------------------------------------------

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error(
        "OpenAI API key was not found. "
        "Please add OPENAI_API_KEY to your .env file."
    )
    st.stop()

client = OpenAI(api_key=api_key)


# --------------------------------------------------
# Send the conversation to OpenAI
# --------------------------------------------------

def get_ai_response(messages, assistant_type):

    if assistant_type == "Healthcare":
        instructions = """
You are a Healthcare AI Assistant.
Be professional.
Explain things simply.
Do not diagnose the user.
Encourage the user to consult a qualified healthcare professional
when appropriate.
"""

    elif assistant_type == "Travel":
        instructions = """
You are a Travel Planning Assistant.
Help users plan trips clearly and practically.
Provide organized suggestions for destinations, transportation,
accommodation, budgets, and activities.
Remind users to verify current visa rules, travel restrictions,
prices, and schedules from official sources.
"""

    else:
        instructions = """
You are a Python Programming Mentor.
Explain programming concepts step by step.
Use simple language and practical examples.
Help the user understand the logic instead of only providing code.
"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        instructions=instructions,
        input=messages
    )

    return response.output_text


# --------------------------------------------------
# Create the message list when the session starts
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# Sidebar
# assistant_type must be created before the title uses it
# --------------------------------------------------

with st.sidebar:
    st.header("⚙️ Settings")

    assistant_type = st.selectbox(
        "Choose an AI Assistant",
        [
            "Healthcare",
            "Travel",
            "Programming"
        ]
    )

    # Store the first selected assistant type
    if "previous_assistant_type" not in st.session_state:
        st.session_state.previous_assistant_type = assistant_type

    # Clear the conversation when the assistant changes
    if assistant_type != st.session_state.previous_assistant_type:
        st.session_state.messages = []
        st.session_state.previous_assistant_type = assistant_type
        st.rerun()

    # Manual clear button
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    # Build the downloadable chat-history string
    chat_history = ""

    for message in st.session_state.messages:
        role = message["role"].capitalize()
        content = message["content"]

        chat_history += f"{role}:\n{content}\n\n"

    st.download_button(
        label="📥 Download Chat History",
        data=chat_history,
        file_name=f"{assistant_type.lower()}_chat_history.txt",
        mime="text/plain",
        disabled=len(st.session_state.messages) == 0
    )

    st.divider()

    st.subheader("🤖 About")

    st.write(
        """
This application demonstrates:

- OpenAI API integration
- Streamlit chat interface
- Multiple AI assistants
- Conversation memory
- Dynamic instructions
- Downloadable chat history
- Session-state management

**Developer:** Raviteja Cherukuri
"""
    )


# --------------------------------------------------
# Dynamic page heading
# --------------------------------------------------

assistant_icons = {
    "Healthcare": "🏥",
    "Travel": "✈️",
    "Programming": "💻"
}

assistant_icon = assistant_icons[assistant_type]

st.title(f"{assistant_icon} {assistant_type} AI Assistant")

st.write(
    f"Choose an assistant from the sidebar and start a conversation "
    f"with the **{assistant_type} Assistant**."
)


# --------------------------------------------------
# Display previous conversation messages
# --------------------------------------------------

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


# --------------------------------------------------
# Receive a new question
# --------------------------------------------------

question = st.chat_input(
    f"Ask the {assistant_type} Assistant a question"
)


# --------------------------------------------------
# Process the question
# --------------------------------------------------

if question:

    # Save the user's question
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    # Display the user's question immediately
    with st.chat_message("user"):
        st.write(question)

    try:
        #raise Exception("This is a test error.")
        # Show an assistant bubble while waiting
        with st.chat_message("assistant"):
            with st.spinner("🤖 AI is thinking..."):
                answer = get_ai_response(
                    st.session_state.messages,
                    assistant_type
                )

        # Save the assistant's answer
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        # Rerun so chat display and download history
        # both contain the latest answer
        st.rerun()

    except Exception as error:
        st.error(f"Something went wrong: {error}")


# --------------------------------------------------
# Footer
# --------------------------------------------------

st.divider()

st.caption("Built by Raviteja  using Streamlit and the OpenAI API.")