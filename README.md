# Integrated Python-Based Productivity Management System

**Student Name:** Rohan Tomar | **Roll No:** 2601420022 | **Course:** B.Tech CSE (Data Science), K.R. Mangalam University

## Phase 1: System Design & Architecture
* **Objective:** A modular CLI-based productivity tracker that allows users to manage daily tasks, persist records in CSV format, and analyze work patterns using Pandas and Matplotlib.
* **Data Schema (`tasks_data.csv`):** `task_id`, `title`, `category`, `priority` (`High`/`Medium`/`Low`), `status` (`Pending`/`Completed`), `hours_spent`, `date`.
* **Architecture:**
  * `main.py`: Menu-driven CLI controller with exception handling.
  * `task_manager.py`: CRUD operations (Add, View, Update, Delete, Search) and CSV storage handler.
  * `analytics.py`: Data aggregation using Pandas and visual chart generation using Matplotlib (`productivity_trends.png`).
  * `test_app.py`: Automated unit tests covering valid, invalid, and boundary inputs.

## Phase 2 & 3: Execution Instructions
1. Install dependencies:
   ```bash
   pip install pandas matplotlib
