# 🏡 Havenly – Property Finder Web Application

## 📌 Project Overview

Havenly is a web-based property finder application designed to make finding rental and lease properties easier. It helps users explore residential properties based on locality, budget, property type, BHK configuration, and furnishing preferences.

The platform aims to provide a simple, user-friendly experience for people searching for apartments, independent houses, and PG accommodations.

The initial focus is on popular residential localities in Bengaluru, with plans to expand to other locations.

## 🎯 Project Objectives

- Develop a user-friendly property search platform.
- Help users discover rental and lease properties.
- Implement locality-based property filtering.
- Display important property information, including rent, deposit, area, and furnishing.
- Provide a platform for property owners to list their properties.
- Build a scalable backend using Python and Django.

## ✨ Features

### Current Frontend Features
- Property search interface.
- Locality-based search.
- Property listing cards.
- Budget and BHK filters.
- Property type and furnishing filters.
- Rent and lease options.
- Property sorting by price.
- Responsive user interface.
- Login and registration interface (demonstration only).

### Planned Backend Features
- Django-based backend.
- Django REST Framework API.
- Database integration.
- Dynamic property listings.
- User authentication.
- Property owner registration.
- Property listing management.
- PostgreSQL database integration.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| HTML5 | Webpage structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend functionality |
| Python | Backend development |
| Django | Backend framework |
| Django REST Framework | API development |
| SQLite | Initial database |
| PostgreSQL | Planned production database |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
Havenly/
│
├── index.html
│
└── backend/
    ├── manage.py
    ├── config/
    │   ├── settings.py
    │   ├── urls.py
    │   └── ...
    │
    └── properties/
        ├── models.py
        ├── views.py
        ├── serializers.py
        ├── urls.py
        └── admin.py
```

*The backend structure will be completed as development progresses.*

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project

```bash
cd Havenly
```

### 3. Open the Frontend

Open `index.html` in your browser or use the VS Code Live Server extension.

### 4. Set Up the Backend

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install django djangorestframework
```

Run database migrations:

```bash
python manage.py migrate
```

Start the development server:

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

*Backend setup instructions will be updated as the project develops.*

## 🔮 Future Enhancements

- Complete frontend and backend integration.
- User authentication and authorization.
- Property owner and tenant dashboards.
- Property image uploads.
- Google Maps or OpenStreetMap integration.
- Verified property listings.
- Advanced search and filtering.
- Contact owner functionality.
- Mobile application development.

## 🎓 Learning Outcomes

Through this project, I aim to gain practical experience in:

- Frontend web development.
- Python backend development.
- Django and REST API development.
- Database design and management.
- Full-stack application development.
- Git and GitHub version control.

## 👨‍💻 Developer

**R. Perarasu**

Aspiring Python Developer | Interested in Backend Development, Data Analytics and Cloud Technologies.

---

⭐ If you find this project interesting, feel free to explore the repository!
