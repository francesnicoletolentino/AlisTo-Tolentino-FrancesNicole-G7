AlisTo
Web-Based Student Safety Alert and Emergency Contact Management System

Overview
AlisTo is a web-based student safety system designed to help students create and monitor emergency alerts. It also allows administrators to monitor submitted SOS alerts and manage their response status.

The system provides account authentication, role-based access, student profile management, and SOS alert management.

Technologies Used
- Python
- Django 5.2.19
- PostgreSQL
- HTML and CSS
- Django Templates
- psycopg
- python-dotenv

Features
Account Management
- Student and administrator registration and login.
- Logout functionality.
- Password hashing through Django authentication.
- Role-based dashboard access.

Student Features
- Access a student dashboard.
- Manage student profile information.
- Create SOS alerts.
- View personal SOS alert records.
- Cancel pending SOS alerts.

Administrator Features
- Access an administrator dashboard.
- View and monitor all submitted SOS alerts.
- Update alert statuses.

SOS Alert Statuses
- Pending
- Acknowledged
- Responding
- Resolved
- Cancelled

User Roles
Student
- Accesses student-specific pages.
- Creates and views personal SOS alerts.
- Can only cancel their own pending SOS alerts.

Administrator
- Accesses administrator-specific pages.
- Monitors all student SOS alerts.
- Updates alert statuses.

Project Structure
```text
AlisTo/
│
├── accounts/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── students/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── contacts/
│   └── models.py
│
├── alerts/
│   ├── migrations/
│   ├── templates/
│   │   └── alerts/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── config/
│   ├── settings.py
│   └── urls.py
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

    Installation and Setup

1. Clone the Repository
```bash
git clone https://github.com/francesnicoletolentino/AlisTo-Tolentino-FrancesNicole-G7.git
cd AlisTo-Tolentino-FrancesNicole-G7
```

2. Create and Activate a Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install Dependencies

```bash
pip install -r requirements.txt
```

4. Create the PostgreSQL Database
Open PostgreSQL through pgAdmin or the PostgreSQL command line.
Create a database named:

```text
alisto_db
```

5. Configure Environment Variables
Create a `.env` file in the project root directory.
Add the following variables using your own PostgreSQL credentials:

```env
DB_NAME=alisto_db
DB_USER=postgres
DB_PASSWORD=your_postgresql_password
DB_HOST=localhost
DB_PORT=5432
```

Do not upload or commit the `.env` file to GitHub.

6. Apply Database Migrations
```bash
python manage.py migrate
```

7. Create an Administrator Account

```bash
python manage.py createsuperuser
```

Follow the prompts to create your administrator account.

8. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

Running Automated Tests

To run the SOS Alert Management tests:

```bash
python manage.py test alerts
```

The tests cover:
- SOS alert form validation.
- Emergency contact ownership.
- Student alert creation and privacy.
- Administrator access and status updates.
- Student access restrictions.
- Alert cancellation rules.

Database

AlisTo uses PostgreSQL as its database.

The main data models include:
- User: Stores account information and user roles.
- StudentProfile: Stores student profile information.
- EmergencyContact: Stores student emergency contact details.
- SOSAlert: Stores SOS alert records, descriptions, locations, statuses, and timestamps.

Security and Access Control
- User passwords are handled through Django's authentication system.
- Login is required to access protected pages.
- Role-based restrictions separate student and administrator access.
- Students can only access their own SOS alert records.
- Administrators can monitor and update all SOS alerts.
- Environment variables store database credentials outside the source code.

Project Repository
GitHub: https://github.com/francesnicoletolentino/AlisTo-Tolentino-FrancesNicole-G7.git