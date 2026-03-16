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



# 
Please implement Phase 3 (User Story 1) from tasks.md only.

Scope:
- user registration endpoint
- login endpoint
- logout endpoint
- session/token handling
- frontend login page

Constraints:
1. Do not implement todo or expense features yet
2. Reuse Phase 1 and Phase 2 foundations
3. Keep UI simple and clean
4. Do not proceed to Phase 4 automatically

After finishing provide:
- modified files
- created files
- how to manually test login/register


#
Analyze the backend Python code and generate a requirements_back.txt file for the project.

Requirements:
- detect all imported external libraries
- include correct package names
- place the file at project root as requirements_back.txt
- do not modify existing application code

# 修改vite 網頁是用預設的，而不是此專案要的
Please first read tasks.md and use it as the source of truth.

Current situation:
- Phase 3 backend authentication is already implemented and tested successfully
- The current frontend is a Vite React project
- The frontend still shows the default Vite page
- The Phase 3 frontend authentication UI is missing or not connected

Your task:
1. Read tasks.md and identify exactly what Phase 3 requires for the frontend
2. Inspect the current frontend structure
3. Determine what is missing or disconnected
4. Implement only the minimum frontend work needed to complete the Phase 3 frontend authentication flow
5. Make sure the frontend no longer shows the default Vite page
6. Connect the frontend to the existing backend authentication API
7. Do not modify backend logic
8. Do not proceed to Phase 4

Requirements:
- Keep the UI simple and clean
- Reuse the existing Vite React project
- Only create or modify the necessary frontend files
- Use tasks.md to stay within Phase 3 scope

After finishing, provide:
1. which Phase 3 frontend requirements from tasks.md were implemented
2. created files
3. modified files
4. how I should test the frontend manually

# 
Please first read tasks.md and use it as the source of truth.

Current situation:
- Phase 3 backend authentication is already implemented and tested successfully
- The current frontend is a Vite React project
- The frontend still shows the default Vite page
- The Phase 3 frontend authentication UI is missing or not connected

Your task:
1. Read tasks.md and identify exactly what Phase 3 requires for the frontend
2. Inspect the current frontend structure
3. Determine what is missing or disconnected
4. Implement only the minimum frontend work needed to complete the Phase 3 frontend authentication flow
5. Make sure the frontend no longer shows the default Vite page
6. Connect the frontend to the existing backend authentication API
7. Do not modify backend logic
8. Do not proceed to Phase 4

Requirements:
- Keep the UI simple and clean
- Reuse the existing Vite React project
- Only create or modify the necessary frontend files
- Use tasks.md to stay within Phase 3 scope

After finishing, provide:
1. which Phase 3 frontend requirements from tasks.md were implemented
2. created files
3. modified files
4. how I should test the frontend manually


# 
Please read the project documents before implementation:

- design.md
- plan.md
- tasks.md

Phase 1–3 are already completed (project setup, backend auth, frontend auth).

Now implement Phase 4 according to tasks.md.

Goal:
Implement Todo management for the AI Secretary.

Required features:
- create todo
- list todos
- update todo
- delete todo

Requirements:
1. Todos must belong to the authenticated user
2. Use the existing authentication token
3. Follow the current backend structure (models/services/api)
4. Keep the frontend UI simple
5. Do not modify Phase 1–3 functionality

After finishing provide:
1. created files
2. modified files
3. manual testing steps for todo CRUD