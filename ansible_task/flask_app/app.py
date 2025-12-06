import os # Import the os module to read environment variables
from flask import Flask
import mysql.connector

# Correct the application definition typo
app = Flask(__name__)

@app.route("/")
def index():
    try:
        # --- FIX: Read connection details from environment variables ---
        db = mysql.connector.connect(
            host=os.environ.get("DB_HOST"),        # Read host IP from Ansible ENV var
            user=os.environ.get("DB_USER"),        # Read user from Ansible ENV var
            password=os.environ.get("DB_PASSWORD"), # Read password from Ansible ENV var
            database=os.environ.get("DB_NAME")     # Read DB name from Ansible ENV var
        )
        return "Connected to Database Successfully!"
    except Exception as e:
        # Note: If you want to see the error in logs, uncomment the print statement:
        # print(f"Database connection failed: {e}")
        return "Database connection failed! (Check DB_HOST and Docker logs.)"

if __name__ == "__main__":
    # Ensure the app listens on all interfaces (0.0.0.0) so it's accessible outside the container
    app.run(host="0.0.0.0")
