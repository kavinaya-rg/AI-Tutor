
from database import (
    initialize_database,
    create_conversation,
    save_message,
    get_all_conversations,
    get_messages,
    rename_conversation,
    delete_conversation
)

# Initialize database
initialize_database()

# Create a test conversation
chat_id = create_conversation("Photosynthesis Test")

print("Created conversation:", chat_id)

# Save messages
save_message(chat_id, "user", "What is photosynthesis?")
save_message(chat_id, "model", "Plants make their own food using sunlight.")

# Retrieve conversations
print("\nAll conversations:")
print(get_all_conversations())

# Retrieve messages
print("\nConversation messages:")
print(get_messages(chat_id))

# Rename conversation
rename_conversation(chat_id, "Plant Science")

print("\nAfter renaming:")
print(get_all_conversations())

# Delete test conversation
delete_conversation(chat_id)

print("\nAfter deleting:")
print(get_all_conversations())
