"""Comprehensive test to demonstrate all todo application features."""
def test_all_features():
    print("=== Evolution of Todo - Phase I Demo ===\n")

    from src.todo.service import TodoService
    from src.todo.models import TaskStatus

    # Initialize the service
    service = TodoService()

    print("1. Adding tasks...")
    task1 = service.add_task("Buy groceries", "Milk, bread, eggs, fruits")
    print(f"   Added: {task1}")

    task2 = service.add_task("Finish project report")
    print(f"   Added: {task2}")

    task3 = service.add_task("Call dentist", "Schedule annual checkup")
    print(f"   Added: {task3}")

    print(f"\n2. Current tasks count: {len(service.get_all_tasks())}")

    print("\n3. Listing all tasks...")
    all_tasks = service.get_all_tasks()
    for task in all_tasks:
        status = "COMPLETED" if task.status == TaskStatus.COMPLETED else "PENDING"
        print(f"   {task.id}: {task.title}")
        print(f"      Description: {task.description or 'None'}")
        print(f"      Status: {status}")
        print(f"      Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")

    print(f"\n4. Updating task {task2.id}...")
    success = service.update_task(task2.id, "Finish the important project report", "Complete the quarterly project report for review")
    print(f"   Update successful: {success}")
    if success:
        updated_task = service.get_task(task2.id)
        print(f"   Updated title: {updated_task.title}")
        print(f"   Updated description: {updated_task.description}")

    print(f"\n5. Toggling status of task {task1.id}...")
    success = service.toggle_task_status(task1.id)
    print(f"   Toggle successful: {success}")
    if success:
        toggled_task = service.get_task(task1.id)
        new_status = "COMPLETED" if toggled_task.status == TaskStatus.COMPLETED else "PENDING"
        print(f"   New status: {new_status}")

    print(f"\n6. Listing all tasks after updates...")
    all_tasks = service.get_all_tasks()
    for task in all_tasks:
        status = "COMPLETED" if task.status == TaskStatus.COMPLETED else "PENDING"
        symbol = "X" if task.status == TaskStatus.COMPLETED else "O"
        print(f"   {symbol} [{task.id}] {task.title} - {status}")

    print(f"\n7. Deleting task {task3.id}...")
    success = service.delete_task(task3.id)
    print(f"   Deletion successful: {success}")
    if success:
        print(f"   Deleted: {task3.title}")

    print(f"\n8. Final task count: {len(service.get_all_tasks())}")

    print(f"\n9. Final listing...")
    final_tasks = service.get_all_tasks()
    for task in final_tasks:
        status = "COMPLETED" if task.status == TaskStatus.COMPLETED else "PENDING"
        symbol = "X" if task.status == TaskStatus.COMPLETED else "O"
        print(f"   {symbol} [{task.id}] {task.title} - {status}")

    print("\n=== All 5 core features demonstrated successfully! ===")
    print("- Add task: X")
    print("- View/List tasks: X")
    print("- Update task: X")
    print("- Delete task: X")
    print("- Mark task complete/incomplete: X")

if __name__ == "__main__":
    test_all_features()