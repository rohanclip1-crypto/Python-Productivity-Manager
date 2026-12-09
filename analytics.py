import os
import pandas as pd
import matplotlib.pyplot as plt

FILE_NAME = "tasks_data.csv"


def run_productivity_analysis():
    """Analyzes productivity trends using Pandas and generates visual charts."""
    if not os.path.exists(FILE_NAME):
        print("[Error] Data file not found. Add tasks first.")
        return

    try:
        df = pd.read_csv(FILE_NAME)
        if df.empty:
            print("[Info] No task records available for analysis.")
            return

        df["hours_spent"] = pd.to_numeric(df["hours_spent"], errors="coerce").fillna(0)

        total_tasks = len(df)
        completed_tasks = len(df[df["status"] == "Completed"])
        pending_tasks = len(df[df["status"] == "Pending"])
        completion_rate = (completed_tasks / total_tasks) * 100
        total_hours = df["hours_spent"].sum()

        print("\n" + "=" * 50)
        print("        PRODUCTIVITY ANALYTICS SUMMARY")
        print("=" * 50)
        print(f"Total Tasks Logged     : {total_tasks}")
        print(f"Completed Tasks        : {completed_tasks}")
        print(f"Pending Tasks          : {pending_tasks}")
        print(f"Completion Rate        : {completion_rate:.2f}%")
        print(f"Total Hours Invested   : {total_hours:.2f} hrs")
        print("-" * 50)

        print("\nHours Spent by Category:")
        category_summary = df.groupby("category")["hours_spent"].sum()
        print(category_summary.to_string())

        print("\nTasks by Priority Level:")
        priority_summary = df["priority"].value_counts()
        print(priority_summary.to_string())
        print("=" * 50)

        # Generate Visual Insights Chart
        fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

        # Chart 1: Hours Spent per Category (Bar Chart)
        category_summary.plot(kind="bar", ax=axes[0], color="#2b7bba", edgecolor="black")
        axes[0].set_title("Total Hours Spent by Category")
        axes[0].set_xlabel("Category")
        axes[0].set_ylabel("Hours")
        axes[0].tick_params(axis="x", rotation=30)

        # Chart 2: Task Completion Status (Pie Chart)
        status_counts = df["status"].value_counts()
        status_counts.plot(
            kind="pie",
            ax=axes[1],
            autopct="%1.1f%%",
            startangle=90,
            colors=["#4caf50", "#ff9800"]
        )
        axes[1].set_title("Task Completion Ratio")
        axes[1].set_ylabel("")

        plt.tight_layout()
        chart_file = "productivity_trends.png"
        plt.savefig(chart_file)
        plt.close()
        print(f"\n[Success] Visual chart saved as '{chart_file}'.")

    except Exception as e:
        print(f"[Analysis Error] Failed to analyze data: {e}")
