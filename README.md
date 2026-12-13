# Optimal long-range link counts for quantum memories with secret matchings

Read the [manuscript](Quantum-memory-links-submission.md) or download the [submission ZIP](https://github.com/wildfew/quantum-memory-links/raw/main/quantum-memory-links-github.zip) with the manuscript, figures and verification scripts.

The repository contains ten finite checks for the paper. They explore how the timing of link reports affects a cut, how private choices affect fault probabilities, and how to route and teleport qubits on small layouts.

## Quick start

Use **Python 3.10+** and **Node.js 18+** with `node` on your PATH. The scripts use only the standard libraries and generate their own inputs. They need no package installation, external data or network access.

From the repository root, run

```sh
python run_all.py
```

Use `python3` if that is the name of your Python 3 interpreter. The [runner](run_all.py) prints each script’s results and stops at the first failure. A successful run exits with status zero and ends with `All 10 checks passed.`

For individual commands, paper sections and expected results, see the [reproduction guide](code/README.md).

## When does a report arrive?

In Appendix D.3, an attack clears the rectangles touched by each reported pair. What happens if the report arrives one tick later? Run the four-tick example on a 6 × 6 grid with Python alone.

```sh
python -I -B code/check_report_cut.py
```

```text
Cases 24576, peak budget 32/36
Connected with immediate reports 0, with one-tick delay 768
```

In all 768 surviving cases the hidden pair first acts in the last layer and touches the last rectangle in the sweep. Its report then arrives too late for the clearing rule to cut every path. A surviving tensor path alone does not establish that the circuit stores a qubit.

## Scope

These checks test individual constructions and proof steps on finite instances. They do not establish the spectral or asymptotic bounds, simulate the full decoder or certify memory performance against arbitrary attacks.

Two scripts come from an earlier archive. The [source notice](code/README.md#source-of-the-two-archived-scripts) gives their attribution and explains their section labels.
