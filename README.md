
# Student Task Manager

A simple task management web application built using Python, Flask, and SQLite.

This project helps users organize their tasks by adding, viewing, completing, and deleting them through a web interface.

## Features

- Add new tasks
- View all tasks
- Mark tasks as completed
- Delete tasks with confirmation
- Prevent duplicate tasks
- Display success and error messages
- View task summary (total, completed, and pending tasks)
- Store tasks using an SQLite database

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Git and GitHub

## Project Structure

student_task_manager/
- app.py
- database.py
- task_manager.py
- tasks.json
- tasks.db (created automatically)
- templates/
  - index.html
- static/
  - style.css

## Installation and Setup

1. Clone the repository:

   git clone https://github.com/vaishnavi-dev-bit/student-task-manager.git

2. Navigate to the project folder:

   cd student-task-manager

3. Create a virtual environment:

   python -m venv venv

4. Activate the virtual environment:

   Windows:
   venv\Scripts\activate

5. Install Flask:

   pip install flask

6. Run the application:

   python app.py

7. Open your browser and visit:

   http://127.0.0.1:5000

## What I Learned

- Building a web application using Flask
- Working with SQLite databases
- Performing CRUD operations
- Handling form submissions and validation
- Using Git and GitHub for version control

## Future Improvements

This project was developed as a learning project and may be improved with additional features in the future.
