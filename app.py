from flask import Flask, request, render_template_string
import mysql.connector

app = Flask(__name__)


# ==============================
# DATABASE SETTINGS
# ==============================
DB_CONFIG = {
    "user": "Tandrima",
    "password": "Tandrima@123",
    "host": "localhost",
    "database": "studentdata",
    "port": 3306,
}


def get_connection():
    """Create and return a connection to the MySQL database."""
    return mysql.connector.connect(**DB_CONFIG)


# ==============================
# FRONT-END PAGE (HTML + CSS)
# ==============================
HOME_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Student Management System</title>
    <style>
        body {
            margin: 0;
            font-family: Arial, Helvetica, sans-serif;
            background-color: #e8f5e9;
            color: #1b3d1f;
        }

        header {
            background-color: #1b5e20;
            color: white;
            padding: 20px;
            text-align: center;
        }

        header h1 {
            margin: 0;
            font-size: 26px;
        }

        .container {
            max-width: 480px;
            margin: 40px auto;
            background-color: white;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
            padding: 30px;
            border-top: 5px solid #2e7d32;
        }

        h2 {
            color: #1b5e20;
            text-align: center;
            margin-top: 0;
        }

        .alert {
            padding: 12px;
            border-radius: 4px;
            margin-bottom: 15px;
            font-size: 15px;
        }

        .alert.success {
            background-color: #c8e6c9;
            color: #1b5e20;
            border-left: 5px solid #2e7d32;
        }

        .alert.error {
            background-color: #ffebee;
            color: #b71c1c;
            border-left: 5px solid #c62828;
        }

        label {
            display: block;
            margin-top: 15px;
            font-weight: bold;
            color: #2e7d32;
        }

        input {
            width: 100%;
            padding: 10px;
            margin-top: 6px;
            border: 1px solid #a5d6a7;
            border-radius: 4px;
            font-size: 15px;
            box-sizing: border-box;
        }

        input:focus {
            outline: none;
            border-color: #2e7d32;
            box-shadow: 0 0 4px #a5d6a7;
        }

        button {
            width: 100%;
            margin-top: 25px;
            padding: 12px;
            background-color: #2e7d32;
            color: white;
            border: none;
            border-radius: 4px;
            font-size: 16px;
            cursor: pointer;
        }

        button:hover {
            background-color: #1b5e20;
        }

        footer {
            text-align: center;
            color: #1b5e20;
            font-size: 13px;
            padding: 20px;
        }
    </style>
</head>
<body>

    <header>
        <h1>Student Management System</h1>
    </header>

    <div class="container">
        <h2>Add New Student</h2>

        {% if message %}
            <div class="alert {{ message_type }}">{{ message }}</div>
        {% endif %}

        <form action="/save" method="post">
            <label for="name">Student Name</label>
            <input type="text" id="name" name="name" placeholder="Enter full name" required>

            <label for="age">Age</label>
            <input type="number" id="age" name="age" placeholder="Enter age" min="1" required>

            <label for="fees">Fees</label>
            <input type="number" id="fees" name="fees" placeholder="Enter fees amount" min="0" step="any" required>

            <label for="location">Location</label>
            <input type="text" id="location" name="location" placeholder="Enter city or address" required>

            <button type="submit">Save Student</button>
        </form>
    </div>

    <footer>
        &copy; 2026 Student Management System
    </footer>

</body>
</html>
"""


# ==============================
# ROUTES
# ==============================
@app.route("/")
def index():
    """Show the home page with the form."""
    return render_template_string(HOME_PAGE, message=None, message_type=None)


@app.route("/save", methods=["POST"])
def save_student():
    """Receive the form data and save it to the database."""
    name = request.form.get("name", "").strip()
    age = request.form.get("age", "").strip()
    fees = request.form.get("fees", "").strip()
    location = request.form.get("location", "").strip()

    # Simple check: all fields must be filled
    if not name or not age or not fees or not location:
        return render_template_string(
            HOME_PAGE,
            message="Please fill in all the fields.",
            message_type="error",
        )

    sql = """
        INSERT INTO STUDENT_ANUDIP (sname, sage, sfees, sloc)
        VALUES (%s, %s, %s, %s)
    """

    try:
        con = get_connection()
        cur = con.cursor()
        cur.execute(sql, (name, age, fees, location))
        con.commit()
        cur.close()
        con.close()

        return render_template_string(
            HOME_PAGE,
            message="Student saved successfully!",
            message_type="success",
        )

    except mysql.connector.Error as err:
        return render_template_string(
            HOME_PAGE,
            message=f"Database error: {err}",
            message_type="error",
        )


# ==============================
# START THE APP
# ==============================
if __name__ == "__main__":
    app.run(debug=True)