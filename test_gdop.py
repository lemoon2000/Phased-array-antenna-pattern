import numpy as np
from leo_tdoa_simulation import TDOALocalizationSimulator, SimulationParameters

print("Testing GDOP calculation after fix:")
print("="*60)

for spacing_km in [10, 50, 100, 150, 200, 500]:
    params = SimulationParameters()
    params.satellite_spacing = spacing_km * 1e3
    
    sim = TDOALocalizationSimulator(params)
    sim.setup_scenario(0, 0)
    
    gdop = sim.calculate_gdop()
    
    time_precision = 8e-9
    estimated_error = gdop * time_precision * 3e8
    
    print(f"Spacing: {spacing_km:4d} km, GDOP: {gdop:8.2f}, Estimated error: {estimated_error:8.1f} m")
