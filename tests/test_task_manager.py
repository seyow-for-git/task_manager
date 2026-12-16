
import pytest

from task_manager import add_task, get_tasks, complete_task, delete_task, tasks
def test_add_task():
    tasks.clear()

    result = add_task("Study Python")

    assert result["id"] == 1
    assert result["title"] == "Study Python"
    assert result["completed"] is False
    assert len(tasks) == 1


def test_add_task_rejects_empty_title():
    tasks.clear()

    with pytest.raises(ValueError):
        add_task("")


def test_add_task_removes_extra_spaces():
    tasks.clear()

    result = add_task("  Practice SQL  ")

    assert result["title"] == "Practice SQL"

def test_get_tasks():
    tasks.clear()

    add_task("Study Python")
    add_task("Practice SQL")

    result = get_tasks()

    assert len(result) == 2
    assert result[0]["title"] == "Study Python"
    assert result[1]["title"] == "Practice SQL"

def test_complete_task():
    tasks.clear()

    add_task("Study Python")

    result = complete_task(1)

    assert result["completed"] is True
    assert result["title"] == "Study Python"


def test_complete_nonexistent_task():
    tasks.clear()

    with pytest.raises(ValueError):
        complete_task(99)


def test_delete_task():
    tasks.clear()

    add_task("Study Python")
    add_task("Practice SQL")

    deleted = delete_task(1)

    assert deleted["title"] == "Study Python"
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Practice SQL"


def test_delete_nonexistent_task():
    tasks.clear()

    with pytest.raises(ValueError):
        delete_task(99)
