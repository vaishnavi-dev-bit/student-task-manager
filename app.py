import os
from dotenv import load_dotenv
from flask import (
    Flask, render_template, request,
    redirect, url_for, flash, session
)

from functools import wraps
from werkzeug.security import check_password_hash

from database import (
    init_db,
    create_user,
    get_user_by_username,
    add_task as db_add_task,
    get_tasks,
    complete_task as db_complete_task,
    delete_task as db_delete_task,
    get_summary
)

load_dotenv()

app = Flask(__name__)

app.secret_key = os.getenv("SECRET_KEY")

# Initialize the database
init_db()


# Login required decorator
def login_required(route_function):

    @wraps(route_function)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:
            flash("Please login to continue.", "error")
            return redirect(url_for("login"))

        return route_function(*args, **kwargs)

    return wrapper


# Home / Dashboard
@app.route("/")
@login_required
def home():

    user_id = session["user_id"]
    tasks = get_tasks(user_id)

    return render_template("index.html", tasks=tasks)


# Registration
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not username or not password or not confirm_password:
            flash("Please fill in all fields.", "error")
            return redirect(url_for("register"))

        if len(username) < 3:
            flash("Username must contain at least 3 characters.", "error")
            return redirect(url_for("register"))

        if len(password) < 6:
            flash("Password must contain at least 6 characters.", "error")
            return redirect(url_for("register"))

        if password != confirm_password:
            flash("Passwords do not match!", "error")
            return redirect(url_for("register"))

        if create_user(username, password):
            flash("Registration successful! Please login.", "success")
            return redirect(url_for("login"))

        flash("Username already exists!", "error")
        return redirect(url_for("register"))

    return render_template("register.html")


# Login
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = get_user_by_username(username)

        if user and check_password_hash(user["password_hash"], password):

            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]

            flash("Login successful!", "success")
            return redirect(url_for("home"))

        flash("Invalid username or password!", "error")

    return render_template("login.html")


# Logout
@app.route("/logout")
@login_required
def logout():

    session.clear()

    flash("You have been logged out.", "success")
    return redirect(url_for("login"))


# Add a new task
@app.route("/add", methods=["POST"])
@login_required
def add_task():

    task_name = request.form.get("task_name", "").strip()
    user_id = session["user_id"]

    if not task_name:
        flash("Task name cannot be empty!", "error")
        return redirect(url_for("home"))

    if db_add_task(user_id, task_name):
        flash("Task added successfully!", "success")

    else:
        flash("This task already exists!", "error")

    return redirect(url_for("home"))


# Complete a task
@app.route("/complete/<int:task_id>", methods=["POST"])
@login_required
def complete_task(task_id):

    user_id = session["user_id"]

    result = db_complete_task(user_id, task_id)

    if result == "success":
        flash("Task completed successfully!", "success")

    elif result == "already_completed":
        flash("Task is already completed!", "error")

    else:
        flash("Invalid task!", "error")

    return redirect(url_for("home"))


# Delete a task
@app.route("/delete/<int:task_id>", methods=["POST"])
@login_required
def delete_task(task_id):

    user_id = session["user_id"]

    if db_delete_task(user_id, task_id):
        flash("Task deleted successfully!", "success")

    else:
        flash("Invalid task!", "error")

    return redirect(url_for("home"))


# Display task summary
@app.route("/summary")
@login_required
def task_summary():

    user_id = session["user_id"]

    tasks = get_tasks(user_id)
    total, completed, pending = get_summary(user_id)

    return render_template(
        "index.html",
        tasks=tasks,
        total=total,
        completed=completed,
        pending=pending
    )


if __name__ == "__main__":
    app.run(debug=True)
