# Exploratory search in the double-angle row

Run `python3 -B sweep.py` from this directory. The script uses the standard library. The output is recorded in [sweep.txt](sweep.txt).

The finite patterns are made of triangular grids, parallelogram grids, strips and optionally one prescribed pentagon. Angles are encoded as integer multiples of the base angle plus a multiple of π. In [general.py](general.py) the generator joins pieces cyclically, permitting straight contacts, with parameters 0, 2 and 3 for the central patterns. The extra batch at parameter 5 forces one pentagon. Each proposed arrangement imposes integer equations and finite bounds on the lengths. The solver tries the remaining free variables after elimination. These templates restrict the number of switches and possible boundary runs. The solver considers a relaxation including some placements that would require further geometric checks.

The lines starting with `done` give the inputs, the number of generated systems and the number with a candidate. The unforced runs generate 4, 448 and 3,250 systems at each of the three scales tested. The control at $(2,3,7)$ produces candidates. Neither $(9,10,19)$ nor $(17,21,19)$ gives one. These outputs concern this generator only. They are not used in any nonexistence proof.

The strip and phase motivations come from [Arifuddin](https://github.com/Foundation-0/incentre-lattices/blob/01df1e4550de07d02b2c9b9880cc0dae9ba8e22d/erdos_634/PROOF.md) and [Paliy](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/DOUBLE_FIVE_CUT.md).
