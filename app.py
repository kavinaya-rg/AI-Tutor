
import streamlit as st

from database import (
    initialize_database,
    create_conversation,
    save_message,
    get_all_conversations,
    get_messages,
    rename_conversation,
    delete_conversation,
    get_memory_data,
    get_messages_after,
    update_conversation_memory,
)

from src.llm import (
    ask_gemini,
    generate_title,
    summarize_conversation,
)


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AI Tutor",
    page_icon="💚",
    layout="wide",
    initial_sidebar_state="expanded",
)

initialize_database()


# ==================================================
# 2. SESSION STATE
# ==================================================

if "active_conversation_id" not in st.session_state:
    st.session_state.active_conversation_id = None

if "theme" not in st.session_state:
    st.session_state.theme = "Dark"

if "confirm_delete_id" not in st.session_state:
    st.session_state.confirm_delete_id = None


# ==================================================
# 3. THEME COLORS
# ==================================================

theme = st.session_state.theme

if theme == "Dark":
    bg = "#050505"
    sidebar_bg = "#101010"
    text = "#FFFFFF"
    secondary = "#AAAAAA"
    bubble = "#222222"
    border = "#383838"
    input_bg = "#171717"

else:
    bg = "#FFFFFF"
    sidebar_bg = "#F5F5F5"
    text = "#000000"
    secondary = "#555555"
    bubble = "#F0F0F0"
    border = "#DDDDDD"
    input_bg = "#FFFFFF"


# ==================================================
# 4. CUSTOM CSS
# ==================================================

st.markdown(
    f"""
    <style>

    @import url(
        'https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap'
    );

    :root {{
        --bg: {bg};
        --sidebar: {sidebar_bg};
        --text: {text};
        --secondary: {secondary};
        --bubble: {bubble};
        --border: {border};
        --input: {input_bg};
        --green: #39FF14;
    }}

    /* Main application */

    .stApp {{
        background-color: var(--bg);
        color: var(--text);
    }}

    .stApp p,
    .stApp label,
    .stApp span {{
        color: var(--text);
    }}

    /* Sidebar */

    [data-testid="stSidebar"] {{
        background-color: var(--sidebar);
        border-right: 1px solid var(--border);
    }}

    /* Pixel headings */

    h1, h2, h3 {{
        font-family: 'Press Start 2P', monospace !important;
        color: var(--text) !important;
        line-height: 1.7 !important;
    }}

    .pixel-subtitle {{
        font-family: 'Press Start 2P', monospace;
        color: var(--green) !important;
        font-size: 11px;
        line-height: 2;
    }}

    /* Buttons */

    .stButton > button,
    .stFormSubmitButton > button {{
        background-color: var(--green);
        color: #000000 !important;
        border: 1px solid var(--green);
        border-radius: 9px;
        font-weight: bold;
        transition: 0.2s;
    }}

    .stButton > button:hover,
    .stFormSubmitButton > button:hover {{
        background-color: #FFFFFF;
        color: #000000 !important;
        box-shadow: 0 0 12px var(--green);
        border-color: var(--green);
    }}

    /* Chat message containers */

    [data-testid="stChatMessage"] {{
        background: transparent;
        border: none;
        width: 100%;
        padding: 8px 0;
        display: flex;
        align-items: flex-start;
    }}

    /* User messages: right side */

    [data-testid="stChatMessage"]:has(
        [data-testid="chatAvatarIcon-user"]
    ) {{
        flex-direction: row-reverse;
    }}

    [data-testid="stChatMessage"]:has(
        [data-testid="chatAvatarIcon-user"]
    ) [data-testid="stChatMessageContent"] {{
        background: var(--green);
        color: #000000;
        border-radius: 16px 16px 3px 16px;
        padding: 12px 18px;
        max-width: 75%;
        margin-left: auto;
    }}

    /* Tutor messages: left side */

    [data-testid="stChatMessage"]:has(
        [data-testid="chatAvatarIcon-assistant"]
    ) [data-testid="stChatMessageContent"] {{
        background: var(--bubble);
        color: var(--text);
        border: 1px solid var(--border);
        border-radius: 16px 16px 16px 3px;
        padding: 12px 18px;
        max-width: 75%;
        margin-right: auto;
    }}

    /* User bubble text */

    [data-testid="stChatMessage"]:has(
        [data-testid="chatAvatarIcon-user"]
    ) [data-testid="stMarkdownContainer"] p {{
        color: #000000 !important;
    }}

    /* Tutor bubble text */

    [data-testid="stChatMessage"]:has(
        [data-testid="chatAvatarIcon-assistant"]
    ) [data-testid="stMarkdownContainer"] p {{
        color: var(--text) !important;
    }}

    /* Chat input area */

    [data-testid="stChatInput"] {{
        background: var(--input);
        border: 1px solid var(--border);
        border-radius: 22px;
        padding: 8px 12px;
        box-shadow: none;
    }}

    [data-testid="stChatInput"] textarea {{
        background: transparent;
        color: var(--text) !important;
        border: none;
    }}

    [data-testid="stChatInput"] textarea::placeholder {{
        color: var(--secondary);
    }}

    [data-testid="stChatInput"] button {{
        background: var(--green);
        color: #000000;
        border-radius: 50%;
    }}

    [data-testid="stChatInput"] button:hover {{
        background: #FFFFFF;
        color: #000000;
        box-shadow: 0 0 10px var(--green);
    }}

    /* Text inputs */

    .stTextInput input {{
        background: var(--input);
        color: var(--text);
        border: 1px solid var(--border);
        border-radius: 8px;
    }}

    /* Dropdown */

    [data-baseweb="select"] {{
        background: var(--input);
    }}

    /* Dividers */

    hr {{
        border-color: var(--border);
    }}

    /* Captions */

    .stCaption {{
        color: var(--secondary);
    }}

    </style>
    """,
    unsafe_allow_html=True,
)


# ==================================================
# 5. SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown(
        '<p class="pixel-subtitle">AI TUTOR</p>',
        unsafe_allow_html=True,
    )

    st.divider()

    st.markdown("### Appearance")

    selected_theme = st.selectbox(
        "Choose theme",
        ["Dark", "Light"],
        index=0 if theme == "Dark" else 1,
    )

    if selected_theme != theme:
        st.session_state.theme = selected_theme
        st.rerun()

    st.divider()

    # New Chat

    if st.button("+ New Chat", use_container_width=True):

        st.session_state.active_conversation_id = None
        st.session_state.confirm_delete_id = None

        st.rerun()

    st.markdown("### Your Conversations")

    conversations = get_all_conversations()

    # Conversation history

    for chat_id, title, created_at in conversations:

        is_active = (
            st.session_state.active_conversation_id == chat_id
        )

        button_title = f"{'● ' if is_active else ''}{title}"

        if st.button(
            button_title,
            key=f"chat_{chat_id}",
            use_container_width=True,
        ):

            st.session_state.active_conversation_id = chat_id
            st.session_state.confirm_delete_id = None

            st.rerun()

    # Rename and Delete

    active_id = st.session_state.active_conversation_id

    if active_id is not None:

        selected_chat = next(
            (chat for chat in conversations if chat[0] == active_id),
            None,
        )

        if selected_chat:

            st.divider()

            st.markdown("### Manage Chat")

            with st.form("rename_form"):

                new_title = st.text_input(
                    "Conversation title",
                    value=selected_chat[1],
                )

                rename_clicked = st.form_submit_button(
                    "Rename Chat",
                    use_container_width=True,
                )

                if rename_clicked:

                    if new_title.strip():

                        rename_conversation(
                            active_id,
                            new_title.strip(),
                        )

                        st.rerun()

                    else:
                        st.error("Title cannot be empty.")

            if st.button("Delete Chat", use_container_width=True):

                st.session_state.confirm_delete_id = active_id
                st.rerun()

            if st.session_state.confirm_delete_id == active_id:

                st.warning("Are you sure you want to delete this chat?")

                if st.button("Confirm Delete", use_container_width=True):

                    delete_conversation(active_id)

                    st.session_state.active_conversation_id = None
                    st.session_state.confirm_delete_id = None

                    st.rerun()


# ==================================================
# 6. MAIN HEADER
# ==================================================

st.markdown(
    '<p class="pixel-subtitle">YOUR LEARNING SPACE</p>',
    unsafe_allow_html=True,
)

st.title("AI Tutor")

st.caption("One tutor. Every subject. Endless possibilities.")

st.divider()


# ==================================================
# 7. DISPLAY CONVERSATION
# ==================================================

active_id = st.session_state.active_conversation_id

if active_id is not None:

    messages = get_messages(active_id)

    for role, content, created_at in messages:

        display_role = (
            "assistant" if role == "model" else "user"
        )

        with st.chat_message(display_role):

            st.markdown(content)

else:

    st.markdown("### Hello! 👋")

    st.write(
        "I'm your AI tutor. Ask me anything about "
        "mathematics, science, programming, history, "
        "languages or any other subject!"
    )


# ==================================================
# 8. CHAT INPUT
# ==================================================

question = st.chat_input("Ask anything...")

if question:

    history = []

    active_id = st.session_state.active_conversation_id

    # Retrieve previous messages

    if active_id is not None:

        previous_messages = get_messages(active_id)

        history = [
            (role, content)
            for role, content, created_at in previous_messages
        ]

    # Display user message

    with st.chat_message("user"):

        st.markdown(question)

    try:

        # Generate Gemini response

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

              memory_summary = ""

            if active_id is not None:
              memory_summary, _ = get_memory_data(active_id)

            answer = ask_gemini(
              question,
              history,
              memory_summary
            )

            st.markdown(answer)

        # Create conversation after successful response

        if active_id is None:

            title = generate_title(question)

            active_id = create_conversation(title)

            st.session_state.active_conversation_id = active_id

        
        # Save messages permanently

        save_message(
            active_id,
            "user",
            question,
        )

        save_message(
            active_id,
            "model",
            answer,
        )

        # Update long-term memory when enough new messages accumulate

        try:
            existing_summary, summarized_through_id = (
                get_memory_data(active_id)
            )

            unsummarized_messages = get_messages_after(
                active_id,
                summarized_through_id
            )

            # Keep the latest 20 messages for short-term memory
            if len(unsummarized_messages) >= 30:

                older_messages = unsummarized_messages[:-20]

                summary_input = [
                    (role, content)
                    for message_id, role, content in older_messages
                ]

                updated_summary = summarize_conversation(
                    existing_summary,
                    summary_input
                )

                last_summarized_id = older_messages[-1][0]

                update_conversation_memory(
                    active_id,
                    updated_summary,
                    last_summarized_id
                )

        except Exception as memory_error:
            print(f"Memory update failed: {memory_error}")

        st.rerun()


    

    except Exception as error:

        st.error(f"Something went wrong: {error}")
