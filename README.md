# Student Task Manager

A beginner-friendly web application built using **Python, Flask, and SQLite** that helps students manage their daily tasks through a personal dashboard.

The application supports multiple users, allowing each user to register, log in, and manage their own private tasks.

## Features


- **User Registration:** Create a new account using a username and password.
- **User Login & Logout:** Secure authentication with session management.
- **Password Hashing:** Passwords are stored securely as hashes.
- **Personal Dashboard:** Each user gets their own dashboard.
- **Add Tasks:** Create new tasks easily.
- **View Tasks:** Display personal tasks.
- **Complete Tasks:** Mark pending tasks as completed.
- **Delete Tasks:** Delete tasks with confirmation.
- **Duplicate Prevention:** Prevent duplicate task names for the same user.
- **Task Summary:** View total, completed, and pending tasks.
- **Data Persistence:** Store user accounts and tasks using SQLite.
- ## Application Screenshot

![Student Task Manager Dashboard](screenshots/Screenshot%20(22).png)

### Login Page

![Student Task Manager Login](screenshots/Screenshot%20(23).png)

### Registration Page

![Student Task Manager Registration](screenshots/Screenshot%20(27).png)

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Git & GitHub

## Project Structure

```text
student_task_manager/
│
├── app.py
├── database.py
├── task_manager.py
├── tasks.json
├── tasks.db
├── .env
├── .gitignore
├── README.md
│
├── templates/
│   ├── index.html
│   ├── login.html
│   └── register.html
│
└── static/
    └── style.css
```

Note: `tasks.db` and `.env` are generated or maintained locally and should not be uploaded to GitHub.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/vaishnavi-dev-bit/student-task-manager.git
```

### 2. Navigate to the project folder

```bash
cd student-task-manager
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install flask python-dotenv
```

### 6. Configure the secret key

Generate a random key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Create a `.env` file in the project folder:

```env
SECRET_KEY=your_generated_secret_key
```

Replace the placeholder with your generated key.

### 7. Run the application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

Register an account to get started.

## What I Learned

- Building web applications using Flask.
- Connecting Python applications with SQLite databases.
- Implementing user registration and authentication.
- Password hashing and session management.
- Working with HTML templates and CSS.
- Handling database operations using SQL.
- Using Git and GitHub for version control.

## Future Improvements

- Password reset functionality.
- Email verification.
- Improved dashboard design.
- Additional task management features.

---

**Developed as a learning project to improve my Python, backend development, and database management skills.**
