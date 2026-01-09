Faculty Student Directory
This is a DBMS mini project designed to act as a digital directory for managing student information across different university departments. The project focuses on implementing CRUD operations to handle data efficiently within a relational database system.

Project Description
The Faculty Student Directory allows staff members to maintain an organized record of students. It is built using Python Flask for the backend and MySQL for storage. The system helps solve the problem of manual record-keeping by providing a centralized dashboard where data can be added, viewed, or removed instantly.

Main Features
Secured login system for faculty access only.

Centralized dashboard showing student names, emails, and their assigned sectors.

A search feature that uses SQL LIKE commands to filter through the directory quickly.

Sidebar navigation to view students by specific departments like Computer, Mechanical, or Electronics.

Ability to enroll new students into the directory via a pop-up form.

Option to delete student records when they are no longer needed.

Technical Details
The system follows a relational database model. The data is normalized into three main tables: users, students, and departments. By using a JOIN query in the backend, the application displays the department name instead of just a numeric ID, making the interface more user-friendly. The frontend uses a dark obsidian theme for better visual clarity during administrative use.

Installation and Setup
Open XAMPP and ensure Apache and MySQL are running.

Create a database named university_db in your phpMyAdmin panel.

Import the SQL file to set up the necessary table structures.

Install the required Python packages: flask and mysql-connector-python.

Launch the application by running python app.py in your command prompt.

Open your browser and navigate to http://127.0.0.1:5000/ to access the directory.

Future Scope
I plan to improve this directory by adding an edit feature to update existing student details. I also intend to implement password hashing for the login system to protect user credentials. Adding a feature to export the student directory into an Excel or PDF format would also be a valuable addition for administrative reporting.

To push this to GitHub:
Copy the text above.

Open your README.md file and replace everything with this new text.

In your terminal, run:

git add README.md
git commit -m "Updated project name to Faculty Student Directory"
git push origin main
