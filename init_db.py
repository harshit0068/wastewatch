import sqlite3

def init_db():
    # Connect to the SQLite database
    # This will create the database.db file if it does not exist
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    # Create the 'reports' table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            latitude REAL NOT NULL,
            longitude REAL NOT NULL,
            severity TEXT NOT NULL,
            status TEXT DEFAULT 'Reported',
            image_path TEXT
        )
    ''')

    # Dummy reports near SRM campus (around 12.82, 80.04)
    # Using mixed severities and status 'Reported'
    dummy_data = [
        (12.8210, 80.0415, 'High', 'Reported', 'sample_image_1.jpg'),
        (12.8255, 80.0390, 'Medium', 'Reported', 'sample_image_2.jpg'),
        (12.8190, 80.0450, 'Low', 'Reported', 'sample_image_3.jpg'),
        (12.8225, 80.0385, 'High', 'Reported', 'sample_image_4.jpg'),
        (12.8200, 80.0425, 'Medium', 'Reported', 'sample_image_5.jpg')
    ]

    # Insert the dummy data into the reports table
    cursor.executemany('''
        INSERT INTO reports (latitude, longitude, severity, status, image_path)
        VALUES (?, ?, ?, ?, ?)
    ''', dummy_data)

    # Commit changes and close the connection
    conn.commit()
    conn.close()

    print("Database 'database.db' has been initialized and 5 dummy records have been inserted.")

if __name__ == '__main__':
    init_db()
