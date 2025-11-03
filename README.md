# Clinical-Records-Management-System
The system manages patient details, doctor appointments, and medical reports in a centralized, secure platform. It was built to simplify data handling for clinics and hospitals, reducing manual paperwork and improving data accessibility

Project Vision

In emergency situations, quick and accurate access to a patient's medical history can be life-saving. LiveDoc is a web-based Electronic Health Record (EHR) system designed to solve this problem by leveraging QR Code technology for instant, secure retrieval of critical patient data.
This application allows users (or medical professionals) to register, manage comprehensive clinical history (allergies, medical problems, etc.), and generate a unique, link-based QR code that grants immediate access to their profile and dashboard.


✨ Core Functionality & Features

* 🔐 Secure User Authentication: Complete system for user registration (signup.html) with OTP verification via email to ensure account security.
* 🔗 QR Code Generation: Generates a unique, personalized QR code for each patient, containing a secure link to their clinical profile (qr_display.html).
* 📷 QR Code Scanning: Allows medical staff or authorized users to scan a patient's QR code (via the /scanqr route) to instantly access their data.
* 📝 Comprehensive Clinical Data Entry: Dedicated forms for logging and tracking:
    * Patient Demographics
    * Allergies (Food/Drug)
    * Medical Problems/History
* 📊 Interactive Dashboard: Displays an organized view of the patient's key stats (e.g., BP Levels, Sugar Levels), clinical history summaries, and profile information (dashboard.html).
* ☎️ Integrated Communication: Uses a Twilio client for potential SMS alerts (or similar features) and SMTP for email communications.


💻 Tech Stack & Dependencies

Category	Component	Files Used	Description
Backend	Flask (Python)	app.py	Handles all routing, API endpoints, form submissions, and database interactions.
Database	SQLite	database.py, Details.db, History.db	Dual database architecture for separation of user authentication and clinical history.
Security	qrcode, smtplib, twilio	app.py	Generates QR codes, sends OTP for email verification, and handles SMS communication.
UI/UX	HTML/CSS/JS	home.html, dashboard.html, etc.	Templated front-end with responsive design for medical-themed appearance.
Media Handling	PIL, cv2, base64	app.py	Used for processing image files (profile photos, medical reports) and base64 encoding for display.

⚙️ Local Setup and Installation

Follow these steps to get the LiveDoc system running on your local machine.

1. Prerequisites

Ensure you have Python 3.x and pip installed.

2. Clone the Repository

git clone

3. Install Dependencies

Due to the use of modules like qrcode, Pillow, cv2 (likely opencv-python), and database drivers, you will need a comprehensive requirements file.

# Assuming a requirements.txt file exists listing all dependencies:
pip install -r requirements.txt

4. Initialize the Databases

The application uses two SQLite databases. Run the following command (which often calls the initialize_database function in database.py) to ensure all necessary tables (details, Patient, Allergies, MedicalProblems, Pregnancy) are created:
Bash

# This function is likely called at the start of app.py or in a separate script.
python database.py
# If not, ensure the initialize_database function is manually triggered.

5. Configuration (Important)

Update the following global variables in app.py with your credentials:
Variable	File	Purpose
hosts	app.py	Change to your local IP or 127.0.0.1:5000 for development.
account_sid, auth_token, num	app.py	Your Twilio credentials for SMS functionality.
app.secret_key	app.py	Change this to a unique, highly secure string for session management.
6. Run the Application

Start the Flask development server:
Bash

python app.py
The application will be available at the IP/port specified by the Flask server (default: http://127.0.0.1:5000/).
