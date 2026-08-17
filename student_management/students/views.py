from django.shortcuts import render, redirect
from django.http import HttpRequest
import re

students = [
    {
        "id": 1,
        "name": "Rahul",
        "email": "rahul@gmail.com",
        "phone": "9876543210",
        "age": "20"
    },
    {
        "id": 2,
        "name": "Priya",
        "email": "priya@gmail.com",
        "phone": "9876543211",
        "age": "21"
    },
    {
        "id": 3,
        "name": "Amit",
        "email": "amit@gmail.com",
        "phone": "9876543212",
        "age": "19"
    }
]


def validate_student(name, email, phone, age):

    errors = {}

    name_pattern = r"^[A-Za-z ]{2,50}$"

    email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

    phone_pattern = r"^[6-9]\d{9}$"

    age_pattern = r"^(1[0-9]|[2-9][0-9])$"

    if not re.fullmatch(name_pattern, name):
        errors["name"] = "Name should contain only letters and spaces."

    if not re.fullmatch(email_pattern, email):
        errors["email"] = "Enter a valid email address."

    if not re.fullmatch(phone_pattern, phone):
        errors["phone"] = "Enter a valid 10-digit phone number."

    if not re.fullmatch(age_pattern, age):
        errors["age"] = "Age must be between 10 and 99."

    return errors

def student_list(request: HttpRequest):

    context = {
        "students": students
    }

    return render(
        request,
        "home/student_list.html",
        context
    )

def add_student(request: HttpRequest):

    if request.method == "POST":

        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        age = request.POST.get("age", "").strip()

        errors = validate_student(
            name,
            email,
            phone,
            age
        )

        if not errors:

            if students:
                new_id = max(student["id"] for student in students) + 1
            else:
                new_id = 1

            students.append({
                "id": new_id,
                "name": name,
                "email": email,
                "phone": phone,
                "age": age
            })

            return redirect("student_list")

        context = {
            "errors": errors,
            "name": name,
            "email": email,
            "phone": phone,
            "age": age
        }

        return render(
            request,
            "home/student_form.html",
            context
        )

    return render(
        request,
        "home/student_form.html"
    )

def edit_student(request: HttpRequest, id):

    student = None

    for item in students:
        if item["id"] == id:
            student = item
            break

    if student is None:
        return redirect("student_list")

    if request.method == "POST":

        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        age = request.POST.get("age", "").strip()

        errors = validate_student(
            name,
            email,
            phone,
            age
        )

        if not errors:

            student["name"] = name
            student["email"] = email
            student["phone"] = phone
            student["age"] = age

            return redirect("student_list")

        context = {
            "student": student,
            "errors": errors,
            "name": name,
            "email": email,
            "phone": phone,
            "age": age
        }

        return render(
            request,
            "home/student_edit.html",
            context
        )

    context = {
        "student": student
    }

    return render(
        request,
        "home/student_edit.html",
        context
    )

def delete_student(request: HttpRequest, id):

    global students

    students = [
        student
        for student in students
        if student["id"] != id
    ]

    return redirect("student_list")