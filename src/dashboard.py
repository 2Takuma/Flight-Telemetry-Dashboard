import vpython as vp
import time as time
import math

def init_dashboard():
    print("Initializing Dashboard...")
    
    # Scene setup: Window and Camera
    scene = vp.canvas(title='Flight Telemetry Dashboard',
                      width=1000, height=800,
                      center=vp.vector(0, 0, 0),
                      background=vp.color.black)
    
    # Draw Earth as sphere with vpython textures
    earth = vp.sphere(pos=vp.vector(0, 0, 0),
                      radius=50,
                      texture=vp.textures.earth)
    
    satellite = vp.sphere(pos=vp.vector(500, 0, 0),
                          radius=10,
                          color=vp.color.red,
                          make_trail=True,          # Orbital path
                          trail_type='points',
                          interval=10,              # 1 dot per 10 frames
                          retain=50)                # Keep last 50 dots in trail

    readout = vp.label(pixel_pos=True, pos=vp.vector(20, 480, 0), 
                       align='left', text='Awaiting Telemetry...', 
                       box=False, color=vp.color.green, height=15)
    
    graph_display = vp.graph(title="Orbital Velocity (m/s)", 
                             width=800, height=250, 
                             xtitle="Time", ytitle="Velocity",
                             fast=True)
    
    velocity_curve = vp.gcurve(color=vp.color.cyan, width=2)

    # Return the scene and satellite so callers can interact with them
    return scene, satellite, readout, velocity_curve

if __name__ == "__main__":
    init_dashboard()