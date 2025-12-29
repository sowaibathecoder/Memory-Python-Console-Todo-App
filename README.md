# Phase I – In-Memory Python Console Todo App (Hackathon II)

A simple interactive command-line application that manages a list of todo tasks entirely in memory.

## Features

- **Add Tasks**: Create new tasks with titles and optional descriptions
- **View Tasks**: Display all tasks with proper formatting and status indicators
- **Mark Complete/Incomplete**: Toggle task completion status
- **Update Tasks**: Modify existing task titles and descriptions
- **Delete Tasks**: Remove tasks with confirmation
- **Interactive Menu**: Easy-to-use command-line interface

## Requirements

- Python 3.12+
- Typer library

## Installation

1. Clone or download the project
2. Install the required dependency:
   ```bash
   uv add typer
   ```
   Or install all project dependencies:
   ```bash
   uv install -e .
   ```

## Usage

Run the application:
```bash
python main.py
```

The application will display a menu with the following options:
1. Add task
2. View tasks
3. Mark task as complete/incomplete
4. Update task
5. Delete task
6. Exit

Follow the on-screen prompts to interact with the application.

## Project Structure

```
src/
├── models.py          # Task dataclass definition
├── storage.py         # In-memory storage and helper functions
├── operations.py      # Core business logic functions
├── cli.py             # Input validation and helper functions
└── main.py            # Application entry point

pyproject.toml         # Project dependencies
```

## Data Model

Each task has the following properties:
- `id`: int (auto-incremented, starting at 1)
- `title`: str (required, 1–100 characters)
- `description`: str | None (optional, max 500 characters)
- `completed`: bool (default: False)
- `created_at`: datetime (UTC, set at creation time)

## Architecture

The application follows a clean architectural pattern:
- **Models**: Handle data representation (Task dataclass)
- **Storage**: Manage in-memory persistence (module-level list)
- **Operations**: Contain business logic functions
- **CLI**: Provide user interface and input validation
- **Main**: Application entry point with menu loop

## Non-Functional Requirements

- All input is stripped of leading/trailing whitespace
- Invalid menu choices or non-numeric input shows error messages
- Application entry point: `python main.py`
- No persistence - data is lost on exit

## Development History

This project was developed using a specification-driven approach with:
- Feature specification in `specs/todo-app-feature/spec.md`
- Implementation plan in `specs/todo-app-feature/plan.md`
- Task breakdown in `specs/todo-app-feature/tasks.md`
- Complete development history in `history/prompts/`
