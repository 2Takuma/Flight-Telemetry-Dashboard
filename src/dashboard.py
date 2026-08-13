def init_dashboard():
    print("Initializing 3D Canvas and UI...")
    
    # 1. The 3D Canvas (Your existing code)
    scene = vp.canvas(title='Mission Control: Flight Telemetry',
                      width=800, height=500,
                      center=vp.vector(0, 0, 0),
                      background=vp.color.black)
    
    earth = vp.sphere(pos=vp.vector(0, 0, 0), radius=50, 
                      color=vp.color.blue, texture=vp.textures.earth)
    
    satellite = vp.sphere(pos=vp.vector(500, 0, 0), radius=10, 
                          color=vp.color.red, make_trail=True, retain=100)
    
    # 2. Add Live Text Readouts
    # This creates a text label anchored to the screen, not the 3D world
    readout = vp.label(pixel_pos=True, pos=vp.vector(20, 480, 0), 
                       align='left', text='Awaiting Telemetry...', 
                       box=False, color=vp.color.green, height=15)
    
    # 3. Add a Live Velocity Graph
    # This creates a separate graph window below the 3D canvas
    graph_display = vp.graph(title="Orbital Velocity (m/s)", 
                             width=800, height=250, 
                             xtitle="Time", ytitle="Velocity",
                             fast=True)
    
    velocity_curve = vp.gcurve(color=vp.color.cyan, width=2)
    
    # Return the new UI elements so main.py can update them
    return scene, satellite, readout, velocity_curve