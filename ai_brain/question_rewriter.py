import os

from dotenv import load_dotenv
from google import genai


load_dotenv()

API_KEY = os.getenv(
    "GEMINI_API_KEY"
)

client = genai.Client(
    api_key=API_KEY
)


def rewrite_question(
    question,
    chat_history
):

    # No previous conversation.
    # The original question can be searched directly.

    if not chat_history:

        return question.strip()

    # Use only the recent conversation.
    recent_messages = chat_history[-6:]

    conversation_parts = []

    for message in recent_messages:

        role = message["role"]

        content = message["content"]

        if role == "user":

            conversation_parts.append(
                f"Student: {content}"
            )

        elif role == "assistant":

            conversation_parts.append(
                f"Assistant: {content}"
            )

    conversation = "\n".join(
        conversation_parts
    )

    prompt = f"""
You are helping an AI College Assistant
understand a student's latest question.

Your task is to rewrite the student's latest
question into a standalone search question
that can be used to search college documents.

Conversation:
{conversation}

Latest student question:
{question}

Rules:

1. Preserve the exact meaning of the latest
   student question.

2. Use previous conversation only when it
   helps resolve missing context.

3. If the latest question is already
   standalone, return it unchanged or with
   only minor grammatical improvements.

4. Do not answer the question.

5. Do not add information that is not present
   in the conversation.

6. Do not invent college rules, numbers,
   dates, names, or requirements.

7. Return ONLY the rewritten search question.

Examples:

Conversation:
Student: What is the attendance requirement?
Assistant: Students should attend 75% or more.

Latest student question:
What if I join late?

Output:
What is the attendance requirement if a student joins the university late?

Conversation:
Student: What happens if I don't pay the fee on time?
Assistant: The allotted seat may be declared vacant.

Latest student question:
Can I ask for permission?

Output:
Can a student ask for written permission if they cannot pay the fee by the prescribed date?
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    rewritten_question = (
        response.text.strip()
    )

    if not rewritten_question:

        return question.strip()

    return rewritten_question