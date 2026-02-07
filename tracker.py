import pandas as pd
import os
from datetime import datetime, timedelta

DATA_FILE = "data/activity.csv"


# -------------------------------
# Ensure file exists
# -------------------------------
def init_tracker():
    if not os.path.exists("data"):
        os.mkdir("data")

    if not os.path.exists(DATA_FILE):
        df = pd.DataFrame(columns=["date", "count"])
        df.to_csv(DATA_FILE, index=False)


# -------------------------------
# Mark Today Completed
# -------------------------------
def mark_today_completed():
    init_tracker()

    today = datetime.now().strftime("%Y-%m-%d")

    df = pd.read_csv(DATA_FILE)

    if today in df["date"].values:
        df.loc[df["date"] == today, "count"] += 1
    else:
        df = pd.concat(
            [df, pd.DataFrame([{"date": today, "count": 1}])],
            ignore_index=True
        )

    df.to_csv(DATA_FILE, index=False)


# -------------------------------
# Get Activity Matrix (LeetCode Style)
# -------------------------------
def get_activity_matrix():
    init_tracker()
    df = pd.read_csv(DATA_FILE)

    # Last 28 days (4 weeks)
    days = []
    today = datetime.now()

    for i in range(27, -1, -1):
        day = today - timedelta(days=i)
        date_str = day.strftime("%Y-%m-%d")

        count = 0
        if date_str in df["date"].values:
            count = int(df[df["date"] == date_str]["count"].values[0])

        days.append(count)

    # Convert into 4 rows × 7 cols grid
    matrix = []
    for i in range(0, 28, 7):
        matrix.append(days[i:i+7])

    return matrix


# -------------------------------
# Streak Calculation
# -------------------------------
def get_streak():
    init_tracker()
    df = pd.read_csv(DATA_FILE)

    streak = 0
    today = datetime.now()

    for i in range(0, 365):
        day = today - timedelta(days=i)
        date_str = day.strftime("%Y-%m-%d")

        if date_str in df["date"].values:
            streak += 1
        else:
            break

    return streak
