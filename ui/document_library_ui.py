import streamlit as st
from pathlib import Path
from datetime import datetime

from database.database import (
    get_documents,
    get_document_chunks,
    delete_document
)


def format_uploaded_date(uploaded_at):
    try:
        date = datetime.fromisoformat(
            uploaded_at.replace("Z", "+00:00")
        )
        return date.strftime("%d %b %Y, %I:%M %p")
    except Exception:
        return uploaded_at


def render_document_library():

    st.title("📚 Document Library")

    st.write(
        "View and manage the college documents used by the AI assistant."
    )

    documents = get_documents()

    # ---------------------------------------------------------
    # Empty state
    # ---------------------------------------------------------

    if not documents:
        st.info(
            "📭 No documents have been uploaded yet."
        )
        return

    # ---------------------------------------------------------
    # Dashboard
    # ---------------------------------------------------------

    total_documents = len(documents)

    total_chunks = sum(
        document[6]
        for document in documents
    )

    categories = set(
        document[3]
        for document in documents
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "📄 Documents",
            total_documents
        )

    with col2:
        st.metric(
            "🧩 Total Chunks",
            total_chunks
        )

    with col3:
        st.metric(
            "📂 Categories",
            len(categories)
        )

    st.divider()

    # ---------------------------------------------------------
    # Search and category filter
    # ---------------------------------------------------------

    col1, col2 = st.columns([2, 1])

    with col1:
        search_text = st.text_input(
            "🔎 Search documents",
            placeholder="Search by document title or file name...",
            key="library_search"
        )

    with col2:

        category_options = [
            "All Categories"
        ] + sorted(categories)

        selected_category = st.selectbox(
            "📂 Category",
            category_options,
            key="library_category"
        )

    # ---------------------------------------------------------
    # Filter documents
    # ---------------------------------------------------------

    filtered_documents = []

    search_value = search_text.strip().lower()

    for document in documents:

        title = document[1]
        file_name = document[2]
        category = document[3]

        if search_value:

            searchable_text = (
                f"{title} {file_name}"
            ).lower()

            if search_value not in searchable_text:
                continue

        if (
            selected_category != "All Categories"
            and category != selected_category
        ):
            continue

        filtered_documents.append(document)

    # ---------------------------------------------------------
    # No results
    # ---------------------------------------------------------

    if not filtered_documents:
        st.info(
            "No documents match your search."
        )
        return

    st.write(
        f"**{len(filtered_documents)} "
        f"document{'s' if len(filtered_documents) != 1 else ''}**"
    )

    # ---------------------------------------------------------
    # Documents
    # ---------------------------------------------------------

    for document in filtered_documents:

        (
            document_id,
            title,
            file_name,
            category,
            file_path,
            uploaded_at,
            chunk_count
        ) = document

        details_key = (
            f"library_details_{document_id}"
        )

        chunks_key = (
            f"library_chunks_{document_id}"
        )

        delete_key = (
            f"library_delete_{document_id}"
        )

        # -----------------------------------------------------
        # Document card
        # -----------------------------------------------------

        with st.container(border=True):

            st.markdown(
                f"### 📄 {title}"
            )

            st.caption(
                file_name
            )

            meta_col1, meta_col2, meta_col3 = st.columns(3)

            with meta_col1:
                st.caption(
                    f"📂 Category\n\n**{category}**"
                )

            with meta_col2:
                st.caption(
                    f"🧩 Chunks\n\n**{chunk_count}**"
                )

            with meta_col3:
                st.caption(
                    f"📅 Uploaded\n\n"
                    f"**{format_uploaded_date(uploaded_at)}**"
                )

            st.write("")

            # -------------------------------------------------
            # Action buttons
            # -------------------------------------------------

            action_col1, action_col2, action_col3, action_col4 = st.columns(
                [1, 1, 1, 5]
            )

            # VIEW
            with action_col1:

                if file_path:

                    pdf_path = Path(file_path)

                    if pdf_path.exists():

                        pdf_name = pdf_path.name

                        st.link_button(
                            "📖 View",
                            f"/app/static/documents/{pdf_name}",
                            use_container_width=True
                        )

                    else:
                        st.button(
                            "📖 View",
                            disabled=True,
                            use_container_width=True,
                            key=f"view_disabled_{document_id}"
                        )

                else:
                    st.button(
                        "📖 View",
                        disabled=True,
                        use_container_width=True,
                        key=f"view_disabled_{document_id}"
                    )

            # DETAILS
            with action_col2:

                if st.button(
                    "ℹ️ Details",
                    key=f"details_button_{document_id}",
                    use_container_width=True
                ):

                    st.session_state[details_key] = not st.session_state.get(
                        details_key,
                        False
                    )

                    if st.session_state[details_key]:
                        st.session_state[delete_key] = False

            # DELETE
            with action_col3:

                if st.button(
                    "🗑️ Delete",
                    key=f"delete_button_{document_id}",
                    use_container_width=True
                ):

                    st.session_state[delete_key] = not st.session_state.get(
                        delete_key,
                        False
                    )

                    if st.session_state[delete_key]:
                        st.session_state[details_key] = False

            # -------------------------------------------------
            # DETAILS
            # -------------------------------------------------

            if st.session_state.get(
                details_key,
                False
            ):

                st.divider()

                details_header_col1, details_header_col2 = st.columns(
                    [5, 1]
                )

                with details_header_col1:

                    st.markdown(
                        "#### ℹ️ Document Details"
                    )

                with details_header_col2:

                    if st.button(
                        "✕ Close",
                        key=f"close_details_{document_id}",
                        use_container_width=True
                    ):

                        st.session_state[details_key] = False
                        st.session_state[chunks_key] = False
                        st.rerun()

                detail_col1, detail_col2 = st.columns(2)

                with detail_col1:

                    st.write(
                        f"**Document ID:** {document_id}"
                    )

                    st.write(
                        f"**Title:** {title}"
                    )

                    st.write(
                        f"**Category:** {category}"
                    )

                with detail_col2:

                    st.write(
                        f"**File:** {file_name}"
                    )

                    st.write(
                        f"**Chunks:** {chunk_count}"
                    )

                    st.write(
                        f"**Uploaded:** "
                        f"{format_uploaded_date(uploaded_at)}"
                    )

                st.write("")

                # ---------------------------------------------
                # View chunks
                # ---------------------------------------------

                chunk_col1, chunk_col2 = st.columns(
                    [2, 5]
                )

                with chunk_col1:

                    if st.button(
                        "🧩 View Chunks",
                        key=f"chunks_button_{document_id}",
                        use_container_width=True
                    ):

                        st.session_state[chunks_key] = not st.session_state.get(
                            chunks_key,
                            False
                        )

                with chunk_col2:

                    if st.session_state.get(
                        chunks_key,
                        False
                    ):

                        if st.button(
                            "✕ Close Chunks",
                            key=f"close_chunks_{document_id}"
                        ):

                            st.session_state[chunks_key] = False
                            st.rerun()

                # ---------------------------------------------
                # Chunks
                # ---------------------------------------------

                if st.session_state.get(
                    chunks_key,
                    False
                ):

                    chunks = get_document_chunks(
                        document_id
                    )

                    if not chunks:

                        st.info(
                            "No chunks found for this document."
                        )

                    else:

                        st.write(
                            f"**{len(chunks)} chunks**"
                        )

                        for chunk in chunks:

                            (
                                chunk_id,
                                chunk_text,
                                page_number,
                                page_end,
                                section_number
                            ) = chunk

                            page_text = str(
                                page_number
                            )

                            if page_end != page_number:

                                page_text += (
                                    f"-{page_end}"
                                )

                            with st.expander(
                                f"Chunk {chunk_id}  •  "
                                f"Page {page_text}"
                            ):

                                st.caption(
                                    f"Section: "
                                    f"{section_number or 'N/A'}"
                                )

                                st.write(
                                    chunk_text
                                )

            # -------------------------------------------------
            # DELETE CONFIRMATION
            # -------------------------------------------------

            if st.session_state.get(
                delete_key,
                False
            ):

                st.divider()

                st.warning(
                    f'Are you sure you want to delete '
                    f'"{title}"?'
                )

                delete_col1, delete_col2 = st.columns(2)

                with delete_col1:

                    if st.button(
                        "Cancel",
                        key=f"cancel_delete_{document_id}",
                        use_container_width=True
                    ):

                        st.session_state[delete_key] = False
                        st.rerun()

                with delete_col2:

                    if st.button(
                        "🗑️ Confirm Delete",
                        key=f"confirm_delete_{document_id}",
                        type="primary",
                        use_container_width=True
                    ):

                        delete_document(
                            document_id
                        )

                        st.session_state[details_key] = False
                        st.session_state[chunks_key] = False
                        st.session_state[delete_key] = False

                        st.rerun()

        st.write("")