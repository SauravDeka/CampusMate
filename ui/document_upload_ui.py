import streamlit as st

from services.pdf_extractor import extract_text_from_pdf
from services.text_chunker import chunk_document
from services.document_embeddings import sync_embedding_index
from services.document_classifier import classify_document
from services.document_storage import save_uploaded_pdf

from database.database import save_document


# ============================================================
# DOCUMENT UPLOAD
# ============================================================

def render_document_upload():

    st.title(
        "📤 Document Upload"
    )

    st.write(
        "Upload and process college documents used by the AI assistant."
    )


    # ========================================================
    # UPLOAD DOCUMENT
    # ========================================================

    st.subheader(
        "📤 Upload Document"
    )


    document_title = st.text_input(
        "Document Title",
        placeholder="Example: General Guidelines for Admissions",
        key="document_title"
    )


    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"],
        key="document_uploader"
    )


    if uploaded_file is not None:

        st.success(
            f"Selected: {uploaded_file.name}"
        )


    # ========================================================
    # PROCESS AND SAVE
    # ========================================================

    if st.button(
        "📄 Process & Save Document",
        type="primary",
        use_container_width=True
    ):

        if not document_title.strip():

            st.warning(
                "Please enter a document title first."
            )

        elif uploaded_file is None:

            st.warning(
                "Please upload a PDF first."
            )

        else:

            # =================================================
            # EXTRACT TEXT
            # =================================================

            with st.spinner(
                "Reading document..."
            ):

                result = extract_text_from_pdf(
                    uploaded_file
                )


            full_text = result["text"]

            pages = result["pages"]

            status = result["status"]

            confidence = result["confidence"]


            # =================================================
            # EXTRACTION STATUS
            # =================================================

            if status == "good":

                st.success(
                    "Document text extracted successfully."
                )


            elif status == "warning":

                st.warning(
                    f"Document was processed, but some text "
                    f"may not have been read reliably. "
                    f"OCR confidence: {confidence:.1f}%"
                )


            elif status == "poor":

                st.error(
                    f"Document text could not be read reliably. "
                    f"OCR confidence: {confidence:.1f}%"
                )


            # =================================================
            # CHECK EXTRACTED TEXT
            # =================================================

            if not full_text:

                st.error(
                    "No readable text was found in this PDF."
                )


            else:

                # =============================================
                # CREATE CHUNKS
                # =============================================

                with st.spinner(
                    "Preparing document for search..."
                ):

                    all_chunks = chunk_document(
                        pages,
                        document_name=uploaded_file.name
                    )


                # =============================================
                # CLASSIFY DOCUMENT
                # =============================================

                with st.spinner(
                    "Classifying document..."
                ):

                    category = classify_document(
                        document_title.strip(),
                        full_text
                    )


                st.info(
                    f"📂 Automatically classified as: "
                    f"**{category}**"
                )


                # =============================================
                # SAVE ORIGINAL PDF
                # =============================================

                with st.spinner(
                    "Saving original PDF..."
                ):

                    file_path = save_uploaded_pdf(
                        uploaded_file
                    )


                # =============================================
                # SAVE DATABASE RECORD
                # =============================================

                try:

                    with st.spinner(
                        "Saving document information..."
                    ):

                        document_id = save_document(
                            document_title.strip(),
                            uploaded_file.name,
                            category,
                            all_chunks,
                            file_path
                        )


                except Exception:

                    from pathlib import Path

                    pdf_path = Path(
                        file_path
                    )


                    if pdf_path.exists():

                        try:

                            pdf_path.unlink()

                        except OSError:

                            pass

                    raise


                # =============================================
                # UPDATE SEARCH INDEX
                # =============================================

                with st.spinner(
                    "Updating search index..."
                ):

                    embedding_count = (
                        sync_embedding_index()
                    )


                # =============================================
                # SUCCESS
                # =============================================

                st.success(
                    "✅ Document saved successfully!"
                )


                st.write(
                    f"**Document ID:** {document_id}"
                )


                st.write(
                    f"**Category:** {category}"
                )


                st.write(
                    f"**Chunks saved:** {len(all_chunks)}"
                )


                st.write(
                    f"**Chunks indexed:** {embedding_count}"
                )


                st.write(
                    "**Original PDF:** Saved successfully"
                )


                # =============================================
                # EXTRACTED TEXT
                # =============================================

                with st.expander(
                    "📖 View Extracted Text"
                ):

                    st.text(
                        full_text
                    )


                # =============================================
                # TEXT CHUNKS
                # =============================================

                with st.expander(
                    "🧩 View Text Chunks"
                ):

                    for chunk in all_chunks:

                        st.write(
                            f"**Chunk "
                            f"{chunk['chunk_id']}**"
                        )


                        st.text(
                            chunk["text"]
                        )


                        page_text = str(
                            chunk["page_number"]
                        )


                        if (
                            chunk["page_end"]
                            != chunk["page_number"]
                        ):

                            page_text += (
                                f"-{chunk['page_end']}"
                            )


                        st.caption(
                            f"Page: {page_text} | "
                            f"Section: "
                            f"{chunk['section_number'] or 'N/A'}"
                        )