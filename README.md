# : Student Management System :

A web-based student record management application built with **Python**, **Flask**, and **MySQL**. The application provides a clean and professional form for adding student records to a MySQL database, with clear success and error messages shown directly on the page.

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-000000?logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-Database-4479A1?logo=mysql&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-Frontend-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-Styling-1572B6?logo=css3&logoColor=white)

---

## Tech Card :

| Category | Technology | Purpose |
|---|---|---|
| Programming Language | Python 3 | Core application logic and server-side processing |
| Web Framework | Flask | Handles web routes, form requests, and page rendering |
| Database | MySQL | Stores student records in a relational table |
| Database Connector | mysql-connector-python | Connects the Python application to the MySQL database |
| Frontend Markup | HTML5 | Structure of the user interface |
| Frontend Styling | CSS3 | Green colour theme and layout of the interface |
| Development Environment | Visual Studio Code | Code editing and running the application |

---

## Features :

- Web form for entering student details (name, age, fees, and location)
- Required-field validation before data is sent to the database
- Secure data insertion using parameterized SQL queries
- Success and error messages displayed on the same page
- Clean, professional green-themed user interface
- Database rules enforced for data consistency

---

## Project Structure :

```
student-management-system/
│
├── app.py
├── requirements.txt
├── README.md
│
└── docs/
    └── screenshots/
        ├── frontend-success.jpeg
        ├── database-structure.jpeg
        └── database-tables.jpeg
```

| File | Description |
|---|---|
| `app.py` | Main application file containing the Flask routes, database connection, and HTML interface |
| `requirements.txt` | List of Python packages required to run the project |
| `README.md` | Project documentation |
| `docs/screenshots/` | Screenshots of the application and database |

---

## Application Screenshots :

### Student Form with Success Message

<img width="1600" height="824" alt="Frontend" src="https://github.com/user-attachments/assets/617f3a4b-2f06-493d-be61-0f6373dd65a2" />


### Database Table Structure

<img width="803" height="968" alt="SQL_database1" src="https://github.com/user-attachments/assets/9b9dd87f-5103-4528-aaca-9fc0a34dab3c" />


### Database Tables and Stored Records

<img width="1196" height="833" alt="SQL_database2" src="https://github.com/user-attachments/assets/009deb98-82c7-4697-b3da-59aec32eea6a" />


---

## Prerequisites :
 
Before running the project, make sure the following are installed:

- Python 3.8 or later
- MySQL Server
- pip (Python package installer, included with Python)
- Visual Studio Code (recommended)

---

## Installation and Setup :

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/student-management-system.git
cd student-management-system
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment:

- **Windows:** `venv\Scripts\activate`
- **macOS / Linux:** `source venv/bin/activate`

### Step 3: Install the Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Create the Database and Table

Open MySQL Workbench or the MySQL command line and run the following SQL:

```sql
CREATE DATABASE IF NOT EXISTS studentdata;
USE studentdata;

CREATE TABLE IF NOT EXISTS student_anudip (
    std INT NOT NULL AUTO_INCREMENT,
    sname VARCHAR(22),
    sage INT,
    sfees INT,
    sLoc VARCHAR(222),
    PRIMARY KEY (std)
);
```

### Step 5: Configure the Database Connection

Open `app.py` and update the `DB_CONFIG` dictionary with your MySQL details:

```python
DB_CONFIG = {
    "user": "your_mysql_username",
    "password": "your_mysql_password",
    "host": "localhost",
    "database": "studentdata",
    "port": 3306,
}
```

### Step 6: Run the Application

```bash
python app.py
```

Open a web browser and go to:

```
http://127.0.0.1:5000
```

To stop the server, press `Ctrl + C` in the terminal.

---
 
## Usage :

1. Open the application in the browser at `http://127.0.0.1:5000`.
2. Enter the student's name, age, fees, and location.
3. Click **Save Student**.
4. A green message confirms that the record was saved. If there is a problem, a red message explains the error.

---

## How the Project Works :

The application follows a simple request and response process:

1. The user opens the home page, and the server displays the form.
2. The user fills in the form and clicks **Save Student**. The browser sends the data to the `/save` route.
3. The `save_student()` function reads the four form values and checks that none of them are empty.
4. The `get_connection()` function opens a connection to the MySQL database.
5. An `INSERT` statement adds the new record to the `student_anudip` table.
6. The changes are saved, and the same page is shown again with a success message.

---

## Methods and Functions Used :

This section explains the main functions and methods used in the project and why each one was chosen.

### Flask Functions :

| Function / Element | What It Does | Why It Is Used |
|---|---|---|
| `Flask(__name__)` | Creates the web application object | Flask is a lightweight framework that is easy to learn and suitable for small projects. |
| `@app.route("/")` | Connects a URL to a Python function | It tells Flask which function should run when a user visits a specific address. |
| `@app.route("/save", methods=["POST"])` | Connects the `/save` address to the save function and allows only form submissions | The POST method is the standard way to send form data that will be stored. |
| `request.form.get("name", "")` | Reads a value that the user typed in the form | It safely reads each field. If a field is missing, it returns an empty string instead of causing an error. |
| `.strip()` | Removes extra spaces from the beginning and end of text | It prevents values made only of spaces from being saved. |
| `render_template_string()` | Builds an HTML page from a text template and fills in values | It keeps the HTML and Python code in one file, which makes the project easier for beginners to understand. |
| `{% if message %}` | A template instruction that shows the message only when there is one | It displays the success or error message only when needed. |
| `app.run(debug=True)` | Starts the local web server | Debug mode shows detailed error messages and restarts the server automatically when the code changes. |
| `if __name__ == "__main__":` | Starts the server only when the file is run directly | It prevents the server from starting when this file is imported by another program. |

### MySQL Connector Functions

| Function / Method | What It Does | Why It Is Used |
|---|---|---|
| `mysql.connector.connect(**DB_CONFIG)` | Opens a connection to the MySQL database | It creates the link between the application and the database. The `**` symbol passes all settings from the dictionary at once. |
| `con.cursor()` | Creates a cursor, which is an object that runs SQL commands | It is the standard way to send SQL statements to the database. |
| `cur.execute(sql, values)` | Runs the SQL statement with the given values | Using `%s` placeholders keeps user input separate from the SQL command, which protects the database against SQL injection attacks. |
| `con.commit()` | Saves the changes permanently in the database | Without this step, the inserted data is not stored. |
| `cur.close()` and `con.close()` | Closes the cursor and the connection | It frees the resources used by the database connection. |
| `mysql.connector.Error` | Represents a database error | It allows the application to catch database problems and show a readable message instead of crashing. |

### Custom Functions

| Function | What It Does | Why It Is Used |
|---|---|---|
| `get_connection()` | Creates and returns a database connection | All database settings are used in one place, so the connection code is not repeated. |
| `index()` | Displays the home page with the empty form | It is the entry point of the application for the user. |
| `save_student()` | Receives the form data, checks it, and saves it to the database | It keeps the saving process in one clear function, which is easy to follow and maintain. |

---

## Validation and Database Rules

The application uses several levels of checking to keep the data correct:

- **HTML form:** The fields are marked as required, and the age and fees fields accept only numbers.
- **Python code:** The `save_student()` function checks that no field is empty.
- **Database:** The table can include CHECK constraints that enforce the business rules. For example, the sample table in this project uses the following rules:
  - Age must be greater than 18.
  - Location must be `kol`, `del`, or `chen`.
  - Fees must be exactly 1000.
  - Name can be up to 22 characters long.

If a value breaks a database rule, the database returns an error, and the application displays it on the page.

---

## Configuration Notes

- The database username and password are stored in the `DB_CONFIG` dictionary in `app.py`.
- For security, do not upload real passwords to a public repository. Consider storing them in environment variables.
- Table names are case-sensitive on Linux and macOS. Make sure the table name in the SQL statement matches the name in the database.

---

## Troubleshooting

| Problem | Possible Cause | Solution |
|---|---|---|
| `Check constraint ... is violated` | The entered values do not follow the database rules | Enter values that match the rules listed in the Validation section. |
| `Can't connect to MySQL server` | MySQL Server is not running | Start the MySQL service and try again. |
| `Access denied for user` | The username or password in `DB_CONFIG` is incorrect | Correct the credentials in `app.py`. |
| `Unknown database 'studentdata'` | The database has not been created | Run the database setup SQL from Step 4. |
| `pip is not recognized` | Python was installed without adding it to PATH | Reinstall Python and select the option to add it to PATH. |

---

## Future Improvements

- Store database credentials in environment variables
- Add server-side validation for all rules in Python
- Display, edit, and delete student records
- Add a search feature for student records
- Move the HTML into a separate templates folder

---

## Author

**Tandrima Nandy**

---

## License

This project is intended for educational purposes.# Students_Addmission_Databases_using_Flask_SQL
