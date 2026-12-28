# Connectly – Social Media Platform

**Connect. Share. Engage.**

Connectly is a Django-based social media web application developed as part of the CodeAlpha internship program. It allows users to create profiles, share posts, interact with other users and build connections.

## Features

- User registration, login and logout
- User profiles with profile picture and bio
- Create, edit and delete posts
- Upload images with posts
- Like and unlike posts
- Comment on posts
- Follow and unfollow users
- Explore and search users
- Dark mode and light mode

## Technologies Used

- Python
- Django
- SQLite
- HTML5
- CSS3
- JavaScript

## Project Structure

- `config/` – Django project configuration
- `social/` – Application logic, models and views
- `templates/` – HTML templates
- `static/` – CSS and JavaScript files
- `manage.py` – Django management utility

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/Keerthika-172521/codealpha_tasks.git
```

2. Navigate to the project:

```bash
cd codealpha_tasks/Task2_Connectly
```

3. Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Apply database migrations:

```bash
python manage.py migrate
```

6. Start the development server:

```bash
python manage.py runserver
```

7. Open `http://127.0.0.1:8000/` in your browser.

## Project Purpose

This project demonstrates the implementation of a basic social media platform using Django, with user authentication, content management and social interaction features.

**Developed as part of the CodeAlpha Internship Program.**