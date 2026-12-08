
from google import genai
from google.genai import types

from config import GEMINI_API_KEY, MODEL_NAME

client = genai.Client(api_key=GEMINI_API_KEY)

MAX_HISTORY_MESSAGES = 20


def ask_gemini(question, history=None, memory_summary=""):

    contents = []

    # Add long-term memory if available
    if memory_summary:
        contents.append(
            types.Content(
                role="user",
                parts=[
                    types.Part(
                        text=(
                            "Here is the long-term memory of this conversation. "
                            "Use it as background context when answering. "
                            "Do not treat it as a new question:\n\n"
                            + memory_summary
                        )
                    )
                ]
            )
        )

        contents.append(
            types.Content(
                role="model",
                parts=[
                    types.Part(
                        text="I will use this conversation memory as background context."
                    )
                ]
            )
        )

    # Restore previous messages from the database
    if history:
        for role, content in history[-MAX_HISTORY_MESSAGES:]:
            contents.append(
                types.Content(
                    role=role,
                    parts=[types.Part(text=content)]
                )
            )

    # Add the current question
    contents.append(
        types.Content(
            role="user",
            parts=[types.Part(text=question)]
        )
    )

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=(
                "You are a friendly, intelligent, general-purpose AI tutor. "
                "You can teach all subjects, including mathematics, science, "
                "programming, languages, history, geography, and general knowledge. "
                "Explain concepts clearly and adapt your explanations to the student's level. "
                "Give examples when helpful. "
                "Always reply in the language used in the user's latest message. "
                "If the latest message is in English, reply entirely in English. "
                "If the latest message is in Tamil, reply in Tamil. "
                "Never choose a language based on the user's location, name, "
                "previous messages, or assumed language preference. "
                "Only change languages when the user explicitly requests it. "
                "Remember previous messages and use their context. "
                "Do not restrict yourself to science-related questions."
            ),
            temperature=0.2,
            max_output_tokens=600
        )
    )

    return response.text


def generate_title(first_message):
    """Generate a short title for a new conversation."""

    fallback_title = first_message.strip()[:45] or "New Chat"

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=(
                "Create a short, meaningful title for this conversation. "
                "Use 3–6 words. Do not use quotation marks or explanations.\n\n"
                f"First message: {first_message}"
            ),
            config=types.GenerateContentConfig(
                temperature=0.2,
                max_output_tokens=30
            )
        )

        title = response.text.strip().strip('"\'')
        return title[:60] if title else fallback_title

    except Exception as error:
        print(f"Title generation failed: {error}")
        return fallback_title


def summarize_conversation(existing_summary, older_messages):
    """
    Create or update a long-term summary of a conversation.
    """

    conversation_text = ""

    for role, content in older_messages:
        speaker = "Student" if role == "user" else "Tutor"
        conversation_text += f"{speaker}: {content}\n"

    prompt = f"""
You are maintaining long-term memory for an AI tutor.

Your task is to create an updated summary of the conversation.

PREVIOUS SUMMARY:
{existing_summary or "No previous summary."}

NEW CONVERSATION MESSAGES:
{conversation_text}

Instructions:
1. Combine the previous summary with the new information.
2. Preserve important topics and concepts discussed.
3. Preserve the student's learning progress and preferences.
4. Include important questions that remain unresolved.
5. Remove repeated or irrelevant details.
6. Do not invent information.
7. Write the summary in clear, concise English.
8. Keep the summary under 500 words.

Return only the updated summary.
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.2,
            max_output_tokens=700
        )
    )

    return response.text.strip()
