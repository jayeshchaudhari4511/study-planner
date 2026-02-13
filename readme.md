

# 📘 Study Planner Application

## 📌 Project Overview

The **Study Planner Application** is a web-based productivity tool built using Django (Python framework).
It helps students organize their study schedule, manage tasks, set goals, and track their academic progress efficiently.

This project was developed as part of a course assignment under the Python stack.

---

## 🚀 Features

* ✅ User Authentication (Admin-based)
* ✅ Subject Creation & Management
* ✅ Task Creation with Deadlines
* ✅ Goal Setting
* ✅ Study Session Tracking
* ✅ Dashboard Analytics (Completed vs Pending Tasks)
* ✅ Django Admin Panel for Data Management

---

## 🛠️ Tech Stack

**Backend:** Django (Python)
**Frontend:** HTML5, CSS3, Bootstrap
**Database:** SQLite
**ORM:** Django ORM

---

## 🗄️ Database Entities

The application includes the following properly related models:

* User
* Subject
* Task
* Goal
* StudySession

Each task and goal is linked to a specific user, ensuring structured and organized data management.

---

## 📊 How It Works

1. Admin logs into the system.
2. Subjects are created (e.g., Mathematics, Physics).
3. Tasks are assigned with deadlines under subjects.
4. Goals are defined with target study hours.
5. Study sessions track time spent on tasks.
6. The dashboard analyzes:

   * Total completed tasks
   * Total pending tasks

---

## 📁 Project Structure

```
studyplanner/
│
├── manage.py
├── studyplanner/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── planner/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   ├── admin.py
│   └── templates/
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone <your-repository-link>
cd studyplanner
```

### 2️⃣ Install Dependencies

```bash
pip install django
```

### 3️⃣ Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4️⃣ Create Superuser

```bash
python manage.py createsuperuser
```

### 5️⃣ Run the Server

```bash
python manage.py runserver
```

Open in browser:

```
http://127.0.0.1:8000/
```

Admin Panel:

```
http://127.0.0.1:8000/admin/
```

---

## 🎯 Project Objective

The objective of this project is to provide students with a structured platform to:

* Plan study schedules
* Track deadlines
* Monitor productivity
* Improve time management

---

## 🔮 Future Improvements

* User registration & login system
* Reminder notifications
* Advanced analytics with charts
* Role-based access control
* Cloud deployment

---

## 👨‍💻 Developed By

Logic Looters Team