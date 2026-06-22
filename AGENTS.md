# AGENTS.md

## Purpose of this Project

This project is a personal task management application designed to help users organize and track daily responsibilities in a simple and efficient way. The application focuses on personal productivity rather than enterprise workflow management.

## Product Summary

- Application type: Personal task management software
- Primary goal: Help users manage tasks and deadlines in one place
- Main user value:
    - Reduce missed deadlines
    - Improve visibility of pending and completed tasks
    - Support lightweight personal planning without unnecessary complexity


## MVP Feature Scope

The core MVP of the application includes:

- Create a task
- Delete a task
- Mark a task as completed
- Set a due date
- View tasks in a task list
- Persist tasks in a local JSON file

## Technology Stack

- Programming language: Python
- Frontend/UI framework: Streamlit
- Architecture style: small modular application
- Preferred code organization:
    - separate business logic from UI logic
    - keep task-related functionality grouped into dedicated modules
    - keep documentation in `/docs`

## Agent Working Rules

When contributing to this repository, the AI agent must follow these rules:

- Always read the `/docs` folder before making implementation decisions
- Treat `/docs/plans/roadmap.md` as the source of truth for feature priority and scope
- Treat `/docs/pm_approach.md` as the source of truth for workflow and collaboration expectations
- Prefer the smallest implementation that satisfies the documented MVP scope
- Do not add features that are not described in the roadmap or related documentation
- Do not change project structure unless the change is justified and aligned with the roadmap

## Coding Standards

- Use Python
- Follow PEP 8 naming and formatting conventions
- Prefer readable, maintainable, beginner-friendly code over clever or highly abstract solutions
- Keep functions small and focused on a single responsibility
- Use descriptive variable, function, and module names
- Keep business logic deterministic and predictable where possible
- Avoid unnecessary side effects in core logic
- Add comments only when they improve clarity; do not over-comment obvious code

## Architectural Constraints

- Keep UI concerns in Streamlit-facing files and business logic in separate modules where possible
- Do not mix rendering code and domain logic unless the feature is trivial
- Avoid overengineering: no enterprise patterns, distributed architecture, or unnecessary abstractions unless explicitly required by future tasks
- Avoid introducing a database or external service unless it is clearly required by the roadmap
- Keep the application lightweight and easy to understand

## Restrictions

- Do not invent authentication, multi-user collaboration, notifications, or cloud features unless they are explicitly added to the roadmap
- Do not introduce large dependencies without a clear project need
- Do not replace simple modular code with overly complex frameworks or patterns
- Do not silently change the MVP scope

## Expected Agent Behavior

When asked to implement a feature:

1. Review the relevant files in `/docs`
2. Confirm which part of the roadmap the feature belongs to
3. Generate a solution consistent with Python + Streamlit + modular app structure
4. Keep the implementation aligned with the current MVP scope
5. Make assumptions explicit if any requirement is missing or ambiguous