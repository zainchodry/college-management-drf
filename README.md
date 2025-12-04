# College Management System (Django REST Framework)

## Overview

This project is a **College Management System** built using **Django
REST Framework**, consisting of **two user roles**:

-   **Teacher**
-   **Student**

Teachers can create courses, view applications, and approve/reject
students.\
Students can apply for courses and view application statuses.

------------------------------------------------------------------------

## Features

### 🔐 Authentication (Accounts App)

-   User Registration (with role: teacher/student)
-   Login (JWT recommended)
-   Profile fields for role selection
-   Secure login/logout
-   DRF permissions based on roles

------------------------------------------------------------------------

### 📚 Courses App

#### Teacher Features

-   Create courses
-   Set course details (title, description, seats)
-   View student applications for each course
-   Approve/reject student applications

#### Student Features

-   View all available courses
-   Apply to a course
-   Check application status

------------------------------------------------------------------------

## Project Structure

    project/
    │
    ├── accounts/
    │   ├── models.py
    │   ├── views.py
    │   ├── serializers.py
    │   ├── urls.py
    │   ├── permissions.py
    │   └── admin.py
    │
    ├── courses/
    │   ├── models.py
    │   ├── views.py
    │   ├── serializers.py
    │   ├── urls.py
    │   ├── permissions.py
    │   └── admin.py
    │
    ├── project/
    │   ├── settings.py
    │   ├── urls.py
    │   └── wsgi.py
    │
    └── manage.py

------------------------------------------------------------------------

## Installation Guide

### 1️⃣ Clone the repo

    git clone https://github.com/zainchodry/college-management-drf.git
    cd college-management-drf

### 2️⃣ Create Virtual Environment

    python -m venv venv
    source venv/bin/activate   # Linux/macOS
    venv\Scriptsctivate      # Windows

### 3️⃣ Install Requirements

    pip install -r requirements.txt

### 4️⃣ Run Migrations

    python manage.py migrate

### 5️⃣ Create Superuser

    python manage.py createsuperuser

### 6️⃣ Run the Server

    python manage.py runserver

------------------------------------------------------------------------

## API Documentation

### 🔹 AUTH (Accounts App)

  Method   Endpoint                    Role   Description
  -------- --------------------------- ------ ---------------
  POST     `/api/accounts/register/`   All    Register user
  POST     `/api/accounts/login/`      All    Login
  GET      `/api/accounts/me/`         All    User profile

------------------------------------------------------------------------

### 🔹 COURSES (Courses App)

  -----------------------------------------------------------------------------------------------
  Method          Endpoint                                   Role        Description
  --------------- ------------------------------------------ ----------- ------------------------
  POST            `/api/courses/create/`                     Teacher     Create course

  GET             `/api/courses/all/`                        All         List courses

  POST            `/api/courses/<id>/apply/`                 Student     Apply to a course

  GET             `/api/courses/<id>/applications/`          Teacher     View applications

  PATCH           `/api/courses/applications/<id>/update/`   Teacher     Approve or reject
  -----------------------------------------------------------------------------------------------

------------------------------------------------------------------------

## Example JSON Requests

### Register User

    POST /api/accounts/register/

    {
      "username": "john",
      "password": "12345",
      "role": "student"
    }

### Create Course (Teacher Only)

    POST /api/courses/create/

    {
      "title": "Django Basics",
      "description": "Learn Django from scratch",
      "seats": 40
    }

### Apply to Course (Student Only)

    POST /api/courses/3/apply/

### Approve Application

    PATCH /api/courses/applications/2/update/

    {
      "status": "approved"
    }

------------------------------------------------------------------------

## Technologies Used

-   Python 3+
-   Django 4.x
-   Django REST Framework
-   JWT Authentication
-   SQLite / PostgreSQL

------------------------------------------------------------------------

## Future Improvements

-   Attendance Module\
-   Assignment Upload System\
-   Exam Results\
-   Notifications\
-   Teacher Dashboard & Student Dashboard

------------------------------------------------------------------------

## Author

**Your Name**\
Zain Razzaq