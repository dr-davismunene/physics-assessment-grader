# Mutation analysis of the grader

Material for the preprint *Property-Based Autograding of Computational Physics Assignments: Design, Mutation Analysis and Tolerance Calibration* (Munene, 2026).

`submissions/` holds eleven variant submissions. Each replaces one routine of the reference solution with a common error or an alternative method:

| File | Change |
|---|---|
| `leapfrog_kdk.py` | Kick-drift-kick leapfrog (correct alternative) |
| `symplectic_euler.py` | Semi-implicit Euler |
| `rk2_midpoint.py` | Explicit midpoint (RK2) |
| `rk4.py` | Classical Runge-Kutta |
| `verlet_new_accel_only.py` | Velocity updated with the new acceleration only |
| `timestep_halved.py` | Advances by dt/2 per step |
| `repulsive_gravity.py` | Force sign reversed |
| `inverse_r_force.py` | Force proportional to 1/r |
| `one_sided_pairs.py` | Third law broken |
| `euler_nbody_only.py` | N-body system advanced with forward Euler |
| `frozen_nbody.py` | N-body routine returns its inputs |

Reproduce the results:

```bash
python study/mutation_study.py scores 40   # scores over 40 seeds
python study/mutation_study.py metrics     # energy error, observed order, reversal error
python study/mutation_study.py nbody       # proposed N-body checks
```
