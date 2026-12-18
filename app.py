
from flask import Flask
import os
import psycopg2
from psycopg2.extras import RealDictCursor

app = Flask(__name__)

def get_db_connection():
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise RuntimeError("Chua cau hinh DATABASE_URL")

    return psycopg2.connect(
        database_url,
        cursor_factory=RealDictCursor
    )

@app.route("/")
def home():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL
        )
    """)

    conn.commit()

    cursor.execute("SELECT COUNT(*) AS total FROM users")

    if cursor.fetchone()["total"] == 0:
        cursor.execute("""
            INSERT INTO users (name) VALUES
            ('Nguyen Van A'),
            ('Tran Van B'),
            ('Le Van C')
        """)
        conn.commit()

    cursor.execute("SELECT id, name FROM users ORDER BY id")
    users = cursor.fetchall()
    total_users = len(users)

    cursor.close()
    conn.close()

    html = f"""
    <!DOCTYPE html>
    <html lang="vi">
    <head>
        <meta charset="UTF-8">
        <title>Python Users</title>
    </head>
    <body>
        <h1>PYTHON FLASK USERS MANAGEMENT</h1>
	<p>xinchao123</p>
        <h2>Danh sach Users</h2>
	<p>Tong so nguoi dung: {total_users}</p>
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
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))
