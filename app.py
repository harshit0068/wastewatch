from flask import Flask, render_template, jsonify, request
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

@app.route('/api/reports', methods=['POST'])
def add_report():
    try:
        data = request.get_json()
        lat = data.get('latitude')
        lng = data.get('longitude')
        severity = data.get('severity', 'Medium')
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO reports (latitude, longitude, severity, status) VALUES (?, ?, ?, ?)',
            (lat, lng, severity, 'Reported')
        )
        conn.commit()
        report_id = cursor.lastrowid
        conn.close()
        
        return jsonify({
            'id': report_id, 'latitude': lat, 'longitude': lng, 
            'severity': severity, 'status': 'Reported'
        }), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/claim/<int:report_id>', methods=['POST'])
def claim_report(report_id):
    try:
        conn = get_db_connection()
        conn.execute('UPDATE reports SET status = ? WHERE id = ?', ('In Progress', report_id))
        conn.commit()
        conn.close()
        return jsonify({'success': True, 'id': report_id})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
