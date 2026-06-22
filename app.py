from datetime import date
import streamlit as st

from app.task_management.create_task_command import CreateTaskCommand
from app.task_management.delete_task_command import DeleteTaskCommand
from app.task_management.task_repository import load_tasks
from app.task_management.toggle_task_command import ToggleTaskCommand


st.set_page_config(
    page_title="Task Management App",
    page_icon="📝",
    layout="centered"
)


def apply_custom_styles() -> None:
    st.markdown(
        """
        <style>
        .stApp {
            background-color: #F2FFF5;
            color: #203229;
        }

        .block-container {
            max-width: 860px;
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        /* Headings / body text */
        h1, h2, h3, h4, h5, h6, p, label, div {
            color: #203229;
        }

        /* Task form card */
        div[data-testid="stForm"] {
            background-color: #CCFFDB;
            padding: 1.25rem;
            border: 1px solid #BFEFCD;
            border-radius: 14px;
            margin-top: 1.25rem;
            box-shadow: 0 2px 10px rgba(76, 149, 108, 0.08);
        }

        /* Text inputs / date inputs */
        div[data-baseweb="input"] > div,
        div[data-baseweb="base-input"] > div {
            background-color: #F9FFF9;
            border: 1px solid #A9D8B8;
            border-radius: 10px;
        }

        /* Main buttons */
        div.stButton > button,
        div[data-testid="stFormSubmitButton"] button {
            background-color: #6FD69C;
            color: white;
            border: none;
            border-radius: 10px;
            padding: 0.25rem 0.65rem;
            min-height: 2rem;
            line-height: 1;
            font-weight: 600;
        }

        div.stButton > button:hover,
        div[data-testid="stFormSubmitButton"] button:hover {
            background-color: #3D7A57;
            color: white;
        }

        /* Checkbox alignment */
        div[data-testid="stCheckbox"] {
            padding-top: 0.05rem;
        }

        /* Divider tone */
        hr {
            border-color: #CFEED8;
        }

        /* Utility classes for row content */
        .cell-top-pad {
            padding-top: 0.35rem;
        }

        .completed-text {
            color: #6D7C72;
        }

        .overdue-text {
            color: #C75146;
            font-weight: 600;
        }

        .normal-text {
            color: #203229;
        }

        .muted-caption {
            color: #5F7467;
        }
        </style>
        """,
        unsafe_allow_html=True
    )


def render_header() -> None:
    st.title("Task Management")
    st.caption("A lightweight personal task manager with due dates and completion tracking.")


def sort_tasks(tasks: list[dict]) -> list[dict]:
    """Sort tasks by due date (earliest first)."""
    return sorted(tasks, key=lambda task: task["due_date"])


def is_overdue(task: dict) -> bool:
    if task["completed"]:
        return False

    try:
        due = date.fromisoformat(task["due_date"])
        return due < date.today()
    except ValueError:
        return False


def render_task_table(tasks: list[dict]) -> None:
    st.subheader("Task List")

    if not tasks:
        st.info("No tasks yet. Add your first task below.")
        return

    tasks = sort_tasks(tasks)

    header_done, header_due, header_title, header_delete = st.columns([0.8, 1.35, 4.2, 0.7])
    header_done.markdown("**Done**")
    header_due.markdown("**Due date**")
    header_title.markdown("**Task**")
    header_delete.markdown("**Delete**")

    st.divider()

    for task in tasks:
        done_col, due_col, title_col, delete_col = st.columns([0.8, 1.35, 4.2, 0.7])

        checkbox_value = done_col.checkbox(
            "Completed",
            value=task["completed"],
            key=f"checkbox_{task['id']}",
            label_visibility="collapsed"
        )

        overdue = is_overdue(task)

        # Due date cell
        if overdue:
            due_col.markdown(
                f"<div class='cell-top-pad overdue-text'>{task['due_date']}</div>",
                unsafe_allow_html=True
            )
        else:
            due_col.markdown(
                f"<div class='cell-top-pad normal-text'>{task['due_date']}</div>",
                unsafe_allow_html=True
            )

        # Title cell
        if task["completed"]:
            title_col.markdown(
                f"<div class='cell-top-pad completed-text'><s>{task['title']}</s></div>",
                unsafe_allow_html=True
            )
        elif overdue:
            title_col.markdown(
                f"<div class='cell-top-pad overdue-text'>{task['title']}</div>",
                unsafe_allow_html=True
            )
        else:
            title_col.markdown(
                f"<div class='cell-top-pad normal-text'>{task['title']}</div>",
                unsafe_allow_html=True
            )

        if checkbox_value != task["completed"]:
            command = ToggleTaskCommand(task["id"], checkbox_value)
            command.execute()
            st.rerun()

        # Small spacer so delete aligns better with the row text
        delete_col.markdown("<div class='cell-top-pad'></div>", unsafe_allow_html=True)

        if delete_col.button("×", key=f"delete_{task['id']}", help="Delete task"):
            command = DeleteTaskCommand(task["id"])
            command.execute()
            st.rerun()


def render_add_task_form() -> None:
    st.subheader("Add New Task")

    with st.form("add_task_form", clear_on_submit=True):
        title = st.text_input("Task name", max_chars=100)
        due_date = st.date_input("Due date")

        submitted = st.form_submit_button("Add Task")

    if submitted:
        command = CreateTaskCommand(
            {
                "title": title,
                "due_date": str(due_date)
            }
        )
        result = command.execute()

        if result["success"]:
            st.success(f'Task "{result["task"]["title"]}" added successfully.')
            st.rerun()
        else:
            st.error(result["error"])


def main() -> None:
    apply_custom_styles()
    render_header()

    tasks = load_tasks()
    render_task_table(tasks)

    st.divider()
    render_add_task_form()


if __name__ == "__main__":
    main()