import random
import streamlit as st

# ----- PAGE CONFIG -----
st.set_page_config(
    page_title="Indian Fake News Headline Generator",
    page_icon="📰",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ----- CUSTOM CSS -----
st.markdown(
    """
    <style>
    .main {
        background: radial-gradient(circle at top, #ffeaa7 0, #fab1a0 25%, #ff7675 55%, #2d3436 100%);
        background-attachment: fixed;
    }

    /* Centered news-paper style title box */
    .news-title-box {
        background: linear-gradient(90deg, #d63031, #ff7675);
        padding: 0.6rem 1.3rem;
        border-radius: 999px;
        display: inline-flex;
        align-items: center;
        gap: 0.6rem;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.35);
        color: #fff;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        font-weight: 700;
        font-size: 0.85rem;
    }

    .news-title-box span.badge {
        background: #ffeaa7;
        color: #d63031;
        padding: 0.18rem 0.55rem;
        border-radius: 4px;
        font-size: 0.78rem;
    }

    /* Headline card */
    .headline-card {
        background: #fffaf3;
        padding: 1.7rem 1.9rem;
        border-radius: 1.1rem;
        box-shadow: 0 25px 45px rgba(0, 0, 0, 0.45);
        border: 1px solid #ffb142;
        position: relative;
        overflow: hidden;
    }

    .headline-card::before {
        content: "";
        position: absolute;
        inset: 0;
        background-image: repeating-linear-gradient(
            90deg,
            rgba(0,0,0,0.04) 0,
            rgba(0,0,0,0.04) 1px,
            transparent 1px,
            transparent 4px
        );
        opacity: 0.35;
        pointer-events: none;
    }

    .headline-section-title {
        font-family: "Georgia", serif;
        font-size: 1.2rem;
        margin-bottom: 0.3rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #e17055;
    }

    .headline-text {
        font-size: 1.4rem;
        line-height: 1.5;
        margin-top: 0.7rem;
        margin-bottom: 0.7rem;
        font-weight: 700;
        font-family: "Georgia", serif;
        color: #2d3436;
    }

    .headline-tagline {
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 0.16em;
        color: #636e72;
    }

    .subnote {
        font-size: 0.75rem;
        color: #555;
        border-left: 3px solid #ff5252;
        padding-left: 0.6rem;
        margin-top: 0.5rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----- DATA -----
subjects = [
    "Shahrukh Khan",
    "Virat Kohli",
    "Nirmala Sitharaman",
    "A Mumbai Cat",
    "A Group of Monkeys",
    "An Auto Rickshaw Driver",
    "A Bollywood Director",
    "A Pune Startup Founder",
]

actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on",
    "organizes",
    "tweets about",
    "argues with",
]

places = [
    "at Red Fort",
    "in Mumbai local train",
    "with a plate of samosas",
    "inside Parliament",
    "at Ganga ghat",
    "near Gateway of India",
    "in Bengaluru traffic",
    "at a chai stall",
]

def generate_headline():
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places)
    return f"BREAKING: {subject} {action} {place}!"

# ----- UI -----
# Title inside a box (news label style)
st.markdown(
    """
    <div style="text-align:center; margin-top:0.8rem; margin-bottom:0.4rem;">
        <div class="news-title-box">
            <span class="badge">TODAY</span>
            <span>Indian Fake News Headline Generator</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write("Create fun, random headlines for your Python project demo.")

with st.container():
    st.markdown("<div class='headline-card'>", unsafe_allow_html=True)

    if "headline" not in st.session_state:
        st.session_state.headline = "Click the button to generate a headline."

    st.markdown(
        "<div class='headline-section-title'>Front Page · Top Story</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<div class='headline-tagline'>Digital Edition · India</div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        f"<div class='headline-text'>{st.session_state.headline}</div>",
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("📰 Generate Headline", use_container_width=True):
            st.session_state.headline = generate_headline()
            st.rerun()      # correctly indented inside the if

    with col2:
        if st.button("📋 Copy to Clipboard", use_container_width=True):
            st.code(st.session_state.headline, language="text")

    st.markdown(
        "<p class='subnote'>This app is for learning only. "
        "Do not share these headlines as real news.</p>",
        unsafe_allow_html=True,
    )

    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")
st.caption("Made by Avinash • B.Tech CSE • ")


## Terminal  python -m streamlit run app.py run the program
