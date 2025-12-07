from flask import Flask, render_template, request
import pyodbc

app = Flask(__name__)

# SQL Server connection
conn_str = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=DESKTOP-2I8D1C3\SQLEXPRESS;"          
    "DATABASE=FlaskDB;"
    "UID=sa;"
    "PWD=Phuluphy4@"
)

@app.route("/", methods=["GET", "POST"])
def form():
    if request.method == "POST":
        fname = request.form["first_name"]
        lname = request.form["last_name"]
        email = request.form["email"]

        try:
            conn = pyodbc.connect(conn_str)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO Users (FirstName, LastName, Email) VALUES (?, ?, ?)",
                (fname, lname, email)
            )
            conn.commit()
            conn.close()
            return "Data saved successfully!"
        except Exception as e:
            return f"Error: {e}"

    return render_template("form.html")

if __name__ == "__main__":
    app.run(debug=True)
