# DESIGN.md

## Overview

This document defines the UI contract for the Task Management application.  
The interface must remain minimal, readable, and focused on fast personal task entry and task tracking.  
The frontend must be implemented in a way that stays consistent with the backend task-management module and its command-based business logic.

---

# 1. Framework Choice

- **Frontend framework:** Streamlit
- **Language:** Python
- **UI approach:** Single-page interface with a lightweight task list view and an inline task creation form
- **Integration rule:** UI actions must call the existing backend command/module layer rather than implement business logic directly in the UI

---

# 2. Product UI Scope

The UI supports the following task management actions:

- Display all tasks in a structured task list
- Add a new task using a form
- Mark a task as completed or not completed
- Delete a task
- Visually highlight overdue tasks
- Persist tasks through the backend repository layer

The current UI scope does **not** include:

- Categories
- Priority labels
- Multi-page navigation
- Authentication
- Advanced filtering
- Drag-and-drop reordering

---

# 3. Layout Rules

## Page Structure

The page must contain the following sections in this order:

1. **Application header**
   - Title: `Task Management`
   - Short supporting caption explaining the purpose of the app

2. **Task List section**
   - A table-like layout showing current tasks
   - Each task row must contain:
     - completion checkbox
     - due date
     - task title
     - delete action

  - The completion checkbox must be positioned on the far left of the row
  - The delete action must be positioned on the far right
  - Tasks must be sorted by due date ascending (earliest first)

3. **Add New Task section***
   - A compact task creation form placed below the task list
   - The form must contain:
     - `Task name` input
     - `Due date` input
     - `Add Task` submit button
   - `Task name` is required
   - `Task name` maximum length is 100 characters
   - `Due date` is required
   - On successful submission, the form must trigger the backend task creation logic

---

# 4. Visual Style

## Color Palette

Use the following color palette consistently across the application:

### Core colors

- **Background:** `#F2FFF5`
- **Primary text:** `#203229`
- **Card / form background:** `#CCFFDB`
- **Card border:** `#BFEFCD`
- **Input border:** `#A9D8B8`

### Accent / action colors

- **Primary button background:** `#6FD69C`
- **Primary button hover:** `#3D7A57`
- **Button text:** `#FFFFFF`

### Semantic colors

- **Completed task text:** `#6D7C72`
- **Overdue task text / overdue due date:** `#C75146`
- **Muted caption text:** `#5F7467`

---

# 5. Typography and Spacing

- Use Streamlit’s default font stack
- Body text must remain simple and readable with no decorative font styling
- Avoid large blocks of text in the interface
- Use consistent vertical spacing between sections.
- Forms and task preview containers should have visible padding.
- Avoid overly dense layouts.

- The form card should have:
  - rounded corners
  - visible border separation from the page background

---

# 6. Component Rules

## Buttons

- Buttons must have rounded corners
- There should be one clear primary action button for creating a task.
- Do not place two competing primary buttons next to each other.
## Inputs

- Text and date inputs must use a light background
## Checkbox

- The completion checkbox must be aligned with the task row content
- It must appear at the far left of each task row
- It should represent task completion

---

# 7. Task State Visual Rules

## Normal task
- Title uses the normal text color
- Due date uses the normal text color

## Completed task
- Title must be displayed with a strikethrough
- Completed task text uses the completed/muted color
- Completed tasks are still shown in the same table

## Overdue task
A task is overdue when:
- it is not completed, and
- its due date is earlier than the current date

When a task is overdue:
- the due date must be shown in the overdue color
- the task title must also be shown in the overdue color

---
# 8. Accessibility Rules

- All inputs must have visible labels.
- Keep text contrast readable against the background.
- Keep the interaction flow simple and keyboard-friendly.

---
# 9. Backend Integration Rules

The UI must not implement business logic directly.  
Instead, user actions must call the existing backend commands.

## Required command integrations

- **Create task action** → `CreateTaskCommand`
- **Toggle completion action** → `ToggleTaskCommand`
- **Delete task action** → `DeleteTaskCommand`

## Repository usage

- The UI loads current tasks through the repository layer
- Task persistence must remain delegated to the repository module
- The UI must not manually manipulate the JSON storage file

---
