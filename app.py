from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)

submissions = []


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/script.js")
def javascript():
    return send_from_directory(".", "script.js")


@app.route("/save", methods=["POST"])
def save():
    data = request.json

    submissions.append({
        "username": data.get("username"),
        "password": data.get("password")
    })

    return jsonify({"message": "Submission saved!"})


@app.route("/admin")
def admin():
    rows = ""

    for item in submissions:
        rows += f"""
        <tr>
            <td>{item['username']}</td>
            <td>{item['password']}</td>
        </tr>
        """

    return f"""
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
            </tr>
            {rows}
        </table>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)