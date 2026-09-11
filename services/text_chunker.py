import re


CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200


def clean_text(text):

    if not text:
        return ""

    text = text.replace(
        "\r\n",
        "\n"
    )

    text = text.replace(
        "\r",
        "\n"
    )

    lines = []

    for line in text.split("\n"):

        line = re.sub(
            r"[ \t]+",
            " ",
            line
        )

        line = line.strip()

        if line:
            lines.append(line)

    return "\n".join(lines)


def get_section_info(line):

    match = re.match(
        r"^(\d{1,3})\.\s+([A-Za-z][^\n]*)$",
        line.strip()
    )

    if not match:
        return None, None

    section_number = int(
        match.group(1)
    )

    section_title = match.group(2).strip()

    return (
        section_number,
        section_title
    )


def is_section_heading(line):

    section_number, _ = get_section_info(
        line
    )

    return section_number is not None


def create_page_words(
    text,
    page_number
):

    words = text.split()

    return [
        {
            "word": word,
            "page": page_number
        }
        for word in words
    ]


def get_page_range(words):

    if not words:
        return None, None

    page_numbers = [
        item["page"]
        for item in words
    ]

    return (
        min(page_numbers),
        max(page_numbers)
    )


def make_chunk(
    words,
    chunk_id,
    document_name,
    section_number=None
):

    text = " ".join(
        item["word"]
        for item in words
    )

    page_number, page_end = get_page_range(
        words
    )

    return {
        "chunk_id": chunk_id,
        "text": text,
        "page_number": page_number,
        "page_end": page_end,
        "section_number": section_number,
        "document_name": document_name
    }


def split_words_into_chunks(
    words,
    document_name,
    section_number=None,
    start_chunk_id=1
):

    if not words:
        return []

    chunks = []

    start = 0
    chunk_id = start_chunk_id

    while start < len(words):

        end = min(
            start + CHUNK_SIZE,
            len(words)
        )

        chunk_words = words[
            start:end
        ]

        chunks.append(
            make_chunk(
                chunk_words,
                chunk_id,
                document_name,
                section_number
            )
        )

        chunk_id += 1

        if end >= len(words):
            break

        start = end - CHUNK_OVERLAP

    return chunks


def build_sections(pages):

    sections = []

    current_section = None
    preamble_words = []

    for page in pages:

        page_number = page[
            "page_number"
        ]

        page_text = clean_text(
            page["text"]
        )

        if not page_text:
            continue

        lines = page_text.split(
            "\n"
        )

        for line in lines:

            line = line.strip()

            if not line:
                continue

            section_number, section_title = (
                get_section_info(line)
            )

            # ------------------------------------------------
            # NORMAL NUMBERED SECTION
            # ------------------------------------------------

            if section_number is not None:

                if current_section is not None:

                    sections.append(
                        current_section
                    )

                current_section = {
                    "section_number": section_number,
                    "words": []
                }

                current_section[
                    "words"
                ].extend(
                    create_page_words(
                        line,
                        page_number
                    )
                )

                continue

            # ------------------------------------------------
            # SPECIAL CASE:
            #
            # In the RGU PDF, Section 13 heading is missing
            # from the extracted text.
            #
            # The fee section starts with:
            #
            # "(a) The fee(s) and other charges..."
            #
            # and continues until Section 14.
            # ------------------------------------------------

            normalized_line = line.lower()

            if (
                normalized_line.startswith(
                    "(a) the fee(s) and other charges"
                )
                or
                normalized_line.startswith(
                    "(a) the fee(s)"
                )
            ):

                if current_section is not None:

                    sections.append(
                        current_section
                    )

                current_section = {
                    "section_number": 13,
                    "words": []
                }

                current_section[
                    "words"
                ].extend(
                    create_page_words(
                        line,
                        page_number
                    )
                )

                continue

            # ------------------------------------------------
            # NORMAL CONTENT
            # ------------------------------------------------

            if current_section is not None:

                current_section[
                    "words"
                ].extend(
                    create_page_words(
                        line,
                        page_number
                    )
                )

            else:

                preamble_words.extend(
                    create_page_words(
                        line,
                        page_number
                    )
                )

    # ------------------------------------------------
    # SAVE LAST SECTION
    # ------------------------------------------------

    if current_section is not None:

        sections.append(
            current_section
        )

    # ------------------------------------------------
    # PREAMBLE
    # ------------------------------------------------

    if preamble_words:

        if sections:

            sections[0]["words"] = (
                preamble_words
                + sections[0]["words"]
            )

        else:

            sections.append(
                {
                    "section_number": None,
                    "words": preamble_words
                }
            )

    return sections


def build_chunks(
    sections,
    document_name
):

    all_chunks = []

    chunk_id = 1

    for section in sections:

        section_number = section[
            "section_number"
        ]

        words = section[
            "words"
        ]

        section_chunks = (
            split_words_into_chunks(
                words,
                document_name,
                section_number,
                chunk_id
            )
        )

        all_chunks.extend(
            section_chunks
        )

        chunk_id += len(
            section_chunks
        )

    return all_chunks


def chunk_document(
    pages,
    document_name=""
):

    sections = build_sections(
        pages
    )

    chunks = build_chunks(
        sections,
        document_name
    )

    return chunks