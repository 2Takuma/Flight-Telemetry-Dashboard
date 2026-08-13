import threading
import sqlite3
import time
import vpython as vp
import math

from src.database import create_telemetry_table
from src.generator import generate_telemetry
from src.dashboard import init_dashboard

def main():
    print("--- Telemetry System Initializing ---")
    
    # Ensure database schema is ready
    create_telemetry_table()
    
    data_thread = threading.Thread(target=generate_telemetry, daemon=True)
    data_thread.start()
    print("Background telemetry stream active.")
    
    scene, satellite, readout, velocity_curve = init_dashboard()
    
    # isolation_level=None forces the connection to read live data instead of a cached snapshot
    conn = sqlite3.connect('data/flight_telemetry.db', isolation_level=None)
    cursor = conn.cursor()
    
    print("Starting 3D render loop...")
    
    start_time = time.time()
    
    while True:
        # Limit the loop to 30 iterations per second.
        vp.rate(30)
        
        try:
            # Query database for nearest row
            cursor.execute('''
                    SELECT pos_x, pos_y, pos_z, vel_x, vel_y, vel_z
                    FROM flight_data
                    ORDER BY timestamp DESC
                    LIMIT 1
                ''')
            row = cursor.fetchone()
            
            # If data pulled successfully, update satellite's vector
            if row:
                # Update 3D Position
                satellite.pos = vp.vector(row[0], row[1], row[2])
                
                # Calculate absolute velocity (magnitude of the vector)
                v_mag = math.sqrt(row[3]**2 + row[4]**2 + row[5]**2)
                
                # Calculate distance from Earth (Altitude)
                altitude = math.sqrt(row[0]**2 + row[1]**2 + row[2]**2) - 50 # subtract earth radius
                
                # Update the Text Readout
                readout.text = f"ALTITUDE: {altitude:.1f} km\nVELOCITY: {v_mag:.1f} m/s\nSTATUS: NOMINAL"
                
                # Update the Graph (Plotting velocity against elapsed time)
                elapsed_time = time.time() - start_time
                velocity_curve.plot(elapsed_time, v_mag)

        except sqlite3.Error as e:
            print(f"Database error: {e}")

if __name__ == "__main__":
    main()