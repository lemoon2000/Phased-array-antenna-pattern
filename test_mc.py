import numpy as np
from leo_tdoa_simulation import MonteCarloAnalysis, SimulationParameters, C

params = SimulationParameters()
mc = MonteCarloAnalysis(params)

print('Testing GDOP calculation for different spacings...')
for spacing_km in [10, 50, 100, 200, 500]:
    params.satellite_spacing = spacing_km * 1e3
    
    from leo_tdoa_simulation import TDOALocalizationSimulator
    sim = TDOALocalizationSimulator(params)
    sim.setup_scenario(0, 0)
    
    sat_positions = np.array([sat.position for sat in sim.satellites])
    target_pos = np.array([0.0, 0.0, 0.0])
    
    H = []
    for i in range(1, len(sat_positions)):
        diff = sat_positions[i] - target_pos
        dist = np.linalg.norm(diff)
        unit_vec = diff / dist
        ref_diff = sat_positions[0] - target_pos
        ref_dist = np.linalg.norm(ref_diff)
        ref_unit = ref_diff / ref_dist
        
        row = unit_vec - ref_unit
        H.append(row)
    
    H = np.array(H)
    H_pseudo_inv = np.linalg.pinv(H.T @ H)
    gdop = np.sqrt(np.trace(H_pseudo_inv))
    
    time_precision = 8e-9
    estimated_error = gdop * time_precision * C
    
    print(f'Spacing: {spacing_km} km, GDOP: {gdop:.2f}, Estimated error: {estimated_error:.1f} m')

print()
print('Testing find_minimum_spacing...')
min_spacing = mc.find_minimum_spacing(100.0)
print(f'Minimum spacing for 100m accuracy: {min_spacing/1e3:.0f} km')
