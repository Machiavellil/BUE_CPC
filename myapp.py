import streamlit as st
import random
import requests
import pandas as pd

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="ICPC BUE University Archive", 
    layout="wide", 
    page_icon="🏆"
)

# --- HELPER FUNCTION: FETCH REAL PROBLEM FROM CODEFORCES API ---
def get_random_cf_problem(rating, tag):
    try:
        url = "https://codeforces.com/api/problemset.problems"
        response = requests.get(url).json()
        if response["status"] == "OK":
            all_problems = response["result"]["problems"]
            # Filter by exact rating and tag
            filtered = [
                p for p in all_problems 
                if p.get("rating") == rating and (tag == "Any" or tag in p.get("tags", []))
            ]
            if filtered:
                return random.choice(filtered)
        return None
    except:
        return None
    
def get_cf_user(handle):
    try:
        url = f"https://codeforces.com/api/user.info?handles={handle}"
        response = requests.get(url).json()
        if response["status"] == "OK":
            return response["result"][0]
        return None
    except:
        return None

# --- MODERN THEME CUSTOM CSS ---
st.markdown("""
    <style>
    /* Main background with a dark gradient */
    .stApp {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
        color: white;
    }
    
    /* Sidebar styling with Glassmorphism */
    section[data-testid="stSidebar"] {
        background-color: rgba(0, 0, 0, 0.4) !important;
        backdrop-filter: blur(10px);
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }

    /* Resource Card Styling */
    .resource-card {
        background: rgba(255, 255, 255, 0.05);
        padding: 20px;
        border-radius: 15px;
        border-left: 5px solid #00d2ff;
        border-top: 1px solid rgba(255, 255, 255, 0.1);
        transition: transform 0.3s ease, background 0.3s ease;
        margin-bottom: 15px;
        color: white;
    }
    .resource-card:hover {
        transform: translateY(-5px);
        background: rgba(255, 255, 255, 0.1);
        box-shadow: 0 10px 20px rgba(0, 0, 0, 0.3);
    }

    /* Glowing Navigation & Buttons */
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3em;
        background: linear-gradient(45deg, #004a99, #00d2ff);
        color: white;
        font-weight: bold;
        border: none;
        box-shadow: 0 4px 15px rgba(0, 210, 255, 0.2);
        transition: 0.3s;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0 6px 20px rgba(0, 210, 255, 0.4);
        color: white;
    }

    /* Headings */
    h1, h2, h3 {
        color: #00d2ff !important;
    }
    
    /* Text Input & Selectbox visibility */
    .stTextInput>div>div>input, .stSelectbox>div>div>div {
        background-color: rgba(255, 255, 255, 0.05) !important;
        color: white !important;
        border-radius: 10px !important;
    }

    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
        background-color: transparent;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        background-color: rgba(255, 255, 255, 0.05);
        border-radius: 10px 10px 0px 0px;
        color: white;
    }
    .stTabs [aria-selected="true"] {
        background-color: rgba(0, 210, 255, 0.2) !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    # Lottie Animation Placeholder (You can add the library if desired)
    st.markdown("<h1 style='text-align: center;'>🏆</h1>", unsafe_allow_html=True)
    st.title("📌 Navigation")
    st.markdown("Welcome, **President**! 🫡")
    selection = st.radio("Go to Section:", [
        "🏠 Home & ICPC Intro", 
        "📚 Theory & Roadmaps", 
        "📝 Training Sheets (The Grind)", 
        "🎯 Active Training (Random Challenge)",
        "🤝 Team Matchmaker",
        "💻 Practice Platforms",
        "🎥 Video Lectures & Solutions"
    ])
    st.divider()
    st.info("BUE Competitive Programming Community Archive 🇪🇬")

# --- PAGE 1: HOME & INTRODUCTION ---
if selection == "🏠 Home & ICPC Intro":
    st.title("🏆 ICPC BUE University Archive")
    st.markdown("### Your one-stop shop for mastering Competitive Programming.")
    
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("""
        <div class="resource-card">
            <h2>What is ICPC?</h2>
            <p>The <b>International Collegiate Programming Contest (ICPC)</b> is the "Olympics of Programming." 
            It's a team-based competition (3 members) where you solve complex algorithmic problems under a time limit.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.subheader("Why Join?")
        st.markdown("""
        * **Elite Problem Solving:** You'll learn to solve problems that 99% of developers find impossible.
        * **Career Rocket:** Top-tier companies (Google, Meta, etc.) prioritize ICPC contestants.
        * **The Thrill:** Nothing beats the adrenaline of a last-minute 'Accepted' green balloon.
        """)
    
    
    st.header("The Competitive Path in Egypt")
    
    levels = {
        "1️⃣ ECPC Qualifications": "Held within BUE to select the best teams to represent us nationally.",
        "2️⃣ ECPC (Egyptian CPC)": "The national battleground where all Egyptian universities compete for regional slots.",
        "3️⃣ ACPC (Africa & Arab CPC)": "The regional championship involving the best minds from the Arab world and Africa.",
        "4️⃣ ICPC World Finals": "The global stage where you compete against the best universities in the world."
    }
    for level, desc in levels.items():
        with st.expander(level):
            st.write(desc)

# --- PAGE 2: THEORY & ROADMAPS ---
elif selection == "📚 Theory & Roadmaps":
    st.title("📖 Theory & Structured Learning")
    
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("""
        <div class="resource-card">
            <h3>Standard Manuals</h3>
            <ul>
                <li><b><a href="https://cp-algorithms.com/" style="color:#00d2ff;">CP-Algorithms</a></b> - The absolute encyclopedia for CP.</li>
                <li><b><a href="https://usaco.guide/" style="color:#00d2ff;">USACO Guide</a></b> - Highly structured path from Bronze to Platinum.</li>
                <li><b><a href="https://www.geeksforgeeks.org/blogs/how-to-prepare-for-acm-icpc/" style="color:#00d2ff;">GeeksForGeeks ICPC Prep</a></b> - Topic checklist.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="resource-card">
            <h3>Community Roadmaps</h3>
            <p><b><a href="https://github.com/hazemadelkhalel/Competitive-Programming-Library/tree/main/Road%20Map" style="color:#00d2ff;">Competitive Programming Library</a></b> - Hazem Adel's roadmap and practice plans.</p>
        </div>
        """, unsafe_allow_html=True)

# --- PAGE 3: TRAINING SHEETS ---
elif selection == "📝 Training Sheets (The Grind)":
    st.title("🎯 The Training Sheets")
    st.info("Consistent practice is the only way to improve. Start from the level that fits you.")

    tab1, tab2 = st.tabs(["Beginner / Junior", "Intermediate / Advanced"])

    with tab1:
        st.markdown("""
        <div class="resource-card">
            <ul>
                <li><b><a href="https://codeforces.com/group/MWSDmqGsZm/contests" style="color:#00d2ff;">ICPC Assiut University Sheet</a></b> - The legendary 'Assiut Sheet'.</li>
                <li><b><a href="https://goo.gl/unDETI" style="color:#00d2ff;">Mostafa Saad's Juniors Sheet</a></b> - The golden standard (900+ problems).</li>
                <li><b><a href="https://vjudge.net/group/level1sheetonly" style="color:#00d2ff;">ICPC Mansoura Level 1</a></b> - Focused basic training.</li>
                <li><b><a href="https://vjudge.net/group/rokba" style="color:#00d2ff;">Rokba VJudge Group</a></b> - Community training group.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with tab2:
        st.markdown("""
        <div class="resource-card">
            <ul>
                <li><b><a href="https://codeforces.com/group/Rilx5irOux/contests" style="color:#00d2ff;">ACPC Scientific Committee Archive</a></b> - Regional level problems.</li>
                <li><b><a href="https://docs.google.com/spreadsheets/d/1blSbPr1pAFZSzlAi2IVdTeytz2yO7Ejx9SeQWOSxY0w/edit#gid=1542041463" style="color:#00d2ff;">Problems Sheet by Topic</a></b> - Massive spreadsheet.</li>
                <li><b><a href="https://vjudge.net/group/mans2024" style="color:#00d2ff;">ICPC Mansoura Higher Levels</a></b> - Advanced ECPC/ACPC prep.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# --- PAGE 4: RANDOM CHALLENGE ---
elif selection == "🎯 Active Training (Random Challenge)":
    st.title("🎲 Smart Random Challenge")
    st.write("Fetching live problems from Codeforces API...")
    
    c1, c2 = st.columns([1, 2])
    with c1:
        diff = st.select_slider("Rating", options=[800, 1000, 1200, 1400, 1600, 1900, 2100])
        tag = st.selectbox("Topic", ["Any", "implementation", "math", "greedy", "dp", "graphs", "strings", "data structures"])
    
    if st.button("Generate My Challenge"):
        with st.spinner("Talking to Codeforces..."):
            problem = get_random_cf_problem(diff, tag)
            if problem:
                st.balloons()
                url = f"https://codeforces.com/contest/{problem['contestId']}/problem/{problem['index']}"
                st.markdown(f"""
                <div class="resource-card" style="text-align: center;">
                    <h2>🎯 Target Acquired: {problem['name']}</h2>
                    <a href="{url}" target="_blank"><button style="width:100%; height:50px; border-radius:10px; background:#00d2ff; border:none; color:black; font-weight:bold; cursor:pointer;">START CHALLENGE</button></a>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.error("No problem found with those filters. Try another rating!")

# --- PAGE 5: TEAM MATCHMAKER ---
elif selection == "🤝 Team Matchmaker":
    st.title("🤝 Team Matchmaker")
    st.write("Looking for teammates? Post your profile here.")

    if 'match_data' not in st.session_state:
        st.session_state.match_data = pd.DataFrame(columns=["Name", "Level", "Role", "Contact"])

    with st.form("m_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input("Name / CF Handle")
            level = st.selectbox("Level", ["Newbie", "Pupil", "Specialist", "Expert+"])
        with c2:
            role = st.selectbox("Role", ["Generalist", "Math/Geometry", "Implementation", "DP/Graphs"])
            contact = st.text_input("Contact (WhatsApp/TG)")
        
        if st.form_submit_button("Join the List"):
            if name and contact:
                new_row = pd.DataFrame([[name, level, role, contact]], columns=["Name", "Level", "Role", "Contact"])
                st.session_state.match_data = pd.concat([st.session_state.match_data, new_row], ignore_index=True)
                st.balloons()
            else:
                st.error("Fill Name and Contact!")

    st.divider()
    st.subheader("👥 Current Candidates")
    st.dataframe(st.session_state.match_data, use_container_width=True)

       

# --- PAGE 6: PLATFORMS ---
elif selection == "💻 Practice Platforms":
    st.title("🚀 Competitive Platforms")
    platforms = [
        ("Codeforces", "https://codeforces.com/", "Main platform for contests."),
        ("VJudge", "https://vjudge.net/", "For team practices."),
        ("CSES", "https://cses.fi/problemset/", "Best standard problems."),
        ("AtCoder", "https://atcoder.jp/", "Math-heavy high quality problems.")
    ]
    for name, url, desc in platforms:
        st.markdown(f"""
        <div class="resource-card">
            <h4><a href="{url}" style="color:#00d2ff; text-decoration:none;">{name}</a></h4>
            <p>{desc}</p>
        </div>
        """, unsafe_allow_html=True)


# --- PAGE 7: VIDEOS ---
elif selection == "🎥 Video Lectures & Solutions":
    st.title("📺 Video Archives")
    st.markdown("""
    <div class="resource-card">
        <h3>🎓 Courses</h3>
        <ul>
            <li><a href="https://www.youtube.com/playlist?list=PLPO7_kXilXFaAOldTz8e3H-kDJtgYJmon" style="color:#00d2ff;">UCLA Beginner Track</a></li>
            <li><a href="https://www.youtube.com/playlist?list=PLIOhtFzqhbbGroes7my01e8x6GtP71Ah4" style="color:#00d2ff;">Full Training for CP</a></li>
        </ul>
    </div>
    <div class="resource-card">
        <h3>🧠 Channels</h3>
        <ul>
            <li><a href="https://www.youtube.com/@Errichto/videos" style="color:#00d2ff;">Errichto</a> | <a href="https://www.youtube.com/@ColinGalen" style="color:#00d2ff;">Colin Galen</a></li>
            <li><a href="https://www.youtube.com/@MoamenAhmed98/videos" style="color:#00d2ff;">Moamen Ahmed (ECPC/ACPC Solutions)</a></li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

   