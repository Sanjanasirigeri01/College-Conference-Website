import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "conference_secret_key"


# Create database and table
def init_db():
    conn = sqlite3.connect("conference.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            institute TEXT,
            category TEXT
        )
    """)

    conn.commit()
    conn.close()


init_db()


@app.route('/')
def home():
    return render_template('index.html')


# Admin Login
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "admin123":
            session["admin"] = True
            return redirect(url_for("admin"))

        else:
            return render_template(
                "login.html",
                error="Invalid username or password"
            )

    return render_template("login.html")


# Admin Dashboard / Records
@app.route('/admin')
def admin():

    if not session.get('admin'):
        return redirect(url_for('login'))

    conn = sqlite3.connect("conference.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM registrations")

    registrations = cursor.fetchall()

    conn.close()

    return render_template(
        "admin.html",
        registrations=registrations
    )


# Logout
@app.route('/logout')
def logout():

    session.pop('admin', None)

    return redirect(url_for('login'))


# Registration Form Submit
@app.route('/register', methods=['POST'])
def register():

    name = request.form['name']
    email = request.form['email']
    institute = request.form['institute']
    category = request.form['category']


    conn = sqlite3.connect("conference.db")
    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO registrations
        (name, email, institute, category)
        VALUES (?, ?, ?, ?)
        """,
        (name, email, institute, category)
    )


    conn.commit()
    conn.close()


    return """
    <h2>Registration Successful!</h2>
    <br>
    <a href="/">Go Back to Home</a>
    """


if __name__ == '__main__':
    app.run(debug=True)