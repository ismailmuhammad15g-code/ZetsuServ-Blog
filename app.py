import streamlit as st
import datetime

# --- CONFIGURATION & SETUP ---
st.set_page_config(
    page_title="ZetsuServ Blog",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CUSTOM CSS (CYBERPUNK / DARK MODE VIBE) ---
st.markdown("""
<style>
    /* Main Background */
    .stApp {
        background-color: #0e1117;
        color: #e0e0e0;
    }
    
    /* Sidebar Background */
    [data-testid="stSidebar"] {
        background-color: #161b22;
        border-right: 1px solid #30363d;
    }

    /* Titles and Headers */
    h1, h2, h3 {
        color: #00f2ff !important; /* Neon Cyan */
        font-family: 'Courier New', monospace;
        text-shadow: 0 0 5px #00f2ff;
    }
    
    /* Custom Card Styling */
    .blog-card {
        background-color: #1e252e;
        border: 1px solid #30363d;
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 20px;
        transition: transform 0.2s, box-shadow 0.2s;
    }
    .blog-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 0 15px rgba(0, 242, 255, 0.3);
        border-color: #00f2ff;
    }
    
    /* Metadata tags */
    .meta-tag {
        background-color: #21262d;
        color: #79c0ff;
        padding: 4px 8px;
        border-radius: 4px;
        font-size: 0.8em;
        font-family: monospace;
        border: 1px solid #30363d;
    }

    /* Buttons */
    .stButton>button {
        background-color: #238636;
        color: white;
        border: none;
        border-radius: 6px;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #2ea043;
        color: white;
        box-shadow: 0 0 10px #2ea043;
    }

</style>
""", unsafe_allow_html=True)

# --- MOCK DATA ---
BLOG_POSTS = [
    {
        "id": 1,
        "title": "The Rise of Vibe Coding",
        "date": "2025-10-24",
        "category": "Philosophy",
        "summary": "Why coding is no longer just about syntax, but about the flow, the energy, and the AI synergy.",
        "content": """
### The Shift is Here

Being a software engineer in 2025 is different. It's not just about memorizing algorithms anymore; it's about **orchestrating intelligence**. 

As a **Vibe Coder**, I don't just write lines of code; I curate experiences. I work alongside AI agents, guiding them like a conductor leads an orchestra.

#### Key Takeaways:
1. **Speed**: Prototyping happens in minutes, not days.
2. **Creativity**: We focus on the *what* and *why*, letting AI handle the *how*.
3. **Future**: The barrier to entry is lower, but the ceiling for mastery is higher.

*Stay glitchy.* ⚡
        """
    },
    {
        "id": 2,
        "title": "Python 4.0: What We Know",
        "date": "2025-11-02",
        "category": "Tech News",
        "summary": "Rumors are swirling about the next major version of our favorite snake. Here is the breakdown.",
        "content": """
### Is the GIL finally gone?

The Global Interpreter Lock (GIL) has been the topic of debate for decades. In the latest PEP discussions, it seems we are finally moving towards a truly multi-threaded Python runtime by default.

> "Python is eating the world, and now it's going to digest it faster."

#### Expected Features:
- **JIT Compilation**: Native performance improvements.
- **Typing Strictness**: Optional static typing modes that compile to C-level speeds.
- **AI Integration**: Native tensors in the standard library? Maybe.

Let's wait and see what the core devs cook up. 🐍
        """
    },
    {
        "id": 3,
        "title": "Building Jarvis in Real Life",
        "date": "2025-12-15",
        "category": "AI Projects",
        "summary": "My journey attempting to build a fully voice-controlled home assistant using LLMs.",
        "content": """
### "Hello, Computer."

I decided to stop waiting for big tech to give me a smart home, and built one myself using Python and local LLMs.

#### The Stack:
- **Brain**: Llama-4 (Quantized) running locally.
- **Ears**: Whisper OpenAI for speech-to-text.
- **Voice**: Coqui TTS for realistic speech synthesis.
- **Body**: Raspberry Pi 6.

It's not perfect yet. Sometimes it hallucinates that I ordered 50 pizzas. But it's **mine**.

*Code snippets coming in Part 2.* 🤖
        """
    }
]

# --- SESSION STATE MANAGEMENT ---
if 'view' not in st.session_state:
    st.session_state.view = 'home'
if 'current_post' not in st.session_state:
    st.session_state.current_post = None

def go_to_post(post):
    st.session_state.view = 'read'
    st.session_state.current_post = post

def go_home():
    st.session_state.view = 'home'
    st.session_state.current_post = None

# --- SIDEBAR ---
with st.sidebar:
    st.markdown("## 👤 **Ismail Mohammad**")
    st.caption("🚀 Vibe Coder | AI Enthusiast | 15yo")
    
    # Profile Image Placeholder (Circle)
    st.markdown("""
    <div style="display:flex; justify-content:center; margin-bottom: 20px;">
        <div style="width:120px; height:120px; border-radius:50%; background: linear-gradient(45deg, #00f2ff, #0000ff); display:flex; align-items:center; justify-content:center; font-size:50px;">
            👨‍💻
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 📡 **About Me**")
    st.info(
        "I'm not just writing code; I'm building my ambition. "
        "Passionate about Artificial Intelligence and the future of software. "
        "Welcome to my digital garden."
    )
    
    st.markdown("---")
    st.markdown("### 🔗 **Connect**")
    st.link_button("GitHub Profile", "https://github.com/ismail-mohammad") # Replace with your real link if you have one
    st.link_button("Twitter / X", "https://twitter.com") 
    
    st.markdown("---")
    st.caption("© 2025 ZetsuServ Inc.")

# --- MAIN CONTENT ---

# HEADER
st.title("⚡ ZetsuServ Blog")
st.markdown("##### *Insights from the Vibe Coding Era*")
st.markdown("---")

# ROUTING LOGIC
if st.session_state.view == 'home':
    # --- HOME PAGE ---
    
    col1, col2 = st.columns([2, 1])
    with col1:
        st.subheader("📝 Latest Posts")
    with col2:
        # Search / Filter placeholder
        filter_cat = st.selectbox("Filter by Category", ["All", "Philosophy", "Tech News", "AI Projects"])

    # Display Cards
    for post in BLOG_POSTS:
        if filter_cat == "All" or post['category'] == filter_cat:
            
            # Start of Card Container
            with st.container():
                st.markdown(f"""
                <div class="blog-card">
                    <h3 style="margin-bottom:0;">{post['title']}</h3>
                    <div style="margin: 10px 0;">
                        <span class="meta-tag">📅 {post['date']}</span>
                        <span class="meta-tag">🏷️ {post['category']}</span>
                    </div>
                    <p style="color: #b0b0b0;">{post['summary']}</p>
                </div>
                """, unsafe_allow_html=True)
                
                # We use a unique key for the button using the post ID
                if st.button(f"Read Article ➔", key=f"btn_{post['id']}"):
                    go_to_post(post)
                    st.rerun()
            
            st.markdown("<br>", unsafe_allow_html=True)

elif st.session_state.view == 'read':
    # --- READING PAGE ---
    post = st.session_state.current_post
    
    if post:
        if st.button("⬅ Back to Home"):
            go_home()
            st.rerun()
            
        st.markdown("---")
        
        # Article Header
        st.title(post['title'])
        st.markdown(f"**Date:** {post['date']} | **Category:** `{post['category']}`")
        
        st.markdown("---")
        
        # Article Content
        st.markdown(post['content'])
        
        st.markdown("---")
        st.markdown("### 💬 Thoughts?")
        st.text_area("Leave a comment (Simulation)", placeholder="Great article, Ismail!...")
        st.button("Submit Comment")

    else:
        st.error("Error: Post not found.")
        if st.button("Go Back"):
            go_home()
