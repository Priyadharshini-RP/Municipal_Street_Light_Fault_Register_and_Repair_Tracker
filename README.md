# Municipal_Street_Light_Fault_Register_and_Repair_Tracker
#  Street Light Fault Management System

 **Project Demo Video:**
**Google Drive Link:** https://drive.google.com/file/d/1tttvJ8T7fTGwce7wnF9e5Xg6tePpPxIo/view?usp=sharing

---

# Problem Statement

Municipal offices currently record street light complaints manually, making it difficult to track repair progress and identify frequently affected areas. This project provides a digital system to register, update, search, and monitor street light faults efficiently.

---

# Objective

To develop a web-based application that records street light fault reports, stores them in a database, allows users to update fault information, and helps monitor the repair status through a simple dashboard.

---

# Technologies Used

* **Frontend:** HTML5, CSS3, JavaScript
* **Backend:** Python Flask
* **Database:** SQLite
* **IDE:** Visual Studio Code

---

# Project Structure

```text
Street-Light-Fault-Management-System/
│── app.py
│── data.db
│── index.html
│── style.css
│── script.js
└── README.md
```

---

# Features

* View all street light fault records
* Add new fault records
* Update existing fault records
* Search records by street name
* Filter records by status (All, Pending, Fixed)
* Display total number of records
* Responsive user interface
* SQLite database integration
* Dynamic data loading using Fetch API

---

# Field Description

| Field      | Description                                                       |
| ---------- | ----------------------------------------------------------------- |
| ID         | Automatically generated unique record ID                          |
| Pole ID    | Unique identification number of the street light pole             |
| Ward       | Municipal ward where the street light is located                  |
| Street     | Name of the street where the fault occurred                       |
| Fault Type | Type of fault (Bulb Fuse, Wire Damage, Pole Damage, Switch Fault) |
| Status     | Current repair status (Pending or Fixed)                          |

---

# Database

The application uses an **SQLite** database (`data.db`) to store all street light fault records permanently.

---

# Derived Value

The application automatically calculates and displays:

**Total Records**

Whenever a new fault is added or an existing record is updated, the total number of records displayed on the dashboard is refreshed automatically.

---

# How to Run the Application

### Step 1

Clone the repository.

```bash
git clone https://github.com/your-username/Street-Light-Fault-Management-System.git
```

### Step 2

Move into the project folder.

```bash
cd Street-Light-Fault-Management-System
```

### Step 3

Install Flask.

```bash
pip install flask
```

### Step 4

Run the application.

```bash
python app.py
```

### Step 5

Open your browser and visit:

```
http://127.0.0.1:5000/
```

---

# API Endpoints

| Method | Endpoint | Purpose                         |
| ------ | -------- | ------------------------------- |
| GET    | /        | Load the application            |
| GET    | /get     | Retrieve all records            |
| POST   | /add     | Add a new fault record          |
| POST   | /update  | Update an existing fault record |

---

# Testing

The application was tested using the following scenarios:

* Added a new fault record successfully.
* Updated an existing record.
* Searched records using the street name.
* Filtered records by Pending and Fixed status.
* Verified that newly added records were saved in the SQLite database.
* Confirmed that the total record count updates automatically after every change.

---

# Screenshots

Include the following screenshots in a folder named **screenshots**.

* Dashboard
* Add Record
* Search Function
* Filter Function
* Update Record

Example:

```text
screenshots/
├── dashboard.png
├── add-record.png
├── search.png
├── filter.png
└── update-record.png
```

---

# Future Enhancements

* Delete fault records
* Add reported date and repaired date
* User authentication
* Dashboard analytics
* Export reports to PDF or Excel
* Email/SMS notifications
* Advanced search and sorting

---

# Limitations

* Delete functionality is not implemented.
* Reported Date and Repaired Date fields are not included.
* Loading and error state handling can be enhanced.

---

# Author

**Priyadharshini RP**

B.E. Computer Science and Engineering

---

# License

This project was developed for educational purposes as part of the **SIH 2026 Internal Practical Assessment**.
