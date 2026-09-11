import streamlit as st
from pathlib import Path
import base64


# ============================================================
# BACKGROUND IMAGE
# ============================================================

BACKGROUND_PATH = Path("background_img/bg1.png")


def load_background_image():

    if not BACKGROUND_PATH.exists():
        return None

    try:

        with open(BACKGROUND_PATH, "rb") as file:

            image_data = file.read()

        return base64.b64encode(
            image_data
        ).decode("utf-8")

    except Exception:

        return None


# ============================================================
# LANDING PAGE
# ============================================================

def render_landing_page():

    background_image = load_background_image()


    # ========================================================
    # BACKGROUND
    # ========================================================

    if background_image:

        background_style = f"""
            background-image:
                linear-gradient(
                    rgba(10, 20, 35, 0.18),
                    rgba(10, 20, 35, 0.18)
                ),
                url("data:image/png;base64,{background_image}");

            background-size: cover;
            background-position: center center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        """

    else:

        background_style = """
            background:
                linear-gradient(
                    135deg,
                    #dbeafe,
                    #eff6ff
                );
        """


    # ========================================================
    # GLOBAL CSS
    # ========================================================

    st.markdown(
        f"""
        <style>

        /* ====================================================
           FULL PAGE
           ==================================================== */

        html,
        body,
        [data-testid="stApp"],
        [data-testid="stAppViewContainer"] {{

            margin: 0 !important;
            padding: 0 !important;

            min-height: 100vh !important;

        }}


        [data-testid="stAppViewContainer"] {{

            {background_style}

        }}


        /* ====================================================
           REMOVE STREAMLIT TOP BAR
           ==================================================== */

        [data-testid="stHeader"] {{

            background: transparent !important;

            height: 0 !important;

            min-height: 0 !important;

        }}


        [data-testid="stToolbar"] {{

            display: none !important;

        }}


        /* ====================================================
           HIDE SIDEBAR
           ==================================================== */

        section[data-testid="stSidebar"] {{

            display: none !important;

        }}


        /* ====================================================
           MAIN CONTENT
           ==================================================== */

        [data-testid="stMainBlockContainer"] {{

            max-width: 1250px !important;

            padding-top: 0 !important;

            padding-bottom: 10px !important;

            margin-left: auto !important;

            margin-right: auto !important;

        }}


        /* ====================================================
           BRAND — TOP LEFT
           ==================================================== */

        .campus-brand {{

            position: fixed;

            top: 20px;

            left: 30px;

            z-index: 9999;

            color: white;

            font-family: Arial, sans-serif;

            text-shadow:
                0 2px 8px
                rgba(0,0,0,0.45);

        }}


        .campus-brand-name {{

            font-size: 21px;

            font-weight: 800;

            line-height: 1.1;

        }}


        .campus-brand-subtitle {{

            margin-top: 4px;

            font-size: 11px;

            color:
                rgba(255,255,255,0.92);

        }}


        /* ====================================================
           ADMIN BUTTON
           ==================================================== */

        button[kind="secondary"] {{

            position: fixed !important;

            top: 18px !important;

            right: 24px !important;

            z-index: 10000 !important;

            width: 112px !important;

            min-width: 112px !important;

            height: 44px !important;

            min-height: 44px !important;

            padding: 0 !important;

            border-radius: 12px !important;

            background:
                rgba(8,17,34,0.90) !important;

            color: white !important;

            border:
                1px solid
                rgba(255,255,255,0.82) !important;

            font-family:
                Arial, sans-serif !important;

            font-size: 14px !important;

            font-weight: 700 !important;

            box-shadow:
                0 6px 20px
                rgba(0,0,0,0.30) !important;

        }}


        button[kind="secondary"]:hover {{

            background:
                rgba(8,17,34,0.98) !important;

            border:
                1px solid white !important;

            color: white !important;

        }}


        button[kind="secondary"]:focus {{

            border:
                1px solid white !important;

            box-shadow:
                0 6px 20px
                rgba(0,0,0,0.30) !important;

        }}


        /* ====================================================
           START CHAT BUTTON
           ==================================================== */

        .chat-wrapper {{

            display: flex;

            justify-content: center;

            width: 100%;

        }}


        .chat-wrapper button {{

            width: 360px !important;

            height: 60px !important;

            min-height: 60px !important;

            border-radius: 15px !important;

            border: none !important;

            background:
                linear-gradient(
                    135deg,
                    #1468ff,
                    #287cff
                ) !important;

            color: white !important;

            font-size: 18px !important;

            font-weight: 700 !important;

            box-shadow:
                0 10px 28px
                rgba(20,104,255,0.35) !important;

            transition:
                all 0.2s ease !important;

        }}


        .chat-wrapper button:hover {{

            transform:
                translateY(-2px);

            box-shadow:
                0 14px 32px
                rgba(20,104,255,0.45) !important;

        }}


        /* ====================================================
           FEATURE CARDS
           ==================================================== */

        .feature-card {{

            height: 100px;

            border-radius: 16px;

            background:
                rgba(255,255,255,0.78);

            border:
                1px solid
                rgba(255,255,255,0.85);

            box-shadow:
                0 8px 25px
                rgba(0,0,0,0.15);

            display: flex;

            flex-direction: column;

            align-items: center;

            justify-content: center;

            text-align: center;

            backdrop-filter:
                blur(7px);

            -webkit-backdrop-filter:
                blur(7px);

            box-sizing: border-box;

        }}


        .feature-icon {{

            font-size: 29px;

            line-height: 1;

            margin-bottom: 8px;

        }}


        .feature-name {{

            font-family:
                Arial, sans-serif;

            font-size: 15px;

            font-weight: 700;

            color: #17233d;

        }}


        /* ====================================================
           FOOTER
           ==================================================== */

        .footer-title {{

            text-align: center;

            color: white;

            font-family:
                Arial, sans-serif;

            font-size: 13px;

            font-weight: 800;

            letter-spacing: 1.7px;

            text-shadow:
                0 2px 8px
                rgba(0,0,0,0.50);

        }}


        .footer-subtitle {{

            text-align: center;

            color:
                rgba(255,255,255,0.92);

            font-family:
                Arial, sans-serif;

            font-size: 11px;

            margin-top: 4px;

            text-shadow:
                0 2px 8px
                rgba(0,0,0,0.45);

        }}


        /* ====================================================
           MOBILE
           ==================================================== */

        @media (max-width: 768px) {{

            .campus-brand {{

                left: 15px;

                top: 15px;

            }}


            .campus-brand-name {{

                font-size: 18px;

            }}


            .campus-brand-subtitle {{

                font-size: 9px;

            }}


            button[kind="secondary"] {{

                top: 12px !important;

                right: 12px !important;

                width: 96px !important;

                min-width: 96px !important;

                height: 40px !important;

                min-height: 40px !important;

                font-size: 13px !important;

            }}


            .feature-card {{

                height: 85px;

            }}


            .feature-name {{

                font-size: 12px;

            }}

        }}

        </style>
        """,
        unsafe_allow_html=True
    )


    # ========================================================
    # BRAND
    # ========================================================

    st.html(
        """
        <div class="campus-brand">

            <div class="campus-brand-name">
                🎓 CampusMate
            </div>

            <div class="campus-brand-subtitle">
                Your College Assistant
            </div>

        </div>
        """
    )


    # ========================================================
    # TOP SPACE
    # ========================================================

    st.markdown(
        "<div style='height:58px;'></div>",
        unsafe_allow_html=True
    )


    # ========================================================
    # ADMIN BUTTON
    #
    # ADMIN NOW GOES DIRECTLY TO ADMIN AREA.
    # NO LOGIN PAGE.
    # ========================================================

    if st.button(
        "🔐 Admin",
        key="landing_admin_button"
    ):

        st.session_state.current_page = "admin"

        st.rerun()


    # ========================================================
    # HERO SECTION
    # ========================================================

    st.html(
        """
        <div style="
            text-align:center;
            padding-top:65px;
            font-family:Arial,sans-serif;
        ">

            <div style="
                font-size:48px;
                line-height:1;
                margin-bottom:12px;
                text-shadow:
                    0 3px 10px
                    rgba(0,0,0,0.35);
            ">
                🎓
            </div>


            <div style="
                font-size:62px;
                font-weight:800;
                letter-spacing:-2.5px;
                line-height:1.05;
                color:#ffffff;
                text-shadow:
                    0 3px 12px
                    rgba(0,0,0,0.40);
            ">
                Campus<span style="color:#1769ff;">Mate</span>
            </div>


            <div style="
                margin-top:18px;
                font-size:27px;
                font-weight:700;
                color:#ffffff;
                text-shadow:
                    0 2px 8px
                    rgba(0,0,0,0.40);
            ">
                One-stop assistant for college information
            </div>


            <div style="
                max-width:720px;
                margin:16px auto 0 auto;
                font-size:17px;
                line-height:1.55;
                color:#ffffff;
                text-shadow:
                    0 2px 8px
                    rgba(0,0,0,0.40);
            ">
                Get quick and reliable information about your college,
                academics, admissions, examinations, fees, attendance,
                hostel, scholarships, notices, and more.
            </div>

        </div>
        """
    )


    # ========================================================
    # START CHAT
    # ========================================================

    st.markdown(
        "<div style='height:22px;'></div>",
        unsafe_allow_html=True
    )


    left_chat, middle_chat, right_chat = st.columns(
        [3.8, 2.4, 3.8],
        gap="small"
    )


    with middle_chat:

        st.markdown(
            "<div class='chat-wrapper'>",
            unsafe_allow_html=True
        )

        if st.button(
            "💬  Start Chat  →",
            key="landing_start_chat",
            type="primary",
            use_container_width=True
        ):

            st.session_state.current_page = "student"

            st.rerun()

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )


    # ========================================================
    # FEATURE CARDS
    # ========================================================

    st.markdown(
        "<div style='height:20px;'></div>",
        unsafe_allow_html=True
    )


    columns = st.columns(
        5,
        gap="small"
    )


    features = [
        ("📚", "Academics"),
        ("📄", "Admissions"),
        ("🎓", "Examinations"),
        ("₹", "Fees"),
        ("🏠", "Hostel")
    ]


    for column, feature in zip(
        columns,
        features
    ):

        icon, name = feature

        with column:

            st.html(
                f"""
                <div class="feature-card">

                    <div class="feature-icon">
                        {icon}
                    </div>

                    <div class="feature-name">
                        {name}
                    </div>

                </div>
                """
            )


    # ========================================================
    # FOOTER
    # ========================================================

    st.markdown(
        "<div style='height:17px;'></div>",
        unsafe_allow_html=True
    )


    st.html(
        """
        <div>

            <div class="footer-title">
                YOUR QUESTIONS, OUR SUPPORT
            </div>

            <div class="footer-subtitle">
                Explore. Ask. Get Answers. Anytime.
            </div>

        </div>
        """
    )