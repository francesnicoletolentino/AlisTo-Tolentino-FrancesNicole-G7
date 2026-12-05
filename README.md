# AlisTo
### Web-Based Student Safety Alert and Emergency Contact Management System

## Live Application

**Website:** https://alisto-tolentino-francesnicole-g7.onrender.com

**GitHub Repository:** https://github.com/francesnicoletolentino/AlisTo-Tolentino-FrancesNicole-G7

## Project Overview

AlisTo is a web-based student safety system designed to help students create and monitor emergency alerts. It also allows administrators to monitor submitted SOS alerts and manage their response status.

The system provides account authentication, role-based access, student profile management, emergency contact management, and SOS alert management.

## Software Requirements Specification

The Software Requirements Specification (SRS) document describes the system's requirements, features, user roles, and constraints.

[View the AlisTo SRS](docs/AlistTo_SRS.pdf)

## Technologies Used

- Python
- Django 5.2.19
- PostgreSQL
- HTML and CSS
- Django Templates
- psycopg
- python-dotenv
- Gunicorn
- Render
- Supabase

## Features

### Account Management
- Student and administrator login.
- Logout functionality.
- Password hashing through Django authentication.
- Role-based dashboard access.

### Student Features
- Access a student dashboard.
- Manage student profile information.
- Manage emergency contacts.
- Create SOS alerts.
- View personal SOS alert records.
- Cancel pending SOS alerts.

### Administrator Features
- Access an administrator dashboard.
- View and monitor all submitted SOS alerts.
- Update alert statuses.
- Access emergency records and system reports.

## SOS Alert Statuses

- Pending
- Acknowledged
- Responding
- Resolved
- Cancelled

## User Roles

### Student
- Accesses student-specific pages.
- Manages personal profile and emergency contacts.
- Creates and views personal SOS alerts.
- Can only cancel their own pending SOS alerts.

### Administrator
- Accesses administrator-specific pages.
- Monitors all student SOS alerts.
- Updates alert statuses.
- Reviews emergency records and reports.

## Project Structure

```text
AlisTo/
│
├── accounts/
├── students/
├── contacts/
├── alerts/
├── config/
├── docs/
│   └── AlistTo_SRS.pdf
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/francesnicoletolentino/AlisTo-Tolentino-FrancesNicole-G7.git
cd AlisTo-Tolentino-FrancesNicole-G7
```

### 2. Create and Activate a Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database through pgAdmin or the PostgreSQL command line.

For a local setup, you may name the database:

```text
alisto_db
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your own PostgreSQL credentials:

```env
DB_NAME=alisto_db
DB_USER=postgres
DB_PASSWORD=your_postgresql_password
DB_HOST=localhost
DB_PORT=5432
```

Do not upload or commit your `.env` file to GitHub.

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Create an Administrator Account

```bash
python manage.py createsuperuser
```

Follow the prompts to create your administrator account.

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

## Running Automated Tests

To run the Django automated tests:

```bash
python manage.py test
```

The tests cover:

- Account management.
- Student profile validation.
- Emergency contact ownership.
- SOS alert form validation.
- Student alert creation and privacy.
- Administrator access and status updates.
- Alert cancellation rules.

## Database

AlisTo uses PostgreSQL as its database.

The main data models include:

- **User:** Stores account information and user roles.
- **StudentProfile:** Stores student profile information.
- **EmergencyContact:** Stores student emergency contact details.
- **SOSAlert:** Stores SOS alert records, descriptions, locations, statuses, and timestamps.

The deployed application uses a hosted PostgreSQL database through Supabase.

## Security and Access Control

- User passwords are handled through Django's authentication system.
- Login is required to access protected pages.
- Role-based restrictions separate student and administrator access.
- Students can only access their own SOS alert records.
- Administrators can monitor and update all SOS alerts.
- Environment variables store database credentials outside the source code.
- CSRF protection is used for form submissions.
- Server-side validation checks submitted information.

## Deployment

The application is deployed using Render and uses Supabase for its hosted PostgreSQL database.

**Live URL:** https://alisto-tolentino-francesnicole-g7.onrender.com

Production configuration includes:

- Django production settings.
- `DEBUG=False`.
- Environment-based configuration for sensitive values.
- Gunicorn as the application server.
- Static file collection through Django.
- HTTPS access through the deployed website.

## Test Accounts

Test accounts are available for checking the student and administrator features.

For security, test passwords should be provided separately and should not be published in this repository.

## Project Repository

GitHub: https://github.com/francesnicoletolentino/AlisTo-Tolentino-FrancesNicole-G7