from pathlib import Path
import uuid


# ============================================================
# PDF STORAGE
# ============================================================

DOCUMENTS_DIR = Path("static/documents")


def save_uploaded_pdf(uploaded_file):

    DOCUMENTS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    unique_name = (
        f"document_{uuid.uuid4().hex}.pdf"
    )

    file_path = DOCUMENTS_DIR / unique_name

    with open(
        file_path,
        "wb"
    ) as file:

        file.write(
            uploaded_file.getbuffer()
        )

    return str(file_path)