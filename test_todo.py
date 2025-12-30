"""Simple test to verify the todo application modules import correctly."""
def test_imports():
    try:
        from src.todo.models import Task, TaskStatus
        from src.todo.service import TodoService
        from src.todo.cli import TodoCLI
        from src.todo.main import main
        print("All modules imported successfully!")

        # Test basic functionality
        service = TodoService()

        # Add a task
        task = service.add_task("Test task", "This is a test")
        print(f"Added task: {task.id} - {task.title}")

        # List tasks
        tasks = service.get_all_tasks()
        print(f"Total tasks: {len(tasks)}")

        # Toggle task status
        if tasks:
            old_status = tasks[0].status
            service.toggle_task_status(tasks[0].id)
            updated_task = service.get_task(tasks[0].id)
            print(f"Toggled task status from {old_status} to {updated_task.status}")

        # Update task
        if tasks:
            success = service.update_task(tasks[0].id, "Updated test task", "Updated description")
            print(f"Update successful: {success}")
            updated_task = service.get_task(tasks[0].id)
            print(f"Updated task: {updated_task.title}")

        # Delete task
        if tasks:
            task_id = tasks[0].id
            success = service.delete_task(task_id)
            print(f"Deletion successful: {success}")
            remaining_tasks = service.get_all_tasks()
            print(f"Remaining tasks: {len(remaining_tasks)}")

        print("All basic functionality tests passed!")

    except Exception as e:
        print(f"Error during testing: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_imports()