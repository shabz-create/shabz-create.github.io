"""
Earthquake tower simulation
===========================
Question: how much does a small swinging weight cut the sway of a tower?

The tower is treated as one mass on a spring, pushed around by the ground.
The damper is a second, much smaller mass on its own spring, riding on top.
We step through time in tiny slices and use F = ma at every slice.

Run it:      python earthquake_tower.py
Needs:       pip install numpy matplotlib
"""

import math
import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------------- settings
# Change these to match your own model tower.
TOWER_MASS = 1.0          # kg, the part that sways
TOWER_STIFFNESS = 160.0   # N/m, force needed to bend the top sideways by 1 m
TOWER_DAMPING = 0.02      # 2% damping: how fast the sway dies out by itself
DAMPER_MASS = 0.05        # kg, 5% of the tower
SHAKE_TIME = 20.0         # seconds
DT = 0.001                # seconds per step


def natural_frequency(stiffness, mass):
    """How many times per second a mass on a spring swings by itself (Hz)."""
    return math.sqrt(stiffness / mass) / (2 * math.pi)


def best_damper(mass_ratio):
    """Den Hartog's formulas for a well-tuned damper.
    Returns (damper frequency / tower frequency, damper damping)."""
    tuning = 1 / (1 + mass_ratio)
    damping = math.sqrt(3 * mass_ratio / (8 * (1 + mass_ratio) ** 3))
    return tuning, damping


def simulate(ground_accel, dt=DT, damper_mass=0.0, tuning=1.0, damper_damping=0.1,
             start=0.0):
    """Return the tower's sway (m) at every time step.

    x, v = position and speed of the tower, measured from the ground
    y, w = position and speed of the damper, measured from the tower
    """
    M, K = TOWER_MASS, TOWER_STIFFNESS
    omega = math.sqrt(K / M)
    C = 2 * TOWER_DAMPING * M * omega

    m = damper_mass
    omega_d = tuning * omega
    k = m * omega_d ** 2
    c = 2 * damper_damping * m * omega_d

    x, v, y, w = start, 0.0, 0.0, 0.0
    sway = np.zeros(len(ground_accel))

    for i, ag in enumerate(ground_accel):
        damper_push = k * y + c * w                 # force of the damper on the tower
        a = (-K * x - C * v + damper_push) / M - ag  # F = ma for the tower
        if m > 0:
            b = -damper_push / m - a - ag            # F = ma for the damper
            w += b * dt
            y += w * dt
        v += a * dt                                  # speed first,
        x += v * dt                                  # then position
        sway[i] = x
    return sway


# ---------------------------------------------------------------- shaking
def steady_shaking(frequency, strength=0.5):
    """Smooth back-and-forth shaking, like a shake table. strength is in m/s^2."""
    t = np.arange(0, SHAKE_TIME, DT)
    return strength * np.sin(2 * math.pi * frequency * t)


def made_up_earthquake(seed, strength=2.0):
    """Random shaking that builds up and dies away. NOT a real recorded earthquake."""
    rng = np.random.default_rng(seed)
    t = np.arange(0, SHAKE_TIME, DT)
    shaking = np.zeros(len(t))
    for f in rng.uniform(0.5, 6.0, 40):              # 40 random frequencies, 0.5 to 6 Hz
        shaking += np.sin(2 * math.pi * f * t + rng.uniform(0, 2 * math.pi))
    envelope = np.minimum(t / 3, 1) * np.exp(-np.maximum(t - 8, 0) / 4)
    shaking *= envelope
    return strength * shaking / np.max(np.abs(shaking))


# ---------------------------------------------------------------- checks
def run_checks():
    """Compare the simulation with answers you can work out by hand."""
    omega = math.sqrt(TOWER_STIFFNESS / TOWER_MASS)
    quiet = np.zeros(int(SHAKE_TIME / DT))

    # 1. Pull the tower 1 cm, let go, and time its swings.
    sway = simulate(quiet, start=0.01)
    crossings = np.where((sway[:-1] < 0) & (sway[1:] >= 0))[0]
    period = np.mean(np.diff(crossings)) * DT
    by_hand = 2 * math.pi / omega
    print(f"  Swing period:      simulated {period:.4f} s, by hand {by_hand:.4f} s")
    assert abs(period / by_hand - 1) < 0.01

    # 2. Shake at the natural frequency: the sway should level off at a / (2 * damping * omega^2).
    sway = simulate(steady_shaking(natural_frequency(TOWER_STIFFNESS, TOWER_MASS)))
    top = np.max(np.abs(sway[-2000:]))
    by_hand = 0.5 / (2 * TOWER_DAMPING * omega ** 2)
    print(f"  Sway at resonance: simulated {top*100:.2f} cm, by hand {by_hand*100:.2f} cm")
    assert abs(top / by_hand - 1) < 0.02

    # 3. Steps half as long should give nearly the same answer.
    quake = made_up_earthquake(1)
    tuning, damping = best_damper(DAMPER_MASS / TOWER_MASS)
    times = np.arange(0, SHAKE_TIME, DT)
    fine = np.interp(np.arange(0, SHAKE_TIME, DT / 2), times, quake)
    a = np.max(np.abs(simulate(quake, DT, DAMPER_MASS, tuning, damping)))
    b = np.max(np.abs(simulate(fine, DT / 2, DAMPER_MASS, tuning, damping)))
    print(f"  Half-size steps:   answer changes by {abs(a/b-1)*100:.2f}%")
    assert abs(a / b - 1) < 0.01


# ---------------------------------------------------------------- graphs
INK, SOFT, GREY, BLUE = "#1f2a30", "#5b676d", "#9aa5aa", "#2a78d6"


def tidy(ax, title, xlabel, ylabel):
    ax.set_title(title, loc="left", fontsize=13, fontweight="bold", color=INK, pad=14)
    ax.set_xlabel(xlabel, color=SOFT)
    ax.set_ylabel(ylabel, color=SOFT)
    ax.tick_params(colors=SOFT, length=0)
    ax.grid(axis="y", color="#e4e8ea", linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ax.spines.values():
        side.set_visible(False)


def graph_sway(without, with_damper, filename):
    t = np.arange(0, SHAKE_TIME, DT)
    fig, ax = plt.subplots(figsize=(9, 4.4), dpi=160)
    ax.plot(t, without * 100, color=GREY, linewidth=1.6, label="No damper")
    ax.plot(t, with_damper * 100, color=BLUE, linewidth=2, label="With damper")
    cut = (1 - np.max(np.abs(with_damper)) / np.max(np.abs(without))) * 100
    tidy(ax, f"The damper cuts peak sway by {cut:.0f}% in this simulated earthquake",
         "Time (s)", "Sway at the top (cm)")
    ax.legend(frameon=False, loc="upper right", labelcolor=INK)
    fig.tight_layout()
    fig.savefig(filename)
    plt.close(fig)


def graph_tuning(tunings, peaks, no_damper, filename):
    fig, ax = plt.subplots(figsize=(9, 4.4), dpi=160)
    ax.axhline(no_damper * 100, color=GREY, linewidth=1.6)
    ax.text(tunings[-1], no_damper * 100 + 0.35, "No damper", ha="right", va="bottom", color=INK)
    ax.plot(tunings, np.array(peaks) * 100, color=BLUE, linewidth=2)
    i = int(np.argmin(peaks))
    ax.plot(tunings[i], peaks[i] * 100, "o", color=BLUE, markersize=9,
            markeredgecolor="white", markeredgewidth=2)
    ax.annotate(f"Least sway at {tunings[i]:.2f}", (tunings[i], peaks[i] * 100),
                xytext=(0, -20), textcoords="offset points", ha="center", color=INK)
    ax.set_ylim(0, no_damper * 100 * 1.15)
    tidy(ax, "The damper only works well when it is tuned to the tower",
         "Damper frequency divided by tower frequency", "Sway under steady shaking (cm)")
    fig.tight_layout()
    fig.savefig(filename)
    plt.close(fig)


# ---------------------------------------------------------------- main
def main():
    f = natural_frequency(TOWER_STIFFNESS, TOWER_MASS)
    ratio = DAMPER_MASS / TOWER_MASS
    tuning, damping = best_damper(ratio)
    string = 9.81 / (2 * math.pi * f * tuning) ** 2

    print("Checks against hand calculations")
    run_checks()

    print("\nTower and damper")
    print(f"  Tower sways {f:.2f} times per second")
    print(f"  Damper is {ratio*100:.0f}% of the tower's mass, tuned to {f*tuning:.2f} Hz")
    print(f"  Hanging weight for a real model: string about {string*100:.1f} cm long")

    print("\nSteady shaking at the tower's own frequency (worst case)")
    shaking = steady_shaking(f)
    without = np.max(np.abs(simulate(shaking)))
    with_d = np.max(np.abs(simulate(shaking, DT, DAMPER_MASS, tuning, damping)))
    print(f"  Peak sway: {without*100:.2f} cm without, {with_d*100:.2f} cm with "
          f"({(1-with_d/without)*100:.0f}% less)")

    print("\nTen different made-up earthquakes")
    cuts = []
    for seed in range(1, 11):
        quake = made_up_earthquake(seed)
        a = simulate(quake)
        b = simulate(quake, DT, DAMPER_MASS, tuning, damping)
        cuts.append((1 - np.max(np.abs(b)) / np.max(np.abs(a))) * 100)
        if seed == 1:
            graph_sway(a, b, "sway.png")
    print("  Cut in peak sway for each: " + ", ".join(f"{c:.0f}%" for c in cuts))
    print(f"  Average {np.mean(cuts):.0f}%, worst {min(cuts):.0f}%, best {max(cuts):.0f}%")

    tunings = np.arange(0.6, 1.41, 0.04)
    peaks = [np.max(np.abs(simulate(shaking, DT, DAMPER_MASS, r, damping))) for r in tunings]
    graph_tuning(tunings, peaks, without, "tuning.png")
    print("\nSaved sway.png and tuning.png")


if __name__ == "__main__":
    main()
