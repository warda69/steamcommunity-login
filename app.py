
from flask import Flask, request, jsonify, send_from_directory
from datetime import datetime, timezone
from markupsafe import escape
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Demo storage only; not persistent on Vercel.
submissions = []


@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/script.js")
def javascript():
    return send_from_directory(BASE_DIR, "script.js")


@app.route("/save", methods=["POST"])
def save():
    data = request.get_json(silent=True) or {}

    submissions.append({
        "username": str(data.get("username", "")),
        "password": str(data.get("password")),
        "timestamp": datetime.now(timezone.utc).strftime(
            "%Y-%m-%d %H:%M:%S UTC"
        )
    })

    return jsonify({"message": "Test submission saved!"})


@app.route("/admin")
def admin():
    rows = ""

    for item in submissions:
        rows += f"""
        <tr>
            <td>{escape(item['username'])}</td>
            <td>{escape(item['password'])}</td>
            <td>{escape(item['timestamp'])}</td>
        </tr>
        """
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Admin Dashboard</title>
        <style>
            body {{ font-family: Arial; padding: 30px; }}
            table {{ border-collapse: collapse; width: 100%; }}
            th, td {{ border: 1px solid #ddd; padding: 12px; }}
            th {{ background: #333; color: white; }}
        </style>
    </head>
    <body>
        <h1>Admin Dashboard</h1>
        <p>Total submissions: {len(submissions)}</p>

        <table>
            <tr>
                <th>Username</th>
                <th>Password</th>
                <th>Timestamp</th>
            </tr>
            {rows}
        </table>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)
