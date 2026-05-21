from flask import Flask, render_template
import psycopg2
import os

app = Flask(__name__)

# Database configuration
DB_CONFIG = {
    'host': 'db',
    'database': 'mydb',
    'user': 'postgres',
    'password': 'password'
}

def get_db_connection():
    conn = psycopg2.connect(**DB_CONFIG)
    return conn

@app.route('/')
def index():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('SELECT * FROM users;')
        users = cur.fetchall()
        cur.close()
        conn.close()
        return render_template('index.html', users=users)
    except Exception as e:
        return f"Error connecting to database: {e}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)