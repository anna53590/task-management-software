# Roadmap

## Product Vision

Build a lightweight personal task management application that helps users capture tasks, keep track of deadlines, and monitor completion status through a simple and focused interface.

The product is intentionally designed around personal task tracking rather than complex project planning. The goal is to keep the experience fast, clear, and low-friction while still supporting the most important task-management actions.

---

# MVP Scope

The Minimum Viable Product (MVP) includes the essential functionality needed for lightweight personal task management:

- Create a task
- Delete a task
- Mark a task as completed or not completed
- Require a due date for every task
- View tasks in a structured task list
- Persist tasks in local JSON storage
- Sort and display tasks by due date
- Highlight overdue tasks visually

The MVP is intentionally limited to a single-user local task management workflow. It does not include collaboration, authentication, advanced filtering, or analytics.

---

# Implementation Stages

## Stage 1 — Planning and Repository Setup

**Goal:** establish project structure, AI instructions, and planning documents.

Includes:

- README with product overview
- AGENTS.md with machine-readable project rules
- project management approach documentation
- roadmap and MVP scope definition
- supporting documentation structure in `/docs`

**Status:** Complete

---

## Stage 2 — Task Creation Requirements and Feature Specification

**Goal:** define the task creation feature as a constrained engineering contract before implementation.

Includes:

- BDD requirements for task creation
- Mermaid flow documentation for task creation logic
- documentation of validation rules and default behavior assumptions

**Priority:** High  
**Status:** Complete

### Scope adjustments

- The original task creation specification included optional fields such as description, priority, and category.
- During implementation planning, the scope was reduced to a more focused task model centered on **task title + due date + completion state**.
- This reduction simplified the product and aligned the feature set with the final MVP direction.

---

## Stage 3 — Task Management Backend Module

**Goal:** implement the backend task-management module using a structured architectural pattern.

Includes:

- task domain model
- task creation validation logic
- task creation workflow
- task completion toggle logic
- task deletion logic
- JSON-based persistence
- Command Pattern implementation for task actions

**Priority:** High  
**Status:** Complete

### Scope adjustments

- The backend module was expanded beyond the original “task creation only” implementation to support the complete MVP interaction model:
    - create task
    - toggle task completion
    - delete task

- Persistence was implemented using a local `tasks.json` file instead of temporary in-memory state so that tasks remain available between application runs.
- The Command Pattern was retained as the main structural pattern to keep task actions modular and explicit.

---

## Stage 4 — Streamlit User Interface and Integration

**Goal:** provide a simple web interface that connects directly to the backend task-management module.

Includes:

- task list displayed
- checkbox completion toggle
- delete action for individual tasks
- add-task form
- UI connection to backend command objects
- visual highlighting for overdue and completed tasks
- custom styling for a clean and lightweight interface

**Priority:** High
**Status:** Complete

---

## Stage 5 — Testing, Cleanup, and Deployment Preparation

**Goal:** prepare the application for stable use, documentation handoff, and deployment.

Includes:

- final code cleanup and consistency review
- validation of create / toggle / delete flows
- review of architecture and roadmap documentation
- deployment configuration files

**Priority:** High

---

# Deferred / Future Features

The following items are outside the MVP scope and are intentionally postponed for future iterations:

- editing existing tasks
- task categories
- task priority levels
- filtering tasks by category or completion state
- user authentication
- multi-user collaboration
- recurring tasks
- reminders and notifications
- calendar integration
- cloud synchronization
- analytics or productivity dashboards

---

# Scope Control Rules

To keep the project manageable, implementation should follow these principles:

- MVP features take priority over advanced enhancements
- the application should remain focused on fast personal task capture and completion tracking
- new features should not be added unless they clearly support the product vision
- technical decisions should favor simplicity, maintainability, and readability
- any significant scope change should be reflected in this roadmap before implementation proceeds