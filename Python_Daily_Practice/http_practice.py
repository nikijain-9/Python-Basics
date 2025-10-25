import requests

BASE_URL = "https://jsonplaceholder.typicode.com/todos"


def get_todos():
    """Fetch all todos"""
    print("\n📋 Fetching all todos...")
    response = requests.get(BASE_URL)
    if response.status_code == 200:
        todos = response.json()[:5]  # show only first 5
        for todo in todos:
            print(f"{todo['id']}. {todo['title']} - Completed: {todo['completed']}")
    else:
        print(f"Error fetching todos: {response.status_code}")


def add_todo():
    """Add a new todo"""
    title = input("\nEnter a new todo title: ")
    payload = {"title": title, "completed": False, "userId": 1}
    response = requests.post(BASE_URL, json=payload)
    if response.status_code == 201:
        todo = response.json()
        print(f"✅ Todo added: {todo}")
    else:
        print(f"Error adding todo: {response.status_code}")


def update_todo():
    """Update an existing todo"""
    todo_id = input("\nEnter the ID of the todo to update: ")
    new_title = input("Enter new title: ")
    payload = {"title": new_title, "completed": True}
    response = requests.put(f"{BASE_URL}/{todo_id}", json=payload)
    if response.status_code == 200:
        todo = response.json()
        print(f"✅ Todo updated: {todo}")
    else:
        print(f"Error updating todo: {response.status_code}")


def delete_todo():
    """Delete a todo"""
    todo_id = input("\nEnter the ID of the todo to delete: ")
    response = requests.delete(f"{BASE_URL}/{todo_id}")
    if response.status_code == 200:
        print("✅ Todo deleted successfully.")
    else:
        print(f"Error deleting todo: {response.status_code}")


def main():
    while True:
        print("\n=== Fake API Client ===")
        print("1. Get Todos")
        print("2. Add Todo")
        print("3. Update Todo")
        print("4. Delete Todo")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            get_todos()
        elif choice == "2":
            add_todo()
        elif choice == "3":
            update_todo()
        elif choice == "4":
            delete_todo()
        elif choice == "5":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice. Try again!")


if __name__ == "__main__":
    main()
