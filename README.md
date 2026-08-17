# 🎓 Student Management System

A simple and responsive **Student Management System** built using **Python, Django, HTML, and CSS**.

This project allows users to add, view, edit, and delete student information.

---

## 🚀 Features

- ➕ Add Student
- 👀 View All Students
- ✏️ Edit Student
- 🗑️ Delete Student
- ✅ Form validation
- ❌ Error message handling
- 📱 Responsive design
- 🎨 Modern CSS UI
- 🔐 Django CSRF protection
- 🗃️ Database integration

---

## 🛠️ Technologies Used

- Python
- Django
- HTML5
- CSS3
- SQLite
- Git
- GitHub

---

## 📂 Project Structure

```text
student_management/
│
├── manage.py
│
├── student_management/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── students/
│   ├── migrations/
│   ├── templates/
│   │   ├── student_list.html
│   │   ├── add_student.html
│   │   └── edit_student.html
│   │
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
└── db.sqlite3
