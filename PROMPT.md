# prompt 1 -
Please read the design.md file located in the project root.

I want you to follow the speckit workflow to transform this design document into a structured development plan.

Steps:

1. Use speckit to generate a formal specification from design.md
2. Use speckit to generate an implementation plan
3. Use speckit to break the plan into executable development tasks

Requirements:

- Preserve the intent of design.md
- Do not invent unnecessary complex features
- Assume this is a student project
- Focus on clear and testable functionality

At this stage, do NOT modify any source code.

Only produce:
- specification
- implementation plan
- task list

# prompt -
Follow the Spec-Driven Development workflow using the existing Spec Kit project.

Input:
design.md

Steps:

1. Analyze the design.md document
2. Generate a detailed specification document (spec.md)
3. Generate an implementation plan (plan.md)
4. Generate a task breakdown (tasks.md)

Requirements:

- Follow Spec Kit structure
- Place files under specs/001-ai-secretary/
- Do not implement code yet
- Only produce architecture and planning documents

#
Please read the generated spec-driven documents, especially tasks.md, and use them as the source of truth.

Do not skip ahead.

First, summarize:
1. the current execution order
2. which phase should be implemented first
3. which files are likely to be touched for the first phase

Do not write code yet.
Only provide an implementation checklist for the next step.

#
Please implement Phase 1 from tasks.md only.

Scope:
- T001 Create backend module skeleton in backend/src/api/ backend/src/models/ backend/src/services/
- T002 Create frontend module skeleton in frontend/src/components/ frontend/src/pages/ frontend/src/services/
- T003 Define environment configuration strategy for frontend and backend
- T004 Define common API error response contract and frontend handling approach

Constraints:
1. Do not implement user stories yet
2. Do not modify unrelated files
3. Keep the project structure minimal and clean
4. Follow the generated tasks.md exactly
5. The frontend UI should remain simple, clean, and suitable for a student project
6. Do not proceed to Phase 2 after finishing Phase 1

After finishing, provide:
1. modified files
2. created folders/files
3. what was done for each task
4. how I should verify Phase 1 manually

#
Please implement Phase 2 from tasks.md only.

Scope:
- T005 Define authentication/session strategy and protected route policy
- T006 Define SQLite schema blueprint for User, TodoItem, and ExpenseRecord
- T007 Define request validation and ownership enforcement rules
- T008 Define API client abstraction and auth token propagation rules

Constraints:
1. Do not implement full login pages yet
2. Do not implement todo or expense CRUD yet
3. Only implement the architectural foundations required for later phases
4. Keep compatibility with the existing Phase 1 skeleton
5. Do not proceed to Phase 3 automatically
6. Keep the frontend structure simple and clean

After finishing, provide:
1. modified files
2. created files
3. explanation of architectural decisions
4. how to verify Phase 2 manually