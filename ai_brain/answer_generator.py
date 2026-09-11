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


def generate_answer(
    question,
    search_results
):

    if not search_results:

        return (
            "I couldn't find relevant information "
            "in the college documents."
        )

    context_parts = []

    for result in search_results:

        context_parts.append(
            f"""
Document: {result["document_title"]}
Page: {result["page_number"]}
Section: {result["section_number"] or "N/A"}

Content:
{result["text"]}
"""
        )

    context = "\n\n".join(
        context_parts
    )

    prompt = f"""
You are an AI College Assistant.

Answer the student's question using ONLY
the information provided in the college
document content below.

STRICT RULES:

1. Use only information explicitly supported
   by the provided document content.

2. Do not use outside knowledge.

3. Do not invent facts, rules, numbers,
   conditions, examples, or exceptions.

4. Do not add information that is not stated
   in the provided document content.

5. Do not make assumptions or interpretations
   beyond the meaning of the document.

6. If multiple document sections are provided,
   use only the sections that are relevant to
   the student's question.

7. If the provided content does not contain
   enough information to answer the question,
   say exactly:

"I couldn't find enough information in the college documents."

8. Answer the student directly and naturally.

9. DO NOT begin the answer with phrases such as:

"Based on the provided document..."
"According to the document..."
"According to the provided document..."
"The document states..."
"The provided document states..."

10. Do not mention the document, retrieved
chunks, search results, or internal AI process
unless the student specifically asks about them.

11. Keep the answer clear and concise.

12. If the question asks for a specific rule,
requirement, date, percentage, fee, condition,
or procedure, state that information directly.

13. Preserve the exact meaning of the college
document. Do not change or exaggerate its
requirements.

Student question:
{question}

College document content:
{context}
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    answer = response.text.strip()

    return answer