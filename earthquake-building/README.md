# Earthquake-stabilizing building

A 60 cm model tower on a shake table, with a small weight hanging in the top to calm the sway. **Status: design stage.** The simulation and CAD model are done, and the real tower comes next.

**Question:** how much does a small swinging weight cut the sway of a tower in an earthquake?

**Answer so far:** in ten made-up earthquakes, a weight with 5% of the tower's mass cut the peak sway by 32% on average (between 22% and 48%). When the ground shook steadily at the tower's own frequency, which is the worst case, it cut the sway by 79%.

These results come from a computer simulation. No physical tower has been tested yet.

![Sway with and without the damper](sway.png)

## What's in this folder

| File | What it is |
|---|---|
| [`earthquake_tower.py`](earthquake_tower.py) | The simulation. Makes the two graphs below |
| [`compare_test.py`](compare_test.py) | Predicts the real tower's sway, to compare with test results |
| [`materials.md`](materials.md) | Parts to buy and pieces to cut |
| [`build-guide.md`](build-guide.md) | How to build it, tune it and test it, step by step |
| [`cad/`](cad) | The 3D model as a STEP file, which most CAD programs open, and a picture of it |
| [`video/`](video) | A 3-minute video of the idea and the build |

You can also [turn the tower around in 3D](https://shabz-create.github.io/#projects).

![CAD model of the tower on its shake table](cad/shake_tower.png)

## Run it

```
pip install numpy matplotlib
python earthquake_tower.py
```

It takes a few seconds, prints the results and saves two graphs.

## How it works

1. **The tower is a mass on a spring.** Push the top sideways and the frame pulls it back with force `-Kx`. By itself it swings at `f = sqrt(K/M) / (2*pi)`, which is about 2 times per second here.
2. **The earthquake moves the ground.** Measured from the ground, that feels like an extra force of `-M * a_ground` on the tower.
3. **The damper is a second small mass** attached to the tower. It swings out of step with the tower, so its force pulls against the sway. This is called a tuned mass damper.
4. **The code repeats F = ma 1,000 times per second.** At each step it finds the acceleration, updates the speed, then updates the position.

The damper must swing at nearly the same frequency as the tower. If it's tuned wrong, it does much less:

![Effect of tuning](tuning.png)

## How I know the code is right

The program checks itself each time it runs:

| Check | Simulated | By hand |
|---|---|---|
| Time for one swing | 0.4968 s | 0.4967 s |
| Sway when shaken at its own frequency | 7.76 cm | 7.81 cm |
| Change when the time steps are half as long | 0.10% | should be near 0 |

## Predicting the real tower

`compare_test.py` uses the size and weight of the tower in the CAD model. With the table moving 2 mm each way, it predicts 4.8 cm of sway with the washers taped still and 0.7 cm with them swinging. The inputs are estimates, to be replaced with measurements once the tower is built.

## Limits

- The whole tower is treated as one mass. A real tower also bends in more complicated ways.
- The earthquakes are random shaking made by the code, not real recordings.
- The tower's mass and stiffness are example values, not measurements.
- Nothing breaks or bends permanently, no matter how hard it shakes.

## Credit

The code, CAD model, video and build guide were made with Claude (AI).
