"""Todo service for managing in-memory todo storage."""

from src.models.todo import Todo


class TodoService:
    """Manages in-memory todo storage and operations.

    Attributes:
        _todos: Internal list storing all Todo instances
        _next_id: Counter for generating auto-incrementing IDs
    """

    def __init__(self) -> None:
        """Initialize empty todo storage with ID counter starting at 1."""
        self._todos: list[Todo] = []
        self._next_id: int = 1

    def add(self, title: str, description: str) -> Todo:
        """Add a new todo to storage.

        Args:
            title: Non-empty todo title (pre-validated by caller)
            description: Non-empty todo description (pre-validated by caller)

        Returns:
            The newly created Todo instance with assigned ID
        """
        todo = Todo(
            id=self._next_id,
            title=title,
            description=description,
            completed=False,
        )
        self._todos.append(todo)
        self._next_id += 1
        return todo

    def list_all(self) -> list[Todo]:
        """Return all todos in storage.

        Returns:
            List of all Todo instances in insertion order (may be empty)
        """
        return self._todos

    def get_by_id(self, todo_id: int) -> Todo | None:
        """Find a todo by its ID.

        Args:
            todo_id: The ID of the todo to find

        Returns:
            The Todo instance if found, None otherwise
        """
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        return None

    def update(self, todo_id: int, title: str, description: str) -> bool:
        """Update a todo's title and description.

        Args:
            todo_id: The ID of the todo to update
            title: New title (pre-validated as non-empty by caller)
            description: New description (pre-validated as non-empty by caller)

        Returns:
            True if todo was found and updated, False otherwise
        """
        todo = self.get_by_id(todo_id)
        if todo is None:
            return False
        todo.title = title
        todo.description = description
        return True

    def delete(self, todo_id: int) -> bool:
        """Delete a todo by ID.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            True if todo was found and deleted, False otherwise
        """
        todo = self.get_by_id(todo_id)
        if todo is None:
            return False
        self._todos = [t for t in self._todos if t.id != todo_id]
        return True

    def toggle_complete(self, todo_id: int) -> bool:
        """Toggle a todo's completion status.

        Args:
            todo_id: The ID of the todo to toggle

        Returns:
            True if todo was found and toggled, False otherwise
        """
        todo = self.get_by_id(todo_id)
        if todo is None:
            return False
        todo.completed = not todo.completed
        return True
