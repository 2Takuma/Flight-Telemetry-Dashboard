import sqlite3
import time
import math

def generate_telemetry():
    conn = sqlite3.connect('data/flight_telemetry.db', isolation_level=None)
    conn.execute("PRAGMA journal_mode=WAL;")
    cursor = conn.cursor()
    
    # Physics Constants
    GM = 100000.0   # Simplified Gravitational Constant * Mass of Earth
    dt = 0.1        # Time step (how much time passes per loop)
    
    # Initial Position and Velocity
    pos_x, pos_y, pos_z = 500.0, 0.0, 0.0
    vel_x, vel_y, vel_z = 0.0, 15.0, 0.0
    
    print("Starting engine... (Press Ctrl+C to stop)")
    
    try:
        while True:
            current_time = time.time()
           
           # Distance of Satellite from origin of Earth
            r = math.sqrt(pos_x**2 + pos_y**2 + pos_z**2)
            
            # Magnitute of gravitational acceleration and add tiny amount to prevent dividing by 0
            accel_mag = -GM/(r**2 + 1e-6)
            
            # Multiply magnitude by normalized direction vector
            accel_x = accel_mag * (pos_x / r)
            accel_y = accel_mag * (pos_y / r)
            accel_z = accel_mag * (pos_z / r)
 
            # Update Velocity
            vel_x += accel_x * dt
            vel_y += accel_y * dt
            vel_z += accel_z * dt
            
            # Update Position
            pos_x += vel_x * dt
            pos_y += vel_y * dt
            pos_z += vel_z * dt  
            
            
            #Insert data
            try:
                cursor.execute('''
                    INSERT INTO flight_data 
                    (timestamp, pos_x, pos_y, pos_z, vel_x, vel_y, vel_z)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                ''', (current_time, pos_x, pos_y, pos_z, vel_x, vel_y, vel_z))
                
                conn.commit()
                print(f"[{current_time:.2f}] X: {pos_x:.1f} | Y: {pos_y:.1f} | Vel: {math.sqrt(vel_x**2 + vel_y**2):.1f}")
            except sqlite3.OperationalError:
                pass        # Skip frame if database is busy
            
            time.sleep(0.05)
            
    except KeyboardInterrupt:
        print("\nEngine terminated.")
    finally:
        conn.close()

if __name__ == "__main__":
    generate_telemetry()