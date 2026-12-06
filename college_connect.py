
from datetime import date
from urllib.parse import urlparse

import pandas as pd
import streamlit as st

from database import add_task, get_tasks


REQUIRED_COLUMNS = [
    "title",
    "subject",
    "deadline",
    "difficulty",
    "importance",
    "duration",
]


def valid_url(url):
    parsed = urlparse(url.strip())
    return (
        parsed.scheme == "https"
        and bool(parsed.hostname)
        and "." in parsed.hostname
    )


def clean_tasks(df):
    df.columns = df.columns.str.strip().str.lower()

    missing = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            "Missing columns: " + ", ".join(missing)
        )

    clean = df[REQUIRED_COLUMNS].copy()

    clean["title"] = clean["title"].fillna("").astype(str).str.strip()
    clean["subject"] = clean["subject"].fillna("").astype(str).str.strip()

    clean["difficulty"] = (
        clean["difficulty"].fillna("").astype(str).str.strip().str.title()
    )

    clean["importance"] = (
        clean["importance"].fillna("").astype(str).str.strip().str.title()
    )

    clean["deadline"] = pd.to_datetime(
        clean["deadline"],
        format="%Y-%m-%d",
        errors="coerce"
    )

    clean["duration"] = pd.to_numeric(
        clean["duration"],
        errors="coerce"
    )

    valid = (
        clean["title"].str.len().between(1, 150)
        & clean["subject"].str.len().between(1, 100)
        & clean["deadline"].notna()
        & clean["difficulty"].isin(["Easy", "Medium", "Hard"])
        & clean["importance"].isin(["Low", "Medium", "High"])
        & clean["duration"].between(15, 600)
        & (clean["duration"] % 1 == 0)
    )

    rejected = int((~valid).sum())

    clean = clean.loc[valid].copy()
    clean["deadline"] = clean["deadline"].dt.strftime("%Y-%m-%d")
    clean["duration"] = clean["duration"].astype(int)

    return clean, rejected


def show_college_connect():
    st.title("🎓 College Connect")
    st.write("Access your college apps and import academic tasks.")

    st.subheader("🔗 College Applications")

    camu_url = st.text_input(
        "Your college CAMU website link",
        placeholder="Paste your college's official HTTPS login URL"
    )

    col1, col2 = st.columns(2)

    with col1:
        if valid_url(camu_url):
            st.link_button("🎓 Open CAMU", camu_url)
        else:
            st.info("Enter a valid CAMU HTTPS link.")

    with col2:
        st.link_button(
            "📧 Open Outlook",
            "https://outlook.office.com/"
        )

    st.caption(
        "These buttons open the official websites. "
        "They do not read your accounts automatically."
    )

    st.divider()
    st.subheader("📥 Import College Assignments")

    st.write(
        "Upload a CSV file containing your assignment details. "
        "The file will be checked before tasks are saved."
    )

    example = pd.DataFrame([
        {
            "title": "Python Assignment",
            "subject": "Python",
            "deadline": "2026-12-05",
            "difficulty": "Hard",
            "importance": "High",
            "duration": 90
        },
        {
            "title": "Maths Revision",
            "subject": "Mathematics",
            "deadline": "2026-12-08",
            "difficulty": "Medium",
            "importance": "Medium",
            "duration": 60
        }
    ])

    st.download_button(
        "⬇️ Download Sample CSV",
        data=example.to_csv(index=False).encode("utf-8"),
        file_name="college_tasks_template.csv",
        mime="text/csv"
    )

    uploaded_file = st.file_uploader(
        "Upload assignment CSV",
        type=["csv"]
    )

    if uploaded_file is None:
        return

    try:
        raw = pd.read_csv(uploaded_file)

        if len(raw) > 1000:
            st.error("Please upload a file with at most 1000 rows.")
            return

        cleaned, rejected = clean_tasks(raw)

    except (ValueError, pd.errors.ParserError, UnicodeError) as error:
        st.error(f"CSV could not be processed: {error}")
        return

    st.write(f"Valid rows: {len(cleaned)}")
    st.write(f"Rejected rows: {rejected}")

    if cleaned.empty:
        st.warning("No valid tasks found.")
        return

    st.dataframe(cleaned, use_container_width=True)

    if st.button("✅ Import Tasks", type="primary"):
        existing = {
            (
                task["title"],
                task["subject"],
                task["deadline"],
                task["difficulty"],
                task["importance"],
                int(task["duration"])
            )
            for task in get_tasks()
        }

        added = 0
        skipped = 0

        for row in cleaned.itertuples(index=False):
            key = (
                row.title,
                row.subject,
                row.deadline,
                row.difficulty,
                row.importance,
                int(row.duration)
            )

            if key in existing:
                skipped += 1
                continue

            add_task(*key)
            existing.add(key)
            added += 1

        st.success(
            f"Imported {added} tasks. "
            f"Skipped {skipped} duplicate tasks."
        )
        st.info(
            "Imported tasks are now available in My Tasks "
            "and the AI Study Planner."
        )