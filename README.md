# Cyber-Security-Base-Exercise-App

# Installation and Startup Guide

## 1. Clone the repository

```bash
git clone git@github.com:MildMunshin/Cyber-Security-Base-Exercise-App.git
```

```bash
cd Cyber-Security-Base-Exercise-App
```

## 2. Create and activate a virtual environment

```bash
python3 -m venv venv
```

```bash
source venv/bin/activate
```

## 3. Install dependencies

```bash
python3 -m pip install django "selenium<4" "urllib3<2" beautifulsoup4 requests django-extensions Werkzeug pyOpenSSL
```

## 4. Set up the database

```bash
cd mysite
```

```bash
python3 manage.py migrate
```

## 5. Create test users

```bash
python3 manage.py shell
```

```python
from django.contrib.auth.models import User

User.objects.create_user(username="alice", password="redqueen")
User.objects.create_user(username="bob", password="squarepants")
```

```python
exit()
```

## 6. Start the development server

```bash
python3 manage.py runserver
```

Open the application in your browser:

[http://localhost:8000/](http://localhost:8000/)

Log in using one of the test accounts created in the previous step.
