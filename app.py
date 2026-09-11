import streamlit as st

from ui.landing_page import render_landing_page
from ui.student_ui import render_student_assistant
from ui.document_upload_ui import render_document_upload
from ui.document_library_ui import render_document_library


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="CampusMate",
    page_icon="🎓",
    layout="wide"
)


# ============================================================
# SESSION STATE
# ============================================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "current_page" not in st.session_state:
    st.session_state.current_page = "landing"

if "admin_page" not in st.session_state:
    st.session_state.admin_page = "Document Upload"


# ============================================================
# LANDING PAGE
# ============================================================

if st.session_state.current_page == "landing":

    render_landing_page()


# ============================================================
# STUDENT ASSISTANT
# ============================================================

elif st.session_state.current_page == "student":

    render_student_assistant()


# ============================================================
# ADMIN AREA
# ============================================================

elif st.session_state.current_page == "admin":

    # ========================================================
    # ADMIN PAGE STYLE
    # ========================================================

    st.markdown(
        """
        <style>

        /* ====================================================
           MAIN ADMIN CONTENT
           ==================================================== */

        [data-testid="stMainBlockContainer"] {

            max-width: 900px !important;

            margin-left: auto !important;
            margin-right: auto !important;

            padding-left: 20px !important;
            padding-right: 20px !important;

        }


        /* ====================================================
           SIDEBAR
           ==================================================== */

        section[data-testid="stSidebar"] {

            display: block !important;

            width: 260px !important;

            min-width: 260px !important;

        }


        section[data-testid="stSidebar"] > div {

            padding-top: 30px !important;
            padding-left: 18px !important;
            padding-right: 18px !important;

        }


        /* ====================================================
           SIDEBAR TITLE
           ==================================================== */

        .admin-sidebar-title {

            font-size: 22px;

            font-weight: 800;

            margin-bottom: 4px;

        }


        .admin-sidebar-subtitle {

            font-size: 12px;

            opacity: 0.65;

            margin-bottom: 25px;

        }


        /* ====================================================
           NAVIGATION LABEL
           ==================================================== */

        .admin-nav-label {

            font-size: 12px;

            font-weight: 700;

            text-transform: uppercase;

            letter-spacing: 0.8px;

            opacity: 0.55;

            margin-top: 15px;

            margin-bottom: 10px;

        }


        /* ====================================================
           SIDEBAR BUTTONS
           ==================================================== */

        section[data-testid="stSidebar"]
        div.stButton > button {

            width: 100% !important;

            min-height: 46px !important;

            text-align: left !important;

            justify-content: flex-start !important;

            border-radius: 10px !important;

            border: 1px solid transparent !important;

            background: transparent !important;

            font-size: 14px !important;

            font-weight: 600 !important;

            padding-left: 15px !important;

            margin-bottom: 6px !important;

        }


        section[data-testid="stSidebar"]
        div.stButton > button:hover {

            background: rgba(255,255,255,0.08) !important;

            border-color: rgba(255,255,255,0.12) !important;

        }


        /* ====================================================
           SIDEBAR DIVIDER
           ==================================================== */

        .admin-sidebar-divider {

            height: 1px;

            background: rgba(255,255,255,0.12);

            margin: 20px 0;

        }


        /* ====================================================
           MAIN ADMIN HEADER
           ==================================================== */

        .admin-header {

            margin-top: 10px;

            margin-bottom: 10px;

        }


        /* ====================================================
           BACK BUTTON
           ==================================================== */

        .admin-back-button button {

            border-radius: 10px !important;

        }

        </style>
        """,
        unsafe_allow_html=True
    )


    # ========================================================
    # ADMIN SIDEBAR
    # ========================================================

    with st.sidebar:

        st.markdown(
            """
            <div class="admin-sidebar-title">
                🔐 Admin Panel
            </div>

            <div class="admin-sidebar-subtitle">
                CampusMate Management
            </div>

            <div class="admin-sidebar-divider"></div>

            <div class="admin-nav-label">
                Document Management
            </div>
            """,
            unsafe_allow_html=True
        )


        # ====================================================
        # DOCUMENT UPLOAD BUTTON
        # ====================================================

        if st.button(
            "📤  Document Upload",
            key="sidebar_document_upload"
        ):

            st.session_state.admin_page = "Document Upload"

            st.rerun()


        # ====================================================
        # DOCUMENT LIBRARY BUTTON
        # ====================================================

        if st.button(
            "📚  Document Library",
            key="sidebar_document_library"
        ):

            st.session_state.admin_page = "Document Library"

            st.rerun()


        st.markdown(
            '<div class="admin-sidebar-divider"></div>',
            unsafe_allow_html=True
        )


        # ====================================================
        # BACK TO CAMPUSMATE
        # ====================================================

        if st.button(
            "←  Back to CampusMate",
            key="sidebar_back_home"
        ):

            st.session_state.current_page = "landing"

            st.rerun()


    # ========================================================
    # ADMIN HEADER
    # ========================================================

    st.markdown(
        """
        <div class="admin-header">
        """,
        unsafe_allow_html=True
    )

    st.title("🔐 Admin")

    st.write(
        "Manage the documents used by CampusMate."
    )

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )


    st.divider()


    # ========================================================
    # DOCUMENT UPLOAD
    # ========================================================

    if st.session_state.admin_page == "Document Upload":

        render_document_upload()


    # ========================================================
    # DOCUMENT LIBRARY
    # ========================================================

    elif st.session_state.admin_page == "Document Library":

        render_document_library()