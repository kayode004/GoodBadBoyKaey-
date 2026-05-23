import streamlit as st
from datetime import datetime

# ═══════════════════════════════════════════════════════════
# PAGE CONFIGURATION
# ═══════════════════════════════════════════════════════════
st.set_page_config(
    page_title="Goodbadboykaey | Afrobeat Artist",
    page_icon="🎤",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ═══════════════════════════════════════════════════════════
# CUSTOM STYLING
# ═══════════════════════════════════════════════════════════
st.markdown("""
<style>
    /* Global */
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    body {
        background: linear-gradient(135deg, #0b0b0f 0%, #1a1a2e 50%, #0f3460 100%);
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #0b0b0f 0%, #1a1a2e 50%, #0f3460 100%);
        color: #ffffff;
    }
    
    /* Headers */
    h1, h2, h3, h4, h5, h6 {
        color: #ffcc00 !important;
        font-weight: 800;
        letter-spacing: 1px;
    }
    
    h2 {
        border-bottom: 3px solid #ff4d6d;
        padding-bottom: 10px;
    }
    
    /* Hero Section */
    .hero-title {
        font-size: 54px;
        font-weight: 900;
        color: #ffcc00;
        text-align: center;
        text-shadow: 2px 2px 8px rgba(0,0,0,0.5);
        letter-spacing: 3px;
        margin-bottom: 10px;
        animation: fadeIn 0.8s ease-in;
    }
    
    .hero-subtitle {
        font-size: 24px;
        text-align: center;
        color: #ff4d6d;
        margin-bottom: 5px;
        font-weight: 600;
    }
    
    .hero-caption {
        font-size: 16px;
        text-align: center;
        color: #b0b0b0;
        margin-bottom: 30px;
        font-style: italic;
    }
    
    /* Cards */
    .card {
        background: linear-gradient(135deg, #1a1a1a 0%, #2d2d4a 100%);
        padding: 30px;
        border-radius: 15px;
        margin-bottom: 20px;
        border-left: 5px solid #ff4d6d;
        box-shadow: 0 8px 32px rgba(255, 77, 109, 0.15);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 48px rgba(255, 77, 109, 0.25);
    }
    
    /* Music Cards */
    .music-card {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        padding: 25px;
        border-radius: 12px;
        margin-bottom: 15px;
        border: 2px solid #ffcc00;
        transition: all 0.3s ease;
    }
    
    .music-card:hover {
        background: linear-gradient(135deg, #ff4d6d 0%, #ff1744 100%);
        transform: scale(1.02);
    }
    
    .music-title {
        color: #ffcc00;
        font-size: 20px;
        font-weight: 700;
        margin-bottom: 8px;
    }
    
    .music-card:hover .music-title {
        color: #ffffff;
    }
    
    /* Links */
    a {
        color: #ffcc00 !important;
        text-decoration: none;
        font-weight: 700;
        transition: color 0.3s ease;
    }
    
    a:hover {
        color: #ff4d6d !important;
        text-decoration: underline;
    }
    
    /* Button */
    .button-style {
        display: inline-block;
        background: linear-gradient(135deg, #ff4d6d 0%, #ff1744 100%);
        color: white;
        padding: 12px 24px;
        border-radius: 25px;
        text-decoration: none;
        font-weight: 700;
        transition: all 0.3s ease;
        border: none;
        cursor: pointer;
        font-size: 14px;
    }
    
    .button-style:hover {
        transform: scale(1.05);
        box-shadow: 0 8px 20px rgba(255, 77, 109, 0.4);
    }
    
    /* Divider */
    .divider {
        border: 0;
        height: 2px;
        background: linear-gradient(90deg, transparent, #ff4d6d, transparent);
        margin: 30px 0;
    }
    
    /* Social Links Section */
    .social-links {
        display: flex;
        flex-wrap: wrap;
        gap: 15px;
        justify-content: center;
        margin-top: 20px;
    }
    
    .social-badge {
        background: linear-gradient(135deg, #ff4d6d 0%, #ff1744 100%);
        color: white;
        padding: 8px 16px;
        border-radius: 20px;
        font-weight: 700;
        font-size: 12px;
        text-transform: uppercase;
        box-shadow: 0 4px 15px rgba(255, 77, 109, 0.3);
    }
    
    /* Contact Info */
    .contact-info {
        background: rgba(255, 77, 109, 0.1);
        padding: 15px;
        border-radius: 10px;
        border-left: 4px solid #ff4d6d;
        margin-bottom: 10px;
        font-size: 16px;
    }
    
    /* Animations */
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .fade-in {
        animation: fadeIn 0.8s ease-in;
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .hero-title {
            font-size: 36px;
        }
        .hero-subtitle {
            font-size: 18px;
        }
    }
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════
# HERO SECTION
# ═══════════════════════════════════════════════════════════
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.markdown('<div class="hero-title">🎤 GOODBADBOYKAEY</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-subtitle">Skelebe! ❤️🎤</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-caption">Afrobeat • Love • Reality • Motivation | Bringing Nigerian Love Sound to the Global Stage</div>',
        unsafe_allow_html=True
    )

st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════
# BIO SECTION
# ═══════════════════════════════════════════════════════════
st.markdown('<div class="card fade-in">', unsafe_allow_html=True)
st.subheader("🔥 About Goodbadboykaey")
st.write("""
Nigerian Afrobeat artist known for his unique soulful melodies, captivating storytelling, and ability to blend emotion 
with rhythm effortlessly using Yoruba, Pidgin, and English.

His mission is to take Nigerian love sound to the global stage while giving love and motivation to his Skelebes 
(dedicated fans). With hits like "Cry," "How Are You," and "Handle," he's building a movement that celebrates 
authentic emotion and artistic excellence.

**The Skelebe Movement:** A community of music lovers, dreamers, and believers in authentic African sound.
""")
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════
# MUSIC & STREAMS SECTION
# ═══════════════════════════════════════════════════════════
st.markdown('<div class="card fade-in">', unsafe_allow_html=True)
st.subheader("🎧 Music & Streams")
st.write("Stream on all major platforms")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="music-card">
        <div class="music-title">🎵 Cry</div>
        <p style="color: #b0b0b0; font-size: 14px; margin-bottom: 12px;">Soulful ballad about heartbreak and healing</p>
        <a href="https://onerpm.link/107035513428" target="_blank" class="button-style">▶ Listen Now</a>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="music-card">
        <div class="music-title">💛 How Are You</div>
        <p style="color: #b0b0b0; font-size: 14px; margin-bottom: 12px;">Uplifting track for the Skelebes</p>
        <a href="https://onerpm.link/291046490048" target="_blank" class="button-style">▶ Listen Now</a>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="music-card">
        <div class="music-title">🔥 Handle</div>
        <p style="color: #b0b0b0; font-size: 14px; margin-bottom: 12px;">High-energy motivational anthem</p>
        <a href="https://onerpm.link/267234383069" target="_blank" class="button-style">▶ Listen Now</a>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════
# EVENTS & TICKETS SECTION
# ═══════════════════════════════════════════════════════════
st.markdown('<div class="card fade-in">', unsafe_allow_html=True)
st.subheader("🎉 Live Events & Tickets")
st.write("Connect with Goodbadboykaey at live performances and exclusive events")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div style="background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); padding: 25px; border-radius: 12px; 
                border: 2px solid #ffcc00; text-align: center;">
        <div style="font-size: 28px; margin-bottom: 10px;">🎪</div>
        <div style="color: #ffcc00; font-size: 18px; font-weight: 700; margin-bottom: 10px;">Concerts & Shows</div>
        <p style="color: #b0b0b0; margin-bottom: 15px;">Experience live performances and exclusive events</p>
        <a href="https://www.ticketmaster.com" target="_blank" class="button-style">🎫 Get Tickets</a>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); padding: 25px; border-radius: 12px; 
                border: 2px solid #ffcc00; text-align: center;">
        <div style="font-size: 28px; margin-bottom: 10px;">💻</div>
        <div style="color: #ffcc00; font-size: 18px; font-weight: 700; margin-bottom: 10px;">Online Events</div>
        <p style="color: #b0b0b0; margin-bottom: 15px;">Join virtual concerts & exclusive fan sessions</p>
        <a href="https://www.eventbrite.com" target="_blank" class="button-style">🌐 View Events</a>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════
# COLLABORATION & CONTACT SECTION
# ═══════════════════════════════════════════════════════════
st.markdown('<div class="card fade-in">', unsafe_allow_html=True)
st.subheader("📩 Collaboration & Partnerships")

col1, col2 = st.columns([2, 1])

with col1:
    st.write("""
    **Interested in collaborating?**
    
    Whether you're a producer, fellow artist, brand, or content creator, let's create something amazing together.
    Goodbadboykaey is open to meaningful partnerships that align with the Skelebe movement.
    
    Reach out for:
    - Music production collaborations
    - Feature requests
    - Brand partnerships
    - Event appearances
    - Content creation opportunities
    """)

with col2:
    st.markdown("""
    <div class="contact-info">
        <div style="font-size: 20px; margin-bottom: 8px;">✉️</div>
        <div style="color: #ffcc00; font-weight: 700; margin-bottom: 5px;">Collaboration</div>
        <a href="mailto:Holyboykaey04@gmail.com?subject=Collaboration%20Inquiry">Holyboykaey04@gmail.com</a>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════
# SOCIAL MEDIA SECTION
# ═══════════════════════════════════════════════════════════
st.markdown('<div class="card fade-in">', unsafe_allow_html=True)
st.subheader("🌍 Connect on Social Media")
st.write("Join the Skelebe community across all platforms")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div style="text-align: center;">
        <div style="font-size: 40px; margin-bottom: 10px;">📱</div>
        <a href="https://www.instagram.com/boykaey" target="_blank" class="button-style">Instagram</a>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="text-align: center;">
        <div style="font-size: 40px; margin-bottom: 10px;">🎵</div>
        <a href="https://www.tiktok.com/@boykaey" target="_blank" class="button-style">TikTok</a>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="text-align: center;">
        <div style="font-size: 40px; margin-bottom: 10px;">▶️</div>
        <a href="https://www.youtube.com/@boykaey" target="_blank" class="button-style">YouTube</a>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div style="text-align: center;">
        <div style="font-size: 40px; margin-bottom: 10px;">🎧</div>
        <a href="https://open.spotify.com/artist/boykaey" target="_blank" class="button-style">Spotify</a>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════
# FOOTER
# ═══════════════════════════════════════════════════════════
st.markdown("""
<div style="text-align: center; color: #b0b0b0; padding: 30px; margin-top: 50px;">
    <div style="font-size: 12px; margin-bottom: 10px;">
        © 2024 Goodbadboykaey | All Rights Reserved
    </div>
    <div style="font-size: 11px; color: #808080;">
        Made with ❤️ for the Skelebes | Powered by Streamlit
    </div>
    <div style="font-size: 10px; color: #606060; margin-top: 10px;">
        Last Updated: January 2024 | Version 2.0
    </div>
</div>
""", unsafe_allow_html=True)
