import pytest
import json
import os
from unittest.mock import patch, mock_open
from functions import load_todos, save_todos, add_todo, complete_todo, delete_todo


# ─────────────────────────────────────────
# Fixtures
# ─────────────────────────────────────────

@pytest.fixture
def empty_todos():
    return []

@pytest.fixture
def sample_todos():
    return [
        {"task": "Buy groceries", "done": False},
        {"task": "Learn Python", "done": False},
        {"task": "Read a book", "done": True},
    ]

@pytest.fixture
def temp_json_file(tmp_path):
    """Creates a temporary JSON file for file I/O tests."""
    file = tmp_path / "todos.json"
    return str(file)


# ─────────────────────────────────────────
# load_todos()
# ─────────────────────────────────────────

class TestLoadTodos:

    def test_returns_empty_list_when_file_missing(self, temp_json_file):
        # File doesn't exist yet
        assert load_todos(temp_json_file) == []

    def test_loads_todos_from_existing_file(self, temp_json_file, sample_todos):
        with open(temp_json_file, "w") as f:
            json.dump(sample_todos, f)
        assert load_todos(temp_json_file) == sample_todos

    def test_returns_empty_list_when_file_contains_null(self, temp_json_file):
        with open(temp_json_file, "w") as f:
            json.dump(None, f)
        assert load_todos(temp_json_file) == []

    def test_returns_empty_list_for_empty_json_array(self, temp_json_file):
        with open(temp_json_file, "w") as f:
            json.dump([], f)
        assert load_todos(temp_json_file) == []


# ─────────────────────────────────────────
# save_todos()
# ─────────────────────────────────────────

class TestSaveTodos:

    def test_saves_todos_to_file(self, temp_json_file, sample_todos):
        save_todos(sample_todos, temp_json_file)
        with open(temp_json_file, "r") as f:
            data = json.load(f)
        assert data == sample_todos

    def test_saves_empty_list(self, temp_json_file):
        save_todos([], temp_json_file)
        with open(temp_json_file, "r") as f:
            data = json.load(f)
        assert data == []

    def test_overwrites_existing_file(self, temp_json_file, sample_todos):
        save_todos(sample_todos, temp_json_file)
        new_todos = [{"task": "New task", "done": False}]
        save_todos(new_todos, temp_json_file)
        with open(temp_json_file, "r") as f:
            data = json.load(f)
        assert data == new_todos


# ─────────────────────────────────────────
# add_todo()
# ─────────────────────────────────────────

class TestAddTodo:

    def test_adds_task_to_empty_list(self, empty_todos):
        add_todo(empty_todos, "Buy groceries")
        assert len(empty_todos) == 1
        assert empty_todos[0]["task"] == "Buy groceries"

    def test_new_task_is_not_done(self, empty_todos):
        add_todo(empty_todos, "Buy groceries")
        assert empty_todos[0]["done"] == False

    def test_adds_multiple_tasks(self, empty_todos):
        add_todo(empty_todos, "Task 1")
        add_todo(empty_todos, "Task 2")
        add_todo(empty_todos, "Task 3")
        assert len(empty_todos) == 3

    def test_preserves_existing_tasks(self, sample_todos):
        original_count = len(sample_todos)
        add_todo(sample_todos, "New task")
        assert len(sample_todos) == original_count + 1

    def test_does_not_add_empty_task(self, empty_todos):
        add_todo(empty_todos, "")
        assert len(empty_todos) == 0

    def test_does_not_add_whitespace_task(self, empty_todos):
        add_todo(empty_todos, "   ")
        assert len(empty_todos) == 0


# ─────────────────────────────────────────
# complete_todo()
# ─────────────────────────────────────────

class TestCompleteTodo:

    def test_marks_task_as_done(self, sample_todos):
        complete_todo(sample_todos, 1)
        assert sample_todos[0]["done"] == True

    def test_completes_last_task(self, sample_todos):
        complete_todo(sample_todos, len(sample_todos))
        assert sample_todos[-1]["done"] == True

    def test_already_completed_task_stays_done(self, sample_todos):
        complete_todo(sample_todos, 3)  # index 3 is already done
        assert sample_todos[2]["done"] == True

    def test_does_not_modify_other_tasks(self, sample_todos):
        complete_todo(sample_todos, 1)
        assert sample_todos[1]["done"] == False  # task 2 unchanged

    def test_invalid_index_zero(self, sample_todos):
        original = [t.copy() for t in sample_todos]
        complete_todo(sample_todos, 0)
        assert sample_todos == original  # no changes

    def test_invalid_index_too_large(self, sample_todos):
        original = [t.copy() for t in sample_todos]
        complete_todo(sample_todos, 99)
        assert sample_todos == original

    def test_invalid_negative_index(self, sample_todos):
        original = [t.copy() for t in sample_todos]
        complete_todo(sample_todos, -1)
        assert sample_todos == original


# ─────────────────────────────────────────
# delete_todo()
# ─────────────────────────────────────────

class TestDeleteTodo:

    def test_deletes_first_task(self, sample_todos):
        task = sample_todos[0]["task"]
        delete_todo(sample_todos, 1)
        assert all(t["task"] != task for t in sample_todos)

    def test_reduces_list_length(self, sample_todos):
        original_count = len(sample_todos)
        delete_todo(sample_todos, 1)
        assert len(sample_todos) == original_count - 1

    def test_deletes_last_task(self, sample_todos):
        task = sample_todos[-1]["task"]
        delete_todo(sample_todos, len(sample_todos))
        assert all(t["task"] != task for t in sample_todos)

    def test_invalid_index_zero(self, sample_todos):
        original_count = len(sample_todos)
        delete_todo(sample_todos, 0)
        assert len(sample_todos) == original_count  # no deletion

    def test_invalid_index_too_large(self, sample_todos):
        original_count = len(sample_todos)
        delete_todo(sample_todos, 99)
        assert len(sample_todos) == original_count

    def test_delete_from_empty_list(self, empty_todos):
        delete_todo(empty_todos, 1)  # should not raise
        assert empty_todos == []