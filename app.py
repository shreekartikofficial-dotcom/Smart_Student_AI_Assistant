
import streamlit as st
import pandas as pd
import plotly.express as px
from college_connect import show_college_connect
from calendar_reminders import show_calendar_reminders

from study_planner import (
    generate_study_plan,
    get_backlog
)
from ai_model import predict_priority
from datetime import date, datetime
from html import escape

from database import (
    create_table,
    add_task,
    get_tasks,
    update_status,
    update_task,
    delete_task
)

# Create database table
create_table()

# Page settings
st.set_page_config(
    page_title="StudySmart AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Load custom dashboard CSS
with open("style.css", "r", encoding="utf-8") as file:
    st.markdown(
        f"<style>{file.read()}</style>",
        unsafe_allow_html=True
    )


# Custom CSS
st.markdown("""
<style>
    .stApp {
        background-color: #F8F7FF;
    }

    [data-testid="stSidebar"] {
        background-color: #EEE9FF;
    }

    .block-container {
        max-width: 1200px;
        padding-top: 2rem;
    }

    h1, h2, h3 {
        color: #3B286A;
    }

    .welcome-box {
        background: linear-gradient(120deg, #7155D9, #A58AF4);
        padding: 28px;
        border-radius: 18px;
        margin-bottom: 24px;
    }

    .welcome-box h2 {
        color: white;
        margin: 0;
    }

    .welcome-box p {
        color: #F3EFFF;
        margin-top: 8px;
    }

    .metric-card {
        background: white;
        border-radius: 16px;
        padding: 22px;
        border: 1px solid #EAE5FA;
        box-shadow: 0 4px 14px rgba(90, 70, 140, 0.08);
    }

    .metric-card h3 {
        color: #776C91;
        font-size: 14px;
        margin: 0;
    }

    .metric-card h1 {
        color: #5336B1;
        font-size: 32px;
        margin-top: 8px;
    }

    .ai-box {
        background: #EEE9FF;
        border-left: 5px solid #8061E7;
        padding: 22px;
        border-radius: 16px;
        margin: 24px 0;
    }

    .task-card {
        background: white;
        border: 1px solid #EAE5FA;
        border-radius: 13px;
        padding: 16px;
        margin-bottom: 12px;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("🎓 StudySmart AI")
    st.caption("Your Personal Study Assistant")
    st.divider()
    page = st.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "📋 My Tasks",
            "🤖 AI Assistant",
            "📅 Study Planner",
            "🚨 Backlog Rescue",
            "📊 Progress Tracker",
            "🎓 College Connect",
            "⏰ Early Reminders"
        ],
        label_visibility="collapsed"
    )
    st.divider()
    st.info("✨ Study smarter, not harder!")

# Get latest tasks from database
tasks = get_tasks()

total = len(tasks)
completed = sum(
    1 for task in tasks if task["status"] == "Completed"
)
pending = total - completed

# Dashboard
if page == "🏠 Dashboard":

    st.markdown("""
    <div class="welcome-box">
        <h2>Welcome to StudySmart AI 👋</h2>
        <p>Plan your day, complete your tasks
        and achieve your goals!</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    for col, label, number in [
        (col1, "📚 Total Tasks", total),
        (col2, "✅ Completed", completed),
        (col3, "⏳ Pending", pending)
    ]:
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <h3>{label}</h3>
                <h1>{number}</h1>
            </div>
            """, unsafe_allow_html=True)

    
    # Dynamic AI recommendation
    pending_for_ai = [
        task for task in tasks
        if task["status"] == "Pending"
    ]

    if pending_for_ai:
        ai_results = []

        for task in pending_for_ai:
            priority = predict_priority(
                task["deadline"],
                task["difficulty"],
                task["importance"],
                task["duration"]
            )

            ai_results.append({
                "title": task["title"],
                "priority": priority,
                "deadline": task["deadline"]
            })

        priority_order = {
            "High": 0,
            "Medium": 1,
            "Low": 2
        }

        ai_results.sort(
            key=lambda t: (
                priority_order[t["priority"]],
                t["deadline"]
            )
        )

        top_task = ai_results[0]

        safe_title = escape(top_task["title"])
        safe_priority = escape(top_task["priority"])

        st.markdown(f"""
        <div class="ai-box">
            <h3>🤖 AI Study Recommendation</h3>
            <p>Complete <b>{safe_title}</b> first.</p>
            <p>Predicted Priority:
            <b>{safe_priority}</b></p>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.info(
            "Add a task to get AI study recommendations."
        )


    st.subheader("📋 Upcoming Tasks")

    pending_tasks = [
        task for task in tasks
        if task["status"] == "Pending"
    ]

    if not pending_tasks:
        st.success("No pending tasks! 🎉")

    for task in pending_tasks[:5]:
        title = escape(task["title"])
        subject = escape(task["subject"])
        deadline = escape(task["deadline"])
        importance = escape(task["importance"])

        st.markdown(f"""
        <div class="task-card">
            <strong>📚 {title}</strong>
            <p>{subject} | Due: {deadline}</p>
            <small>Importance: {importance}</small>
        </div>
        """, unsafe_allow_html=True)

    st.subheader("🎯 Your Overall Progress")

    if total > 0:
        progress_value = completed / total
    else:
        progress_value = 0

    st.progress(progress_value)

    st.caption(
        f"{completed} out of {total} tasks completed"
    )

# Task Manager
elif page == "📋 My Tasks":

    st.title("📋 My Tasks")
    st.write("Add and manage your college assignments.")

    with st.expander("➕ Add New Task", expanded=True):

        with st.form("add_task_form"):
            title = st.text_input("Task Name")
            subject = st.text_input("Subject")
            deadline = st.date_input(
                "Deadline",
                value=date.today()
            )

            difficulty = st.selectbox(
                "Difficulty",
                ["Easy", "Medium", "Hard"]
            )

            importance = st.selectbox(
                "Importance",
                ["Low", "Medium", "High"]
            )

            duration = st.number_input(
                "Required Time (minutes)",
                min_value=15,
                max_value=600,
                value=60,
                step=15
            )

            submitted = st.form_submit_button(
                "💾 Save Task",
                type="primary"
            )

            if submitted:
                if not title.strip() or not subject.strip():
                    st.error(
                        "Please enter task name and subject."
                    )
                else:
                    add_task(
                        title.strip(),
                        subject.strip(),
                        deadline.isoformat(),
                        difficulty,
                        importance,
                        int(duration)
                    )
                    st.success("Task added successfully!")
                    st.rerun()

    st.subheader("📚 Saved Tasks")

    if not tasks:
        st.info("No tasks yet. Add your first task above!")

    for task in tasks:
        task_id = task["id"]

        with st.container(border=True):

            st.markdown(
                f"#### {escape(task['title'])}"
            )

            st.write(
                f"**Subject:** {task['subject']} | "
                f"**Deadline:** {task['deadline']}"
            )

            st.write(
                f"**Difficulty:** {task['difficulty']} | "
                f"**Importance:** {task['importance']} | "
                f"**Time:** {task['duration']} min"
            )

            st.write(f"**Status:** {task['status']}")

            col1, col2 = st.columns(2)

            with col1:
                if task["status"] == "Pending":
                    if st.button(
                        "✅ Complete",
                        key=f"complete_{task_id}"
                    ):
                        update_status(task_id, "Completed")
                        st.rerun()
                else:
                    if st.button(
                        "↩️ Mark Pending",
                        key=f"pending_{task_id}"
                    ):
                        update_status(task_id, "Pending")
                        st.rerun()

            with col2:
                if st.button(
                    "🗑️ Delete",
                    key=f"delete_{task_id}"
                ):
                    delete_task(task_id)
                    st.rerun()

            with st.expander("✏️ Edit Task"):
                with st.form(f"edit_form_{task_id}"):

                    new_title = st.text_input(
                        "Task Name",
                        value=task["title"],
                        key=f"title_{task_id}"
                    )

                    new_subject = st.text_input(
                        "Subject",
                        value=task["subject"],
                        key=f"subject_{task_id}"
                    )

                    new_deadline = st.date_input(
                        "Deadline",
                        value=date.fromisoformat(
                            task["deadline"]
                        ),
                        key=f"date_{task_id}"
                    )

                    difficulties = [
                        "Easy", "Medium", "Hard"
                    ]

                    new_difficulty = st.selectbox(
                        "Difficulty",
                        difficulties,
                        index=difficulties.index(
                            task["difficulty"]
                        ),
                        key=f"difficulty_{task_id}"
                    )

                    importance_levels = [
                        "Low", "Medium", "High"
                    ]

                    new_importance = st.selectbox(
                        "Importance",
                        importance_levels,
                        index=importance_levels.index(
                            task["importance"]
                        ),
                        key=f"importance_{task_id}"
                    )

                    new_duration = st.number_input(
                        "Required Time (minutes)",
                        min_value=15,
                        max_value=600,
                        value=task["duration"],
                        step=15,
                        key=f"duration_{task_id}"
                    )

                    save_changes = st.form_submit_button(
                        "Save Changes"
                    )

                    if save_changes:
                        if (
                            not new_title.strip()
                            or not new_subject.strip()
                        ):
                            st.error(
                                "Name and subject are required."
                            )
                        else:
                            update_task(
                                task_id,
                                new_title.strip(),
                                new_subject.strip(),
                                new_deadline.isoformat(),
                                new_difficulty,
                                new_importance,
                                int(new_duration)
                            )
                            st.rerun()

# AI Assistant

elif page == "🤖 AI Assistant":

    st.title("🤖 AI Priority Predictor")
    st.write(
        "Our trained Decision Tree model "
        "predicts the priority of your tasks."
    )

    pending_tasks = [
        task for task in tasks
        if task["status"] == "Pending"
    ]

    if not pending_tasks:
        st.info("Add a pending task to see AI predictions.")

    else:
        for task in pending_tasks:

            priority = predict_priority(
                task["deadline"],
                task["difficulty"],
                task["importance"],
                task["duration"]
            )

            with st.container(border=True):
                st.subheader(task["title"])
                st.write(f"Subject: {task['subject']}")
                st.write(f"Deadline: {task['deadline']}")

                if priority == "High":
                    st.error("🔴 AI Priority: HIGH")

                elif priority == "Medium":
                    st.warning("🟡 AI Priority: MEDIUM")

                else:
                    st.success("🟢 AI Priority: LOW")


# Study Planner

elif page == "📅 Study Planner":

    st.title("📅 Smart Study Planner")
    st.write(
        "Create your daily study plan using AI priorities."
    )

    available_time = st.slider(
        "How many minutes can you study today?",
        min_value=30,
        max_value=480,
        value=120,
        step=30
    )

    st.info(
        f"📚 Available study time: {available_time} minutes"
    )

    if st.button(
        "✨ Generate My Study Plan",
        type="primary"
    ):
        plan, remaining, time_left = generate_study_plan(
            tasks,
            available_time
        )

        if not plan and not remaining:
            st.warning(
                "No pending tasks found. Add some tasks first."
            )

        else:
            st.subheader("✅ Recommended Study Plan")

            if not plan:
                st.warning(
                    "No complete task fits into your available time."
                )

            for number, task in enumerate(plan, start=1):
                with st.container(border=True):

                    st.markdown(
                        f"### {number}. {task['title']}"
                    )

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.write(
                            f"📘 {task['subject']}"
                        )

                    with col2:
                        st.write(
                            f"⏱️ {task['duration']} min"
                        )

                    with col3:
                        st.write(
                            f"🎯 {task['ai_priority']}"
                        )

            used_time = available_time - time_left

            st.progress(
                used_time / available_time
            )

            st.caption(
                f"Planned study time: {used_time} minutes"
            )

            st.success(
                f"Free time remaining: {time_left} minutes"
            )

            if remaining:
                st.subheader("📌 Tasks for Later")

                for task in remaining:
                    st.warning(
                        f"{task['title']} needs "
                        f"{task['duration']} minutes. "
                        "Keep it for another study session."
                    )

            st.caption(
                "This schedule is a suggestion. "
                "It does not change your saved tasks."
            )


elif page == "🚨 Backlog Rescue":

    st.title("🚨 AI Backlog Rescue")

    st.write(
        "Find unfinished tasks and plan your next study session."
    )

    backlog = get_backlog(tasks)

    if not backlog:
        st.success(
            "🎉 Great work! You have no pending tasks."
        )

    else:
        overdue_tasks = [
            task for task in backlog
            if task["overdue"]
        ]

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "📋 Pending Tasks",
                len(backlog)
            )

        with col2:
            st.metric(
                "🚨 Overdue Tasks",
                len(overdue_tasks)
            )

        if overdue_tasks:
            st.error(
                f"Attention! You have "
                f"{len(overdue_tasks)} overdue tasks."
            )

        st.subheader("📌 Your Pending Tasks")

        for task in backlog:
            with st.container(border=True):

                st.markdown(
                    f"**{task['title']}**"
                )

                st.write(
                    f"AI Priority: {task['ai_priority']}"
                )

                st.write(
                    f"Required Time: {task['duration']} min"
                )

                if task["overdue"]:
                    st.error("Deadline has passed!")
                elif task["days_left"] == 0:
                    st.warning("Due today!")
                else:
                    st.caption(
                        f"Due in {task['days_left']} days"
                    )

        st.divider()

        st.subheader("🔄 Rescue My Schedule")

        rescue_time = st.number_input(
            "Minutes available in your next study session",
            min_value=15,
            max_value=600,
            value=90,
            step=15
        )

        if st.button(
            "✨ Create Rescue Plan",
            type="primary"
        ):
            rescue_plan, remaining, time_left = (
                generate_study_plan(
                    tasks,
                    rescue_time
                )
            )

            if rescue_plan:
                st.success("Your new study plan is ready!")

                for i, task in enumerate(
                    rescue_plan, start=1
                ):
                    st.write(
                        f"**{i}. {task['title']}** "
                        f"- {task['duration']} min "
                        f"({task['ai_priority']} Priority)"
                    )
            else:
                st.warning(
                    "No full task fits in this session."
                )

            st.write(
                f"⏱️ Unused time: {time_left} min"
            )

            if remaining:
                st.subheader("Tasks Still Pending")

                for task in remaining:
                    st.write(
                        f"• {task['title']} "
                        f"({task['duration']} min)"
                    )

            st.caption(
                "This rescue plan is a suggestion only. "
                "Tasks are not changed automatically."
            )

# Progress Tracker

elif page == "📊 Progress Tracker":

    st.title("📊 Student Progress Tracker")

    st.write(
        "Track your assignments and daily progress."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("📚 Total Tasks", total)

    with col2:
        st.metric("✅ Completed", completed)

    with col3:
        st.metric("⏳ Pending", pending)

    st.divider()

    if total == 0:
        st.info(
            "Add tasks to see your progress charts."
        )

    else:
        completion_percent = (completed / total) * 100

        st.subheader("🎯 Overall Completion")

        st.progress(completed / total)

        st.write(
            f"**{completion_percent:.1f}% of tasks completed**"
        )

        st.divider()

        # Status pie chart
        status_data = pd.DataFrame({
            "Status": ["Completed", "Pending"],
            "Tasks": [completed, pending]
        })

        fig_pie = px.pie(
            status_data,
            names="Status",
            values="Tasks",
            hole=0.5,
            title="Task Completion Status",
            color="Status",
            color_discrete_map={
                "Completed": "#8B5CF6",
                "Pending": "#DDD6FE"
            }
        )

        fig_pie.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#3B286A"
        )

        st.plotly_chart(
            fig_pie,
            use_container_width=True
        )

        st.divider()

        # Count tasks for each subject
        df = pd.DataFrame(tasks)

        subject_count = (
            df.groupby("subject")
            .size()
            .reset_index(name="Task Count")
        )

        st.subheader("📚 Subject-wise Tasks")

        fig_bar = px.bar(
            subject_count,
            x="subject",
            y="Task Count",
            color_discrete_sequence=["#8B5CF6"],
            title="Tasks by Subject"
        )

        fig_bar.update_layout(
            xaxis_title="Subject",
            yaxis_title="Number of Tasks",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#3B286A"
        )

        st.plotly_chart(
            fig_bar,
            use_container_width=True
        )

        if completion_percent == 100:
            st.balloons()
            st.success(
                "🎉 Amazing! All your tasks are complete!"
            )
        elif completion_percent >= 50:
            st.success(
                "Great progress! Keep going!"
            )
        else:
            st.info(
                "Every completed task brings you "
                "closer to your goal!"
            )
elif page == "🎓 College Connect":
    show_college_connect()

elif page == "⏰ Early Reminders":
    show_calendar_reminders(st, tasks)
