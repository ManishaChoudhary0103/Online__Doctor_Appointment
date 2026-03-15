# Online Doctor Appointment System

A comprehensive Full-Stack Python web application allowing patients to find doctors, book appointments, and manage them via a personal dashboard.

## Features

- **Patient Registration & Login:** Secure authentication with password hashing.
- **Find Doctors:** Search and view doctor availability and profiles.
- **Appointment Booking:** Seamlessly book time slots with doctors.
- **Patient Dashboard:** Track past and upcoming appointments. Cancel appointments effortlessly.
- **Admin Panel:** Complete management system (add/edit/delete doctors, view complete appointment histories).
- **RESTful APIs:** Complete API endpoints for doctors, appointments, and registration.

## Tech Stack

- **Backend:** Python, Flask, Flask-SQLAlchemy, Flask-Login
- **Frontend:** HTML5, CSS3, JavaScript, Bootstrap 5
- **Database:** SQLite (Auto-generated on start)

## How to Run

1. Ensure you have Python installed.
2. The virtual environment setup is recommended. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python app.py
   ```
4. Access the web interface at: `http://127.0.0.1:5000`

### Admin Access
During registration, tick the **"Register as Admin"** checkbox. This grants you access to the Admin Dashboard to manage doctors and appointments globally.
