---
description: "Task list template for feature implementation"
---

# Tasks: Phase I – In-Memory Python Console Todo App (Hackathon II)

**Input**: Design documents from `/specs/todo-app-feature/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure with src/ directory
- [ ] T002 Initialize pyproject.toml with Typer dependency
- [ ] T003 [P] Create __init__.py files in src/ directory

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Task dataclass in src/models.py with id, title, description, completed, created_at fields
- [X] T005 Create module-level tasks list in src/storage.py
- [X] T006 [P] Implement helper functions _next_id(), _find_task(), _find_index() in src/storage.py
- [X] T007 Setup Typer app instance in src/cli.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks to their todo list and see them displayed in the console application

**Independent Test**: Can be fully tested by adding multiple tasks and viewing them, delivering basic todo list functionality

### Implementation for User Story 1

- [X] T008 [P] Implement add_task() function in src/operations.py
- [X] T009 [P] Implement list_tasks() function in src/operations.py
- [X] T010 [P] Create input validation helper functions in src/cli.py (prompt_title, etc.)
- [X] T011 Create main menu loop in src/main.py with options 1 and 2 implemented
- [X] T012 Test adding and viewing tasks functionality

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - Update and Delete Tasks (Priority: P2)

**Goal**: Enable users to modify or remove existing tasks from their todo list

**Independent Test**: Can be tested by adding tasks, updating them, and deleting them independently of other features

### Implementation for User Story 2

- [X] T013 Implement update_task() function in src/operations.py
- [X] T014 Implement delete_task() function in src/operations.py
- [X] T015 [P] Add confirm_delete() helper function in src/cli.py
- [X] T016 Add update and delete options to main menu loop in src/main.py
- [X] T017 Test update and delete tasks functionality

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P3)

**Goal**: Enable users to track which tasks they've completed and which remain to be done

**Independent Test**: Can be tested by adding tasks, marking them complete/incomplete, and viewing the status changes

### Implementation for User Story 3

- [X] T018 Implement toggle_complete() function in src/operations.py
- [X] T019 Add mark complete/incomplete option to main menu loop in src/main.py
- [X] T020 Test toggle task completion functionality

**Checkpoint**: All user stories should now be independently functional

---
## Phase 6: User Story 4 - Exit Application (Priority: P1)

**Goal**: Enable users to properly exit the application when they're done using it

**Independent Test**: Can be tested by selecting the exit option and verifying the application terminates gracefully

### Implementation for User Story 4

- [X] T021 Implement exit functionality in main menu loop in src/main.py
- [X] T022 Test exit functionality displays "Goodbye!" and terminates properly

**Checkpoint**: All core functionality is now implemented

---
## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T023 [P] Add proper error handling and user feedback messages throughout the application
- [X] T024 [P] Ensure all functions have proper type hints and docstrings
- [X] T025 [P] Format output consistently with [ ] and [x] indicators as specified
- [X] T026 Test complete workflow from add to delete with proper error handling
- [X] T027 Verify all requirements from spec.md are met

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### Within Each User Story

- Core implementation before menu integration
- Operations functions before CLI integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)

---
## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence