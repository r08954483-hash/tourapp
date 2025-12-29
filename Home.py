import streamlit as st

st.set_page_config(
    page_title="SafeTour - Your AI Travel Companion",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for modern aesthetics
st.markdown("""
<style>
    .main {
        background-color: #f0f2f6;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3em;
        background-color: #FF4B4B;
        color: white;
    }
    .hero-text {
        font-family: 'Helvetica Neue', sans-serif;
        font-weight: 700;
        color: #262730;
        text-align: center;
        padding: 2rem;
    }
    .feature-card {
        background-color: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        text-align: center;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Hero Section
st.markdown("<h1 class='hero-text'>🌍 SafeTour: Explore with Confidence</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center; color: #555;'>Smart IV Planning | Tourist Safety | AI Guide</h3>", unsafe_allow_html=True)

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class='feature-card'>
        <h2>🎓 IV Planner</h2>
        <p>Plan your Industrial Visit instantly. Get customized itineraries and cost estimates based on your Department and Year.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='feature-card'>
        <h2>🚨 Safety First</h2>
        <p>Integrated Emergency Alarm and Safety Key features. One-click SOS to keep you and your family safe.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class='feature-card'>
        <h2>🤖 AI Assistant</h2>
        <p>Chat with our AI Guide for instant travel advice, restaurant recommendations, and local secrets.</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.info("👈 Navigate using the sidebar to access IV Planner, Safety Center, and AI Chat!")
