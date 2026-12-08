
from src.llm import ask_gemini
from database import (
    initialize_database,
    create_conversation,
    save_message,
    get_all_conversations,
    get_messages,
    delete_conversation
)

initialize_database()

active_conversation_id = None

print("Tamil + English Science Tutor")
print("Type '/help' to see commands.")
print("Type 'exit' to stop.")

while True:

    question = input("\nYou: ").strip()

    if not question:
        continue

    parts = question.split(maxsplit=1)
    command = parts[0].lower()

    if command == "exit":
        print("Tutor: Goodbye!")
        break

    elif command in ["/new", "/clear"]:
        active_conversation_id = None
        print("Tutor: Started a new conversation!")
        print("Previous conversations are saved.")
        continue

    elif command == "/help":
        print("""
Available commands:

/new       - Start a new conversation
/history   - View saved conversations
/open ID   - Open an old conversation
/delete ID - Delete a conversation
/help      - Show commands
exit       - Quit tutor
""")
        continue

    elif command == "/history":

        conversations = get_all_conversations()

        if not conversations:
            print("Tutor: No saved conversations.")
        else:
            print("\nSaved conversations:")

            for chat_id, title, created_at in conversations:
                print(f"[{chat_id}] {title} - {created_at}")

        continue

    elif command == "/open":

        if len(parts) < 2:
            print("Tutor: Usage: /open ID")
            continue

        try:
            chat_id = int(parts[1])
        except ValueError:
            print("Tutor: Enter a valid conversation ID.")
            continue

        conversations = get_all_conversations()

        selected_chat = next(
            (chat for chat in conversations if chat[0] == chat_id),
            None
        )

        if selected_chat is None:
            print("Tutor: Conversation not found.")
            continue

        active_conversation_id = chat_id

        print(f"\nOpened: {selected_chat[1]}")

        messages = get_messages(chat_id)

        for role, content, created_at in messages:
            label = "You" if role == "user" else "Tutor"
            print(f"\n{label}: {content}")

        continue

    elif command == "/delete":

        if len(parts) < 2:
            print("Tutor: Usage: /delete ID")
            continue

        try:
            chat_id = int(parts[1])
        except ValueError:
            print("Tutor: Enter a valid conversation ID.")
            continue

        conversations = get_all_conversations()

        if not any(chat[0] == chat_id for chat in conversations):
            print("Tutor: Conversation not found.")
            continue

        delete_conversation(chat_id)

        if active_conversation_id == chat_id:
            active_conversation_id = None

        print("Tutor: Conversation deleted!")
        continue

    # Retrieve the active conversation's history
    history = []

    if active_conversation_id is not None:

        messages = get_messages(active_conversation_id)

        history = [
            (role, content)
            for role, content, created_at in messages
        ]

    # Ask Gemini
    try:

        answer = ask_gemini(question, history)

        # Create a conversation only after the first successful response
        if active_conversation_id is None:

            title = question[:45].strip()

            if len(question) > 45:
                title += "..."

            active_conversation_id = create_conversation(title)

        # Save both messages permanently
        save_message(
            active_conversation_id,
            "user",
            question
        )

        save_message(
            active_conversation_id,
            "model",
            answer
        )

        print("\nTutor:", answer)

    except Exception as error:
        print("\nAPI Error:", error)
