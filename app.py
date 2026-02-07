import streamlit as st
import os

# ==============================
# IMPORT MODULES
# ==============================
from planner import (
    generate_week_plan,
    get_ai_insight,
    build_dependency_edges
)

from tracker import (
    mark_today_completed,
    get_streak,
    get_activity_matrix
)

from ui_components import (
    progress_bar,
    streak_box,
    activity_heatmap
)

from bot import study_bot


# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(
    page_title="AI Study Planner Pro MAX 🚀",
    page_icon="🚀",
    layout="wide"
)


# ==============================
# LOAD SPACE THEME CSS
# ==============================
css_path = os.path.join("assets", "style.css")

if os.path.exists(css_path):
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


# ==============================
# MAIN TITLE
# ==============================
st.markdown(
    "<h1 class='big-title'> AI Study Planner Pro MAX</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<p class='subtitle'>Space-Shuttle Mode: Adaptive Planning for Engineers</p>",
    unsafe_allow_html=True
)


# ==============================
# SIDEBAR NAVIGATION
# ==============================
menu = st.sidebar.radio(
    "🛰 Mission Control Panel",
    [
        "🏠 Dashboard",
        "📅 Generate Weekly Plan",
        "🤖 AI Study Coach Bot",
        "📊 History Viewer",
        "⚙️ About"
    ]
)

subjects_default = ["DSA", "OS", "DBMS"]

# ==============================
# SESSION STORAGE
# ==============================
if "latest_plan" not in st.session_state:
    st.session_state.latest_plan = None


# =========================================================
# 🏠 DASHBOARD PAGE
# =========================================================
if menu == "🏠 Dashboard":

    st.markdown("## 🚀 Productivity Mission Overview")

    # REAL streak + activity
    streak = get_streak()
    matrix = get_activity_matrix()

    # METRICS
    c1, c2, c3 = st.columns(3)

    c1.markdown(
        f"<div class='metric-card'>🔥 Streak<br><span>{streak} Days</span></div>",
        unsafe_allow_html=True
    )

    c2.markdown(
        f"<div class='metric-card'>📚 Subjects<br><span>3</span></div>",
        unsafe_allow_html=True
    )

    c3.markdown(
        f"<div class='metric-card'>✅ Avg Progress<br><span>{streak*5}%</span></div>",
        unsafe_allow_html=True
    )

    st.markdown("---")

    # HEATMAP CARD
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("📌 Study Activity Heatmap")
    activity_heatmap(matrix)
    st.markdown("</div>", unsafe_allow_html=True)

    # PROGRESS CARD
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("📈 Subject Progress Tracker")

    progress_bar("DSA", min(100, streak * 10))
    progress_bar("OS", min(100, streak * 7))
    progress_bar("DBMS", min(100, streak * 5))

    st.markdown("</div>", unsafe_allow_html=True)


# =========================================================
# 📅 WEEKLY PLAN GENERATOR
# =========================================================
elif menu == "📅 Generate Weekly Plan":

    st.markdown("## 📅 Generate Adaptive Weekly Schedule")

    left, right = st.columns([1, 1.6])

    # ---------------- LEFT PANEL INPUTS ----------------
    with left:

        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("🧾 Enter Subjects")

        subjects = []

        for name in subjects_default:

            difficulty = st.selectbox(
                f"{name} Difficulty",
                ["Easy", "Medium", "Hard"],
                key=f"diff_{name}"
            )

            weakness = st.selectbox(
                f"{name} Weakness",
                ["Low", "Medium", "High"],
                key=f"weak_{name}"
            )

            deadline = st.slider(
                f"{name} Deadline (Days)",
                1, 15, 5,
                key=f"dead_{name}"
            )

            prereq = st.text_input(
                f"{name} Prerequisite (Optional)",
                "None",
                key=f"pre_{name}"
            )

            subjects.append({
                "name": name,
                "difficulty": difficulty,
                "weakness": weakness,
                "deadline": deadline,
                "prerequisite": prereq
            })

        generate_btn = st.button("🚀 Generate Weekly Plan")

        st.markdown("</div>", unsafe_allow_html=True)

    # ---------------- RIGHT PANEL OUTPUT ----------------
    with right:

        if generate_btn:

            plan = generate_week_plan(subjects)
            st.session_state.latest_plan = plan

            st.success("✅ Weekly Plan Generated Successfully!")

            # WEEKLY TABS
            st.markdown("<div class='card'>", unsafe_allow_html=True)
            st.subheader("📅 Weekly Study Schedule")

            tabs = st.tabs(list(plan.keys()))

            for i, day in enumerate(plan.keys()):
                with tabs[i]:
                    for task, hrs in plan[day]:
                        st.write(f"🔴 **{task} → {hrs} hrs**")

                    st.info("🟢 Break → 20 mins")

            st.markdown("</div>", unsafe_allow_html=True)

            # COGNITIVE LOAD
            st.markdown("<div class='card'>", unsafe_allow_html=True)
            st.subheader("🧠 Cognitive Load Meter")
            st.warning("High Load Today → Balanced with lighter revision sessions")
            st.markdown("</div>", unsafe_allow_html=True)

            # AI INSIGHTS
            st.markdown("<div class='card'>", unsafe_allow_html=True)
            st.subheader("💡 AI Insights")

            for sub in subjects_default:
                st.success(get_ai_insight(sub))

            st.markdown("</div>", unsafe_allow_html=True)

            # STREAK UPDATE BUTTON
            st.markdown("<div class='card'>", unsafe_allow_html=True)
            st.subheader("🔥 Study Streak Tracker")

            if st.button("✅ Mark Today Completed"):
                mark_today_completed()
                st.success("Today's session saved! Heatmap + streak updated.")

            streak_box(get_streak())

            st.markdown("</div>", unsafe_allow_html=True)


# =========================================================
# 🤖 BOT PAGE
# =========================================================
elif menu == "🤖 AI Study Coach Bot":

    st.markdown("## 🤖 AI Study Coach (Smart Assistant)")

    if st.session_state.latest_plan is None:
        st.warning("Generate a weekly plan first to activate the bot.")
    else:
        user_msg = st.text_area("Ask your coach:")

        if st.button("Send 🚀"):
            reply = study_bot(user_msg, st.session_state.latest_plan, subjects_default)
            st.markdown("<div class='card'>", unsafe_allow_html=True)
            st.success(reply)
            st.markdown("</div>", unsafe_allow_html=True)


# =========================================================
# 📊 HISTORY VIEWER
# =========================================================
elif menu == "📊 History Viewer":

    st.markdown("## 📊 History Viewer")

    st.info("Hackathon version: history logs can be extended using JSON/DB.")

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.write("Coming Soon: Full weekly archive + analytics dashboard")
    st.markdown("</div>", unsafe_allow_html=True)


# =========================================================
# ⚙️ ABOUT PAGE
# =========================================================
elif menu == "⚙️ About":

    st.markdown("## ⚙️ About AI Study Planner Pro MAX")

    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.write("""
     AI Study Planner Pro  is an adaptive productivity system for engineering students.

    Features:
    - Cognitive-load balanced weekly planning  
    - Deadline + weakness prioritization  
    - LeetCode-style activity heatmap  
    - Real streak tracking  
    - AI Study Coach Bot  
    - Space-themed hackathon UI  

    Built for UnsaidTalks Hackathon 2026.
    """)

    st.markdown("</div>", unsafe_allow_html=True)
