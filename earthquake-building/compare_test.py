import math
import numpy as np
import earthquake_tower as sim

# Replace these with your own measurements
F_TAPED = 1.82       # Hz, 10 swings / time, washers taped still
DAMPING = 0.02       # from the die-away test
SWAY_MASS = 0.29     # kg, see step 4
WASHER_MASS = 0.018  # kg
STRING = 0.075       # m, the length that worked best
SHAKE = 0.002        # m, how far the table moves each way

w = 2 * math.pi * F_TAPED
sim.SHAKE_TIME = 15.0
sim.TOWER_DAMPING = DAMPING
sim.TOWER_STIFFNESS = (SWAY_MASS + WASHER_MASS) * w**2
shake = sim.steady_shaking(F_TAPED, strength=SHAKE * w**2)

# Taped: the washers are just extra mass
sim.TOWER_MASS = SWAY_MASS + WASHER_MASS
taped = np.max(np.abs(sim.simulate(shake)))

# Swinging: the washers move on their own
sim.TOWER_MASS = SWAY_MASS
f_tower = sim.natural_frequency(sim.TOWER_STIFFNESS, SWAY_MASS)
f_string = math.sqrt(9.81 / STRING) / (2 * math.pi)
swinging = np.max(np.abs(sim.simulate(shake, damper_mass=WASHER_MASS,
                                      tuning=f_string / f_tower,
                                      damper_damping=0.02)))

print(f"Taped {taped*100:.1f} cm, swinging {swinging*100:.1f} cm")
print(f"Reduction {(1 - swinging / taped) * 100:.0f}%")
