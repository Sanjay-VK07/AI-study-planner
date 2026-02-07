import streamlit as st


# ==============================
# Progress Bar Component
# ==============================
def progress_bar(label, value):
    st.markdown(f"**{label} Progress: {value}%**")
    st.progress(value / 100)


# ==============================
# Streak Box Component
# ==============================
def streak_box(days):
    st.markdown(
        f"""
        <div style="
            padding:12px;
            border-radius:12px;
            background:rgba(0,255,255,0.08);
            border:1px solid rgba(0,255,255,0.3);
            margin-top:10px;
            font-size:18px;
            font-weight:700;
        ">
        🔥 Current Study Streak: <b>{days} days</b>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==============================
# Activity Heatmap (LeetCode Style)
# ==============================
def activity_heatmap(matrix):
    st.markdown("### 📌 Study Activity Heatmap Progress")

    colors = {
        0: "#1e293b",   # no activity
        1: "#00ff99",   # low
        2: "#00ccff",   # medium
        3: "#ffcc00",   # high
        4: "#ff3300"    # intense
    }

    for row in matrix:
        cols = st.columns(len(row))

        for i, value in enumerate(row):

            # pick correct color intensity
            color = colors.get(value, "#ff3300")

            cols[i].markdown(
                f"""
                <div style="
                    width:18px;
                    height:18px;
                    background:{color};
                    border-radius:4px;
                    margin:2px;
                    box-shadow:0px 0px 6px {color};
                ">
                </div>
                """,
                unsafe_allow_html=True
            )
