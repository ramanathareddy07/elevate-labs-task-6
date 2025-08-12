from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create database table if it doesn't exist
def init_sqlite_db():
    conn = sqlite3.connect('contacts.db')  # Connect to DB file
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Run table creation when app starts
init_sqlite_db()

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")

        # Save form data into the database
        conn = sqlite3.connect('contacts.db')
        c = conn.cursor()
        c.execute("INSERT INTO contacts (name, email, message) VALUES (?, ?, ?)",
                  (name, email, message))
        conn.commit()
        conn.close()

        return render_template("index.html", success=True)

    return render_template("index.html", success=False)

if __name__ == "__main__":
    app.run(debug=True)