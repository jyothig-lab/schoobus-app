from flask import Flask, render_template
import mysql.connector
import time

app = Flask(__name__)

def connect_db():
    while True:
        try:
            conn = mysql.connector.connect(
                host="db",
                user="admin",
                password="password123",
                database="school_db"
            )
            return conn
        except:
            print("Waiting for MySQL...")
            time.sleep(5)

@app.route("/")
def students():

    conn = connect_db()

    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("students.html", students=data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)