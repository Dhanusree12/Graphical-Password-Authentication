# 🔐 Graphical Password Authentication

A Django-based web application that provides a secure graphical password authentication system. Instead of using traditional text-based passwords, users can authenticate by selecting a sequence of images.

## 🌐 Live Demo

👉 [Visit the Graphical Password Authentication Website]  [http://127.0.0.1:8000/]

## 📌 About the Project

Graphical Password Authentication is a web-based authentication system developed using Django.

The system allows users to register and log in using a graphical password. During registration, users select images as their password, and the selected sequence is used for authentication during login.

## ✨ Features

- 🔐 Graphical password-based authentication
- 🖼️ Image-based password selection
- 👤 User registration and login
- 🔄 Password reset functionality
- 📧 Email-based password reset
- 🗄️ SQLite database
- 🎨 Simple and user-friendly interface
- 🔒 Secure password authentication approach

## 🛠️ Technologies Used

- **Python**
- **Django**
- **OpenCV**
- **NumPy**
- **SQLite**
- **HTML**
- **CSS**
- **JavaScript**

## 📂 Project Structure

```text
GraphicalPassword/
│
├── graphical_pwd_auth/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── home/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── migrations/
│
├── static/
│   └── images/
│       └── pwd/
│
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── pwd.html
│   └── reset.html
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
