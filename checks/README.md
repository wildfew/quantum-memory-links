# Finite checks for *Exponential Lifetime Advantage of Secret Links in Adversarial Quantum Memory*

Run `python -I -B run_all.py` from this directory with Python 3.10 or later. The [runner](run_all.py) executes each program in a separate interpreter and stops on the first failure. To reproduce a single result, run e.g. `python -I -B check_shells.py`. The programs use the standard library, generate their own inputs and run offline. Keep assertions enabled.

## Test cases and results

The figures below were obtained with CPython 3.12.16. Each program specifies the test instances.

| Program | Checks and results |
| --- | --- |
| [check_prime.py](check_prime.py) | At levels 1, 2 and 3 for primes 19 and 23, the base groups have orders 3,420 and 6,072. Each successive reduction has kernel order 6,859 and 12,167, respectively. At each reduction, 400 and 576 labelled faces were checked at a single base point. |
| [check_catalog.py](check_catalog.py) | All 32,768 labelled simple graphs on six vertices at three parameter values give 98,304 separator tests. Sampling gives 240 injection probabilities and 192 joint witness bounds. The minimum retained fraction across 18,360 disjoint source assignments is 64/81. The rounding test covers 123,796 area cases. |
| [check_support.py](check_support.py) | The program checks 47,808 choices of probability vector and cutoff, 44 conditioning cases, 48 logical matrix units, 160 mixture identities and 2,430 entropy inequalities. |
| [check_report_cut.py](check_report_cut.py) | Of 24,576 four-layer layouts, 0 retain a tensor path with immediate reports and 768 retain a path with a one-layer delay. The sweep ends in the final layer and uses up to 32 of 36 sites per slot. A path only shows that this particular cut fails. |
| [check_delay_and_lottery.py](check_delay_and_lottery.py) | Across 256 tables the first selection has probability 11/64 and the second, given the first, has probability 1/6. Of 19,456 two-step relay maps, 1,024 are fault-free. An unrotated Pauli correction fails in 16 fault-free first-step cases. |
| [check_lsv.py](check_lsv.py) | A separate prime-power example at 27 has 19,683 classes in the identity fiber. The quotient graph has 9,828 vertices, degrees 778–801, 3,863,552 edges and 7,727,104 distinct ports. |
| [check_shells.py](check_shells.py) | On four surviving tiles, 531,377 histories give 1,062,754 shell counts for logical widths 1 and 2. In 12,864 tests only the outermost shell yields a count below the logical width. |

## Reading the tests

- **Appendix B** uses a prime tower. The examples at 19 and 23 check reduction of generators and faces. The separate prime-power example at 27 tests port assignment. The spectral and large-degree arguments are analytic.
- **Appendices D and H** give the report timing, the correction for a teleported gate and the order of conditioning in the selection lottery. The four-layer sweep tests connectivity at a large fault fraction. The lottery deliberately correlates a hit with eligibility.
- **Appendix L** gives the graph and probability estimates behind Theorems 7–11. The new shell test isolates the counting step of Theorem 10. Each of six candidate tile pairs is absent, available but unused, or used in a nonempty subset of three stages. Removing the 64 cases with no uses leaves 531,377 histories. The last two stages are the two layers after the sweep. For each layer the test computes distances in the public graph from endpoints reported so far and counts crossings by distance. The attack budget and branch ranks are proved in Appendix L.8.
