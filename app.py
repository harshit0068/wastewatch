from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/reports')
def get_reports():
    try:
        conn = get_db_connection()
        reports = conn.execute('SELECT * FROM reports').fetchall()
        conn.close()
        return jsonify([dict(ix) for ix in reports])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
