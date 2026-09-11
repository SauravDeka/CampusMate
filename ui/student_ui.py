import streamlit as st

from services.document_search import search_documents
from ai_brain.answer_generator import generate_answer
from ai_brain.question_rewriter import rewrite_question


def render_student_assistant():

    # =========================================================
    # CHAT AREA DESIGN
    # =========================================================

    st.markdown(
        """<style>

        /* =====================================================
           MAIN CHAT MESSAGES
           ===================================================== */

        [data-testid="stChatMessage"] {
            max-width: 900px !important;
            margin-left: auto !important;
            margin-right: auto !important;
        }


        /* =====================================================
           WELCOME MESSAGE
           ===================================================== */

        div[data-testid="stAlert"] {
            max-width: 900px !important;
            margin-left: auto !important;
            margin-right: auto !important;
        }


        /* =====================================================
           CHAT INPUT
           ===================================================== */

        div[data-testid="stChatInput"] {
            max-width: 900px !important;
            margin-left: auto !important;
            margin-right: auto !important;
        }


        div[data-testid="stChatInput"] > div {
            border: 1px solid rgba(128, 128, 128, 0.35) !important;
            border-radius: 18px !important;
            background: #20212a !important;
            box-shadow: 0 4px 18px rgba(0, 0, 0, 0.18) !important;
            padding: 4px 8px !important;
        }


        div[data-testid="stChatInput"] textarea {
            min-height: 46px !important;
            max-height: 120px !important;
            padding: 12px 14px !important;
            font-size: 15px !important;
            line-height: 1.5 !important;
            border: none !important;
            background: transparent !important;
        }


        div[data-testid="stChatInput"] textarea:focus {
            outline: none !important;
            box-shadow: none !important;
        }


        div[data-testid="stChatInput"] button {
            border-radius: 12px !important;
            margin-right: 3px !important;
        }


        /* =====================================================
           SOURCES
           ===================================================== */

        [data-testid="stExpander"] {
            max-width: 900px !important;
            margin-left: auto !important;
            margin-right: auto !important;
        }


        /* =====================================================
           CLEAR BUTTON
           ===================================================== */

        div[data-testid="stButton"] button {
            border-radius: 10px !important;
        }


        /* =====================================================
           MOBILE
           ===================================================== */

        @media (max-width: 768px) {

            [data-testid="stChatMessage"],
            div[data-testid="stAlert"],
            div[data-testid="stChatInput"],
            [data-testid="stExpander"] {
                max-width: 100% !important;
            }

        }

        </style>""",
        unsafe_allow_html=True
    )


    # =========================================================
    # CAMPUSMATE HEADER
    # =========================================================

    st.html(
        """
        <div style="
            width: 900px;
            max-width: 100%;
            margin: 10px auto 18px auto;
            text-align: center;
        ">

            <div style="
                font-size: 42px;
                font-weight: 800;
                line-height: 1.2;
                margin-bottom: 8px;
            ">
            🎓CampusMate
            </div>

            <div style="
                font-size: 12px;
                opacity: 0.65;
            ">
                One-stop assistant for college information
            </div>

        </div>
        """
    )


    # =========================================================
    # CLEAR CHAT
    # =========================================================

    if st.session_state.chat_history:

        clear_left, clear_button = st.columns(
            [8.2, 1]
        )

        with clear_button:

            if st.button(
                "🗑️ Clear",
                key="clear_chat_button",
                use_container_width=True
            ):

                st.session_state.chat_history = []

                st.rerun()


    # =========================================================
    # WELCOME
    # =========================================================

    if not st.session_state.chat_history:

        st.info(
            """
            👋 **Hi! I'm CampusMate.**

            Ask me about your college, academics,
            admissions, fees, attendance, hostel,
            examinations, scholarships, notices,
            and other college information.
            """
        )


    # =========================================================
    # CHAT HISTORY
    # =========================================================

    for message in st.session_state.chat_history:

        with st.chat_message(
            message["role"]
        ):

            st.write(
                message["content"]
            )

            # -------------------------------------------------
            # SOURCES
            # -------------------------------------------------

            if (
                message["role"] == "assistant"
                and message.get("sources")
            ):

                with st.expander(
                    "📚 Sources"
                ):

                    for source in message["sources"]:

                        st.caption(
                            f"📄 {source}"
                        )


    # =========================================================
    # CHAT INPUT
    # =========================================================

    question = st.chat_input(
        "Ask CampusMate anything about your college..."
    )


    if not question:

        return


    # =========================================================
    # USER MESSAGE
    # =========================================================

    with st.chat_message(
        "user"
    ):

        st.write(
            question
        )


    st.session_state.chat_history.append(
        {
            "role": "user",
            "content": question
        }
    )


    # =========================================================
    # REWRITE QUESTION
    # =========================================================

    with st.spinner(
        "Understanding your question..."
    ):

        try:

            search_question = rewrite_question(
                question,
                st.session_state.chat_history[:-1]
            )

        except Exception:

            answer = (
                "⚠️ Server is not responding. "
                "Please try again in a moment."
            )

            with st.chat_message(
                "assistant"
            ):

                st.write(
                    answer
                )

            st.session_state.chat_history.append(
                {
                    "role": "assistant",
                    "content": answer,
                    "sources": []
                }
            )

            return


    # =========================================================
    # ASSISTANT RESPONSE
    # =========================================================

    with st.chat_message(
        "assistant"
    ):

        # =====================================================
        # SEARCH
        # =====================================================

        with st.spinner(
            "Searching college information..."
        ):

            try:

                results = search_documents(
                    search_question,
                    limit=5
                )

            except Exception:

                answer = (
                    "⚠️ Server is not responding. "
                    "Please try again in a moment."
                )

                st.write(
                    answer
                )

                st.session_state.chat_history.append(
                    {
                        "role": "assistant",
                        "content": answer,
                        "sources": []
                    }
                )

                return


        # =====================================================
        # NO RESULTS
        # =====================================================

        if not results:

            answer = (
                "I couldn't find relevant information "
                "in the college documents."
            )

            st.write(
                answer
            )

            st.session_state.chat_history.append(
                {
                    "role": "assistant",
                    "content": answer,
                    "sources": []
                }
            )

            return


        # =====================================================
        # GENERATE ANSWER
        # =====================================================

        with st.spinner(
            "Preparing your answer..."
        ):

            try:

                answer = generate_answer(
                    search_question,
                    results
                )

            except Exception:

                answer = (
                    "⚠️ Server is not responding. "
                    "Please try again in a moment."
                )

                st.write(
                    answer
                )

                st.session_state.chat_history.append(
                    {
                        "role": "assistant",
                        "content": answer,
                        "sources": []
                    }
                )

                return


        # =====================================================
        # DISPLAY ANSWER
        # =====================================================

        st.write(
            answer
        )


        # =====================================================
        # SOURCE SELECTION
        # =====================================================

        best_score = max(
            result["score"]
            for result in results
        )


        source_threshold = max(
            0.45,
            best_score * 0.80
        )


        relevant_sources = [
            result
            for result in results
            if result["score"] >= source_threshold
        ]


        if not relevant_sources:

            relevant_sources = [
                results[0]
            ]


        # =====================================================
        # BUILD SOURCES
        # =====================================================

        source_list = []

        shown_sources = set()


        for result in relevant_sources:

            document_title = result["document_title"]

            page_number = result["page_number"]

            page_end = result["page_end"]

            section_number = result["section_number"]


            if page_end != page_number:

                page_text = (
                    f"{page_number}-{page_end}"
                )

            else:

                page_text = str(
                    page_number
                )


            source_key = (
                document_title,
                page_text,
                section_number
            )


            if source_key in shown_sources:

                continue


            shown_sources.add(
                source_key
            )


            source_text = (
                f"{document_title} | "
                f"Page {page_text} | "
                f"Section "
                f"{section_number or 'N/A'}"
            )


            source_list.append(
                source_text
            )


        # =====================================================
        # SOURCES
        # =====================================================

        if source_list:

            with st.expander(
                "📚 Sources"
            ):

                for source in source_list:

                    st.caption(
                        f"📄 {source}"
                    )


        # =====================================================
        # SAVE RESPONSE
        # =====================================================

        st.session_state.chat_history.append(
            {
                "role": "assistant",
                "content": answer,
                "sources": source_list
            }
        )