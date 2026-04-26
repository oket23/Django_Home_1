# Django Basics - Web Frameworks Project

A foundational web application demonstrating the core concepts of the Django framework. This project was created as a practical assignment to learn project initialization, URL routing, and functional views.

## Problem Statement
The goal of this project is to implement a basic web server with three distinct functionalities via separate endpoints:
1. **Current Time:** Displaying the server's current date and time.
2. **Multiplication Table:** Generating and displaying a dynamically styled 10x10 multiplication table.
3. **Programmer's Day:** Calculating and showing the exact date of "Programmer's Day" (the 256th day of the current year).

## Technology Stack
- **Backend:** Python, Django 6.0+
- **Frontend:** HTML5, Inline CSS
- **Server:** Django Development Server

## Architecture Overview
The application utilizes Django's MVT (Model-View-Template) architecture, currently focusing on URL dispatching and Views:
1. **Routing (`urls.py`)**: The project's root URL configuration includes the app-level routes, keeping the structure modular.
2. **Views (`views.py`)**: Functional views handle the core business logic (e.g., date calculations via `datetime` and `timedelta`) and return `HttpResponse` objects containing the generated HTML.
3. **Application Structure**: A dedicated Django app (`myapp`) encapsulates the logic, separated from the main project configuration (`myproject`).

## Project Structure
```text
.
├── myapp/                # Main application containing the logic
│   ├── urls.py           # App-level routing
│   └── views.py          # Functional views (time, table, programmer's day endpoints)
├── myproject/            # Django project configuration
│   ├── settings.py       # Global configuration (registered apps, middleware)
│   └── urls.py           # Root URL routing
├── .gitignore            # Git exclusion rules
├── manage.py             # Django project management script
└── README.md             # Project documentation
```

## How to Run Locally

1. Clone the repository:
   ```bash
   git clone <your-repository-url>
   cd <repository-folder>
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # For Windows:
   venv\Scripts\activate
   # For Linux/macOS:
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install django
   ```

4. Start the local development server:
   ```bash
   python manage.py runserver
   ```

5. Open your browser and navigate to the following endpoints:
   - `http://127.0.0.1:8000/time/`
   - `http://127.0.0.1:8000/table/`
   - `http://127.0.0.1:8000/programmer/`
