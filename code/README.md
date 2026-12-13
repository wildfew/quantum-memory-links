# Reproducing the finite checks

Run the commands below from this `code/` directory. To run everything from the [repository root](../README.md), use `python run_all.py`.

The examples below were reproduced with Python 3.12.14 and Node.js 24.24.0. Python 3.10+ and Node.js 18+ suffice. Keep assertions enabled. The Python flags `-I -B` isolate the interpreter and suppress bytecode files. All ten commands exit with status zero on success.

## Reports, teleportation and feedback

| Command | Paper | Expected results |
| --- | --- | --- |
| `python -I -B check_report_cut.py` | D.3 | Across 24,576 cases, an input–output tensor path survives in 0 cases with immediate reports and 768 with a one-tick delay. |
| `python -I -B check_delay_and_lottery.py` | D.5, H.5 | 256 eligibility tables. First win 11/64, second win given the first 1/6, joint win 11/384. All 19,456 relay maps pass the unitarity test. The 1,024 clean maps agree with the ideal product. |
| `python -I -B check_adaptive_switching.py` | H.3 | 96 Pauli test cases, minimum detection probability 1/3 when a defect is present. 4,096 three-link teleportation maps and 4,096 measurement layers with 24,576 disjoint adjacent Bell measurements and 49,152 untouched endpoints in total. |

**Report timing.** Four 3 × 3 rectangles form a 6 × 6 grid. The program tries 96 hidden edges, 16 patterns of use and 16 sequences of local pairing directions, including installations that go unused. At each tick it clears the 20 seam sites, one scheduled rectangle and the rectangles in the arriving report. It tests connectivity in the undirected graph of gate tensors. The budget of 32 sites lies outside the size assumptions of D.3.

**Lottery.** Four jobs have independent fair eligibility bits in each of two rounds. In this example eligibility also marks a hit. A round with at least two eligible pending jobs selects one uniformly. The events tracked are job 0 winning first and job 1 winning second. Conditioning on job 0 winning raises its hit probability from 1/2 to 1.

**Relay.** The first step uses $T\otimes H$ or $T^\dagger\otimes I$, followed by CNOT or SWAP. Each step has 16 Bell outcomes. The first step has one clean case and 18 single-wire Pauli faults across three positions. The program removes the common Bell amplitude and compares matrix entries at tolerance $10^{-12}$. An unrotated Pauli inverse fails in 16 clean first-step cases.

## Private schedules and masks

| Command | Paper | Expected results |
| --- | --- | --- |
| `python -I -B check_private_switching.py` | §5.1, G.3 | 20,160 injections, 2,520 balanced tables, 4,096 seeds, 1,024 layouts and 41 job subsets. The largest joint hit probability divided by the product of the marginals is 80/63. Of 11,025 nonzero difference pairs, 735 survive key reuse and none survive fresh keys. |
| `node check-private-memory.cjs` | §§3.2, 5.1 | 256 mask pairs and two private outcomes. The maximum entry error is below $10^{-12}$ with fresh keys and about 0.0424 with reuse. Separate counts give 1,280 depolarization histories, 495 placements and 14,400 support pairs. |

The scheduling example uses a synthetic occupancy pattern. The two-tick matrix test retains the reference and the attacker’s register and compares each private outcome separately. One processor wire starts entangled with the attacker, so this test isolates the cancellation identity outside the paper’s public initialization.

## Routing, quotient graphs and moving cuts

| Command | Paper | Expected results |
| --- | --- | --- |
| `python -I -B check_secret_routing.py` | F.2–F.5 | 2,080 port arrivals, 272 shifts, 722 transfers, 2,256 asynchronous batch changes, 9,216 layouts and 160,220 parameter cases. Mean clipped active and waiting loads are 27/52 and 1/2. |
| `node check_routes.cjs` | C.2 | Group sizes 1–3, 6,578 port and permutation choices and 63 matching layers. The peak support is 2 over 121,978 subintervals counting both directions. |
| `python -I -B check_lsv.py` | B.2, B.3, B.5 | At $q=27$, the reduction kernel has 19,683 elements. At one lift, 28 labels and 784 faces pass. The quotient has 9,828 vertices, degrees 778–801, 3,863,552 edges and 7,727,104 distinct ports. |
| `python -I -B verify_geometry.py` | §3 | Of 262,144 schedules on 49 wires, 0 cross with both guards, 262,016 with only the incoming guard and 252,800 with only the outgoing guard. Also checks 9,446 nearest-neighbor schedules and 32 integer maps of rank at most one. |
| `node verify_routing.mjs` | C.1–C.2 | 40,320 binary Cartesian permutations, ten tile routing trials and 651,698 group-path cases. Each tile size and label width appears twice, once for reversal and once for a seeded permutation. |

The transfer trials use seed 137 and include reversal of a partial schedule on labeled wires in cyclic coordinates. They omit physical tile compilation. The group check enumerates the smaller group and the reduction kernel. It does not enumerate the full larger group or test the spectral estimate.

## Source of the two archived scripts

[verify_geometry.py](verify_geometry.py) and [verify_routing.mjs](verify_routing.mjs) are unchanged copies from `fixed-link-qec/verification/` in Qiwei Zhang and Weijian Liu, [*Optimal adversarial fault tolerance on a square grid with fixed links*](https://doi.org/10.5281/zenodo.25131620), Zenodo. The [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) notice applies to that source. The F.1 label printed by `verify_geometry.py` refers to the moving cut in that paper. The tables above use the section numbers of *Optimal long-range link counts for quantum memories with secret matchings*.
