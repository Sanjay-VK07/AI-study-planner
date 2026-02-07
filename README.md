#  AI Study Planner Pro MAX  
### Space-Themed Adaptive Study Scheduler for Engineering Students
##  Live Demo

   Streamlit App:  
https:/ai-study-planner-hvkvnz5f8xhbymvtflroon.streamlit.app/

AI Study Planner Pro MAX is an intelligent study planning system designed to help engineering students manage multiple technical subjects effectively.  
Unlike traditional planners, it generates adaptive weekly schedules by considering subject difficulty, deadlines, weakness levels, and cognitive load.

This project was developed for the **UnsaidTalks AI Study Planner Hackathon 2026**.

---

##  Problem Motivation

Engineering students often struggle with:

- Multiple demanding subjects at the same time  
- Different deadlines and exam priorities  
- Uneven learning pace across topics  
- Mental overload from poorly balanced schedules  

This project addresses these challenges by creating a smart, structured, and personalized study planning assistant.

---

##  Key Features

###  Adaptive Weekly Study Planning
Generates a weekly timetable based on:

- Subject difficulty  
- Student weakness level  
- Deadline urgency  
- Balanced workload distribution  

---

###  Cognitive Load Balancing
Ensures heavy subjects are distributed across the week to prevent burnout.

---

###  Study Streak Tracker
Tracks daily consistency and motivates students to maintain study habits.

---

###   Activity Heatmap
A visual activity calendar that shows study completion intensity over the last 4 weeks.

---

###  AI Study Coach Bot
An integrated assistant that provides:

- Study recommendations  
- Revision guidance  
- Productivity tips  
- Plan explanation support  

---

###  Export Options
Students can download their study plans as:

- PDF Weekly Plan  
- CSV Timetable  

---

###  Space Shuttle Dashboard UI
A space-themed interface inspired by mission control dashboards for an engaging learning experience.

---

##  Tech Stack

- Python 3  
- Streamlit (Frontend + Deployment)  
- Pandas (Tracking + Storage)  
- Custom CSS (Space UI Theme)  

---

##  Project Structure

```bash
study-planner/
│ app.py
│ planner.py
│ tracker.py
│ ui_components.py
│ bot.py
│ export_csv.py
│ pdf_export.py
│ requirements.txt
│ README.md
│
├── assets/
│   └── style.css
│
└── data/
    └── activity.csv
