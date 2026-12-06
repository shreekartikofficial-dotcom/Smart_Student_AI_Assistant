
from datetime import date
from ai_model import predict_priority

PRIORITY_ORDER = {
    "High": 0,
    "Medium": 1,
    "Low": 2
}


def get_pending_tasks(tasks):
    """Keep only tasks that are not completed."""
    return [
        task for task in tasks
        if task["status"] == "Pending"
    ]


def rank_tasks(tasks):
    """Arrange tasks using AI priority and deadline."""

    ranked = []

    for task in get_pending_tasks(tasks):
        priority = predict_priority(
            task["deadline"],
            task["difficulty"],
            task["importance"],
            task["duration"]
        )

        task_copy = task.copy()
        task_copy["ai_priority"] = priority
        ranked.append(task_copy)

    ranked.sort(
        key=lambda task: (
            PRIORITY_ORDER[task["ai_priority"]],
            task["deadline"],
            task["id"]
        )
    )

    return ranked


def generate_study_plan(tasks, available_minutes):
    """Fit important tasks into available study time."""

    available_minutes = int(available_minutes)
    ranked_tasks = rank_tasks(tasks)

    plan = []
    remaining_tasks = []
    time_left = available_minutes

    for task in ranked_tasks:
        duration = int(task["duration"])

        if duration <= time_left:
            plan.append(task)
            time_left -= duration
        else:
            remaining_tasks.append(task)

    return plan, remaining_tasks, time_left


def get_backlog(tasks):
    """Find unfinished tasks and overdue tasks."""

    ranked_tasks = rank_tasks(tasks)
    today = date.today()

    for task in ranked_tasks:
        deadline = date.fromisoformat(
            task["deadline"]
        )

        task["overdue"] = deadline < today
        task["days_left"] = (
            deadline - today
        ).days

    return ranked_tasks
