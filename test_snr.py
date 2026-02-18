import numpy as np
from leo_tdoa_simulation import TDOALocalizationSimulator, SimulationParameters

print("Testing TDOA simulation with phased array antenna pattern:")
print("="*70)

params = SimulationParameters()
params.satellite_spacing = 150e3

sim = TDOALocalizationSimulator(params)
sim.setup_scenario(0, 0)

print("\nSatellite positions and link budget:")
print("-"*70)

for sat in sim.satellites:
    pos = sat.position
    rx_power, snr, distance = sim.calculate_link_budget(sat)
    
    emitter_pos = sim.emitter.position * 1e3
    sat_pos = sat.position * 1e3
    direction = sat_pos - emitter_pos
    dist = np.linalg.norm(direction)
    direction_unit = direction / dist
    
    pointing = np.array([0.0, 0.0, 1.0])
    az_deg, el_deg = sim._calculate_az_el(pointing, direction_unit)
    
    print(f"Sat {sat.id+1}:")
    print(f"  Position: ({pos[0]:.2f}, {pos[1]:.2f}, {pos[2]:.2f}) km")
    print(f"  Distance: {distance/1e3:.2f} km")
    print(f"  Azimuth: {az_deg:.2f}°, Elevation: {el_deg:.2f}°")
    print(f"  RX Power: {rx_power:.2f} dBm")
    print(f"  SNR: {snr:.2f} dB")
    print()
