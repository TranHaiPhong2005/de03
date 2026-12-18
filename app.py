from flask import Flask
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3308")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "userdb")
    )

@app.route("/")
def home():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT id, name FROM users")
    users = cursor.fetchall()

    cursor.close()
    conn.close()

    html = """
    <!DOCTYPE html>
    <html lang="vi">
    <head>
        <meta charset="UTF-8">
        <title>Python Users</title>
    </head>
    <body>
        <h1>PYTHON FLASK USERS MANAGEMENT</h1>
        <h2>Danh sach Users</h2>

        <table border="1" cellpadding="10">
            <tr>
                <th>ID</th>
                <th>Name</th>
            </tr>
    """

    for user in users:
        html += f"""
            <tr>
                <td>{user['id']}</td>
                <td>{user['name']}</td>
            </tr>
        """

    html += """
        </table>
    </body>
    </html>
    """

    return html

if __name__ == "__main__":
    app.run(debug=True)
