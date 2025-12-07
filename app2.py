from flask import Flask, render_template, request, redirect
import pyodbc
import base64

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads/'

# SQL Server connection settings
server = 'DESKTOP-2I8D1C3\SQLEXPRESS'
database = 'FlaskDB'
username = 'sa'
password = 'Phuluphy4@'
driver = '{ODBC Driver 17 for SQL Server}'

def get_connection():
    return pyodbc.connect(
        f'DRIVER={driver};SERVER={server};DATABASE={database};UID={username};PWD={password}'
    )

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        email = request.form["email"]
        photo = request.files["photo"]

        if photo:
            photo_data = photo.read()  # read binary

            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO UsersWithPhoto (first_name, last_name, email, photo)
                VALUES (?, ?, ?, ?)
            """, (first_name, last_name, email, photo_data))
            conn.commit()
            conn.close()

        return redirect("/search")
    return render_template("form2.html")

@app.route("/search")
def search():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM UsersWithPhoto")
    rows = cursor.fetchall()
    conn.close()

    # Convert photo binary to base64 string for HTML display
    users = []
    for row in rows:
        photo_base64 = base64.b64encode(row.photo).decode('utf-8')
        users.append((row.id, row.first_name, row.last_name, row.email, photo_base64))

    return render_template("search.html", users=users)

if __name__ == "__main__":
    app.run(debug=True)
