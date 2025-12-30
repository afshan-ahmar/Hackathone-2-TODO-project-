# Tasks Breakdown - Phase I: In-Memory Python Console Todo App
## Overview
This tasks breakdown defines the implementation approach for Phase I of the Evolution of Todo project - an in-memory console todo application. The 15 tasks follow a sequential order: project setup → models → core service → CLI interface → integration → polish & tests. Each task is designed to be completed in 1-3 Claude Code generations and builds upon the previous tasks to create a complete, functional todo application.

## Task List

### TASK-001: Project Setup and Configuration
*Description:* Set up the project structure according to the constitution requirements, including pyproject.toml, directory structure, and initial configuration files.
*Dependencies:* None
*Acceptance Criteria:*
- Project directory structure matches constitution specification
- pyproject.toml includes proper metadata and dependencies
- UV configuration is set up correctly
- README.md includes basic project information
*Expected Output:* Creates/updates these files: pyproject.toml, README.md, src/todo/__init__.py, tests/__init__.py, specs-history/

### TASK-002: Create Task Data Model
*Description:* Implement the Task dataclass with all required fields and the TaskStatus enum as specified in the plan.
*Dependencies:* TASK-001
*Acceptance Criteria:*
- Task dataclass includes id, title, description, status, and created_at fields
- TaskStatus enum has PENDING and COMPLETED values
- Proper type hints and imports are included
- File follows Python best practices
*Expected Output:* Creates/updates these files: src/todo/models.py

### TASK-003: Implement Todo Service Interface
*Description:* Create the basic TodoService class structure with method signatures but without implementation.
*Dependencies:* TASK-002
*Acceptance Criteria:*
- TodoService class is properly defined
- All required methods have proper signatures with type hints
- Service follows the interface defined in the plan
- Proper imports are included
*Expected Output:* Creates/updates these files: src/todo/service.py

### TASK-004: Implement In-Memory Storage Logic
*Description:* Add the in-memory storage functionality to the TodoService with basic CRUD operations.
*Dependencies:* TASK-003
*Acceptance Criteria:*
- In-memory storage dictionary is properly initialized
- add_task method creates and stores new tasks with unique IDs
- get_all_tasks method returns all tasks
- get_task method retrieves a specific task by ID
- Methods follow proper error handling patterns
*Expected Output:* Creates/updates these files: src/todo/service.py

### TASK-005: Complete Todo Service Implementation
*Description:* Implement the remaining service methods: update, delete, and toggle status.
*Dependencies:* TASK-004
*Acceptance Criteria:*
- update_task method updates task title and/or description
- delete_task method removes tasks from storage
- toggle_task_status method changes task status between PENDING and COMPLETED
- All methods handle invalid IDs gracefully
- Proper return values are implemented for success/failure cases
*Expected Output:* Creates/updates these files: src/todo/service.py

### TASK-006: Create Command Line Interface Structure
*Description:* Set up the basic CLI class structure with command parsing capabilities.
*Dependencies:* TASK-002, TASK-005
*Acceptance Criteria:*
- TodoCLI class is properly defined
- Basic command parsing is set up
- Integration points with TodoService are established
- Input validation framework is in place
*Expected Output:* Creates/updates these files: src/todo/cli.py

### TASK-007: Implement Add and List Commands
*Description:* Add functionality for adding tasks and listing all tasks in the CLI.
*Dependencies:* TASK-006
*Acceptance Criteria:*
- Add command properly captures title and optional description
- List command displays all tasks with proper formatting
- Output includes task ID, title, description, status, and creation date
- User-friendly error messages are provided for invalid inputs
*Expected Output:* Creates/updates these files: src/todo/cli.py

### TASK-008: Implement Update and Delete Commands
*Description:* Add functionality for updating and deleting tasks in the CLI.
*Dependencies:* TASK-007
*Acceptance Criteria:*
- Update command accepts task ID and new title/description
- Delete command accepts task ID and removes the task
- Proper validation ensures task exists before modification
- Success/failure messages are displayed to the user
*Expected Output:* Creates/updates these files: src/todo/cli.py

### TASK-009: Implement Toggle Command and Help System
*Description:* Add functionality for toggling task status and implementing a help system.
*Dependencies:* TASK-008
*Acceptance Criteria:*
- Toggle command accepts task ID and changes its status
- Help command displays available commands and their usage
- Exit command properly terminates the application
- All commands handle invalid inputs gracefully
*Expected Output:* Creates/updates these files: src/todo/cli.py

### TASK-010: Create Main Application Entry Point
*Description:* Implement the main application loop that integrates all components.
*Dependencies:* TASK-009
*Acceptance Criteria:*
- Main function initializes TodoService and TodoCLI
- Application loop handles user commands continuously
- Proper error handling for the main application flow
- Clean exit when user chooses to quit
*Expected Output:* Creates/updates these files: src/todo/main.py

### TASK-011: Add Input Validation and Error Handling
*Description:* Enhance the application with comprehensive input validation and error handling.
*Dependencies:* TASK-010
*Acceptance Criteria:*
- All user inputs are properly validated
- Error messages are user-friendly and actionable
- Invalid commands are handled gracefully
- Service layer errors are properly propagated to CLI
*Expected Output:* Creates/updates these files: src/todo/cli.py, src/todo/service.py

### TASK-012: Implement Formatted Output
*Description:* Add nice formatting to the console output as specified in the UX requirements.
*Dependencies:* TASK-011
*Acceptance Criteria:*
- Task listings are formatted clearly with proper alignment
- Status indicators are visually distinct
- Timestamps are displayed in a user-friendly format
- Optional: Basic color or styling for enhanced UX (if using minimal dependencies)
*Expected Output:* Creates/updates these files: src/todo/cli.py

### TASK-013: Create Unit Tests for Service Layer
*Description:* Implement unit tests for the TodoService to ensure functionality and reliability.
*Dependencies:* TASK-011
*Acceptance Criteria:*
- Tests cover all service methods (add, get, update, delete, toggle)
- Edge cases are tested (invalid IDs, empty inputs, etc.)
- Test cases validate both success and failure scenarios
- Tests follow pytest conventions and best practices
*Expected Output:* Creates/updates these files: tests/test_service.py

### TASK-014: Create Unit Tests for Models and CLI
*Description:* Implement unit tests for the data models and CLI components.
*Dependencies:* TASK-013
*Acceptance Criteria:*
- Tests validate the Task model structure and behavior
- CLI command handling is tested with mock inputs
- Error scenarios in CLI are properly tested
- All critical paths in CLI are covered by tests
*Expected Output:* Creates/updates these files: tests/test_models.py, tests/test_cli.py

### TASK-015: Final Integration Testing and Polish
*Description:* Perform comprehensive integration testing and final polish of the application.
*Dependencies:* TASK-012, TASK-014
*Acceptance Criteria:*
- All 5 basic features work correctly: add, view, update, delete, mark complete/incomplete
- End-to-end functionality is validated
- User experience is smooth and intuitive
- All acceptance criteria from previous tasks are satisfied
- Application runs without errors under normal usage
*Expected Output:* Creates/updates these files: README.md (with usage instructions), any necessary fixes to existing files

## Execution Guidelines
- How to use these tasks: For each task, human creates a sub-spec (e.g. phase1-task001-spec.md), refines it until Claude Code generates correct code, commits, then moves to next task.
- Review process: After each task commit, verify against acceptance criteria before proceeding.
- Final validation: After all tasks, run the console app and demonstrate all 5 basic features.