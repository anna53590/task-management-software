# Feature: Task Creation

## Feature Overview

This feature allows a user to create a new task in the task management application by entering a task name and a due date. The feature is designed for a lightweight personal task workflow, so task creation focuses only on the minimum data needed to track work clearly.

## User Story

**As a** user,  
**I want to** create a new task with a task name and due date,  
**so that** I can keep track of upcoming responsibilities in one place.

---

## Acceptance Criteria

### AC1 — Successful task creation with valid input

**Given** the user provides a non-empty task name and a due date,  
**When** the user submits the task creation form,  
**Then** the system returns a new task with the provided name and due date, a generated task identifier, and the default completion status `false`.

### AC2 — Prevent task creation when the task name is missing

**Given** the user opens the task creation form but does not provide a task name,  
**When** the user submits the form,  
**Then** no task is created and the system returns a validation error indicating that the task name is required.

### AC3 — Prevent task creation when the due date is missing or the task name is too long

**Given** the user submits the task creation form,  
**When** the task name is longer than 100 characters or the due date is missing,  
**Then** no task is created and the system returns a predictable validation error describing the problem.

---

## Input and Output Expectations

### Required Input

- `title` — string, required, must not be empty after trimming whitespace, maximum length 100 characters
- `due_date` — required date value

### Expected Output

If validation succeeds, the system should return a predictable success result containing a new task object with:

- `id`
- `title`
- `due_date`
- `completed = false`

If validation fails, the system should return a predictable error result instead of creating a task.

### Validation Rules

- the task name must not be empty after trimming whitespace
- the task name must not exceed 100 characters
- the due date must be provided

