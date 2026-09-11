import re

from sentence_transformers import SentenceTransformer

from services.document_embeddings import (
    load_embedding_index,
    sync_embedding_index,
    MODEL_NAME
)


MINIMUM_SCORE = 0.35


def load_model():

    return SentenceTransformer(
        MODEL_NAME
    )


def tokenize(text):

    text = text.lower()

    words = re.findall(
        r"\b[a-z0-9]+\b",
        text
    )

    return set(words)


def calculate_keyword_score(
    question,
    text
):

    question_words = tokenize(
        question
    )

    text_words = tokenize(
        text
    )

    if not question_words:
        return 0.0

    matched_words = (
        question_words
        & text_words
    )

    return (
        len(matched_words)
        / len(question_words)
    )


def normalize_phrase(text):

    text = text.lower()

    text = re.sub(
        r"[^a-z0-9\s]",
        " ",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


def calculate_phrase_score(
    question,
    text
):

    question_text = normalize_phrase(
        question
    )

    document_text = normalize_phrase(
        text
    )

    if not question_text:
        return 0.0

    # Important phrases that often identify
    # specific college rules.
    important_phrases = [
        "stipulated date",
        "prescribed date",
        "minimum attendance",
        "attendance requirement",
        "late joining",
        "late join",
        "cancel admission",
        "cancel his admission",
        "cancel her admission",
        "admission cancelled",
        "seat allotted",
        "declared vacant",
        "written permission",
        "report to the university",
        "reporting schedule"
    ]

    matched_phrases = 0

    for phrase in important_phrases:

        if (
            phrase in question_text
            and phrase in document_text
        ):
            matched_phrases += 1

    if matched_phrases > 0:
        return 1.0

    # Also check meaningful two-word combinations
    # from the question.
    question_words = question_text.split()

    if len(question_words) < 2:
        return 0.0

    phrase_matches = 0
    total_phrases = 0

    for i in range(
        len(question_words) - 1
    ):

        phrase = (
            question_words[i]
            + " "
            + question_words[i + 1]
        )

        total_phrases += 1

        if phrase in document_text:
            phrase_matches += 1

    if total_phrases == 0:
        return 0.0

    return (
        phrase_matches
        / total_phrases
    )


def search_documents(
    question,
    limit=5
):

    if not question.strip():
        return []

    sync_embedding_index()

    index_data = load_embedding_index()

    if index_data is None:
        return []

    rows = index_data["rows"]
    embeddings = index_data["embeddings"]

    if not rows:
        return []

    model = load_model()

    question_embedding = model.encode(
        [question],
        normalize_embeddings=True
    )[0]

    semantic_scores = (
        embeddings @ question_embedding
    )

    candidates = []

    for index in range(
        len(rows)
    ):

        row = rows[index]

        text = row[3]

        semantic_score = float(
            semantic_scores[index]
        )

        keyword_score = (
            calculate_keyword_score(
                question,
                text
            )
        )

        phrase_score = (
            calculate_phrase_score(
                question,
                text
            )
        )

        # Final ranking:
        #
        # 65% semantic similarity
        # 20% keyword matching
        # 15% phrase matching
        #
        # Semantic search remains the main signal,
        # while exact terminology gets additional weight.

        combined_score = (
            semantic_score * 0.65
            + keyword_score * 0.20
            + phrase_score * 0.15
        )

        candidates.append(
            {
                "index": index,
                "semantic_score": semantic_score,
                "keyword_score": keyword_score,
                "phrase_score": phrase_score,
                "combined_score": combined_score
            }
        )

    candidates.sort(
        key=lambda item: item["combined_score"],
        reverse=True
    )

    results = []

    for candidate in candidates:

        if (
            candidate["combined_score"]
            < MINIMUM_SCORE
        ):
            continue

        index = candidate["index"]

        row = rows[index]

        chunk_id = row[2]
        text = row[3]
        page_number = row[4]
        page_end = row[5]
        section_number = row[6]
        document_title = row[7]
        file_name = row[8]

        results.append(
            {
                "chunk_id": chunk_id,
                "text": text,
                "page_number": page_number,
                "page_end": page_end,
                "section_number": section_number,
                "document_title": document_title,
                "file_name": file_name,
                "score": candidate["combined_score"],
                "semantic_score": candidate["semantic_score"],
                "keyword_score": candidate["keyword_score"],
                "phrase_score": candidate["phrase_score"]
            }
        )

        if len(results) >= limit:
            break

    return results