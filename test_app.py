import unittest
from task_manager import load_tasks, save_tasks, generate_next_id


class TestProductivitySystem(unittest.TestCase):
    def setUp(self):
        self.backup_data = load_tasks()

    def tearDown(self):
        save_tasks(self.backup_data)

    def test_valid_task_addition(self):
        tasks = load_tasks()
        initial_count = len(tasks)
        new_id = str(generate_next_id(tasks))
        tasks.append({
            "task_id": new_id,
            "title": "Unit Test Task",
            "category": "Coding",
            "priority": "High",
            "status": "Pending",
            "hours_spent": "2.0",
            "date": "2026-12-09"
        })
        save_tasks(tasks)
        reloaded = load_tasks()
        self.assertEqual(len(reloaded), initial_count + 1)

    def test_boundary_empty_list_id(self):
        self.assertEqual(generate_next_id([]), 101)

    def test_search_non_existent_id(self):
        tasks = load_tasks()
        filtered = [t for t in tasks if t["task_id"] == "99999"]
        self.assertEqual(len(filtered), 0)


if __name__ == "__main__":
    unittest.main()
