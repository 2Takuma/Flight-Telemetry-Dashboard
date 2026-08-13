import sqlite3
import os

def create_telemetry_table():
    # 1. Ensure the data directory exists
    os.makedirs('data', exist_ok=True)
    
    # 2. Connect to the SQLite database (this creates the file if it doesn't exist)
    conn = sqlite3.connect('data/flight_telemetry.db')
    cursor = conn.cursor()
    
    # 3. Create the table schema
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS flight_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp REAL NOT NULL,
            pos_x REAL NOT NULL,
            pos_y REAL NOT NULL,
            pos_z REAL NOT NULL,
            vel_x REAL NOT NULL,
            vel_y REAL NOT NULL,
            vel_z REAL NOT NULL
        )
    ''')
    
    # 4. Save the changes and close the connection
    conn.commit()
    conn.close()
    
    print("Database and table successfully initialized!")

if __name__ == "__main__":
    create_telemetry_table()