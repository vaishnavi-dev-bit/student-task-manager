
from flask import Flask, render_template, request, redirect, url_for, flash

from database import (
    init_db,
    add_task as db_add_task,
    get_tasks,
    complete_task as db_complete_task,
    delete_task as db_delete_task,
    get_summary
)

app = Flask(__name__)

app.secret_key = "student_task_manager_secret"

# Initialize the database
init_db()


# View all tasks
@app.route("/", methods=["GET"])
def home():

    tasks = get_tasks()

    return render_template("index.html", tasks=tasks)


# Add a new task
@app.route("/add", methods=["POST"])
def add_task():

    task_name = request.form.get("task_name", "").strip()

    if not task_name:
        flash("Task name cannot be empty!", "error")
        return redirect(url_for("home"))

    if db_add_task(task_name):
        flash("Task added successfully!", "success")

    else:
        flash("This task already exists!", "error")

    return redirect(url_for("home"))


# Complete a task
@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):

    result = db_complete_task(task_id)

    if result == "success":
        flash("Task completed successfully!", "success")

    elif result == "already_completed":
        flash("Task is already completed!", "error")

    else:
        flash("Invalid task!", "error")

    return redirect(url_for("home"))


# Delete a task
@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):

    if db_delete_task(task_id):
        flash("Task deleted successfully!", "success")

    else:
        flash("Invalid task!", "error")

    return redirect(url_for("home"))


# Display task summary
@app.route("/summary", methods=["GET"])
def task_summary():

    tasks = get_tasks()

    total, completed, pending = get_summary()

    return render_template(
        "index.html",
        tasks=tasks,
        total=total,
        completed=completed,
        pending=pending
    )


if __name__ == "__main__":
    app.run(debug=True)
