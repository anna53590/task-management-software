# Task Management Module

## Overview

This module contains the core business logic for the task management application.
Its responsibility is to handle task-related actions in a modular way and provide a clean interface between the frontend and the underlying task storage.

The module supports the following operations:

* create a new task
* mark a task as completed or incomplete
* delete an existing task
* load and persist tasks through a repository layer

The module is designed so that the frontend does not manipulate task data directly.
Instead, UI events trigger command objects, which delegate the business operation to the task service and repository components.

---

# Design Pattern Used

## Command Pattern

This module uses the **Command pattern** to represent user actions as separate command objects.

The implemented commands are:

* `CreateTaskCommand`
* `ToggleTaskCommand`
* `DeleteTaskCommand`

Each command encapsulates one action that can be triggered by the UI.

---

# Why the Command Pattern Was Selected

The Command pattern is a good fit for this module because the application contains multiple user-triggered actions that should remain separate and easy to manage.

## Reasons for choosing this pattern

### 1. Clear separation of actions

Each task-related action is modeled as its own command class:

* create task
* toggle completion
* delete task

This prevents all task behavior from being placed directly inside the UI or in one oversized service function.

### 2. Cleaner frontend-backend boundary

The Streamlit frontend only needs to know **which command to trigger**.
It does not need to implement task creation logic, completion logic, or deletion logic directly.

### 3. Better modularity

Each command is small and focused on one responsibility.
This makes the module easier to test, maintain, and extend.

### 4. Good fit for AI-assisted development

Because the responsibilities are explicit, the Command pattern acts as an architectural constraint for AI-generated code.
It reduces the chance that an AI assistant will mix UI logic, validation logic, and persistence logic into one file.

---

# Module Structure

A simplified structure of the module is:

```text
app/task_management/
├─ command.py
├─ create_task_command.py
├─ toggle_task_command.py
├─ delete_task_command.py
├─ task_service.py
├─ task_repository.py
└─ README.md
```

---

# Component Responsibilities

## `command.py`

Defines the abstract command interface used by concrete commands.

## `create_task_command.py`

Encapsulates the action of creating a new task.

## `toggle_task_command.py`

Encapsulates the action of updating a task’s completion status.

## `delete_task_command.py`

Encapsulates the action of removing a task.

## `task_service.py`

Contains task-related business logic such as:

* validation
* task construction

## `task_repository.py`

Handles persistence concerns, such as:

* loading tasks from JSON storage
* saving updated task lists back to storage

---

# How the Module Interacts with Other Parts of the System

## Interaction with the frontend

The Streamlit UI interacts with this module through command objects:

* submitting the task form triggers `CreateTaskCommand`
* clicking a completion checkbox triggers `ToggleTaskCommand`
* clicking the delete button triggers `DeleteTaskCommand`

This keeps the UI focused on rendering and event handling rather than business rules.

## Interaction with the data model

Task data is represented as structured task objects / dictionaries that contain fields such as:

* `id`
* `title`
* `due_date`
* `completed`

## Interaction with persistence

The module delegates storage to `task_repository.py`, which reads and writes tasks to a JSON file.
This means the command and service layers do not need to know how storage is implemented internally.

---

# Current Feature Scope of the Module

The current module supports the simplified final scope of the application:

* task title
* required due date
* completion toggle
* delete action
* JSON-based persistence

The following features are intentionally out of scope in the current version:

* task categories
* task priorities
* notifications
* recurring tasks

---

# Architectural Benefits

The Command Pattern improves structural integrity in this project by:

* separating task actions from UI code
* providing a consistent execution interface
* making future task actions easier to add
* reducing the risk of tightly coupled “spaghetti” logic
* keeping business logic testable and reusable

---

# Conclusion

The Command pattern was selected because it matches the application’s core interaction model: the user performs a small set of distinct actions on tasks.
Representing these actions as commands makes the system easier to reason about, easier to extend, and less prone to mixing UI code with business logic.
