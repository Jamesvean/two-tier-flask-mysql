from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

@app.route("/")
def home():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "db"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", "rootpassword"),
            database=os.getenv("DB_NAME", "mydb")
        )

        cursor = connection.cursor()
        cursor.execute("SELECT 'Two-Tier Application Connected Successfully!'")
        result = cursor.fetchone()

        cursor.close()
        connection.close()

        return f"""
        <h1>Two-Tier Flask Application</h1>
        <h2>{result[0]}</h2>
        <p>Flask application successfully connected to MySQL.</p>
        """

    except Exception as e:
        return f"<h1>Database connection failed</h1><p>{e}</p>"


@app.route("/health")
def health():
    return {"status": "healthy"}, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
