"""Create an Outlook/Google Calendar compatible .ics file for a saved task.

This module does not connect to an Outlook account or send notifications.
A user must import the downloaded .ics file into their calendar.
"""

from datetime import date, datetime, timedelta, timezone
from uuid import uuid4

INDIA_TIMEZONE = timezone(timedelta(hours=5, minutes=30))


def recommended_advance_days(difficulty: str, duration: int) -> int:
    """A transparent planning suggestion, NOT a machine-learning prediction."""
    if difficulty == "Hard" or duration >= 180:
        return 14
    if difficulty == "Medium" or duration >= 90:
        return 7
    return 3


def early_target_date(deadline: date, advance_days: int) -> date:
    if advance_days < 1:
        raise ValueError("Advance days must be at least 1")
    return deadline - timedelta(days=advance_days)


def _escape_ical(text: str) -> str:
    """Escape literal data safely in iCalendar TEXT fields."""
    return (
        str(text)
        .replace("\\", "\\\\")
        .replace("\r\n", "\n")
        .replace("\r", "\n")
        .replace("\n", "\\n")
        .replace(",", "\\,")
        .replace(";", "\\;")
    )


def _utc_9am(day: date) -> str:
    local_datetime = datetime.combine(day, datetime.min.time()).replace(
        hour=9, tzinfo=INDIA_TIMEZONE
    )
    return local_datetime.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def _calendar_event(title: str, note: str, day: date, uid: str) -> list[str]:
    return [
        "BEGIN:VEVENT",
        f"UID:{uid}",
        f"DTSTAMP:{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}",
        f"DTSTART:{_utc_9am(day)}",
        f"DTEND:{(datetime.strptime(_utc_9am(day), '%Y%m%dT%H%M%SZ').replace(tzinfo=timezone.utc) + timedelta(minutes=30)).strftime('%Y%m%dT%H%M%SZ')}",
        f"SUMMARY:{_escape_ical(title)}",
        f"DESCRIPTION:{_escape_ical(note)}",
        "BEGIN:VALARM",
        "ACTION:DISPLAY",
        f"DESCRIPTION:{_escape_ical(title)}",
        "TRIGGER:-PT30M",
        "END:VALARM",
        "END:VEVENT",
    ]


def make_task_calendar(task: dict, advance_days: int) -> bytes:
    """Generate two calendar entries: early finish-by target and actual deadline."""
    due = date.fromisoformat(str(task["deadline"]))
    early = early_target_date(due, int(advance_days))
    subject = str(task["subject"])
    title = str(task["title"])
    minutes = int(task["duration"])
    base = uuid4().hex

    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//StudySmart AI//Early Study Reminders//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "X-WR-CALNAME:StudySmart AI Reminders",
    ]
    lines.extend(_calendar_event(
        f"StudySmart: Finish {title}",
        f"Early completion goal. Subject: {subject}. Estimated work: {minutes} minutes. "
        f"Actual college deadline: {due.isoformat()}.",
        early,
        f"early-{base}@studysmart.local",
    ))
    lines.extend(_calendar_event(
        f"StudySmart: Submit {title}",
        f"Actual assignment deadline. Subject: {subject}. Verify submission in CAMU.",
        due,
        f"due-{base}@studysmart.local",
    ))
    lines.append("END:VCALENDAR")
    # RFC 5545 uses CRLF line endings; keep long TEXT fields within 75 octets.
    folded = []
    for line in lines:
        current = ""
        for char in line:
            if len((current + char).encode("utf-8")) > 73:
                folded.append(current)
                current = " " + char
            else:
                current += char
        folded.append(current)
    return ("\r\n".join(folded) + "\r\n").encode("utf-8")


def show_calendar_reminders(st, tasks: list[dict]) -> None:
    """Streamlit page. Pass `st` rather than importing at module load time."""
    st.title("📅 Smart Early Reminders")
    st.write("Plan to finish assignments BEFORE their actual deadline.")
    st.info("The downloaded calendar file needs to be imported into Outlook or Google Calendar. No automatic account sync happens.")

    pending = [task for task in tasks if task["status"] == "Pending"]
    if not pending:
        st.warning("Add a pending assignment in My Tasks first.")
        return

    by_id = {int(task["id"]): task for task in pending}
    chosen = st.selectbox(
        "Select your assignment",
        options=list(by_id),
        format_func=lambda task_id: (
            f"{by_id[task_id]['title']} | Due {by_id[task_id]['deadline']}"
        ),
    )
    task = by_id[chosen]
    due = date.fromisoformat(task["deadline"])
    default = recommended_advance_days(task["difficulty"], int(task["duration"]))
    st.caption(f"Suggested lead time: {default} days (based on task size and difficulty, not the ML model).")
    advance = st.number_input(
        "How many days BEFORE the deadline do you want to finish?",
        min_value=1,
        max_value=120,
        value=default,
        step=1,
    )
    goal = early_target_date(due, int(advance))
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Finish by", goal.strftime("%d %b %Y"))
    with col2:
        st.metric("Actual deadline", due.strftime("%d %b %Y"))
    today = date.today()
    if due < today:
        st.error("This assignment deadline is in the past. Edit the task deadline first.")
        return
    if goal < today:
        st.warning("Your selected early date is already past. Choose fewer days or change the deadline.")
        return
    st.write("Your calendar will include two events at 9:00 AM India time: finish-by reminder and submission deadline.")
    st.download_button(
        "📥 Download calendar reminder (.ics)",
        data=make_task_calendar(task, int(advance)),
        file_name=f"studysmart_task_{chosen}_reminders.ics",
        mime="text/calendar",
        type="primary",
    )
    st.caption("Import the .ics into Outlook or Google Calendar. Calendar alerts depend on your device and app settings.")
