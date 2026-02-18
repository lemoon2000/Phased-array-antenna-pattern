import numpy as np
from leo_tdoa_simulation import TDOALocalizationSimulator, SimulationParameters, EARTH_RADIUS

print("Testing satellite positions with Earth curvature correction:")
print("="*70)

R = EARTH_RADIUS / 1e3  # Earth radius in km

for spacing_km in [100, 200, 500, 1000]:
    params = SimulationParameters()
    params.satellite_spacing = spacing_km * 1e3
    
    sim = TDOALocalizationSimulator(params)
    sim.setup_scenario(0, 0)
    
    print(f"\nSpacing: {spacing_km} km")
    print("-" * 50)
    
    for i, sat in enumerate(sim.satellites):
        pos = sat.position
        dist_to_origin = np.sqrt(pos[0]**2 + pos[1]**2 + pos[2]**2)
        dist_to_ground = np.sqrt(pos[0]**2 + pos[1]**2 + (pos[2] + R)**2) - R
        
        print(f"  Sat {i+1}: x={pos[0]:8.2f}, y={pos[1]:8.2f}, z={pos[2]:8.2f} km")
        print(f"         Distance to Earth center: {dist_to_origin:.2f} km")
        print(f"         Distance to ground (perpendicular): {dist_to_ground:.2f} km")
    
    sat1 = sim.satellites[0].position
    for i in range(1, len(sim.satellites)):
        sat_i = sim.satellites[i].position
        dist = np.linalg.norm(sat_i - sat1)
        print(f"\n  Distance Sat1-Sat{i+1}: {dist:.2f} km")
