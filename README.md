# Team Availability Tracker

## Project Description
The Team Availability Tracker is a web application used to check the availability of team members. It allows users to view team members, update their availability status, and see the total number of available members.

## Features
- Display team members with their names and roles.
- Show availability status using green and grey cards.
- Update availability using checkboxes.
- Display the total available members.
- Save availability changes.
- Responsive design for desktop and mobile devices.

## Technologies Used
- Python
- Flask
- HTML
- CSS
- JavaScript
- JSON

## Project Structure
```text
starter/
├── app.py
├── members.json
├── requirements.txt
├── templates/
│   └── index.html
└── README.md
```

## Installation and Setup

### Step 1: Install Python
Install Python on your system.

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
python app.py
```

### Step 4: Open in Browser
Visit:
```text
http://127.0.0.1:5000
```

## API Endpoints
- GET `/members` - Retrieve all team members.
- PATCH `/members/<id>` - Update the availability of a team member.

## Output
The application displays team member cards with availability status and the total available member count.

## Project Purpose
This project helps teams manage and monitor member availability easily.

## Author
B.Tech Computer Science and Engineering Student
