# Optimal long-range link counts for quantum memories with secret matchings

**Qiwei Zhang and Weijian Liu**

Weijian Liu (corresponding author) · Georgia Institute of Technology, Atlanta, GA, USA  
[weijian.liu.dev@gmail.com](mailto:weijian.liu.dev@gmail.com) · [ORCID 0009-0004-4771-2539](https://orcid.org/0009-0004-4771-2539)

## Abstract

A long-range gate can carry quantum information across an erased strip of a two-dimensional memory. Yet an adversary that knows the endpoints can close the crossing. Here we determine the number of extra links needed on a square grid of $N$ qubits when an adversary with quantum memory can corrupt $b$ sites after each layer, including idle and correction wires. Encoding and terminal recovery are ideal. Classical control is private, instantaneous and reliable. For a sufficiently small fixed fault fraction $b/N$, a public matching needs $\Theta(N)$ links to store $k$ qubits for $T\ge\lceil4N/b\rceil$ layers. Sampling the matching once in secret reduces the cost to $\Theta(\min\{N,k+\log(T/\varepsilon)\})$, the optimal peak use even for an adaptive switch. These bounds hold up to a constant encoding rate at entanglement infidelity $0<\varepsilon\le\varepsilon_0<1/2$, averaged over private choices for each attack. The public encoding is identical for every draw. Fresh Pauli masks make the distribution of fault paths independent of the installation. For one qubit stored for $N^2$ layers at infidelity $N^{-3}$, the same $\Theta(\log N)$ links serve every correction cycle. Reporting used pairs after $d\ge1$ layers multiplies the installation cost by $\lceil T/d\rceil$ up to the linear cap. At lower fault fractions the peak cost depends on the area available for encoding and on whether local tests can guide the choice of pairs.

<a id="intro"></a>

## 1. Introduction

Consider a square array of $N$ qubits in which an entire column has just been erased. A nearest-neighbor circuit can refill the column from either side. An adversary can erase those boundary sites again, however, and spend the rest of its fault budget advancing across the array. A single long-range SWAP can put a qubit behind this moving boundary. Whether it survives depends on who knew the endpoints when the faults were chosen.

Encoding a qubit distributes its information over many sites \[[1](#ref-1)\]. In two-dimensional topological memories \[[2](#ref-2)\], geometry constrains the distance $d_{\rm code}$ and the number $k$ of logical qubits. For local commuting projectors, $k d_{\rm code}^2=O(N)$ \[[3](#ref-3)\]. When $k d_{\rm code}^2/N$ diverges, a stabilizer code embedded in the plane needs $\Omega(\max\{k,d_{\rm code}\})$ long interactions \[[4](#ref-4), Theorem 1.2\]. A second geometric constraint comes from the circuit. Locality limits the speed of check measurements \[[5](#ref-5)\] and can increase the space needed for correction \[[6](#ref-6)\]. Thin planar layouts with long edges \[[7](#ref-7)\] and local simulations with extra workspace \[[8](#ref-8)\] trade one resource for the other.

Quantum low-density parity-check (LDPC) codes make the distinction concrete. Expander codes allow constant space overhead for fault tolerance \[[9](#ref-9)\], and good quantum LDPC codes combine positive rate with linear distance \[[10](#ref-10), [11](#ref-11), [12](#ref-12)\]. Implementing repeated checks requires a schedule of couplings, as in proposed low-overhead memories \[[13](#ref-13)\]. The same physical link may serve many gates over the lifetime of the device.

Which links can be reused depends on the noise model. Threshold theorems admit several forms of correlated noise \[[14](#ref-14), [15](#ref-15), [16](#ref-16)\], and even a line can support positive-rate storage under local stochastic noise \[[17](#ref-17)\]. A budget of $b$ sites per layer lets an adversary concentrate all $b$ faults on the same sites indefinitely \[[18](#ref-18)\]. With exact recovery on a square grid, the sustainable budget for a public matching of $s$ links scales as $\sqrt N+s$ \[[19](#ref-19)\]. Even a controller free to change partners at every tick faces the same obstruction at zero error. Allowing a small error changes the question.

*How many long-range links does a quantum memory need if their locations can be kept secret?*

Here we show that a single matching drawn before storage can be as economical as a switch that can choose new partners after each measurement. Take one logical qubit, $T=N^2$ layers and target entanglement infidelity $\varepsilon=N^{-3}$. At a sufficiently small fixed fault fraction $b/N$, a public matching requires $\Theta(N)$ links. A secret matching requires $\Theta(\log N)$ in total. Even the most flexible private switch needs that many pairs in some layer. [Table 1](#table-1) gives the general law for a fixed fault fraction.

The encoding presents an immediate difficulty. The adversary knows where the data start, and the encoder must use the same isometry for every matching. We use the first layer to swap an encoded block into privately sampled cells ([Fig. 1](#fig-1)). A separate port in each cell serves each neighbor in the correction circuit. This separation of the incoming link from the correction ports makes all the installed pairs disjoint.

<a id="fig-1"></a>

![Two draws route the same public sources to different cells. In a selected six-site cell, site 0 receives the state and sites 1–5 serve as ports.](figures/installation.svg)

**Figure 1. A single secret matching serves both loading and correction.** Left, the same public sources $S_1,S_2$ feed different six-site cells in draws I and II. Solid lines show installed links and dashed lines show alternatives in the other draw. Right, each source swaps its state into site 0 in the first layer. The thin horizontal edges are grid edges. Sites 1–5 provide distinct ports for the neighbors of the virtual wire. The link between ports can be used in every correction period. The bottom row identifies the resource counted in each architecture.

The adversary can still probe the array on every tick. Secret randomization is familiar from adversarial communication \[[20](#ref-20)\] and quantum authentication \[[21](#ref-21), [22](#ref-22), [23](#ref-23)\]. Here the same installation has to withstand repeated probes by an adversary that keeps a quantum register. Fresh Pauli masks turn the attack into a distribution over fault sequences \[[24](#ref-24), [25](#ref-25)\]. The useful property is that every draw of the matching gives **the same distribution**. We can therefore fix a fault sequence first and ask how many of the sampled cells it hits.

The converse counts the quantum information that survives a moving cut. Width alone requires enough crossings to carry $k$ qubits. Reliability imposes a second cost, since each sweep gives the adversary another chance to close every crossing. For independent reported erasures, a related argument gives a spacetime lower bound \[[26](#ref-26), Theorem 1\] of order $T(k+\log(T/\varepsilon))$, attained below threshold even with noisy correction \[[27](#ref-27), Corollary 3.3\]. A spacetime bound alone leaves open how many distinct pairs have to span a long distance.

The public cut and routing bounds come from Ref. \[[19](#ref-19)\]. In an unpublished draft, *Adversarial fault budgets for square-grid quantum memory with fixed links or private rewiring*, we developed the reversible decoder and obtained the fixed-fraction switching bound with a schedule sampled in advance. Here a single matching attains the same order in total installed links.

The equivalence breaks down as the fault fraction falls. A longer sweep gives the controller time to serve several wires in succession. Choosing pairs after local tests can then reduce peak use by a further factor of order $\log L/\log\log L$ along suitable families with $L=N/b\to\infty$. A small input region shortens the time available for the first transfer. A stream of reports about used pairs limits the time available to reuse each port.

[Section 2](#model) states the fixed-fraction law ([Theorem 1](#theorem-1)). To prove it we bound the crossings that survive a sweep in [Sec. 3](#cuts), build a positive-rate memory with an exposed decoder in [Sec. 4](#theorem-2) ([Theorem 2](#theorem-2)) and hide its ports in [Sec. 5](#paths). We then vary the fault budget and allow a single disclosure in [Sec. 6](#variable) ([Theorem 3](#theorem-3)), restrict the encoder in [Sec. 7](#ports) ([Theorem 4](#theorem-4)) and introduce delayed reports in [Sec. 8](#reports) ([Theorem 5](#theorem-5)). [Section 9](#discussion) closes with implications for hardware. [Appendix A](#sec-a) gives the cut and masking proofs, [Appendices B](#sec-b) and [C](#sec-c) the decoder and routing, and [Appendix D](#sec-d) the proof for delayed reports. [Appendices E](#sec-e) and [F](#sec-f) treat installation and input transfer, and [Appendices G](#sec-g) and [H](#sec-h) prove the switching bounds.

<a id="model"></a>

## 2. Storage model and optimal link counts

A tick consists of a quantum layer followed by a fault slot. Each of the $N=m^2$ sites on a square grid holds one qubit. A layer applies quantum instruments to disjoint sets of one or two wires. Two-wire operations may use grid edges and the extra pairs allowed in that tick. All pairs take one tick regardless of length or crossings. The $N$ wires include the workspace for correction, and idle wires face the same faults as active ones.

We use natural logarithms, write $[x]_+=\max\{x,0\}$ and use $\asymp$ and $\lesssim$ for equality and inequality up to constant factors. [Table 2](#table-2) collects the main notation.

<a id="sec-2-1"></a>

### 2.1. Connections and private control

**Link allowances.** The integer allowance $s\ge0$ counts only extra pairs. Each of the following limits holds for every realization of the controller's private choices and every execution.

* A **public matching** consists of at most $s$ disjoint pairs installed for the entire run. A **public list** permits up to $s$ candidate pairs for each tick. All lists are public before storage begins. Candidates may share endpoints, and the controller privately chooses a disjoint subset for use.
* A **secret matching** consists of at most $s$ disjoint pairs sampled privately once before encoding, independently of the input. The same matching must serve all $T$ ticks.
* A **private schedule** reserves at most $s$ disjoint pairs for each tick before storage begins. An unused reservation still counts. A **private switch** can choose the pairs adaptively and pays for the maximum number actually used in any tick.

In all five models the controller may adapt operations to its record, subject to the available pairs. Write $s_{\rm fix},s_{\rm pub},s_{\rm sec},s_{\rm pre},s_{\rm pr}$, respectively, for the least feasible allowances. Repeating a matching gives a schedule, and allowing more choices gives

$$
 s_{\rm pr}\le s_{\rm pre}\le s_{\rm sec}\le s_{\rm fix},
 \qquad s_{\rm pr}\le s_{\rm pub}\le s_{\rm fix}.
$$

The adversary knows the protocol, the public connections, the encoding and its location, $T$ and the law of all private choices. During storage it can probe the wires through the fault slots. In the baseline experiment it receives no other information about the realized connections, operations, outcomes, masks or reset environments. Each party retains its own records. The controller has instantaneous, reliable private classical computation, communication, storage and fresh randomness between ticks.

All constructions work with the entire layer chosen before it starts. In proving lower bounds we give the controller additional freedom to use an outcome immediately on as yet unused wires of that layer. The timing matters for [loading](#cat) and for [selecting routes](#adaptive-switch).

A single public, ideal isometry encodes the input for every private draw. The first fault follows layer one. After exactly $T$ ticks, an ideal global recovery has access to the wires, clock and controller's record. The protocol fixes the encoding and recovery independently of the attack. We charge neither operation to the storage time.

<a id="sec-2-2"></a>

### 2.2. Faults and accuracy

**Faults.** The site budget $b$ is an integer with $0\le b\le N$. We use $L=N/b$ only for $b>0$. In each slot the adversary may act jointly on up to $b$ wires and a persistent quantum memory of arbitrary finite dimension. All constructions also tolerate the larger class of instruments with Kraus operators

<a id="eq-1"></a>

$$
 E_{\nu j}=\sum_{\operatorname{wt}(P)\le b}P\otimes B_{\nu jP},
 \qquad \sum_{\nu,j}E_{\nu j}^\dagger E_{\nu j}=I. \tag{1}
$$

Here $P$ ranges over phase-free tensor Paulis, weight counts nonidentity factors, $\nu$ labels the adversary's observed outcome and $j$ a Kraus index. The coefficients act on the adversary's memory and may depend on its record at the beginning of the fault operation. A coherent sum can involve more than $b$ sites overall. The memory starts independent of the input, reference and controller's secrets. For general outcome spaces the sums over outcomes denote integrals as in [Appendix A](#sec-a).

For the baseline lower bounds it suffices to test deterministic Pauli sequences fixed before the run. In the [disclosure variant](#leakage) the sequence may depend on the initial message. The [delayed-report experiment](#reports) permits the adversary to react to reports as they arrive.

Let $\mathcal N_{\mathcal A,\omega}$ be the logical channel for a causal attack $\mathcal A$ and a fixed private random tape $\omega$, averaged over all measurement records without postselection. The tape includes the configuration draw. Write $\mathcal N_{\mathcal A}=\mathbb E_\omega\mathcal N_{\mathcal A,\omega}$. To test the memory, store half of a maximally entangled state with an untouched $k$-qubit reference. For its normalized projector $\Phi_k$ we require

$$
 F_{\rm e}(\mathcal N_{\mathcal A})
 =\operatorname{Tr}\big[\Phi_k(\mathrm{id}\otimes\mathcal N_{\mathcal A})(\Phi_k)\big]
 \ge 1-\varepsilon
 \quad\text{for each }\mathcal A.
$$

The Bell overlap is linear, so this fidelity is $\mathbb E_\omega F_{\rm e}(\mathcal N_{\mathcal A,\omega})$. The same attack rule applies to all draws, using only the information available at the time. A rare draw may fail even though the resource bound holds for every draw. If the adversary learns the installed matching before storage, the public-matching lower bound applies to every draw.

All upper bounds meet the stronger criterion $\epsilon_\diamond=\tfrac12\|\mathcal N_{\mathcal A}-\mathrm{id}\|_\diamond\le\varepsilon$. This bounds the trace distance for every input with a reference and hence the infidelity for the Bell test. At zero error the Choi matrix fixes the channel to be the identity.

<a id="sec-2-3"></a>

### 2.3. A fixed fault fraction

<a id="theorem-1"></a>

**Theorem 1 (optimal link counts).** There exist absolute constants $\beta_0,\rho_0>0$. Fix $0<\beta\le\beta_0$ and $0<\varepsilon_0<1/2$. For sufficiently large $N=m^2$, take $b=\lceil\beta N\rceil$, $1\le k\le\rho_0N$ and $T\ge\lceil4N/b\rceil$. In the baseline experiment the minimum allowances in [Table 1](#table-1) hold uniformly for $0<\varepsilon\le\varepsilon_0$. At $\varepsilon=0$ all five minima are $\Theta(N)$.

<a id="table-1"></a>

**Table 1. Optimal numbers of extra pairs at fixed fault fraction.** A matching counts installed links over the entire run. Lists and switches count a maximum over ticks. The constants may depend on $\beta$ and $\varepsilon_0$.

| Resource minimized | Public information about the pairs | Order of the minimum |
| --- | --- | --- |
| $s_{\rm fix}$, links in a fixed matching | The matching | $\Theta(N)$ |
| $s_{\rm pub}$, candidate pairs per tick | All candidate lists before the run | $\Theta(N)$ |
| $s_{\rm sec}$, links in a matching sampled once | The sampling law | $\Theta(\min\{N,k+\log(T/\varepsilon)\})$ |
| $s_{\rm pre}$, private pairs scheduled in advance | The distribution of reservations | $\Theta(\min\{N,k+\log(T/\varepsilon)\})$ |
| $s_{\rm pr}$, pairs used per tick with private switching | The protocol for choosing pairs | $\Theta(\min\{N,k+\log(T/\varepsilon)\})$ |

The equality of the last three orders has two parts. Even a switch that chooses pairs in response to measurements must leave enough crossings in each sweep (Sec. 3). A single matching can supply all of them by reusing the ports of a protected block (Secs. 4–5). The duration condition gives the adversary time for a sweep. For short runs, terminal recovery alone can suffice.

<a id="table-2"></a>

**Table 2. Notation and scales for the storage experiment.** Symbols local to a proof are defined where they occur.

| Symbol | Meaning |
| --- | --- |
| $N=m^2$, $k$, $T$ | Physical sites, logical qubits and storage ticks |
| $b$, $L=N/b$ | Sites the adversary can corrupt per slot and time to spend $N$ faults ($b>0$) |
| $s$ | Allowed number of extra pairs, counted as in [Table 1](#table-1) |
| $F_{\rm e}$, $\varepsilon$, $\epsilon_\diamond$ | Entanglement fidelity, allowed infidelity and half diamond distance |
| $M$, $D$ | Virtual block size and, in Sec. 5, candidate cells per wire |
| $J=T/L$, $R=\log(J/\varepsilon)$ | Duration in units of $L$ and the reliability parameter in Secs. 6–7 |
| $U$, $F$, $P_U$ | Allowed input region, its area and its edge boundary in Sec. 7 |
| $d$, $s_d$ | Reporting delay and minimum installation at that delay in Sec. 8 |

<a id="cuts"></a>

## 3. Lower bounds from a moving cut

To destroy entanglement with a reference, it suffices to interrupt the quantum wires that connect the beginning of a storage interval to its end. Classical records may still cross the cut. We first count the wires needed to transmit $k$ qubits, then ask how often an adversary can interrupt all of them.

<a id="sec-3-1"></a>

### 3.1. One sweep

Order the grid by columns, from top to bottom within a column. For a prefix $I$, let $\partial I$ be the sites in $I$ with a grid neighbor outside $I$. Then $|\partial I|\le m$. If the last column is filled down to row $j$, only its first $j$ sites and the last $m-j$ sites of the preceding column can contribute.

Number the ticks of a window of length $\ell$ locally from $1$ to $\ell$. Start with $I_0=\varnothing$ and choose nested prefixes $I_1,\ldots,I_\ell$ in advance. In slot $t$ completely depolarize the sites in

$$
 (I_t\setminus I_{t-1})\ \cup\ \partial I_{t-1}.
$$

The first set advances the cut. The second prevents the part already swept from receiving the input again through grid gates.

An extra gate crosses the cut in layer $t$ if exactly one endpoint lies in $I_{t-1}$. Let $C_t$ collect these **inside** endpoints, with $C_1=C_{\ell+1}=\varnothing$. To close a crossing, cut the incoming segment of its inside wire in slot $t-1$ and the outgoing segment in slot $t$. Thus it suffices to depolarize $C_t\cup C_{t+1}$ in slot $t$. With public lists we can include all listed crossings, whether used or idle. With private choices the containment of the required sites in the attack sets will be an event checked on the realized history.

<a id="lemma-1"></a>

**Lemma 1 (surviving indices).** Consider a sweep by single-site depolarizations, with no quantum memory carried across the cut by the attack. Refine the history by fixing the classical records and all Kraus labels, using rank-one Kraus operators for the depolarizations. If all extra crossings are closed, at most $u=N-|I_\ell|$ binary quantum indices connect input to output across the cut. If $g$ crossings lack one or both guards, at most $r=u+2g$ indices remain, with $g\le s(\ell-1)$. The branch contributes at most $\min\{1,2^{r-k}\}$ times its Bell-input probability to the recovered entanglement fidelity.

A depolarized wire has rank-one Kraus operators. On a fixed branch it therefore carries no quantum index across the cut. Expanding the remaining $r$ binary indices gives at most $2^r$ product terms, which bounds the Schmidt rank and hence the Bell overlap \[[28](#ref-28)\]. [Sec. A.2](#sec-a-2) gives the gate assignment and the full count, extending the sweep of Ref. \[[19](#ref-19), Appendix F.1\].

For public lists, guarding the ordinary boundary costs at most $m$ faults and guarding the extra crossings costs at most $2s$. The remaining faults advance the cut. Allowing for the two ends of the interval, fidelity above $1/2$ requires

<a id="eq-2"></a>

$$
 b\le \frac{N-k}{T}+(1-1/T)(m+2s). \tag{2}
$$

A public matching improves $m+2s$ to $m+s$, since each fixed link adds at most one site to the boundary. Equation [(2)](#eq-2) also holds for private choices at zero error. Guessing every required guard then has positive probability, which already rules out perfect recovery if the cut leaves fewer than $k$ indices. At a fixed fault fraction, $N/T\le b/4$ and $m=o(b)$ force $s=\Omega(N)$ in both cases.

**Private choices.** Assume $F_{\rm e}>1/2$ for every attack. For $b\ge m$, advance by $b$ sites in the first slot and $b-m$ thereafter, stopping at the end of the order. Leave extra gates unguarded. Each crossing contributes at most two indices, so every $1\le\ell\le T$ gives

<a id="eq-3"></a>

$$
 k\le [N-\ell b+(\ell-1)m]_+ +2s(\ell-1). \tag{3}
$$

For $\ell=\lceil4N/b\rceil$ in Theorem 1, the first term vanishes for large $N$. We conclude $s\ge1$ and $s=\Omega_\beta(k)$. This gives the cost of width. We next show why even one qubit becomes expensive when the requested error is small.

<a id="sweeps"></a>

<a id="sec-3-2"></a>

### 3.2. Repeated sweeps against a private switch

Suppose $64m\le b\le N$, set $L=N/b$, $\ell=\lceil4L\rceil$, and assume $T\ge\ell$. Let $J_0=\lfloor T/\ell\rfloor$. Use $J_0$ consecutive disjoint windows of length $\ell$. At the start of each, begin a new sweep. Balance the increments so all $N$ sites are swept with at most $\lceil N/\ell\rceil$ new sites per tick. Also depolarize an independent uniform $r_0=\lfloor b/2\rfloor$ element subset $H_t$ of all the wires at every slot. Overlap with the ordinary sweep is allowed. The cost is at most $\lceil N/\ell\rceil+m+r_0\le b$ for large $N$.

Call a window **covered** when $C_t\cup C_{t+1}\subseteq H_t$ throughout it, with $C_t$ now formed from the actual extra gates. A covered window leaves no quantum indices. By Lemma 1 and the rank-one representation,

$$
 \overline F_{\rm e}\le 2^{-k}+(1-2^{-k})\Pr(\text{no covered window}).
$$

Here the bar denotes averaging over the sampled sets. Coverage depends only on those sets and the processor’s classical record, including its private choices.

<a id="lemma-2"></a>

**Lemma 2 (hidden guards).** For $s\le b/128$ and all sufficiently large $N$,

<a id="eq-4"></a>

$$
 \Pr(\text{no covered window})\le
 \exp\!\left[-\tfrac12 J_0\left(\frac{r_0}{16N}\right)^{2s\ell}\right]. \tag{4}
$$

Later crossings may depend on the damage in earlier layers. To compute the probability in [(4)](#eq-4), represent each extra depolarization by a uniform Pauli. A quarter of the sampled sites receive an identity on average. Even after fixing all Pauli words and the entire controller record, those extra sites are still uniform among the positions outside the nonidentity support. They can therefore cover crossings chosen in response to earlier faults. We then discard the Pauli labels and return to the rank-one representation to bound the fidelity. [Sec. A.3](#sec-a-3) proves [(4)](#eq-4) and combines it with [(3)](#eq-3) to obtain, for $0<\varepsilon\le\varepsilon_0<1/2$,

<a id="eq-5"></a>

$$
 s_{\rm pr}\ \ge\ c_1
 \min\left\{b,\ \max\left\{1,\frac{k}{L},
 \frac{\log(T/(L\varepsilon))}{L\log(eL)}\right\}\right\}. \tag{5}
$$

The constant $c_1>0$ can depend on $\varepsilon_0$. The term $k/L$ counts the crossings needed in one sweep. The logarithm in the numerator counts repeated chances to close them. At fixed $\beta$, $L$ is bounded, and [(5)](#eq-5) proves the private lower bound in Theorem 1. The same attack works against the less flexible private schedule and secret matching.

<a id="theorem-2"></a>

## 4. Positive-rate storage with a faulty correction circuit

The same circuit plays two roles. On the full grid it meets the public bound. On a smaller set of $M$ virtual wires it protects the data inside the private constructions. In the latter role the circuit has to tolerate faults introduced while its gates are being routed, and recovery may interrupt a correction period at any tick.

**Theorem 2 (public building block).** Let $N$ be a sufficiently large square and $0\le s\le N$. Set

$$
 P=\min\{N,m+s\},\qquad d=\min\{m,N/\max(1,s)\}.
$$

There are absolute constants $\rho,\tau,c,\zeta,C_0>0$ and a public matching of at most $s$ extra pairs supporting a memory of period $\ell\le C_0d$. For $1\le k\le\rho N$ a single terminal recovery, given the clock phase, recovers the logical input exactly after any finite number of ticks against [(1)](#eq-1) with $b\le\lfloor cP\rfloor$. More generally, the weight allowances can vary by slot provided their sum in each aligned period, including a final partial period, is at most $\zeta N$.

The guarantee extends to initial data in the span of the encoded block under Paulis of weight at most $t=\lfloor\tau N\rfloor$. The target is then the initial logical marginal defined in [Sec. B.6](#sec-b-6), including its correlations with any reference. All correction hardware fits on the $N$ sites. The layout and schedule can be computed deterministically in polynomial time.

The circuit uses a clock, one-wire gates $\mathsf H,X,Z,\operatorname{diag}(1,e^{\pm i\pi/4})$, controlled NOT, SWAP and reset to zero. No syndrome or correction decision is sent to an external classical decoder. The full interaction graph on physical sites has degree at most five. For $s=N$ the period is bounded by a constant, and the memory tolerates a positive fraction of faulty wires in every layer.

The proof combines three ingredients. A constant number of parallel decoding sweeps reduces the weight of old errors. Reversible implementation limits how far a new fault can spread. A quotient of the code graph lets one matching route the whole circuit. [Appendices B](#sec-b) and [C](#sec-c) give the construction and its constants.

**Partial correction.** Single-shot correction uses a single round of syndrome measurements to control the residual error \[[29](#ref-29), [30](#ref-30)\]. For quantum Tanner codes a bounded number of parallel updates suffices for contraction \[[31](#ref-31), Theorem 4.20\]. In the present circuit even the registers that compute the correction can be corrupted. We apply the exact-syndrome estimate to the ideal part of the circuit and propagate the new faults separately. This separation also appears in the spacetime analysis of Bharti *et al.* \[[27](#ref-27), Lemma 3.2\].

Each period starts by resetting the scratch wires. Every subsequent layer is unitary until the next reset. Consider first the ideal circuit on an incoming Pauli of weight $v\le t$. A fixed number of parallel sweeps of the quantum Tanner decoder \[[31](#ref-31), Theorem 4.20\] leaves reduced weight at most $v/8$ in each Pauli sector. The residual therefore has a representative of weight at most $v/4$.

For a complete period, conjugate each new fault through the remaining ideal gates to the end. The unitary depth before routing is a constant $g$. In each simulated layer, each wire label takes part in at most one gate other than a routing SWAP. A one-wire operator therefore spreads to at most $F=2^g$ wires through any part of the circuit, forward or backward. For slot allowances $b_j$, every term of the resulting operator expansion has a data representative satisfying

<a id="eq-6"></a>

$$
 v_{\rm next}\le v/4+F\sum_j b_j. \tag{6}
$$

**Stopping during correction.** At an interior stop, undo the executed unitary prefix on all wires, including any unfinished routing. Conjugation now moves each new fault back to the output of the reset. The weight bound becomes $v+F\sum_j b_j$, with the sum over executed slots including the reset slot. Choosing $\zeta=\tau/(8F)$ keeps a completed period within radius $t$ and an inverted prefix within radius $2t$. At a period boundary simply omit the inversion. In either case the very same data decoder acts on the radius-$2t$ span. [Sec. B.6](#sec-b-6) proves this assertion for coherent sums before any averaging over records.

**Why a single matching suffices.** The code uses a large graph with vertices indexed by group elements. A smaller quotient groups these vertices so that every group needs only a bounded number of neighboring groups for the entire decoder. Lay each group along a grid path. Assign a distinct port on the path to each neighbor, then join corresponding ports once. Within a path the same wire can serve as both workspace and port. For $s>m$, there are order $s$ paths, each of length $O(N/s)$. For $s\le m$, ordinary grid routing takes $O(m)$ ticks per disjoint layer. [Appendix C](#sec-c) proves the routing time and support bounds. This gives $\ell P\le2C_0N$, so $c\le\zeta/(2C_0)$ is sufficient.

**The public tradeoff.** Let $b_{\max}$ denote the largest tolerable per-tick budget for a prescribed duration $T\ge1$. For $1\le k\le\rho N$ the following estimate holds for both public architectures at $0\le\varepsilon<1/2$ and for all five architectures at $\varepsilon=0$.

<a id="eq-7"></a>

$$
 b_{\max}(N,k,T,s,\varepsilon)
 =\Theta\!\left(\min\{N,m+s+N/T\}\right). \tag{7}
$$

Inequality [(2)](#eq-2) and $b\le N-k$ give the upper bound. Theorem 2 supplies the $m+s$ scale capped at $N$. If $N/T$ dominates, keep the encoded block idle, accumulating weight at most $\tau N/2$ when $b\le\tau N/(2T)$. The better of these two procedures proves [(7)](#eq-7).

For the inverse question, [(7)](#eq-7) alone cannot resolve the transition where two terms have comparable size. It does give two useful guarantees. There is a constant $c_2>0$ such that no links are needed when $b\le c_2(m+N/T)$. When $b\ge4(m+N/T)$ and $b\le cN/2$, [(2)](#eq-2) requires order $b$ public pairs, and Theorem 2 with allowance $\lceil b/c\rceil$ suffices. The public entries and the zero-error upper bound in Theorem 1 follow for sufficiently small $\beta_0$. We will also use this exact $O(b)$ construction when a private scheme runs out of space.

<a id="paths"></a>

## 5. Reusing a secret matching

<a id="sec-5-1"></a>

### 5.1. A common distribution of Pauli paths

A wire protected by the code can still reveal its location to an adversary that probes it repeatedly. To hide the placement we apply a fresh Pauli mask to every wire, including idle wires \[[32](#ref-32)\]. Let $Q_0=I$ and draw independent uniform tensor Paulis $Q_j$ at subsequent ticks. In place of layer $\mathcal C_j$ perform

$$
 \operatorname{Ad}_{Q_j}\circ\mathcal C_j\circ\operatorname{Ad}_{Q_{j-1}^\dagger},
 \qquad \operatorname{Ad}_U(X)=UXU^\dagger.
$$

The terminal decoder first undoes $Q_T$. The frame changes are local and can be folded into the disjoint instruments, including resets and identities. Uniform independent symbols use $2N$ fresh secret bits at every physical tick. A smaller family suffices below. The intended circuit is independent of the mask keys.

<a id="lemma-3"></a>

**Lemma 3 (Pauli paths).** In the baseline experiment fix a causal attack satisfying [(1)](#eq-1). Let the placement and the entire random tape of the intended circuit be sampled independently of the masks, the logical input and the initial adversary state. For each realization of this draw the processor may adapt to its own outcomes. After averaging over the masks, its dynamics in the intended frame are a mixture over sequences of Pauli faults of weight at most $b$ per slot. The same distribution of paths works for every draw and every logical input.

*Proof.* Fix the intended draw and a classical history of both parties. Combining adjacent frames leaves $Q_j$ only in the effective fault

$$
 (Q_j^\dagger\otimes I)E_{\nu l}(Q_j\otimes I)
 =\sum_P\chi_{Q_j}(P)\,P\otimes B_{\nu lP},
$$

where $\chi_Q(P)$ is the commutation sign. Average the unnormalized branch. For each pair $P,P'$ on the ket and bra, the factor $\mathbb E[\chi_{Q_j}(P)\chi_{Q_j}(P')]$ is $\mathbf1_{P=P'}$. The coefficients are fixed at the specified history, even if that history's likelihood depends on the masks. This is the Pauli twirl \[[23](#ref-23), Lemma 2.1\] applied separately at each slot, retaining the memory register and recorded outcome $\nu$. For temporal Pauli randomization and correlated trajectories see Refs. \[[24](#ref-24), Sec. III\] and \[[25](#ref-25), Theorem 4\].

Taking the normalized partial trace over the processor in the completeness relation [(1)](#eq-1) gives $\sum_{\nu,l,P}B_{\nu lP}^\dagger B_{\nu lP}=I$. For a refined path including its words, outcomes and Kraus indices, let $B_j$ be its selected memory operator. If the initial adversary state is $\sigma$, the path has weight

$$
 \operatorname{Tr}(B_T\cdots B_1\sigma B_1^\dagger\cdots B_T^\dagger).
$$

For a fixed refined path the remaining processor circuit inserts the indicated Paulis. It is trace preserving after summing over its own outcomes, since each subsequent choice specifies a complete instrument. The attack receives none of these outcomes. Thus the displayed trace gives the entire path weight, and completeness makes the weights sum to one. A path may have temporal correlations. A location chosen in response to a measured fault may depend on that path, even though the initial random tape and the path are independent. $\square$

If the attacker receives reports determined by the draw alone, the same calculation holds at fixed draw. The weights through a given slot can then depend on the draw through the reports already received. [Sec. D.4](#fresh-cells) uses this prefix property.

<a id="mask-cost"></a>

The mask keys can be much shorter than the $2N$ bits used by a uniform Pauli. Distinct terms of [(1)](#eq-1) differ on at most $2b$ sites, so joint uniformity on every set of at most $\min\{2b,N\}$ sites suffices. The required number of fresh bits for these cancellations is $\Theta(b\log(eN/b))$ per tick for $1\le b\le N$ ([Sec. A.4](#sec-a-4)). [Sec. E.10](#private-bits) includes the coins for the layouts, tests and schedules.

<a id="sec-5-2"></a>

### 5.2. Sampling the sites of a protected block

Reserve $M$ disjoint pools of $D$ candidate cells each, one pool per virtual wire. Each cell is a small connected group of physical sites, and all cells are disjoint. Sample one cell privately, uniformly and independently in each pool. For a fixed set $U$ of physical sites, let $X_U$ count selected cells that meet $U$.

<a id="lemma-4"></a>

**Lemma 4 (sampling).** For $1\le h\le M$,

<a id="eq-8"></a>

$$
 \Pr(X_U\ge h)\le\binom Mh\left(\frac{|U|}{MD}\right)^h
 \le \left(\frac{e|U|}{Dh}\right)^h. \tag{8}
$$

*Proof.* Write $p_i$ for the fraction of cells hit in pool $i$. The probability is at most the sum of $\prod_{i\in A}p_i$ over $h$-subsets $A$. At fixed sum, averaging two entries cannot decrease this elementary symmetric polynomial. Terms containing one of the entries contribute the same total, and terms containing both have a nonnegative coefficient times their product. Repeated averaging of a largest and a smallest entry converges to equal entries. Now use $\sum_i p_i\le |U|/D$ and $\binom Mh\le(eM/h)^h$. $\square$

<a id="installation"></a>

<a id="sec-5-3"></a>

### 5.3. A loading port and five correction ports

The layout in [Fig. 1](#fig-1) uses Theorem 2 on a sufficiently large square of $M$ virtual wires, with allowance $M$. The virtual memory has rate at least $\rho$, fault budget $\lfloor cM\rfloor$, initial radius $\lfloor\tau M\rfloor$ and interaction degree at most five. Assume $M\le N/16$. Follow a snake path along successive rows of the square, reversing direction after each row. Reserve the first $M$ sites as public sources for the encoded block, including scratch. Split the remaining path into cells of six sites each. Make $M$ disjoint pools of

$$
 D=\left\lfloor\frac{N-M}{6M}\right\rfloor
 \quad\text{cells each},\qquad MD\ge N/16.
$$

In every selected cell, site zero holds the virtual wire. Assign its at most five virtual neighbors distinct ports among sites one through five. Install a link from each source to site zero of its selected cell, and one between the corresponding ports for each edge of the virtual graph. Ignore any link already provided by the grid. Every endpoint occurs at most once, so the installation is a matching with at most $M+5M/2$ extra links.

In the first tick swap every source into its selected cell. This is the only relocation. Subsequent layers run the virtual circuit in place. To perform one disjoint virtual two-wire layer, move each participating state along its six-site path to the appropriate port, apply the gates at the ports, and undo the local permutations. Allow five forward ticks, one gate tick and five return ticks. A reset layer takes one tick and resets only the prescribed virtual scratch. Idle and routing wires need no clean auxiliary states. In the absence of faults the return permutations restore every other wire.

Fix a Pauli path from Lemma 3. For each simulated layer let $U$ be the union of the fault supports in its at most eleven executed ticks. Include a final partial layer, completing it ideally in terminal recovery. The group boundaries are public and independent of placement. In a unitary layer a cell interacts with at most one partner. Conjugating the new faults by the remaining gates confines their action to the touched cells and their partners, apart from faults on unused sites. The ideal permutations restore the spectator labels. Consequently the new error acts on at most $2X_U$ virtual wires and possibly on auxiliary systems. Expanding it on those virtual wires gives [(1)](#eq-1). A reset layer incurs at most $X_U$ faults. In the first slot the state has already left the sources, so at most $X_U$ virtual wires acquire initial deviations.

Put $\theta=\min\{c/2,\tau,1/4\}$ and $h=\lfloor\theta M\rfloor+1$. If every layer and the relocation slot have $X_U<h$, the inner guarantee applies. Terminal recovery at virtual time zero also works. There are at most $T$ groups of executed ticks, $|U|\le11b$, and [(8)](#eq-8) gives

<a id="eq-9"></a>

$$
 \epsilon_\diamond
 \le T\left(\frac{176e b}{\theta N}\right)^h. \tag{9}
$$

Indeed the good paths and placements give the identity channel. The path and placement weights are input independent, and half the diamond distance between any two channels is at most one. The probability bound requires no independence across the layers.

Take $\beta_0$ small enough that $176e\lceil\beta N\rceil/(\theta N)\le1/2$ for sufficiently large $N$. Choose the least square $M$ above the fixed inner cutoff and at least $\max\{k/\rho,\theta^{-1}\log_2(T/\varepsilon)\}$. Then [(9)](#eq-9) is at most $\varepsilon$. If $M>N/16$, we have $k+\log(T/\varepsilon)=\Omega(N)$ and use the public exact memory instead. This proves all private upper bounds in Theorem 1. $\square$

The installation counts links in one draw. Across draws the public catalog can be larger. The loading step has at most $MD$ possible source links, and each virtual edge has at most $D^2$ possible port pairs. The catalog has size at most $MD+(5M/2)D^2=O(N^2/M)$. By [(2)](#eq-2) any public catalog in this regime needs $\Omega(N)$ candidates.

<a id="variable"></a>

## 6. Installation, scheduling and feedback at lower fault fractions

A sweep takes order $L=N/b$ ticks. When $L$ grows, a switch can divide one virtual layer into many batches. A fixed link can also carry several qubits in succession, but each transfer exposes the same two endpoints. The difference appears in the reliability term of the next theorem.

<a id="theorem-3"></a>

**Theorem 3 (dependence on the fault budget).** There are positive absolute constants $C,\beta_0,\rho_0$, with $C\ge128$ sufficiently large and $\beta_0,\rho_0$ sufficiently small, for which the following statements hold. Take sufficiently large $N=m^2$,

$$
 C\sqrt N\le b\le\beta_0N,\qquad
 1\le k\le\rho_0N,\qquad L=N/b,\qquad T\ge C L.
$$

Fix $0<\varepsilon_0<1/2$. For $0<\varepsilon\le\varepsilon_0$ write

<a id="eq-10"></a>

$$
 \begin{aligned}
 J&=T/L,\quad R=\log(J/\varepsilon),\quad
 k_0=\min\{k,b\},\quad y=L\sqrt{R/N},\\
 A&=\max\{1,(k+R)/L\},\qquad
 S(u)=\min\{b,\max\{1,k/L,u\}\}.
 \end{aligned} \tag{10}
$$

For each architecture in [Table 3](#table-3) the minimum number of pairs is $\Theta(S(u))$, with constants that may depend on $\varepsilon_0$. At $\varepsilon=0$ every cost is $\Theta(b)$. Both switches may use measurement results to choose operations. Only the adaptive switch may use them to choose new locations.

<a id="table-3"></a>

**Table 3. Link costs as the fault budget varies (Theorem 3).** For each row compare $u$ with the width cost $k/L$ and the minimum of one pair, then cap the result at $b$. The matching counts all installed links. A schedule counts peak reservations and a switch counts peak use.

| Resource | Reliability term $u$ |
| --- | --- |
| Public matching $s_{\rm fix}$ or public lists $s_{\rm pub}$ | $b$ |
| Secret matching $s_{\rm sec}$ | $R/\log(e+L\min\{1,R/k_0\})$ |
| Private switch with pair locations chosen in advance $s_{\rm pre}$ | $R/(L\log(e+y))$ |
| Private switch with feedback $s_{\rm pr}$ | $\max\{\min\{b/L^2,R/L\},R/(L\log(eL))\}$ |

Write $H$ and $P_*$ for $\max\{1,k/L,u\}$ in the secret matching and private schedule rows, respectively. The width cost comes from [(3)](#eq-3). The factor $J$ in $R$ counts the order of the number of sweeps in a run, each of which can destroy the stored entanglement. At fixed $L$ every private row reduces to the order in Theorem 1 in the common range of durations.

**When feedback helps.** For polynomial $T$ and $1/\varepsilon$, the two switching peaks agree up to constants. In fact they agree whenever $R=O(N^{1/3})$. If $R\le k+L$, the width and unit terms suffice. Otherwise $y^2\le R^3/N=O(1)$, so $R/L=O(b/L^2)$ and both reliability terms have order $R/L$. At much higher precision the peaks can separate, as [Table 4](#table-4) illustrates.

<a id="table-4"></a>

**Table 4. Changing only the tolerance.** Here $b=\lfloor N^{4/5}\rfloor$, $k=1$, $T=N$ and the encoder may use the whole grid. Entries give asymptotic orders. In the second row the last two columns attain the largest possible gain from feedback.

| Tolerance $\varepsilon$ | Public matching, installed | Public list, per tick | Secret matching, installed | Private schedule, reserved peak | Private switch, adaptive peak |
| --- | --- | --- | --- | --- | --- |
| $N^{-2}$ | $N^{4/5}$ | $N^{4/5}$ | $1$ | $1$ | $1$ |
| $\exp(-N^{3/5}\log L)$ | $N^{4/5}$ | $N^{4/5}$ | $N^{3/5}$ | $N^{2/5}\log L/\log\log L$ | $N^{2/5}$ |

<a id="gain"></a>

**Corollary 1 (largest gain from feedback).** Uniformly in Theorem 3,

$$
 \frac{s_{\rm pre}}{s_{\rm pr}}
 \lesssim \frac{\log(eL)}{\log(e+\log(eL))}.
$$

This order is attained along a family with $L\to\infty$.

*Proof.* Write $d=\log(eL)$. Applying a common floor and cap to two positive numbers moves their ratio toward one. Before applying either, the ratio of the scheduled to the adaptive reliability term is, using $R/L=y^2 b/L^2$,

$$
 \frac{\min\{\max\{1,y^2\},d\}}{\log(e+y)}.
$$

For $y\le1$ this ratio is bounded. On $1\le y\le\sqrt d$ the function $y^2/\log(e+y)$ increases. Above $\sqrt d$ the numerator stays at $d$. The maximum thus has order $d/\log(e+d)$.

For the first row of [Table 4](#table-4), $R\sim(14/5)\log N$, so both switching costs are bounded. For the second, $R\sim N^{3/5}\log L$ and $y^2\sim\log L$. Neither the lower cutoff nor the cap affects the private costs. Substitution gives the three different private orders in the table. $\square$

<a id="cat"></a>

<a id="sec-6-1"></a>

### 6.1. Loading a secret site without a long-range gate

A direct relocation would cost $M$ simultaneous pairs for $M$ virtual wires. We can avoid this peak by distributing the input across the candidate sites before storage begins. Put $D=\lfloor N/M\rfloor$ sites in each of $M$ disjoint pools. For each virtual wire use the public isometry

$$
 |0\rangle\longmapsto |0\rangle^{\otimes D},\qquad
 |1\rangle\longmapsto |1\rangle^{\otimes D}.
$$

Apply the tensor product of these isometries to the encoded virtual block with its workspace. The public encoding map is independent of the chosen locations. For a superposition this is a cat state, with the phase shared across the pool.

For switching, sample one survivor uniformly and independently in each pool. For a [fixed installation](#installed-construction), choose one candidate path uniformly per group, with the wires of a group sharing that choice. Measure all other sites in the $X$ basis in layer one. If $a$ is the parity of the minus outcomes, the branch map from the virtual qubit to its survivor is $2^{-(D-1)/2}Z^a$. This identity holds on inputs entangled across pools and with the reference. A related parity measurement localizes entanglement in anonymous transmission \[[33](#ref-33), Protocol 2\].

The controller may wait until the next layer to apply $Z^a$. Mask the survivor before the first fault, remove the mask at the start of the next layer and fold the correction into that layer, or into recovery when $T=1$. On each path in Lemma 3 the correction commutes through the first fault up to a sign. Thus loading takes one parallel tick. Its cost in input area becomes important in Sec. 7.

<a id="sec-6-2"></a>

### 6.2. Sharing a switch across a virtual layer

Choose a small constant $0<\eta\le\theta/(4e)$ and set $Q=\lfloor\eta L\rfloor$. Decrease $\beta_0$ so that $\eta L\ge2$. Use the virtual memory of Theorem 2 on $M$ wires. Give each virtual layer exactly $Q$ physical ticks, splitting its at most $\lfloor M/2\rfloor$ two-wire gates into batches of at most $\lceil M/(2Q)\rceil$ pairs. Execute single-wire gates, including a simultaneous scratch reset when prescribed, at the start of the group. Pad any unused ticks by masked identities. Choose the batch order independently of the hidden sites. Complete any final interrupted layer ideally inside recovery.

A Pauli path gives a fixed union $U$ of at most $Qb$ sites during any such group. This includes the group containing the last executed tick. A selected wire meets at most one virtual partner within the group. Moving the faults to the end gives weight at most $2X_U$ on virtual wires, since repeated hits have the same possible partner. For the reset group the bound holds directly after reset. The loading tick contributes only initial deviations. With $MD\ge N/2$ and $h=\lfloor\theta M\rfloor+1$, [(8)](#eq-8) gives

<a id="eq-11"></a>

$$
 \epsilon_\diamond\le
 \left(1+\left\lceil\frac{T-1}{Q}\right\rceil\right)
 \left(\frac{2eQb}{\theta N}\right)^h
 \le C_3 J\,2^{-\theta M}, \tag{11}
$$

for an absolute $C_3$, using $Q\ge\eta L/2$ and $J\ge1$. This counts the loading tick and the actual number of virtual layers in physical time.

Choose the smallest admissible square $M$ above $\max\{k/\rho,\theta^{-1}\log_2(C_3J/\varepsilon)\}$. It has order $k+R$. The peak is $O(A)$ when $M\le N$. For $M>N$, $k+R=\Omega(N)$, so the public construction supplies the cap $O(b)$. This proves the switching bound for the first row of [Table 4](#table-4).

**Short intervals at hidden times.** [Lemma G.1](#switching) improves the precision term. At peak $O(x)$, with $k\le xL$ and $1\le x\le c_0 b$, it obtains

$$
 \epsilon_\diamond\le C_5(1+T/L)
 \exp[-c_5 xL\log(e+L\sqrt{x/b})].
$$

Give each outer wire a square of side $D\asymp\sqrt{b/x}$. During the wait for its next gate that wire is encoded across several independently chosen sites. A short interval suffices to correct and decode it, operate on it and encode again. When $L/D$ is large the interval occupies a small fraction of the layer. Choose its start secretly, assigning jobs without replacement to a fixed number of available places for each start tick. The resulting peak bound holds for every draw. To damage many services an attacker must now hit many short intervals as well as their locations. [Appendix G](#switching) checks errors during service and during the longer waits separately, including interrupted layers. Choosing $x$ a sufficiently large constant times $P_*$ or using the public cap gives the stated upper bound.

<a id="adaptive-switch"></a>

<a id="sec-6-3"></a>

### 6.3. Choosing the next pair after a local test

**What can be predicted?** In a window of $W\asymp L$ ticks, a controller with a private schedule knows in advance at most $2sW$ tiles containing every reserved endpoint. The adversary never sees the prediction. In the intermediate regime of [Sec. E.9](#feedback), it samples a set of tiles without replacement, independently of the prediction. It sweeps the complement and attacks the sampled tiles in parallel in successively shorter stages. Containing the prediction is the first of three events that together close the cut. The prediction has to precede the fresh attack. A list of endpoints inferred afterwards from the controller's response would invalidate the probability estimate.

More generally, a prediction may use the processor's past and private tape. Count a miss whenever at least one endpoint of an extra gate lies outside the prediction. If the number of misses in each window is at most $aW$ on every continuation, [Proposition E.5](#feedback) gives, for $1\le s\le b/128$,

$$
 R\lesssim sL\log(e+L\sqrt{s/b})+aL\log(eL).
$$

For a schedule chosen in advance, $a=0$. When $s<R/L$, we have $L\sqrt{s/b}\le L\sqrt{R/N}=y$, giving $s\gtrsim R/(L\log(e+y))$. When $s\ge R/L$ this bound is immediate. Combining it with [(E2)](#eq-e2) for width and allowing $s>b/128$ gives the lower bound in [(E12)](#eq-e12). [Lemma G.1](#switching) attains it. The same lower bound applies when the controller can choose new pairs inside the predicted tiles without restriction beyond the peak.

**Choosing the locations after a test.** [Lemma H.1](#adaptive) constructs a parallel protocol in the range $x\ge C_0\max\{1,k/L,b/L^2\}$ and $\sqrt{b/x}\ge L^{1/2}$. Its peak is $O(x)$. Give each of $M\asymp xL$ virtual wires a square of side $D\asymp\sqrt{b/x}$. Inside each square an inner code protects one wire on $n\asymp\log L$ hidden sites. A job consists of servicing one or two such squares for a virtual gate, reset or idle. It brings their encoded states to short segments, corrects and decodes them, performs the operation and returns the re-encoded states. Only the virtual two-wire gate uses an extra pair.

<a id="fig-2"></a>

![A four-site vertex supports simultaneous tests and a Bell measurement. The fault slot separates these measurements from selection of jobs.](figures/feedback.svg)

**Figure 2. Selection after a route test.** Left, circles and squares mark incoming and outgoing Bell halves. The controller tests one of two copies per edge in a random Pauli basis (white sites). The untested halves (filled sites) are adjacent for either choice and undergo a Bell measurement in the same layer. Right, the proposed route is fixed before layer $t$. The remaining endpoints face fault slot $t$ before the controller selects jobs in layer $t+1$. An edge with a defective copy raises a flag with probability at least $1/3$. A passing edge can still have a defective retained copy.

[Figure 2](#fig-2) separates the information available to the controller from the defects counted in the proof. A route qualifies on the basis of flags alone. We bound the joint probability of qualifying and carrying too many defects ([Sec. H.4](#sec-h-4)). To count rejections we fix the prospective flags and average over route proposals. To count endpoint faults we fix all prospective local choices, including the proposals, and average only over the scheduling lotteries. Conditioning on a job having won would bias the distribution of hits. In a four-job example with 256 eligibility tables, that conditioning raises the hit probability from $1/2$ to $1$ \[[34](#ref-34)\].

The [selection bound](#lottery) and the bounds for waiting faults, rejected rounds and defective routes give

$$
 \epsilon_\diamond\le C(1+T/L)\exp[-c xL\log(eL)].
$$

The tests use Pauli measurements for Bell-state verification \[[35](#ref-35)\]. Related routing schemes use teleportation to move qubits \[[36](#ref-36)\] or exploit multiple paths to distribute entanglement \[[37](#ref-37)\]. For planar entanglement generation under local stochastic noise, see Ref. \[[38](#ref-38)\]. Here the exposed circuit supplies the flags.

**Combining the bounds.** Write $V=\max\{1,k/L,R/(L\log(eL))\}$. Equations [(5)](#eq-5) and [(E1)](#eq-e1) bound the peak from below, up to constants, by

$$
 \max\{\min\{b/L^2,A\},\min\{b,V\}\}
 =\min\{b,A,\max\{b/L^2,V\}\}.
$$

The equality uses $V\le A$ and $b/L^2\le b$. Since $A\asymp\max\{1,k/L,R/L\}$, this expression agrees in order with the adaptive entry of Theorem 3.

On the right, the public exact construction gives the first upper bound and [(11)](#eq-11) the second. For the third take $x=K\max\{b/L^2,V\}$ with a sufficiently large absolute $K$. If $x>c_0 b$, the public construction costs $O(x)$. Otherwise, if $\sqrt{b/x}<L^{1/2}$ then $L\sqrt{x/b}>L^{1/2}$, so [(G2)](#eq-g2) gives a failure exponent $\gtrsim xL\log(eL)$. In the remaining range [(H1)](#eq-h1) holds and [(H2)](#eq-h2) gives the same exponent. In both cases the exponent dominates $\log(C(1+T/L)/\varepsilon)\le R+O(1)$ for sufficiently large $K$.

<a id="sec-6-4"></a>

### 6.4. Repeated use of a fixed port

An attacker that finds a port can target every use of it. It suffices to consider $1\le s\le b/4096$, since larger installations already pay the cap up to a constant. To see the converse, first sweep the complement of a random collection of small squares, then sweep those squares in $q$ ticks. Each installed endpoint has a chance of order $q/L$ to lie in the final region. When they all do, only the last $q-1$ layers can have extra crossings. The [joint containment estimate](#installed-cut) takes $q$ of order $1+k_0/s$. This leaves at most $2s(q-1)<k$ surviving indices. The bound $sq\le5b/4096$ guarantees enough sampled squares to contain the endpoints. With $u=\lfloor b/(64q)\rfloor$ sampled squares, the additional boundary costs at most $4qu\le b/16$.

For achievability use order $x$ groups of $w\asymp 1+k/x$ virtual wires. A group has a bounded number of neighbors by the quotient construction. Its ports are permanently assigned to those neighbors. The period takes $O(w)$ ticks. If $k\le b$, independently chosen paths of length of order $w$ give a failure exponent of order $x\log(L/w)$, as proved in [Lemma E.3](#installed-construction).

When $k>b$, the boundary charge in the converse limits the useful scale to $1+b/x$. A single path per group would still pay for the full width $w$. The [wide-block construction](#sec-f) assigns each group a square of side $D\asymp\sqrt{N/x}$. Groups longer than this side use independently chosen rows to hold batches of order $D$ wires. One batch at a time approaches a fixed port. We bound the number of hits on active batches by averaging over groups, and the number on waiting batches by averaging also over the row choices within each group. The resulting exponent has order $x\log(L/D)$. Since $D^2\asymp N/x$, this logarithm is $\tfrac12\log(Lx/b)+O(1)$. For shorter groups the path estimate already suffices.

The [parameter choice](#inverse) balances the resulting exponent against the number of periods, including each actual period of the run. This proves the installation law. Together with Secs. 6.2–6.3 for switching and [(2)](#eq-2), [(5)](#eq-5) and [(7)](#eq-7) for the public and exact cases, this completes Theorem 3. $\square$

<a id="leakage"></a>

<a id="sec-6-5"></a>

### 6.5. A single disclosure before storage

**Corollary 2 (one disclosure before storage).** For $\varepsilon>0$ and any integer $\ell\ge0$, suppose the attacker can select any function of the installed matching with at most $2^\ell$ outputs and receives its value before the run. The function is chosen after the protocol and its distribution are fixed. All other private choices and signals, including the Pauli keys, remain hidden. Require the same accuracy for every such function and attack, averaged over the installation. At a fixed fault fraction under Theorem 1, the minimum number of secretly installed links becomes

$$
 \Theta_{\beta,\varepsilon_0}\!\left(
 \min\{N,k+\log(T/\varepsilon)+\ell\}\right).
$$

Under Theorem 3 replace $R$ by $R+\ell\log 2$ in $H$ and keep the cap $b$. The comparison constants are independent of $\ell$.

For the upper bound, design for tolerance $\varepsilon/2^\ell$. Each possible message specifies an attack, and restricting its failure probability to placements producing that message only decreases its contribution. Summing over messages gives the desired bound. For the converse, the adversary draws a table of $2^\ell$ independent sweep schedules. The message selects a row that covers the installed endpoints whenever one exists. This multiplies the number of opportunities for a cut by $2^\ell$ ([Sec. E.6](#bounded-disclosure)).

At fixed fault fraction and polynomial duration and inverse tolerance, a disclosure of $O(\log N)$ bits therefore preserves the logarithmic upper bound for one qubit. [Sec. E.10](#private-bits) gives a complementary lower bound on the number of possible installations. A stream of reports about used links has a different cost (Sec. 8).

<a id="ports"></a>

## 7. The cost of a restricted input region

The first layer in [Sec. 6.1](#sec-6-1) selects a site within each pool without using a long-range link. The encoding has already spread the input over those pools. How much of this advantage survives if the encoder must start in a small part of the grid?

Let the public encoder use a prescribed set $U$ of $F$ sites. Optimize over public isometries into $U$, with the exterior initially in a fixed product state. Once the clock starts the controller may use the entire array. Write $s_{\rm pr}(U)$, $s_{\rm pre}(U)$ and $s_{\rm sec}(U)$ for the restricted minima, allowing the value $+\infty$. Let $P_U$ count grid edges with exactly one endpoint in $U$, and let $U^+$ consist of $U$ and its grid neighbors. The first attack below uses only the immediate neighborhood. A longer sweep can exploit a small boundary even when the source is too large to erase in one tick.

<a id="sec-7-1"></a>

### 7.1. The first layer and a finite-time cut

**Proposition 1 (escape from the source).** For $1\le b\le N$ put $L=N/b$ and $r=\min\{s,F\}$. If $b\ge |U^+|$, every private design admits a predetermined Pauli attack with $F_{\rm e}\le\min\{1,2^{r-k}\}$. In particular $r\ge k$ is necessary for fidelity above $1/2$. If $F\le b/8$, we also have

<a id="eq-12"></a>

$$
 \varepsilon\ \ge\ \tfrac12(4L)^{-(r-k+1)} \qquad (r\ge k). \tag{12}
$$

These assertions hold for every $T\ge1$. A known fixed matching cannot achieve fidelity above $1/2$ if $b\ge |U^+|+F$, regardless of its size.

The adversary can depolarize $U^+$ after the first layer. Every output that carries quantum information beyond $U^+$ then needs its own extra pair and its own input site. In a public matching even the distant mates can be erased in the same slot. For private links, sampling extra sites outside $U^+$ gives [(12)](#eq-12). [Sec. E.7](#first-slot) gives the count.

**Small sources.** Let $D_*=k+\log(1/\varepsilon)/\log(eL)$. In the positive-error regime of Theorem 3, suppose $\log T\le C'\log(L/\varepsilon)$ for fixed $C'$. For $C_*D_*\le F\le b/8$, all three private costs are $\Theta(D_*)$ for every such set $U$. Here $C_*$ must be sufficiently large depending on $C'$. The lower bound follows from Proposition 1. For the upper bound, [direct relocation](#small-source) needs $M=O_{C'}(D_*)$ source sites.

**A source cut at arbitrary duration.** Suppose $b>m+P_U$. For any $1\le d\le T$, fidelity above $1/2$ requires

<a id="eq-13"></a>

$$
 k\ \le\ [F-d(b-m-P_U)]_+ + (2d-1)s. \tag{13}
$$

Start the sweep at $I_0=U^c$. Add sites of $U$ in column order at speed $b-m-P_U$, stopping at the end. Every old inner boundary has size at most $m+P_U$, by restricting the column order and including all edges from $U$ to its complement. In the first layer each exterior product factor can be assigned to the side of its own gate. Thus a crossing has no incoming quantum index on its exterior leg. For a grid crossing the outgoing exterior leg is also cut by depolarizing $\partial I_0$ in slot one. An extra crossing can leave one outgoing index in that layer and two indices in each later layer. Applying Lemma 1 to the remaining segments gives [(13)](#eq-13). For any ordering of $U$ one may replace $m+P_U$ by a uniform bound below $b$ on $|\partial(U^c\cup V)|$ over its prefixes $V$.

<a id="theorem-4"></a>

<a id="sec-7-2"></a>

### 7.2. Transfer and storage costs

**Theorem 4 (input area).** In the positive-error regime of Theorem 3 suppose $R\le k$. Let $U$ be a public region of area $F$ with $C_*k\le F\le N$ and $P_U\le b/16$, where $C_*$ is a sufficiently large absolute constant. Put $\lambda=\max\{1,F/b\}$, $E=\log(1/\varepsilon)$ and

$$
 H_U=\max\left\{1,\frac{k}{\lambda},
 \frac{E}{\log(e+\lambda\min\{1,E/k_0\})}\right\}.
$$

Then

<a id="eq-14"></a>

$$
 \boxed{\displaystyle
 s_{\rm pr}(U)\asymp s_{\rm pre}(U)\asymp\max\{1,k/\lambda\},\qquad
 s_{\rm sec}(U)\asymp\min\{b,\max\{H,H_U\}\}.} \tag{14}
$$

The boundary hypothesis includes every axis-aligned rectangle since $P_U\le4m$. The constants are uniform in the shape of $U$, including disconnected sets. A transfer occurs once and costs a reliability term governed by $E$. Storage incurs repeated risks governed by $R=E+\log(T/L)$. At $F=N$, $\lambda=L$ and $H_U\le H$, so [(14)](#eq-14) agrees with Theorem 3.

To see the switching law, put $d=\lceil F/(b-m-P_U)\rceil$ in [(13)](#eq-13). The controller has only $O(\lambda)$ ticks to export $k$ qubits. Conversely, choose a block of order $k$ and spend a small constant fraction of $F/b$ ticks transferring it in batches from secret source sites to secret targets. For $F=O(b)$ a single parallel transfer suffices. Both schedules are fixed in advance. [Sec. E.7](#switch-source) bounds the faults during transfer and storage on the same Pauli path.

**Fixed ports.** Theorem 3 supplies the storage lower bound. To bound the cost of moving out of $U$, the attacker sweeps a randomly chosen part of $U$ **first**. When this part contains all installed endpoints in $U$, every later extra gate lies on the swept side. This reverses the order of the installation attack in [Sec. 6.4](#sec-6-4). A partition by area and boundary cost ensures the argument works even if $U$ has holes. The [source cut](#source-cut) gives the term $H_U$ up to the cap.

For the upper bound, reserve a separate endpoint on each target group for a permanent connection to a source group. These links transfer the input in parallel, one wire per group at a time. The target groups then use their other ports to correct the data. The [source construction](#source-construction) proves both probability estimates, accounts for all workspace inside the grid and treats the cap by an exact construction confined to $U$ when $F/b$ is large.

**A crossover with input area.** Write $z=N^{1/5}$ and take $b=\lfloor N^{4/5}\rfloor$, $k=\lfloor z\rfloor$, $T=N$ and $\varepsilon=N^{-2}$. Then $k\sim L\sim z$ and $E\asymp R\asymp\log N$. Since $\lambda\le L$, the source terms attain or dominate the corresponding storage terms up to constants. For the four source areas in [Table 5](#table-5), Eq. [(14)](#eq-14) reduces to

$$
 s_{\rm pr}(U)\asymp s_{\rm pre}(U)\asymp\max\{1,z/\lambda\},\qquad
 s_{\rm sec}(U)\asymp\max\left\{\frac{z}{\lambda},
 \frac{\log N}{\log(e+\lambda\log N/z)}\right\}.
$$

<a id="table-5"></a>

**Table 5. Optimal private costs for a square source.** Here $b=\lfloor N^{4/5}\rfloor$, $k=\lfloor z\rfloor$ with $z=N^{1/5}$, $T=N$ and $\varepsilon=N^{-2}$. Round areas to squares, taking the smallest square above $C_*k$ in the first row. Entries give orders up to constants.

| Source area $F$ | $\lambda$ | Reserved or adaptive peak | Secret matching |
| --- | --- | --- | --- |
| $\asymp C_* k$ | $1$ | $z$ | $z$ |
| $N/\log N$ | $\asymp z/\log N$ | $\log N$ | $\log N$ |
| $N/\sqrt{\log N}$ | $\asymp z/\sqrt{\log N}$ | $\sqrt{\log N}$ | $\log N/\log\log N$ |
| $N$ | $\asymp z$ | $1$ | $\log N/\log\log N$ |

At area $N/\sqrt{\log N}$ the matching already attains the unrestricted order. A switch continues to benefit from additional area and reaches constant peak only for $F=\Omega(N)$. At the other extreme, for the smallest square in [Table 5](#table-5), Proposition 1 rules out storage with any known fixed matching.

<a id="sec-7-3"></a>

### 7.3. Installation at higher precision

For a secret matching the source law extends beyond $R\le k$. Under Theorem 3 let $P_U\le b/16$ and $F\ge C_*(k+\min\{b,H\})$ for a sufficiently large absolute constant. Then for every positive error in that theorem,

<a id="eq-15"></a>

$$
 s_{\rm sec}(U)\asymp
 \min\{b,\max\{H,\min\{k,H_U\}\}\}. \tag{15}
$$

The [proof in Sec. E.8](#source-precision) explains the truncation at $k$. When gradual transfer is too costly, the first layer can export a whole encoded block before the first fault. The required source area now includes room for the precision of that block.

For example, take integer $t\to\infty$, $N=t^{10}$, $b=t^8$, $k=1$, $T=N$, $\varepsilon=\exp(-t^2)$ and a source square of side $t^4$. Then $F=b$, $P_U\le4t^4$, $L=t^2$ and $R=t^2+8\log t$. Here $H_U=\Theta(t^2)$, but $H=\Theta(t^2/\log t)$. Applying [(14)](#eq-14) outside its hypotheses would overestimate the cost. The unrestricted converse requires order $t^2/\log t$ links, and direct relocation of a block of that order suffices by [(9)](#eq-9), whose base is $O(t^{-2})$.

<a id="reports"></a>

## 8. Delayed reports of used links

A short message about the installation costs only an additive term in the reliability parameter (Corollary 2). A sequence of addresses can reveal exactly the links on which storage depends. To isolate the effect of timing, let the adversary learn each pair only after it has been used.

Keep the secret matching of Section 2. Fix an integer $d\ge0$. At each tick $t$ the following events occur in order.

1. The controller completes the entire quantum layer.
2. If $t-d\ge1$, the adversary receives the list of extra pairs actually used in layer $t-d$, identified by their unordered endpoints. An empty list is observable. Each new use of a pair is reported, even if it appeared earlier.
3. The adversary chooses and applies the fault instrument for slot $t$, using its memory and all reports received so far.

The reports omit grid operations, unused links, gate parameters, outcomes and masks. The matching is still sampled once, independently of the public input isometry. Let $s_d$ be the least installation allowance for which one protocol achieves $F_{\rm e}\ge1-\varepsilon$ against every causal strategy in this experiment, averaging the channel over the hidden choices for each strategy.

For $d\ge T$ no report arrives before recovery, so $s_d=s_{\rm sec}$. At $d=0$ the current layer is reported but future uses remain unknown. The deterministic public schedule of Theorem 2 works at every delay.

<a id="theorem-5"></a>

**Theorem 5 (cost of delayed reports).** Fix $0<\beta\le\beta_0$ and $0<\varepsilon_0<1/2$, with sufficiently small absolute $\beta_0,\rho_0>0$. For sufficiently large $N=m^2$ let $b=\lceil\beta N\rceil$, $1\le k\le\rho_0N$ and $T\ge W=\lceil4N/b\rceil$. Uniformly over integers $d\ge0$ and $0<\varepsilon\le\varepsilon_0$,

<a id="eq-16"></a>

$$
 s_d\asymp_{\beta,\varepsilon_0}
 \begin{cases}
 N,&d=0,\\[2mm]
 \displaystyle\min\left\{N,\left\lceil T/d\right\rceil
 \big(k+\log(T/\varepsilon)\big)\right\},&d\ge1.
 \end{cases} \tag{16}
$$

At zero error $s_d=\Theta_\beta(N)$ for every $d$. The converse allows intralayer control. The constructions use parallel layers and achieve $\epsilon_\diamond\le\varepsilon$ against [(1)](#eq-1) with reports.

<a id="table-6"></a>

**Table 6. One tick of secrecy at two storage times.** Entries give the order of the number of installed links for $k=1$, $\varepsilon=N^{-2}$ and a sufficiently small fixed fault fraction. The first duration is bounded as $N$ grows.

| Duration | Current layer reported, $d=0$ | Previous layer reported, $d=1$ | No report before recovery, $d\ge T$ |
| --- | --- | --- | --- |
| $T=\lceil4N/b\rceil$ | $N$ | $\log N$ | $\log N$ |
| $T=N$ | $N$ | $N$ | $\log N$ |

For the two durations in [Table 6](#table-6), a one-tick delay has markedly different costs. With $d=1$ the controller can move the state out of a cell just before the adversary learns its incoming link ([Fig. 3](#fig-3)). Repeating this operation for $N$ ticks exhausts the supply of fresh cells. For $d=0$ the adversary can erase the whole neighborhood of the link while the state is still there.

<a id="fig-3"></a>

![With one tick of delay, a cell receives data in layer t and sends them on in layer t+1 before the incoming pair is reported.](figures/delay.svg)

**Figure 3. Transfer with a one-tick reporting delay.** Read each column from top to bottom. The controller prepares a Bell pair on $A,B$ at $t-2$ and applies a one-wire gate $U$ to $B$ at $t-1$. The dark boxes are Bell measurements. At $t$ the old output is measured with $A$, transferring the data to $B$ up to a known correction. The next transfer ends before the layer-$t$ list arrives at $t+1$. For $d=0$ that list would arrive before fault slot $t$. The diagram shows $3\le t<T$. Startup uses Bell pairs in the public encoding ([Sec. D.5](#gate-transfer)).

A finite example illustrates the timing in [Sec. D.3](#sec-d-3). On a $6\times6$ grid, apply the same clearing rule to 24,576 four-layer circuits \[[34](#ref-34)\]. With immediate reports every input–output tensor path is cut. Delaying the report by one layer leaves a path in 768 cases. In all of them the extra pair first acts in the last layer and touches the last rectangle of the sweep. The test measures connectivity of the cut circuit.

For an intermediate delay, take $k=1$, $T=N$, $\varepsilon=\varepsilon_0/2$ and $d=\lceil N/\log N\rceil$. Then $s_d=\Theta((\log N)^2)$. The number of intervals contributes one factor of $\log N$. The other comes from the reliability requirement over all $T$ ticks.

*Proof outline.* Once a pair is reported, the adversary can guard its endpoints in every later slot. At most $d+1$ uses per pair can precede protection of both wire segments at a crossing. Counting these uses over disjoint sweeps shows that many windows have few unguarded crossings. Random depolarizations can close the remaining crossings. The attack reacts only to reports already received. The proof chooses a window afterwards, separately on each branch, to certify a rank bound. With immediate reports a stronger attack erases every touched rectangle at its last contact or later.

For the upper bound the controller changes cells once per epoch. Use one tick per epoch for $1\le d<14$ and $1+13\lfloor(d-1)/13\rfloor$ ticks for $d\ge14$, shortening the last epoch as needed. The controller draws all cells and installs their disjoint links before storage. Given the earlier assignments, the Pauli path **through the end of the current epoch** is independent of its new cells. Later faults can depend on those cells through the reports. This is why [Sec. D.4](#fresh-cells) samples against a path prefix. If the required cells do not fit, [(16)](#eq-16) is already of order $N$ and the public memory suffices.

The age of an adversary's topology information also matters in classical networks \[[39](#ref-39), Sec. 1.3 and Lemma 8\]. Here every pair remains installed for the entire run. A report changes the number of future uses that can cross a cut unguarded. Even at $d=0$ the report gives no information about the next list beyond what the attacker can infer from the past.

<a id="discussion"></a>

## 9. Discussion and outlook

A physical link can carry many qubits in succession. When the endpoints are known, two depolarizations suffice to close a crossing of the moving cut. A secret port can be reused throughout the prescribed run when the adversary receives no reports. With reports delayed by $d\ge1$ ticks, our construction changes cells every $\Theta(d)$ ticks, apart from the last epoch. At fixed fault fraction and below the linear cap, this accounts for the factor $\lceil T/d\rceil$ in [(16)](#eq-16). The converse counts early uses across sweeps and applies to any schedule of moves.

The switching results distinguish two uses of classical information. Both controllers can correct a measured syndrome. Only one can use local test results to change the physical location of the next long-range gate. For polynomial duration and inverse tolerance, a schedule drawn in advance is already optimal in order. Near $L^2R/N\asymp\log L$, choosing the location after the test can save a factor of order $\log L/\log\log L$ provided the reliability terms lie between the common lower bound $\max\{1,k/L\}$ and the public cap $b$. To spread the gates over a sweep, the controller also needs time to move the input. A small source can force it to use $\Theta(k)$ pairs in the first layer, even when subsequent correction needs only a constant peak.

Reconfigurable neutral-atom arrays allow the interaction pattern to change during a computation \[[40](#ref-40)\]. A direct way to examine the timing assumption in [Fig. 2](#fig-2) would be to record the interval from a local test to the first two-qubit operation whose location depends on its result. A Pauli correction can often wait in a classical frame \[[41](#ref-41)\]. A decision about where to move a qubit has to arrive before the move. The protocol in [Fig. 2](#fig-2) uses the result in the next layer, with private, reliable classical communication and no distance charge. The large constants in the reversible decoder make the bounds asymptotic resource estimates.

Two questions follow from these distinctions. How does the cost of delayed reports change when $L$ grows and a single sweep spans many ticks? How small can the public catalog of possible pairs be for a given private peak? The latter problem separates the connections used in one run from the contacts a device must make available across runs.

### Data and code availability

The [verification repository](https://github.com/wildfew/quantum-memory-links) contains ten Python and Node.js checks, a runner and [instructions with expected results](https://github.com/wildfew/quantum-memory-links/blob/6327f5b3f7b8167318cada4b6313c83c620270e5/code/README.md) \[[34](#ref-34)\]. The programs generate all instances locally. They cover the moving cut, Pauli masks, graph quotients, routing, feedback and delayed transfers. For example, the two-step relay in [Sec. D.5](#gate-transfer) gives 1,024 fault-free maps agreeing with the ideal gate product and 19,456 unitary maps including faults, after removal of the common Bell amplitude, at entrywise tolerance $10^{-12}$.

### Attribution

The single-sweep bound, public memory and restricted routing adapt the authors' earlier work \[[19](#ref-19)\], distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We revise those arguments here for the exposed correction circuit and private placements. Theorem and equation numbers in citations refer to the linked full versions.

### Use of artificial intelligence

The authors used OpenAI GPT-6.3 Astra in Codex to assist with proof development and checks, searches for counterexamples, literature verification, drafting, editing, figure preparation and the verification programs. The authors take full responsibility for the arguments, results, citations, figures, code and final text.

<a id="sec-a"></a>

## Appendix A. Classical records, moving cuts and Pauli masks

<a id="sec-a-1"></a>

### A.1. Refined histories

Our arguments sum unnormalized positive contributions over histories. For discrete records ordinary Kraus sums suffice. For general instruments we use standard Borel outcome spaces and measurable choices based on prior outcomes. The quantum registers can have arbitrary finite dimension. Here we describe the refinement explicitly.

At a gate following history $x$, write $J_x(B)$ for the unnormalized Choi matrix of the operation associated with outcome set $B$ on an input of dimension $d'$. The probability kernel $\mu_x(B)=\operatorname{Tr}J_x(B)/d'$ dominates its matrix entries. Take refining finite partitions from a countable generator of the outcome space. On each atom $B$ use $J_x(B)/\mu_x(B)$ when the denominator is positive and zero otherwise. These matrix functions are jointly measurable in history and outcome. For each fixed $x$ they are bounded conditional expectations of the entrywise Radon–Nikodym derivative. Martingale convergence gives that derivative $\mu_x$-almost everywhere. Use the limit where it exists and zero elsewhere. The positive square root has columns that reshape to a measurable Kraus list. If the Choi measures are supported on the vectorized operator span in [(1)](#eq-1), the densities and their square roots have range in that same span.

Compose the scalar kernels chronologically, including intralayer decisions, summing over the finite Kraus labels. Branch probabilities are the traces of the resulting unnormalized density operators. Lemma 1 applies to the integrand with rank-one Kraus operators chosen for the depolarizations. For Lemma 2 one can replace these by random Paulis at fixed sampled sets and sum out the replacement labels. Equality of the two channels preserves the distribution of subsequent processor records. The same argument at each fixed report history applies in [Appendix D](#sec-d). Events carried between these representations use only sets and classical records. Lemma 3 uses the instrument densities before normalization. Conditional laws throughout are understood almost surely, with no requirement that a particular history have positive point probability.

<a id="sec-a-2"></a>

### A.2. Proof of Lemma 1 and the one-sweep bounds

*Proof.* A single-site depolarization has Kraus operators $|a\rangle\langle b'|/\sqrt2$, $a,b'\in\{0,1\}$. Fixing the Kraus label ends one wire and starts another with no shared quantum index. Once all classical choices and observations have been fixed, draw the resulting circuit, including an identity on each idle wire. Put gates wholly inside $I_{t-1}$ on the output side and all other gates in layer $t$ on the input side.

For a crossing grid gate, the outgoing wire on its inside operand is depolarized at slot $t$. Its incoming wire was depolarized in the preceding slot since

$$
 \partial I_{t-1}\subseteq(I_{t-1}\setminus I_{t-2})\cup\partial I_{t-2}.
$$

The two segments of the inside wire at a crossing extra gate are cut by the two guards for $C_t$. Both segments matter because the gate can exchange states. A site newly added to the prefix is cut at the slot when it changes sides. Put the incoming wires of the window on the input side and the terminal wires on the output side. The first layer lies entirely on the input side. This leaves at most $u$ indices at unswept sites and at most two more per unguarded crossing.

Expand the surviving indices in the computational basis. The branch map is a sum of at most $2^r$ outer products. Composition with the refined operations before the window and with the subsequent circuit and recovery cannot increase its rank. Thus on a Bell input the normalized nonzero branch has Schmidt rank at most $2^r$ across reference and output. Cauchy–Schwarz bounds its squared Bell overlap by $2^{r-k}$ \[[28](#ref-28)\]. Multiplying by the branch probability proves the claim. $\square$

One may choose a different certifying window for each history before averaging these inequalities. Classical outcomes can determine later operations, even within a layer, but supply no quantum index on a fixed branch. For continuous records see [Sec. A.1](#sec-a-1). When the depolarization schedule is fixed in advance or sampled independently of the processor, its channel is a mixture of predetermined Pauli sequences. By linearity at least one sequence has fidelity no greater than the average.

**Public lists.** A one-slot attack immediately gives $b\le N-k$ if $F_{\rm e}>1/2$ for every attack. Put $h=m+2s$. If $b\ge h$, advance at slot $t$ by

$$
 b-(m+s)\mathbf1_{t>1}-s\mathbf1_{t<T},
$$

stopping at the end of the order. The other faults pay for the ordinary boundary and the two extra guards. At most $[N-Tb+(T-1)h]_+$ wires remain. Since $r<k$ would give fidelity at most $1/2$, we obtain [Eq. (2)](#eq-2).

When $b<h$ the same bound follows by averaging $b\le N-k$ and $b<h$ with weights $1/T$ and $1-1/T$. In Theorem 1, $N/T\le b/4$ and $m=o(b)$, forcing $s=\Omega(b)$.

For a known matching one can instead treat every installed edge as part of the ordinary graph. Each edge adds at most one site to the inner boundary of a prefix, so the same proof gives $m+s$ in place of $m+2s$.

**Exact recovery with private choices.** Bound [(2)](#eq-2) also holds at $\varepsilon=0$ for every private architecture at every $T\ge1$. If $b\ge h$, use the same advances and ordinary boundary. At each slot add a fresh uniform set of $s\mathbf1_{t>1}+s\mathbf1_{t<T}$ sites. In the Pauli representation of the added depolarizations, all added Paulis are identities with positive probability. Conditional on this event, the complete processor record is independent of the sets. For each such record the required $C_t\cup C_{t+1}$ fit and simultaneous coverage has positive probability. Coverage itself refers only to sets and records, so it retains positive probability in the rank-one representation. If [(2)](#eq-2) fails, the covered histories have fewer than $k$ surviving indices and reduce fidelity strictly below one. The one-slot bound and the case $b<h$ follow as before.

For private choices and positive error, a sweep without extra guards leaves at most $[N-\ell b+(\ell-1)m]_+$ sites unswept when $b\ge m$. There are at most $s(\ell-1)$ extra crossings. If the unswept-site bound plus $2s(\ell-1)$ were below $k$, every branch would have overlap at most $1/2$. This proves [Eq. (3)](#eq-3).

<a id="sec-a-3"></a>

### A.3. Proof of Lemma 2 and the reliability bound

*Proof.* Compute the probability in [(4)](#eq-4) using the Pauli representation of the extra depolarizations. For each $H_t$, put independent uniform Paulis, including identities, on that set. Write $P_t$ for the resulting word and $S_t$ for its nonidentity support. Given all words and all the controller's records, the unexposed locations $H_t\setminus S_t$ remain independent uniform subsets of $[N]\setminus S_t$ of cardinality $r_0-|S_t|$. Indeed the likelihood of a particular word given its set is $4^{-r_0}\mathbf1_{S_t\subseteq H_t}$. Once the words are fixed, the law of the entire processor record has no further dependence on the sets.

Before conditioning, the spare counts $r_0-|S_t|$ are independent $\mathrm{Bin}(r_0,1/4)$ variables. A window in which all spare counts are at least $r_0/8$ has probability $p_0\ge1/2$, since a binomial Chernoff bound gives failure probability at most $\ell e^{-r_0/32}$. This tends uniformly to zero for $b\ge64m$.

Condition again on the words and records. In a window with sufficient spare counts, at most $2s\le r_0/16$ additional sites are required per slot. Expose the required inclusions one by one. After any previous successes there are at least $r_0/16$ spare places left among at most $N$ sites, so the conditional probability for the next inclusion is at least $r_0/(16N)$. Thus each such window is covered with conditional probability at least $d_0=(r_0/(16N))^{2s\ell}$. The events use independent remaining subsets across windows. Before conditioning, the number $G$ of windows with sufficient spare counts is $\mathrm{Bin}(J_0,p_0)$. It follows that

$$
 \Pr(\text{no covered window})\le\mathbb E[(1-d_0)^G]
 =(1-p_0d_0)^{J_0}\le e^{-J_0d_0/2}.
$$

The two Kraus representations give the same joint distribution on sets and processor records, since at each fixed set they implement the same channel. We discard the Pauli labels before applying Lemma 1. A fixed Pauli word is reversible and supplies no rank-one cut. $\square$

For $0<\varepsilon\le\varepsilon_0<1/2$, the required fidelity and [(4)](#eq-4) imply

$$
 J_0d_0\le-2\log(1-2\varepsilon)
 \le 4\varepsilon/(1-2\varepsilon_0).
$$

Together with [(3)](#eq-3), $r_0\ge b/3$, $\ell\le5L$ and $J_0\ge T/(2\ell)$, this proves [Eq. (5)](#eq-5). The term $1$ absorbs additive constants after taking logarithms. If $s>b/128$ the first entry of the minimum suffices. If $\varepsilon=0$, a single window with positive coverage probability already contradicts exact recovery, forcing $s>b/128$. At fixed $\beta$, $L$ is bounded and [(5)](#eq-5) gives the private lower bound in Theorem 1, also for a secret matching.

<a id="sec-a-4"></a>

### A.4. Randomness for the Pauli masks

Let $V_t=\sum_{j=0}^{\min(t,N)}3^j\binom Nj$. The cancellations in Lemma 3 can be implemented with $\lceil\log_2 V_{2b}\rceil$ fresh uniform bits per tick. Any mask law giving all these cancellations has min-entropy at least $\log_2 V_b$. For $1\le b\le N$ both quantities have order $b\log(eN/b)$ by the binomial bounds. This counts only the masks. Their keys remain independent of the installation and the scheduling coins.

Indeed, write a Pauli as two binary coordinates per site and let $D$ interchange the two coordinates at every site. For masks $Q$ the required mean signs are $\mathbb E(-1)^{Q^\top Dv}=0$ for every nonzero $v$ on at most $2b$ **sites**. Each such word is the sum of two words of weight at most $b$, by partitioning its support. By Fourier inversion this condition means joint uniformity of the Pauli symbols on every such set. See also the reduced-twirl criterion in Ref. \[[42](#ref-42), Eq. (E1)\]. Uniformity on subsets is also the property used by orthogonal arrays in decoupling constructions \[[43](#ref-43)\].

Take a random binary matrix $G$ with $r=\lceil\log_2 V_{2b}\rceil$ rows, $2N$ columns and independent fair entries. The probability that some required $v$ has $GDv=0$ is at most $(V_{2b}-1)2^{-r}<1$. Fix a good matrix publicly and use $Q=G^\top a$ with a fresh uniform binary $r$-vector $a$. This is an existence argument for selecting $G$. The character indexed by each required $v$ is balanced. Conversely the $V_b$ characters indexed by Paulis of weight at most $b$ are orthonormal in $L^2$ of any such mask law $p$. Apply Bessel's inequality to the normalized indicator of an atom $q$ to obtain $V_b p(q)\le1$. Equivalently, apply Ref. \[[44](#ref-44), Theorem 3.2\] to the $V_b-1$ nonconstant characters, which are balanced and pairwise independent.

<a id="sec-b"></a>

## Appendix B. Positive-rate storage with an exposed decoder

<a id="sec-b-1"></a>

### B.1. What one period must accomplish

A decoder built out of faulty gates faces two kinds of errors. It must reduce errors already present when the period begins. It must also limit the damage from faults that occur while it is working. We use the ideal decoder only for the first estimate. For the second, we bound the support of an operator propagated through any part of the routed circuit.

Secs. B.1–B.6 prove the storage construction of [Theorem 2](#theorem-2). We use quantum Tanner codes \[[11](#ref-11), [45](#ref-45)\] on compatible Ramanujan graphs \[[46](#ref-46)\] and a fixed number of parallel decoding sweeps \[[31](#ref-31)\]. Reduction within the same family determines which groups of wires need permanent links.

Consider Calderbank–Shor–Steane (CSS) blocks \[[47](#ref-47), [48](#ref-48)\] of length $n$, rate at least $R>0$ and distance at least $\delta n$, with bounded row and column weights. Write $H_Z$ for the checks detecting $X$ errors and $H_X$ for those detecting $Z$ errors. For either matrix $H$, let $S_H$ be the row space of the other and put $|x|_{\rm red}=\min_{v\in S_H}|x+v|$. We need a deterministic Boolean map $d_H$ on all reports, of linear size, constant depth and bounded fan-in and fan-out. For some $\alpha>0$ independent of $n$, it must satisfy

<a id="eq-b1"></a>

$$
|x+d_H(Hx)|_{\rm red}\le \tfrac18 |x|_{\rm red}
 \quad\text{if } |x|_{\rm red}\le\alpha n. \tag{B1}
$$

A second requirement concerns geometry. For every link allowance we must place the entire circuit, including its temporary registers, so that its gates can use a single matching. We choose the code length from the available area and the grouping of its wires from the link allowance.

<a id="sec-b-2"></a>

### B.2. Compatible Ramanujan graphs

In this appendix $q$ denotes a field size. Fix a sufficiently large $q=3^{2j+1}>17$ and set $D_0=q+1$. The local code conditions in [Sec. B.3](#sec-b-3) determine how large $q$ must be. For $h\ge1$ use

$$
L_h=\mathbb F_q[u]/(u^h),\qquad
G_h=\operatorname{im}\bigl(\operatorname{SL}_2(L_h)\to\operatorname{PGL}_2(L_h)\bigr).
$$

We use the construction of Lubotzky, Samuels and Vishne \[[46](#ref-46)\], Theorem 7.1, with their parameters $d=2$, $e=r=1$, $s=h$. Thus $d$ is prime to $q$ and $q^e>4d^2+1$. The routing argument needs more than existence at each size. We use the same prime and the same generator labels at all levels so that reduction preserves every face–vertex incidence.

**One prime for every level.** In $\mathcal R=\mathbb F_q[y,1/y,1/(1+y)]$ choose $y_0=\xi/(1-\xi)$ for a nonzero square $\xi\ne1$ in $\mathbb F_q$. Then $\mathcal R/(y-y_0)^h=L_h$ under $y=y_0+u$. The unit $y/(1+y)$ is a square at every level. Its residue is $\xi$, and a square root lifts one coefficient at a time because twice its constant term is nonzero. The determinant class of Proposition 6.7 of Ref. \[[46](#ref-46)\] therefore has order one. Together with Theorem 6.6 there, this identifies the congruence image with $G_h$.

Here is the splitting and generating set explicitly. On the free rank-two $L_h$-module $\mathbb F_{q^2}[u]/(u^h)$ write $m_a$ for multiplication by $a$, and let $\sigma$ raise coefficients to the $q$th power and fix $u$. Choose $c_0$ of norm $1+y_0$ in the cyclic group $\mathbb F_{q^2}^{\times}$ and take $w^2=1+u/(1+y_0)$ with $w(0)=1$. Put

$$
z=m_{c_0w}\sigma,\qquad
S_h=\{[I-m_a z^{-1}]: a\in\mathbb F_{q^2}^{\times},\ a^{q+1}=1\}.
$$

Brackets denote projective classes. We have $z^2=(1+y)I$ and $zm_a=m_{\sigma(a)}z$. For $a,b\in\mathbb F_{q^2}[u]/(u^h)$ the maps $m_a+m_b\sigma$ give the full matrix algebra. Evaluating on $1$ and on a nonzero trace-zero field element $\omega$, then dividing the second image by $\omega$, recovers $a+b$ and $a-b$. This realizes the defining algebra of Ref. \[[46](#ref-46)\], Secs. 4–5, compatibly with reduction. Conjugating $I-z^{-1}$ by $m_v$ gives the stated labels as $v/\sigma(v)$ runs over the norm-one subgroup. These are all the edge generators for $d=2$.

The map $T_a=m_a z^{-1}$ has trace zero in the same basis and $T_a^2=(1+y)^{-1}I$. Thus $\det(I-T_a)=y/(1+y)$ and $(I-T_a)(I+T_a)$ is this scalar times $I$. Inversion pairs the labels $a$ and $-a$. Uniqueness of the expression $m_a+m_b\sigma$ shows that no generator is scalar and distinct labels give distinct projective classes.

**Image and spectrum.** The group $G_h$ is generated by elementary transvections of order three. Indeed, the first column of a determinant-one matrix over a local ring contains a unit, so elementary elimination suffices. The signed swap and diagonal scalings follow from

$$
W(a)=E_{12}(a)E_{21}(-a^{-1})E_{12}(a),\qquad
W(a)W(-1)=\operatorname{diag}(a,a^{-1}),
$$

where $E_{ij}(a)$ adds $a$ times row $j$ to row $i$. This gives a direct check on the image above. In the notation of Ref. \[[46](#ref-46)\], Theorem 6.3 maps the projective norm-one group $G'_1(\mathcal R)$ onto $G_h$. Its subgroup $\Gamma_1=\Gamma\cap G'_1(\mathcal R)$ is normal by Proposition 4.9 and has index $4(q+1)/8=(q+1)/2$ by Eqs. (16)–(17) there. The quotient of $G_h$ by the image of $\Gamma_1$ has order prime to three and hence is trivial. The square determinant class puts the whole image of $\Gamma$ in $G_h$.

Theorem 6.2 of Ref. \[[46](#ref-46)\] gives the Ramanujan property. For the global Jacquet–Langlands input over function fields see the discussion in Ref. \[[49](#ref-49), Remark 1.6 and Sec. 4.2\] and the theorem of Badulescu and Roche \[[50](#ref-50), Theorem 3.2\]. Here the building is the $(q+1)$-regular tree. The connected Cayley graph cannot be bipartite, since word parity would give a nontrivial homomorphism from $G_h$ to $\mathbb Z/2$. Thus its adjacency norm on $\mathbf1^\perp$ is at most $2\sqrt q$ for both left and right multiplication, which are interchanged by inversion.

**Sizes and fibers.** Reduction $\pi_{hi}:G_h\to G_i$ for $1\le i\le h$ sends each label to the same label and is onto. At the special linear level the kernel of one step from $h+1$ to $h$ consists of $I+u^h X$ with $X$ traceless over $\mathbb F_q$. Scalar matrices of determinant one are precisely $\pm I$ at all levels. Counting the first column and then the second at level one gives

$$
|G_h|=\tfrac12 q(q^2-1)q^{3(h-1)},\qquad
|\pi_{hi}^{-1}(g)|=q^{3(h-i)}.
$$

For fixed $q$, enumeration of determinant-one matrices modulo sign and construction of all the reduction and multiplication tables take polynomial time in $|G_h|$.

<a id="sec-b-3"></a>

### B.3. Quantum Tanner codes and partial correction

**Local codes.** For binary codes $U,V$ of length $D_0$ write

$$
U\boxplus V=U\otimes\mathbb F_2^{D_0}+\mathbb F_2^{D_0}\otimes V
=(U^\perp\otimes V^\perp)^\perp.
$$

Fix $C_A,C_B$ of dimensions $D_0/4,3D_0/4$, respectively. These are integers since $q\equiv3\bmod 4$. We choose the codes and their duals to have distances at least $d_r D_0$. For both $(U,V)=(C_A,C_B)$ and $(C_A^\perp,C_B^\perp)$, every $x\in U\boxplus V$ must admit $x=c+r$ in the two indicated summands with

$$
|x|\ge\kappa_0 D_0\bigl(\#\text{ nonzero columns of }c+
                            \#\text{ nonzero rows of }r\bigr).
$$

Here $0<d_r,\kappa_0<1$ are fixed. Such pairs exist for all sufficiently large $D_0$ by Theorem 2.10 and Corollary 2.11 of the full version of Ref. \[[12](#ref-12)\]. To see how Definition 2.9 there gives the displayed inequality, start with any decomposition $x=c_0+r_0$ in the two summands and take the common tensor codeword $z\in U\otimes V$ supplied by that definition. Set $c=c_0+z$ and $r=r_0+z$. Over $\mathbb F_2$ we have $c+r=c_0+r_0=x$, and the two support counts in the definition are precisely the numbers of nonzero columns of $c$ and nonzero rows of $r$. In Eq. (5) there one first takes $d_r$ small and then $\kappa_0$ small at both complementary rates. Dualization preserves uniform sampling at the complementary dimensions, so a union bound gives the simultaneous properties. Choose $D_0$ large enough also for the distance estimate below and Theorem 4.10 of Ref. \[[31](#ref-31)\] at parameter $1/36$. With rational lower bounds on $d_r,\kappa_0$, one pair and ordered bases can be fixed by exhaustive tests at this constant length.

**Four classes of vertices.** Use copies $A=B=S_h$. For $i,j\in\{0,1\}$ let $V_{ij}=G_h\times\{ij\}$. Put one qubit on each face $(g,a,b)\in G_h\times A\times B$, whose corners are

$$
(g,00),\quad(ag,01),\quad(gb,10),\quad(agb,11).
$$

At $v=(p,ij)$ its incident faces form an $A\times B$ array $Q(v)$ with base $g=a^{-j}p b^{-i}$. Thus each class partitions the faces and all corners use the same labels. This is the quadripartite construction of Ref. \[[45](#ref-45), Secs. 2.4–2.6\]. The two generating sets may coincide because the four classes distinguish the corners even if $ag=gb$. Parallel diagonal edges remain distinct faces. Counting multiplicities, the diagonal incidence matrices are products of the left and right adjacency matrices, with norm at most $4q$ on $\mathbf1^\perp$.

Take a tensor basis of $C_A\otimes C_B$ for the $X$ checks at each $V_{00},V_{11}$ vertex and of $C_A^\perp\otimes C_B^\perp$ for the $Z$ checks at $V_{01},V_{10}$. Opposite checks have disjoint views or meet along a line carrying dual codes. Hence they commute. Keep every local basis even when there are global dependencies. There are $3D_0^2/16$ checks per vertex, each of weight at most $D_0^2$, and every face meets only four vertices. The block has

$$
n=D_0^2|G_h|,\qquad k_h\ge n/4,\qquad
d_h\ge\delta n,\qquad \delta=\frac{d_r^2\kappa_0^2}{1024D_0}.
$$

For the rate, subtract the total check count. For the distance, consider $x\in\ker H_Z$ outside $\operatorname{row}(H_X)$. On the two partitions $V_{01},V_{10}$ its local restrictions belong to $C_A\boxplus C_B$. Write $x$ as a sum of columns and rows separately on each partition, minimizing the total number of nonzero lines across both partitions. By the common labels, the local decompositions concatenate to the four line families in the norm of Ref. \[[45](#ref-45), Lemma 8\]. Their total size is at least $d_r^2\kappa_0 n/(512D_0^2)$ by Lemma 8 in the full version of Ref. \[[45](#ref-45)\]. Each partition costs at most $|x|/(\kappa_0D_0)$ lines. Combining these inequalities gives the stated conservative bound. The dual sector follows by exchanging classes and codes as below. A nontrivial logical Pauli is nontrivial in at least one sector.

**The correction on the data.** We describe Algorithms 3–4 of Gu et al. \[[31](#ref-31)\] for $X$ errors. At each $v\in V_{01}\cup V_{10}$ compute a minimum-weight mask $e_v$ on $Q(v)$ realizing the supplied local syndrome, returning zero if it is unattainable. Fix lexicographic ties throughout. Extend masks by zero and form the binary sums

$$
M=\sum_{v\in V_{01}\cup V_{10}}e_v,\qquad
f=\sum_{v\in V_{01}}e_v.
$$

The first is the mismatch. Here $M$ is a binary vector local to this proof, distinct from the virtual block size in the main text. The second sum is the current estimate of the physical error. In each sweep visit $00,01,10,11$ in order. Within a class process all vertices simultaneously. At $v$ take a maximum-weight $x_v\in C_A\boxplus C_B$ supported on $Q(v)$ satisfying

$$
|M|-|M+x_v|\ge |x_v|/2.
$$

Zero permits an idle update. Decompose $x_v=c_v+r_v$ minimizing the total number of nonzero lines. Add $x_v$ to $M$. At a vertex of type $ij$, add $\mathbf1_{j=1}c_v+\mathbf1_{i=0}r_v$ to $f$, namely $r_v,x_v,0,c_v$ in the four respective classes. This implements the sum $\widehat C_1+\widehat R_0$ in Algorithm 3 incrementally. A column runs along a $B$-edge with fixed $j$ and a row along an $A$-edge with fixed $i$. Hence the two endpoints of each line agree on whether to include it in $f$. The decoder returns $f$ even when $M$ is nonzero.

For $Z$ errors flip the first class bit and take the new face coordinates $(gb,a,b^{-1})$. Use the dual component codes, transporting the $B$ coordinates by inversion. With the same transport of the ordered check bases, the new syndrome checks are precisely $H_X$ up to reordering. This exchange preserves line counts, distances and the two expansion conditions.

**A fixed number of sweeps.** Apply Theorem 4.20 of Ref. \[[31](#ref-31)\] with zero syndrome noise. We write $\delta_{\rm dec}=1/36$ for the parameter denoted by $\delta$ there and retain $\delta$ for the relative-distance bound above. We take $\varepsilon=1/2$ for the parallel updates and $\varepsilon'=3\delta_{\rm dec}$ for the sequential comparison. With

$$
A_{\rm dec}=\frac{48}{\kappa_0D_0},\qquad
 C_{\rm dec}=\frac{d_r^2\delta_{\rm dec}^3\kappa_0}{2^{12}D_0^2},\qquad
 \alpha=\frac{\min\{C_{\rm dec},\delta/D_0\}}{2A_{\rm dec}},
$$

the hypothesis $A_{\rm dec}|x|_{\rm red}\le\min\{C_{\rm dec} n,d_h/D_0\}$ holds through weight $\alpha n$. The residual after $K$ sweeps has reduced weight at most $24(31/32)^K |x|_{\rm red}/(5\kappa_0)$. Equivalently one may start with a minimizing representative, since changing it by an element of $S_H$ preserves the syndrome and the residual coset. Thus for any fixed $0<\gamma<1$, choosing $K$ so that the coefficient is at most $\gamma$ gives

<a id="eq-b2"></a>

$$
|x+d_H(Hx)|_{\rm red}\le\gamma|x|_{\rm red}
  \quad (|x|_{\rm red}\le\alpha n). \tag{B2}
$$

For storage take $\gamma=1/8$. The estimate concerns the physical correction, with no requirement to finish decoding. The initialization uses two guesses per face. The weight comparison uses only the current view because all other bits cancel. A face occurs once per class, so each sweep consists of four rounds of bounded local tables and additions. With fixed $K$ these implement total Boolean maps with all the bounds in [Sec. B.1](#sec-b-1).

**Why a full sweep contracts.** To make explicit the passage from a small mismatch to a small data error, we verify the estimate for exact syndromes by adapting the parallel-to-sequential comparison of Gu et al. \[[31](#ref-31), Lemma 4.18\]. The only decoding input needed for this check is the local improvement theorem \[[31](#ref-31), Theorem 4.10\], due to Leverrier and Zémor \[[45](#ref-45), Theorem 12\].

Write $\Delta=D_0$, $\eta=\delta_{\rm dec}=1/36$, and let $e$ be a minimum representative of weight $v\le\alpha n$. Each of the two initial partitions contributes guesses of total weight at most $v$, so $|M_0|\le2v$. The restriction of $e$ plus its guess at each vertex lies in $C_A\boxplus C_B$. These local sums add to $M_0$ because $e$ occurs twice. Product expansion therefore represents $M_0$ with at most $4v/(\kappa_0\Delta)$ nonzero lines.

Here and below a decomposition $M=C_0+C_1+R_0+R_1$ groups columns by the second class bit and rows by the first. Lines with the same edge label and endpoints combine by binary addition. This can only reduce the total count.

After any number of sweeps, continue hypothetically with nonzero single updates $x$ decreasing mismatch weight by at least $(1-\eta)|x|$. Within each class the parallel updates have disjoint views and can be ordered arbitrarily. Every update in the combined sequence decreases weight by at least $|x|/2$, so their total weight is at most $4v$. Adding their line decompositions to the initial one bounds the minimum line count at every stage by $8v/(\kappa_0\Delta)$. For a minimum decomposition $M=C_0+C_1+R_0+R_1$, Gu et al. \[[31](#ref-31), Definition 4.9\] count a vertex in $V_{ij}$ only if $R_i+C_j$ restricts nontrivially there. Each nonzero line of $R_i$ or $C_j$ has a unique endpoint in that class. For every class the active count is thus at most $8v/(\kappa_0\Delta)\le C_{\rm dec}n$ by the total line bound \[[31](#ref-31), Eq. (11)\]. The last inequality uses the choice of $\alpha$. Thus a nonzero mismatch always admits another hypothetical update by \[[31](#ref-31), Theorem 4.10\]. Strict decrease gives a completion to zero.

Compare one actual sweep starting at $M\ne0$ with a hypothetical completion from that same $M$. Its updates $x_j$ cover the support of $M$ and satisfy $\sum_j|x_j|\le |M|/(1-\eta)$. Let $U$ be the union of the supports touched by the actual updates, counting a position even if later updates cancel. For each $x_j$, consider the moment its vertex is processed in the actual sweep. Let $z$ be the chosen update there, possibly zero. Every position of $\operatorname{supp} M\setminus U$ is still one immediately after $z$. If $x_j$ contained at least $3|x_j|/4$ such positions, applying it after $z$ would decrease the current weight by at least $|x_j|/2$. Hence the single local word $z+x_j$ would decrease weight from the pre-update value by at least $(|z|+|x_j|)/2\ge |z+x_j|/2$. It would also be strictly heavier than $z$, since $|z+x_j|-|z|=|x_j|-2|\operatorname{supp}z\cap\operatorname{supp}x_j|\ge |x_j|/2>0$. This contradicts maximality, including when $z=0$. Consequently

$$
 |\operatorname{supp}M\setminus U|
 \le \tfrac34\sum_j |x_j|\le \tfrac{27}{35}|M|.
$$

The sweep decreases weight by at least $|U|/2\ge 4|M|/35$, which in particular gives $|M_K|\le(31/32)^K|M_0|$. A zero mismatch remains zero.

Finally, the residual $e+f$ has zero local syndrome on $V_{01}$ and the same local syndrome as $M$ on $V_{10}$. These identities hold at initialization. To check preservation, observe that the change in $f$ is a sum of columns with $j=1$ and rows with $i=0$, so it has zero syndrome on $V_{01}$. Likewise the change in $f+M$ consists of columns with $j=0$ and rows with $i=1$, and has zero syndrome on $V_{10}$. Both assertions use the common line labels at the endpoints \[[31](#ref-31), Lemma 4.8\]. At the end of the hypothetical completion, the residual therefore has zero syndrome. The initial residual has weight at most $2v$. Each update of $f$ costs at most $\Delta$ times its line count, hence at most $|x|/\kappa_0$. The completed residual has weight at most $2v+4v/\kappa_0<d_h$ since $v\le\alpha n\le\kappa_0\delta n/96$. It is a stabilizer. Undoing only the hypothetical updates bounds the actual residual after $K$ sweeps by

$$
 |e+f_K|_{\rm red}
 \le \frac{|M_K|}{(1-\eta)\kappa_0}
 \le \frac{24}{5\kappa_0}\left(\frac{31}{32}\right)^K v.
$$

The argument applies after the coordinate change for the other sector.

<a id="sec-b-4"></a>

### B.4. A reversible period on exposed wires

Start each period with one simultaneous reset of all quantum scratch. The data idle on this layer. The reset, like every other layer, has its own fault slot. All remaining layers up to the next reset are unitary.

Extract a check by applying a Hadamard to a zero meter, the check controlled by that meter, and a second Hadamard. On a check eigenvector this writes the eigenvalue bit without changing the vector. A controlled $Z$ uses a CNOT between two Hadamards on the target. Each elementary layer has a fault slot. Complete the $Z$ family before the $X$ family. Within a family all controlled factors commute, and greedy edge coloring of the bounded-degree incidence graph gives a constant number of disjoint coupling layers.

For the Boolean operations we use Toffoli gates, which have constant-size decompositions into elementary gates \[[51](#ref-51)\]. To implement them exactly over the gate set of [Section 4](#theorem-2), use the phase identity in Ref. \[[52](#ref-52), Eqs. (5)–(6)\]. For bits $x,y,z$,

$$
4xyz=x+y+z-(x\oplus y)-(x\oplus z)-(y\oplus z)+(x\oplus y\oplus z).
$$

Compute each indicated parity by CNOTs into one of its operands, apply the signed $\pi/4$ phase, and undo the CNOTs. The resulting phase is $(-1)^{xyz}$. Conjugating the target by Hadamards implements Toffoli. Each intermediate layer has its own fault slot.

Evaluate both Boolean maps reversibly, retaining intermediate bits until they can be uncomputed or reset \[[53](#ref-53)\]. Express a gate of bounded fan-in as an XOR of monomials, compute each product into fresh bits, toggle its output bit and reverse the product computation. Color the bounded number of uses of an input or copy its basis value by CNOTs, retaining the original. Apply controlled $X$ and $Z$ corrections from the two output masks, and retain the syndrome, snapshots and garbage until the next reset. This gives $O(n)$ wires and constant unitary depth $g$ before routing, counting every elementary layer. For any Pauli term $X(x)Z(z)V|\psi\rangle$ on the encoded data, the ideal unitary on zero scratch therefore produces

$$
e^{i\theta(x,z)}
 X\bigl(x+d_{H_Z}(H_Zx)\bigr)
 Z\bigl(z+d_{H_X}(H_Xz)\bigr)V|\psi\rangle
 \otimes|\chi(H_Zx,H_Xz)\rangle.
$$

The phase and scratch string are independent of $|\psi\rangle$. This calculation uses only the check matrices and a bounded circuit for each Boolean map.

**Where the Tanner circuit acts.** Assign a face $(g_0,a,b)$, its data and its working registers to $g_0\in G_h$. Assign the four vertex registers at $(p,ij)$ to $p$. A local syndrome lookup takes place at its vertex. For each face, send the two relevant mask entries to the face register to form the initial $M$ and $f$. At a step for one vertex class copy the current mismatch entries by CNOTs to a fresh snapshot at each vertex of that class. Compute the minimizing decomposition there and add the prescribed entries into the two face registers. A face meets just one vertex in this step. The second sector uses the transported labels and fresh registers at the original faces and vertices. No gate requires communication except within one group element or along a face–vertex incidence. Each such incidence joins $g_0$ to one of

$$
g_0,\qquad ag_0,\qquad g_0 b,\qquad ag_0 b.
$$

Each element holds $D_0^2$ data wires and four vertex views. A fixed number of tables on at most $D_0^2$ input bits per view, their scratch and boundedly many face registers suffice. Let $C_{\rm slot}$ bound the resulting number of wires at any element, increasing it to at least $D_1=(D_0+1)^2-1$. These constants may be large, but are fixed before the block length is chosen.

<a id="sec-b-5"></a>

### B.5. One matching from a smaller quotient

**Square grid.** Choose the largest $h$ with $C_{\rm slot}|G_h|\le N$. Since consecutive orders have ratio $q^3$, for all sufficiently large $N$ the data length satisfies

$$
n=D_0^2 |G_h|\ge\lambda N,\qquad
 \lambda=\frac{D_0^2}{q^3 C_{\rm slot}}.
$$

For $s\le m$, route each disjoint layer by the grid schedule of [Sec. C.1](#sec-c-1) in $O(m)=O(d)$ ticks, without extra pairs.

For $s>m$ take $i\le h$ maximal with $D_1|G_i|\le 2s$. The first level fits for all sufficiently large $N$, uniformly in this range of $s$. Group the slots according to $\pi_{hi}$. A possible gate between different groups joins $p$ to $a'pb'$ with $a',b'\in S_i\cup\{1\}$. This follows from the common labels at all levels. Removing loops and repeated edges gives a simple undirected graph of maximum degree at most $D_1$. There are $B=|G_i|$ groups, each with capacity $H=C_{\rm slot}q^{3(h-i)}$. Hence

$$
B\max\{H,D_1\}=C_{\rm slot}|G_h|\le N,\qquad |E|\le D_1 B/2\le s.
$$

These are precisely the bounds [(C1)](#eq-c1) of [Lemma C.1](#lemma-c-1). Its paths and distinct ports give one public matching for the whole period. If $i=h$ then $H=C_{\rm slot}$. Otherwise $D_1q^3|G_i|>2s$, so $H\le N/|G_i|<D_1 q^3 N/(2s)$. In both cases each allowed layer costs $O(H)=O(d)$ ticks. The wire positions are restored after each layer. The construction and all routes are deterministic and polynomial in $N$, and the schedule is independent of the stored width and duration.

**Propagation during routing.** A SWAP permutes supports. In one routed layer each wire label meets at most one nonrouting gate, even when the implementation is cut during a path permutation. By [Appendix C](#sec-c), conjugating an operator on $w$ wires through any subinterval of the unitary part of the period in either direction gives support at most $Fw$, with $F=2^g$ for native SWAPs. The bound follows by taking unions of the one-wire supports and composing at most $g$ layers. It includes all padding and idle sites. On the square we can take a common constant $C_0$ with $\ell\le C_0d$. All wires count toward $N$ and faults may concentrate on the active region.

<a id="sec-b-6"></a>

### B.6. Faults, interruption and exact recovery

Choose $0<\tau\le\lambda\min\{1,\alpha,\delta\}/8$ and set $t=\lfloor\tau N\rfloor$. Thus $2t\le\alpha n$ and $4t<\delta n$. Take $\rho=\lambda/4$. For $1\le k\le\lfloor\rho N\rfloor$ fix $V$ by encoding the $k$ logical qubits and $k_h-k$ zeros in the full code.

**Logical coordinates.** For each syndrome $\sigma$ attainable at weight at most $2t$ choose a minimum-weight Pauli $Q_\sigma$. Any two Paulis of weight at most $2t$ with the same syndrome have a quotient of weight at most $4t$ commuting with all checks. This quotient acts as a scalar on the full code by distance. Different syndromes give orthogonal spaces. This is the exact error-correction condition \[[54](#ref-54)\] in syndrome coordinates. Thus

$$
J_u(|\psi\rangle\otimes|\sigma\rangle)=Q_\sigma V|\psi\rangle
$$

is an isometry onto the radius-$u$ span when restricted to syndromes attained through weight $u$, for $u=t,2t$. The two isometries agree on the smaller domain. Fix a single data channel $\mathcal D$ which applies $J_{2t}^\dagger$ on its image and discards the syndrome. For example, one may project onto the image and output a fixed state on the orthogonal outcome. The logical marginal at radius $t$ is the restriction of this same channel.

**One terminal recovery.** Index the reset by $0$ and the subsequent unitary layers by $1,\ldots,\ell-1$, with a fault slot after each layer. Write $U_{j:a}=U_j\cdots U_{a+1}$ and $U_{j:j}=I$. For clock phase $p=T\bmod\ell$, put $R_0=I$ and $R_p=U_{p-1:0}^\dagger$ for $1\le p<\ell$. On a processor state $\omega$ the recovery returns

$$
 \mathcal D\!\left(\operatorname{Tr}_{\rm scratch}
             [R_p\,\omega\,R_p^\dagger]\right).
$$

Here scratch includes all nondata sites, identified after inversion. At a boundary the completed correction stands. At an interior stop all gates since the last reset are undone, including any unfinished permutations. A stop just after the reset slot uses $R_1=I$. Neither the adversary's record nor a fault location is an input to this channel.

**A total budget for one period.** Allow a different bound $b_j$ in Eq. [(1)](#eq-1) at each slot. Expand the joint Kraus operator for a fixed record using [(1)](#eq-1). In one term write $P_j$ for the Pauli at slot $j$, keeping the adversary's operator coefficients in chronological order. The processor product from the ideal reset output through slot $j$ is

$$
W_j=P_jU_j\cdots P_1U_1P_0
 =\left[\prod_{a=j}^{0} U_{j:a}P_a U_{j:a}^\dagger\right]U_{j:0},
$$

where factors have decreasing index from the left and $W_0=P_0$. The bracket acts on at most $F\sum_{a=0}^j b_a$ wires. Expand it in the Pauli basis on those wires. The support bound applies to each term separately. It need not hold for the union of the supports in a coherent sum. In particular the calculation allows faults on scratch and routing wires during a non-Clifford computation.

For a complete period the rightmost unitary acts on an incoming Pauli of representative weight $v\le t$ with zero scratch. Its syndrome is exact. By [(B1)](#eq-b1) the two corrected components have representatives with combined support at most $(|x|_{\rm red}+|z|_{\rm red})/8\le v/4$. Multiplying by the propagated new faults gives

<a id="eq-b3"></a>

$$
v_{\rm next}\le \tfrac14 v+F\sum_{a=0}^{\ell-1}b_a
 \le \tfrac14 v+F\ell b \quad (b_a\le b). \tag{B3}
$$

Only the first term uses the contraction promise. A fault during syndrome extraction is already included in the second term, regardless of how it changes the subsequent reversible computation.

At an interior stop after slot $j$ the prescribed inverse gives

$$
U_{j:0}^\dagger W_j=\prod_{a=j}^{0} U_{a:0}^\dagger P_a U_{a:0}.
$$

The incoming error is unchanged and the combined weight is at most $v+F\sum_{a=0}^j b_a$. This calculation never inverts the reset.

It suffices that each aligned period, including a final partial period, have total budget at most $\zeta N$, where $\zeta=\tau/(8F)$. Both estimates count the reset slot and every executed slot through the last. The additive term is at most $\tau N/8\le t/4$ for large $N$. Thus the boundary returns to radius $t$ and the interrupted state after inversion lies within radius $2t$. For a uniform budget $b\le cP$ take $c\le\zeta/(2C_0)$, using $\ell P\le 2C_0N$. At time zero the direct application of $\mathcal D$ recovers the target by definition.

**Coherence and induction.** Fix the incoming classical history. The other systems include all nondata wires, records and the adversary's memory, with the untouched reference implicit. A scratch reset has Kraus operators $|0\cdots0\rangle\langle z|$ on the scratch register, so its input bra acts only on auxiliary systems even when the old scratch is entangled. For a refined record $a$ including the reset label and instrument labels, let $K_a$ include the inverse prefix when stopping in the interior. With identities on auxiliary factors understood, the preceding calculations give

$$
K_a J_t=J_u(I_{\rm log}\otimes L_a),\qquad
 \sum_a L_a^\dagger L_a=I.
$$

To see the first identity, apply $K_a$ to $Q_\sigma V|\psi\rangle$ tensored with an arbitrary auxiliary vector. In each summand the output data Pauli has weight at most $u$, with $u=t$ at a completed boundary and $u=2t$ after prefix inversion. Replace it by $Q_{\sigma'}$ for its output syndrome $\sigma'$. The replacement contributes only a phase. The $|\sigma'\rangle\langle\sigma|$ block of $L_a$ sums all the associated phases times the scratch actions and ordered private operators. These are amplitudes, so cross terms within a Kraus operator are retained. Equivalently the environment of an isometric dilation retains orthogonal record labels with auxiliary map $\sum_a|a\rangle\otimes L_a$. Observed outcomes can control later instruments and coherent private registers remain quantum. Compressing $\sum_a K_a^\dagger K_a=I$ by $J_t$ proves the second identity. For stored classical histories take the direct sum of their blocks, using the integrals of [Appendix A](#sec-a) for nondiscrete records.

Decoding and tracing the auxiliary output therefore preserves every joint logical and reference observable, including on mixed inputs correlated with the syndrome and auxiliary systems. Equation [(B3)](#eq-b3) restores the same input promise for the next period. Induction over any finite number of periods followed by at most one partial period proves the exact recovery statement of [Theorem 2](#theorem-2).

**Recovery and continuation.** The ideal decoder need not search for minimum-weight representatives. Starting within $2t$, extract the exact syndrome and iterate the two correction rules of [(B1)](#eq-b1), updating the syndrome by the check matrices. Each sector stays within the promise and has integral reduced weight below one after $1+\lceil\log_8 n\rceil$ iterations. The accumulated correction times the initial representative is then a stabilizer up to phase. Thus for each syndrome this procedure agrees on the code with the inverse representative up to phase. Forgetting the syndrome, undoing a stabilizer encoding obtained by binary elimination and discarding unused logical positions therefore realizes the same marginal in polynomial time. Only the external recovery uses this longer procedure.

**Short horizons.** The same block and layout can remain idle. A total budget through tick $T$ of at most $\tau N/2$ keeps every prefix within $t+\tau N/2\le2t$ for large $N$. The same factorization proves recovery without a prefix inverse. This includes $b\le\tau N/(2T)$, with no indefinite continuation promised at that budget. $\square$

<a id="sec-c"></a>

## Appendix C. Routing the correction circuit

<a id="sec-c-1"></a>

### C.1. Paths and the ordinary square

Label the quantum states by their starting slots and compute all permutations of these labels offline. A routing layer consists of SWAPs on disjoint edges \[[55](#ref-55)\]. As in permutation-based circuit compilation \[[56](#ref-56), [57](#ref-57)\], the schedule depends only on the wire labels. Here we also need a support bound for every interrupted route.

**Path permutations.** On a path of $M$ sites alternate comparisons on odd and even edges, ordering tokens by destination. Thresholding the destinations at any value commutes with comparison, so it suffices to sort every binary instance. Number the ones and zeros separately from the left in their initial order. For an inverted pair consisting of one $i$ and zero $j$, the two symbols become adjacent once all intervening ones have crossed zero $j$ and all intervening zeros have crossed one $i$. Equal symbols retain their order. Each prerequisite crossing therefore has either larger one index or smaller zero index, with the other index fixed. If there are $p$ ones, induction on $p-i+j$ bounds the crossing time by $2(p-i+j)\le2M$, allowing two ticks for the next edge parity. This sorts every thresholded instance and hence the distinct destinations. The comparisons are computed offline on wire labels. The physical schedule consists of fixed SWAPs.

**Square permutations.** We use the Cartesian product argument of Alon, Chung and Graham \[[55](#ref-55), Theorem 4\]. Regard a permutation of the $m\times m$ grid as a bipartite multigraph on two copies of the set of rows. Each token joins its source row to its destination row. The graph is $m$-regular. By Hall's theorem \[[58](#ref-58)\], successive removal of perfect matchings gives a decomposition into $m$ matchings. Assign each matching a distinct intermediate column. Permute each row to bring the tokens to their intermediate columns. Within each column their destination rows are distinct, so a column permutation takes each token to the correct row. A final row permutation completes the schedule. This takes $O(m)$ ticks. Augmenting paths with fixed tie breaking give a deterministic polynomial-time algorithm.

**Disjoint gates.** Place the two operands of each gate on consecutive sites along a snake path through the grid, apply the gates, and undo the routing. Each original token participates in at most one gate other than a SWAP. Through any subinterval of the routed layer, in either direction, a one-wire operator therefore spreads to at most two wires. This also holds for a layer that includes one-wire gates on the remaining tokens.

<a id="sec-c-2"></a>

### C.2. Interactions between groups

The decoder needs only a prescribed graph of possible interactions between groups. Here $d'$ denotes its maximum degree, distinct from the time scale $d$ of [Theorem 2](#theorem-2).

<a id="lemma-c-1"></a>

**Lemma C.1 (restricted matchings, adapted from Ref. \[[19](#ref-19), Lemma J.2\]).** Assign the virtual slots to $B$ groups each of size at most $H\ge1$. Suppose every possible two-wire gate is within a group or joins neighbors in one given simple graph on the groups of maximum degree $d'$. If

<a id="eq-c1"></a>

$$
B\max\{H,d'\}\le N,\qquad |E|\le s, \tag{C1}
$$

where $E$ is the edge set of this graph, a fixed matching of at most $|E|\le d'B/2$ extra edges suffices. Any disjoint layer of allowed pairs can be executed in $O_{d'}(H)$ ticks, returning every wire label to its assigned slot. For a unitary layer implemented with native SWAPs, conjugation through any subinterval in either direction maps an operator on $w$ wires to one supported on at most $2w$ wires. The layout and the schedule for each supplied layer take deterministic polynomial work.

*Proof.* Split a snake path of the square into $B$ disjoint paths on $h=\max\{H,d'\}$ vertices each, ignoring any remainder. Give every neighbor a distinct port on its group's path and join corresponding ports. Ports double as work slots. Different links have disjoint endpoints, and any port pair already adjacent on the grid needs no extra edge. Color the group edges greedily using at most $2d'-1$ colors for $d'\ge1$. Handle each color separately and use a separate stage for pairs within groups.

Two paths joined at designated vertices can realize any permutation of their $2h$ slots in $O(h)$ steps. The numbers of tokens to cross each way are equal. On each path take the longer arm from the port to an end, including the port. It contains at least $\lceil h/2\rceil$ vertices. Split the exchanges into at most two batches of size at most $\lceil h/2\rceil$ each. Within each path permute the next batch to the initial segment of that arm starting at the port. The two equal segments and the port edge form one path. Reverse it to move every selected token to the opposite side. For a second batch repeat with only those tokens still on the wrong side. Finally permute separately to the prescribed positions. Each path permutation takes $O(h)$ layers of parallel adjacent swaps by [Sec. C.1](#sec-c-1).

For a color, this permits arbitrary rearrangement on each disjoint pair of paths. To execute cross-group gates, place operands in adjacent pairs within the two paths. There are $2\lfloor h/2\rfloor$ such positions for pairs. If one pair remains, perform it in an additional round by placing it directly at the two ports. In each round undo the routing after the gates. Within-group gates use just the same path permutations locally. Undoing each routing restores the assigned work slots with the prescribed gate action. A one-wire layer of measurements or resets uses those positions directly.

For the support bound, follow wire labels through the SWAPs, including the labels on unused sites. In this moving labeling all nonrouting gates in a layer have disjoint supports, even those in different color stages. Any subinterval retains a subset of these gates, with permutations at its ends. In either direction a set of $w$ labels can acquire at most one partner per label. This argument applies to operators on arbitrary joint states of the labeled wires. It requires no preparation of the unused slots. The greedy coloring and all path schedules can be computed in polynomial time. $\square$

<a id="sec-d"></a>

## Appendix D. Delayed reports of used pairs

<a id="sec-d-1"></a>

### D.1. Proof of Theorem 5

In [Section 8](#reports) the list arrives after the operations in layer $t$ and before the fault in slot $t$. The report concerns layer $t-d$. We first bound how many crossings can remain open when the controller uses arbitrary instruments and the attack reacts to reports. For the upper bound we construct a schedule with deterministic reports conditional on the installation choices. Its first two ticks in the short-delay case are identity transmissions, so no secret preparation of the input is needed.

<a id="causal-cut"></a>

<a id="sec-d-2"></a>

### D.2. A causal sweep and a reliability bound

We give bounds that also hold when $b/N$ varies. Take $0<\varepsilon\le\varepsilon_0<1/2$. Let $64m\le b\le N$, $L=N/b$, $W=\lceil4L\rceil$, $T\ge W$, $J_0=\lfloor T/W\rfloor$ and $a=\min\{T,d+1\}$. For $s\le b/128$ the fidelity guarantee implies

<a id="eq-d1"></a>

$$
 kJ_0\le 2as,\qquad
 \log(J_0/\varepsilon)
 \lesssim_{\varepsilon_0} \frac{as}{J_0}\log(eL).
 \tag{D1}
$$

**Guarding the reports.** Use the first $J_0$ consecutive disjoint windows of $W$ ticks. Sweep each window as in [Sec. 3.2](#sec-3-2). At each fault slot also depolarize both endpoints of every pair reported up to and including that slot. The ordinary sweep and these guards cost at most $\lceil N/W\rceil+m+2s$ sites. This rule is causal for arbitrary processor decisions. It ignores the additional random choices below.

Fix a processor history, including the actual gates. For a pair first used in layer $r$, call a use at $t$ early if $t\le r+d$. At $t=r+d$ the report can still arrive too late to guard slot $t-1$. For every later use, the first report has arrived by slot $t-1$ and both wire segments at each endpoint are depolarized in slots $t-1,t$. Since a pair occurs at most once per layer, the run contains at most $as$ early uses. Write $u_j$ for their count in window $j$. Some window has $u_j\le as/J_0$. Its first layer cannot cross the empty prefix. Lemma 1 leaves at most $2u_j$ indices. If $kJ_0>2as$, every branch would have overlap at most $1/2$, proving the first inequality of [(D1)](#eq-d1). This argument alone allows $s\le b/8$.

The window is chosen only when factoring a branch. Fixing the records fixes the gates and reports on that branch. Each targeted wire has a rank-one depolarization Kraus operator. Neither a classical report nor later control based on it introduces any quantum index. This attack needs no representation by predetermined Pauli sequences.

**Covering the early uses.** In addition depolarize an independent uniform $r_0=\lfloor b/2\rfloor$ subset $H_t$ at each slot. The total budget is at most $b$ for large $N$, allowing overlap. For a crossing early use in layer $t$ after the first layer of its window, require its inside endpoint to belong to both $H_{t-1}$ and $H_t$. A window satisfying all its requirements leaves no indices. Each slot has at most $2s$ requirements and window $j$ has at most $2u_j$ in total.

Represent only the additional depolarizations by independent uniform Pauli symbols on the sampled sets. Write $S_t$ for the nonidentity support of the resulting word. Conditional on all words and the entire processor record, the sets $H_t\setminus S_t$ remain independent uniform subsets of $[N]\setminus S_t$ of sizes $r_0-|S_t|$. Indeed the likelihood of the word at $t$ given $H_t$ is $4^{-r_0}\mathbf1_{S_t\subseteq H_t}$. At fixed words, the guard rule reads the reports, and no further operation uses the sets $H_t$. The event that a window is covered tests only the sets and processor record. By [Lemma 2](#lemma-2) and [Appendix A](#sec-a), its probability transfers to the rank-one representation, applying equality of the channels at each fixed report history.

Call a window good if every slot has at least $r_0/8$ spare sites. Before conditioning, each window fails this test with probability at most $W e^{-r_0/32}$. By Markov's inequality the probability that more than $J_0/4$ windows fail is at most $4W e^{-r_0/32}$. For sufficiently large $N$ the complementary event has probability at least $p=(1+2\varepsilon_0)/2>2\varepsilon_0$, uniformly in $T$. On every record at most $J_0/4$ windows have $u_j>4as/J_0$. Hence on this event at least $J_0/2$ windows are good and have $u_j\le4as/J_0$.

Condition on the words and records as above. In each of these windows the probability of covering the remaining requirements is at least

$$
 z=\left(\frac{r_0}{16N}\right)^{8as/J_0}.
$$

Indeed $2s\le r_0/16$, so sampling without replacement costs at most a factor $16N/r_0$ in inverse probability for each requested site. Conditional coverage events refer to independent remaining sets in disjoint windows. Thus the chance of at least one covered window is at least $p(1-e^{-J_0 z/2})$. Using the rank-one representation for the overlap bound gives

$$
 p(1-e^{-J_0 z/2})\le2\varepsilon,\qquad
 J_0 z\le \frac{4\varepsilon}{p-2\varepsilon_0}.
$$

For the second estimate use $-\log(1-x)\le x/(1-x)$ with $x=2\varepsilon/p<1$. Substitution of $z$ gives

$$
 \log(J_0/\varepsilon)\le
 \frac{8as}{J_0}\log(16N/r_0)+\log\!\frac{4}{p-2\varepsilon_0}.
$$

Since $r_0\ge b/3$ and $as/J_0\ge k/2\ge1/2$, this proves [(D1)](#eq-d1). We never used independence of the early-use counts from the fault words.

At fixed $\beta$ we have $J_0\asymp_\beta T$ and $\log(eL)=O_\beta(1)$. The width term absorbs the bounded difference $\log(T/J_0)$, so [(D1)](#eq-d1) implies $s\gtrsim_{\beta,\varepsilon_0}(J_0/a)[k+\log(T/\varepsilon)]$. For $d\ge1$, $T/a\asymp\lceil T/d\rceil$. If $s>b/128$ we already have $s=\Omega_\beta(N)$. These alternatives give the capped lower bound in [(16)](#eq-16). At zero error the adversary can ignore all reports and use [Sec. 3.1](#sec-3-1).

<a id="sec-d-3"></a>

### D.3. Immediate reports

For $d=0$ we prove $s_0\gtrsim b/L^2$ in the range of [Sec. D.2](#sec-d-2). This gives the first line of [(16)](#eq-16). Partition the grid into rectangles of side at most $D=\lceil16L\rceil$, shortening the last intervals. At every slot guard both sides of every internal seam by depolarization, at cost at most $4N/D\le b/4$. If $b/D^2<20$, the bound follows from $s\ge1$ by [(3)](#eq-3). Otherwise suppose $s\le b/(8D^2)$.

During the first $W$ ticks depolarize every rectangle in full at least once on a predetermined schedule of at most $\lfloor b/(2D^2)\rfloor$ rectangles per slot. This is feasible. The number $n$ of rectangles satisfies $nD^2\le(m+D)^2\le(1+17/64)^2N$, whereas $W\lfloor b/(2D^2)\rfloor D^2\ge W(0.45b)\ge1.8N$. In addition, just after the current list arrives, depolarize every rectangle touched by any pair on that list. This costs at most $2sD^2\le b/4$ further sites. The three charges sum to at most $b$.

On a refined history let $\lambda_R$ be the last full depolarization slot of rectangle $R$ in the window. Every extra gate touching $R$ in this window occurs by layer $\lambda_R$, including a possible use in that layer. Put internal gates of $R$ through layer $\lambda_R$ on the input side and all later internal gates on the output side. Put every extra gate and every grid gate across a seam on the input side. Each internal transition is cut by the full depolarization at $\lambda_R$. Any mismatched segment at a seam gate is cut by the permanent seam guards, in the preceding slot for an incoming segment and the current slot for an outgoing one. The first layer has only input-side incoming wires. No index survives, so the overlap is at most $2^{-k}$. The argument requires the current report even at the last slot of the window.

<a id="fresh-cells"></a>

<a id="sec-d-4"></a>

### D.4. Sampling locations that will be retired before the next report

Use Theorem 2 on a sufficiently large square of $M$ virtual wires with allowance $M$, rate $\rho$, initial radius $\lfloor\tau M\rfloor$ and per-layer budget $\lfloor cM\rfloor$. Its layers have fixed positions independent of outcomes. In the physical grid use the first $M$ sites of a snake path as public sources holding this block. Split the remaining sites into $B=\lfloor(N-M)/7\rfloor$ disjoint seven-site paths called cells. We will only use this construction when $M\le N/64$ and at most $B/2$ cells in total are needed, so $B\ge N/8$ for large $N$.

An epoch uses at most $M$ new cells and lasts at most $d$ ticks. The exact numbers are deterministic. Sample all required cells as an ordered uniform injection before encoding. Install every edge described below in advance. No cell is assigned twice. The entire schedule of pair locations depends only on the injection. Grid adjacencies that happen to replace an installed link need no report. Every cell, selected or otherwise, starts with a Bell pair on its first two sites and zeros elsewhere. This is part of the free public isometry. All later Bell preparations use physical ticks and are charged. The sources and the other cells together use at most $N$ wires.

**What a fault path can depend on.** Mask every wire at every slot as in Lemma 3. Fix the injection. All reports are then deterministic, including empty reports. The adversary may select its memory operators using the reports available at each slot. As in Lemma 3, average unnormalized branches and sum over processor outcomes, including all Bell results. For any prefix through slot $u$ the weight of a refined path of adversary outcomes, Kraus labels and Pauli words is

$$
 \operatorname{Tr}(B_u\cdots B_1\sigma B_1^\dagger\cdots B_u^\dagger).
$$

Here $B_j$ denotes the selected memory operator of Lemma 3. Summing future labels in reverse order gives this expression by completeness at each history. It is independent of the input and depends on the injection only through the report prefix.

Let the current epoch be $[r,u]$. Since $u-r+1\le d$, every report through its last fault slot concerns a layer at most $u-d\le r-1$. The first use of an extra pair incident to a new cell occurs no earlier than $r$. Earlier preparations use only grid operations. Thus any two completions of the preceding cell assignments give the same report prefix and hence the same path-prefix likelihood. By Bayes' rule, conditional on those preceding assignments and the path through $u$, the new cells are still a uniform injection among the unused cells. This includes conditioning on faults in the preparation slots before $r$. We do not condition on the controller's measurement outcomes or on successful transfers.

A complete path can reveal an assignment. For instance, at $d=1$ let the adversary do nothing in the first slot. Consider two possible first destinations of a given source, both requiring extra pairs. The first report lets the adversary apply $X$ or $Z$ at a fixed site in slot two according to the destination. These cases have identical first-slot prefixes and distinct second-slot words.

**A uniform tail bound.** The groups of slots below are fixed by the schedule, one group per transfer or simulated layer, with at most 13 slots each. A group can include preparation slots from earlier epochs. It is charged only against its own epoch's cells. Let $U$ be the union of its Pauli supports, so $|U|\le13b$, and let $X$ count assigned cells of the epoch meeting $U$. Let $\mathcal F$ record the preceding assignments and the path prefix through the end of this epoch. Given $\mathcal F$, the set $U$ is fixed. At least $B/2$ cells were available for the epoch and at most $|U|$ of them meet $U$. For $1\le h\le M$,

<a id="eq-d2"></a>

$$
 \Pr(X\ge h\mid\mathcal F)
 \le\binom Mh\left(\frac{2|U|}{B}\right)^h
 \le\left(\frac{208 e bM}{Nh}\right)^h.
 \tag{D2}
$$

For any $h$ specified draws the marked fraction cannot increase after a required hit. The first inequality follows by sampling without replacement and summing over the choices of draws. The second uses $B\ge N/8$. Fix $0<\theta\le\min\{\tau/4,c/4,1/4\}$ and take $h=\lfloor\theta M\rfloor+1$. Choose $\beta_0$ small enough that the final base in [(D2)](#eq-d2) is at most $1/2$ for large $N$. Removing the conditioning and summing over at most $T$ groups gives failure probability at most $T2^{-\theta M}$. Preparation slots can belong to several groups. We need no independence between groups.

<a id="gate-transfer"></a>

<a id="sec-d-5"></a>

### D.5. Transferring a layer in one tick

For $1\le d<14$ take one epoch per tick. In the first two ticks transmit the block unchanged. Starting with tick three, execute one virtual layer per tick, including every prescribed reset. Use one fresh cell per gate, counting each idle wire as a one-wire identity. Its first four sites, in path order, are $A_1,B_1,B_2,A_2$. A one-wire job uses just $A_1,B_1$. Each previous output (a public source for the first tick) is paired to the corresponding incoming port $A_i$ of the new cell. The new outputs are the $B_i$. Each output is used in at most one outgoing link and each incoming port in only one incoming link. All the links over all ticks therefore form a single matching.

For a gate $U$ on $q\in\{1,2\}$ wires at tick $t\ge3$, prepare Bell pairs on $A_i,B_i$ in parallel at tick $t-2$ by two-wire replacement channels. At $t-1$ apply $U$ to the adjacent outputs, or to the single output. At $t$ perform Bell measurements between the previous outputs and the incoming ports, in parallel with the local preparations of subsequent epochs. For tick one use the public Bell pairs. For tick two prepare fresh pairs in tick one and omit the identity gate. For a reset simply discard the previous wire and reset the new output locally at tick $t$, omitting its link and preparations. All these operations use disjoint wires at each tick. Only Bell measurements use links between cells. A final truncated run needs no preparations for unexecuted ticks.

Here is the transfer calculation, a form of gate teleportation \[[59](#ref-59)\]. Use the normalized Bell vector $|\Phi\rangle$ and Bell bras $\langle\Phi|(P\otimes I)$ with $P$ ranging over $I,X,Z,XZ$. For a product of $q$ such bras, denoting the product Pauli by $P$, contraction with $(I\otimes U)|\Phi\rangle^{\otimes q}$ maps the input to $2^{-q}UP|\psi\rangle$. The correction $UP^\dagger U^\dagger$ factors into single-wire unitaries. For one wire this is automatic. The only two-wire gates used by Theorem 2 are CNOT and SWAP, both Clifford, so conjugation preserves tensor Paulis up to phase. This restriction is a property of this construction. The converse allows arbitrary two-wire instruments. Fold these factors into the input legs of the next tick's Bell measurements after removing the masks, discard them on reset inputs, or apply them in terminal recovery. No operation in the current layer depends on a current outcome.

On a fixed Pauli path, combine the Pauli errors on the incoming halves into $E_A$ and those on the outgoing halves before and after $U$ into $E_-$ and $E_+$. A tensor product of normalized Bell bras with outcome $P$ gives the conditional linear map

$$
 2^{-q} E_+ U E_- E_A^{\mathsf T}P.
$$

Indeed the incoming-half errors commute with $U$ before transposition through the Bell vectors. The map has squared norm $4^{-q}$ on every normalized input, even with a reference. After the slot fault $F$ on the outputs, the pending correction $C_P=UP^\dagger U^\dagger$ gives, up to the scalar, $(C_P F E_+ U E_- E_A^{\mathsf T}P U^\dagger)U$. The parenthesis is a unitary on this job and is the identity for an untouched job. For a non-Clifford single-qubit $U$ the correction itself can be non-Pauli. It can still be incorporated in the next Bell bra after removing the preceding frame.

Pair replacement removes faults preceding preparation. After the Bell measurements the input wires are discarded. Charge slots $\max\{1,t-2\},\ldots,t$ to the new cells. Each hit cell can affect only its own job, so the new error is supported on at most $2X$ virtual outputs, including any faulty local resets. Deviations on the previous outputs through slot $t-1$ have already been charged there. They enter the transfer as part of its input. The uniform outcome probabilities and the displayed unitary factorization hold on that input even with an entangled reference.

Suppose $X<h$ in every group. The first two transfers implement identities, so their deviations accumulate on at most $4\lfloor\theta M\rfloor\le\lfloor\tau M\rfloor$ wires. Each later layer incurs at most $2\lfloor\theta M\rfloor\le\lfloor cM\rfloor$ new faults. Theorem 2 applies, with no knowledge of the path required for the final corrections or recovery. The construction uses at most $TM$ cells and $TM$ extra edges.

<a id="sec-d-6"></a>

### D.6. Reusing a cell while its use is hidden

For $d\ge14$ take consecutive epochs of length

$$
 D_*=1+13\lfloor(d-1)/13\rfloor,\qquad d/2\le D_*\le d,
$$

shortening only the last epoch. Indeed $D_*\ge14$ and $d\le D_*+12<2D_*$. Thus the number of epochs $\lceil T/D_*\rceil$ lies between $\lceil T/d\rceil$ and $2\lceil T/d\rceil$. Use $M$ cells per epoch, one per virtual wire. Label the first two sites of each path $B_1,A_1$ in that order, followed by five ports for the virtual neighbors. Within the epoch install pairs of corresponding neighbor ports as in [Sec. 5.3](#sec-5-3). Join the previous output $B_1$ (initially the public source) to the new $A_1$. The ports are distinct and the union is a matching.

At the first tick of each epoch perform the single-wire identity transfers of [Sec. D.5](#sec-d-5). Use the public pairs in the first epoch and otherwise prepare each incoming Bell pair locally in the preceding epoch's last tick, concurrently with work in the old cells. The transfer group consists of the preparation slot, when needed, and the transfer slot. Its errors affect at most $X$ output wires. Fold the corrections into the next physical layer or the terminal decoder.

The incoming link of the new $A_1$ is first used at this transfer. The outgoing link of the new $B_1$ is first used at the next transfer, if any. Consequently the current cell's first possible report arrives after the fault slot ending this epoch. Even at epoch length $d$, the next transfer finishes before that report arrives.

For each following 13 ticks implement one virtual layer, using up to six local swaps to reach the designated port, one gate tick and six return ticks. Pad with identities. Perform a reset at the start of its own group and leave its outputs in place. A terminal partial group can be completed ideally in recovery. As in [Sec. 5.3](#sec-5-3) every touched cell meets at most one partner within a group. Propagating the new faults through the remaining operations affects at most $2X$ virtual wires, regardless of the initial contents of the routing sites. The full permutations restore all spectator labels.

Charge the first transfer as an initial deviation. Charge each subsequent transfer to the end of the preceding virtual layer, including a transfer that constitutes the entire final epoch. This is valid because the transfer implements the identity followed by its output error. Every nonfinal epoch contains at least one complete virtual layer, so no layer receives two transfer charges. With $X<h$ in every group the initial charge is at most $\lfloor\theta M\rfloor$. The combined support per virtual layer is at most $(2+1)\lfloor\theta M\rfloor\le\lfloor cM\rfloor$. Thus Theorem 2 again applies. Both the number of cells and the number of extra pairs are $O(M\lceil T/d\rceil)$.

**Finishing the proof.** In either construction choose the least square $M$ above the virtual cutoff and at least $\max\{k/\rho,\theta^{-1}\log_2(T/\varepsilon)\}$. The cell and installation counts are $O(M\lceil T/d\rceil)$, also for $1\le d<14$. If the area tests of [Sec. D.4](#sec-d-4) fail, $M\lceil T/d\rceil=\Omega(N)$ and we use Theorem 2 on the public grid. Otherwise [(D2)](#eq-d2) bounds the probability of any violation by $\varepsilon$. For each injection and Pauli path outside that event the recovered logical channel is the identity. Their weights are input independent, so convexity gives half diamond error at most $\varepsilon$. The exact public solution supplies the cap at every delay, including $d=0$. This proves [(16)](#eq-16). $\square$

<a id="sec-e"></a>

## Appendix E. Cuts, installation and transfer

Unless otherwise stated, let $N=m^2$, $128m\le b\le\beta_0N$, $L=N/b$, $T\ge128L$, $1\le k\le\rho_0N$ and $0<\varepsilon\le\varepsilon_0<1/2$. We may decrease the positive absolute constants $\rho_0,\beta_0$. Logarithms without a subscript are natural. Put $k_0=\min\{k,b\}$, $R=\log(T/(L\varepsilon))$, $A=\max\{1,(k+R)/L\}$ and

$$
 H=\max\left\{1,\frac{k}{L},
 \frac{R}{\log(e+L\min\{1,R/k_0\})}\right\}.
$$

Secs. E.1–E.5 prove the following bounds for private switching and a secretly installed matching.

<a id="eq-e1"></a>

$$
\begin{aligned}
 s_{\rm pr}&\gtrsim
 \max\left\{\min\{b/L^2,A\},
 \min\{b,\max\{1,k/L,R/(L\log(eL))\}\}\right\},\\
 s_{\rm sec}&\asymp\min\{b,H\}.
\end{aligned} \tag{E1}
$$

The comparison constants can depend on $\varepsilon_0$. [Sec. E.6](#bounded-disclosure) treats a disclosure. [Secs. E.7–E.8](#source-cut) give the additional bounds for a restricted public encoder. [Sec. E.9](#feedback) bounds the gain from feedback, and [Sec. E.10](#private-bits) counts private random bits. [Appendix F](#sec-f) supplies the routes for large groups.

<a id="sec-e-1"></a>

### E.1. Converting cuts to reliability bounds

By [Lemma 1](#lemma-1), on any refined branch a cut leaving $u$ binary indices bounds the squared Bell overlap by $2^{u-k}$. The corresponding unnormalized inequality is multiplied by the branch trace.

In particular a sweep of $\lceil4L\rceil$ slots, advancing the grid prefix by $\lceil N/\lceil4L\rceil\rceil$ or fewer wires per slot and guarding its old inner boundary, fits within $b$. Its first layer has no crossing. Each private extra gate in a subsequent layer leaves at most two binary indices. Thus the fidelity requirement forces

<a id="eq-e2"></a>

$$
 k\le 2s(\lceil4L\rceil-1)\le8sL. \tag{E2}
$$

In particular $s\ge1$. This argument applies to all three private architectures. With public lists, or with a public fixed matching, both segments of every crossing can be guarded whenever $2s$ additional faults fit. This gives a lower bound of order $b$ in the present range.

Consider a window of $W\le64L$ ticks. Sample a fresh attack schedule within budget, independently of the processor and earlier schedules. Define success using only the sampled sets and the classical history through that window. It must certify a cut with $u<k$. Examples are the cell inclusions of Lemma E.1 and endpoint containment in [Sec. E.3](#sec-e-3). If success has probability at least $d$ given the past at each window start, the chance that all $J_W=\lfloor T/W\rfloor$ windows fail is at most $(1-d)^{J_W}$. Indeed past failures are already decided at each start, so the bound follows by the tower property. It also holds conditional on a single installation for the entire run when $d$ is uniform in the installation.

On the event of at least one success, the preceding rank bound gives overlap at most $1/2$. The event may depend on the processor record and sampled sets. It uses no unobserved Kraus label. Averaging the unnormalized inequalities therefore gives $\overline F_{\rm e}\le(1+e^{-J_W d})/2$. The same averaged channel is a mixture of predetermined admissible Pauli sequences because the random schedule is independent of the processor. Consequently

<a id="eq-e3"></a>

$$
 J_W d\le-\log(1-2\varepsilon)\le\frac{2\varepsilon}{1-2\varepsilon_0},
 \qquad R\le \log(1/d)+O_{\varepsilon_0}(1). \tag{E3}
$$

The coverage event depends only on the sampled sets and processor records, so its probability is the same in both Kraus representations.

<a id="sparse"></a>

<a id="sec-e-2"></a>

### E.2. Adaptive private gates at low density

**Lemma E.1.** If $1\le s\le 2^{-20} b/L^2$, a window of at most $64L$ ticks admits a predetermined random attack within budget with conditional probability at least $\exp(-C sL)$ of a cut with no surviving quantum index. This holds for any adaptive private choice of the gates and any incoming state.

**Proof.** Partition both coordinate axes into consecutive intervals of length $D=\lceil32L\rceil$, shortening the last interval if necessary. There are $n=\lceil m/D\rceil^2$ rectangular cells. Since $m\ge64L$, we have $D\le m$ and $n\le4N/D^2$. Permanently depolarize both sides of every internal grid seam at each slot of the window. Their union has size at most $4N/D\le b/8$. Each slot can additionally depolarize all the wires in

$$
 a=\left\lfloor\frac{b}{2D^2}\right\rfloor
$$

cells. Our assumption implies $a\ge b/(4D^2)\ge 12s$ and $n/a\le16L$.

Use stages $i=0,\ldots,r$ of lengths $h_i=\lceil16L/2^i\rceil$, with $r=\lceil\log_2(16L)\rceil$. Their sum is at most $64L$ and $h_r=1$. In each stage independently choose a uniformly random subset of $v_i=\min(n,a h_i)$ cells. Depolarize each chosen cell in one slot of that stage, assigning at most $a$ cells per slot in a fixed order. Stage zero covers all cells.

Call a cell touched in a stage if it contains either endpoint of an extra gate used in that stage. For every $i>0$ require that the stage-$i$ subset include every cell touched in stage $i-1$. For $i=r$ also require inclusion of every cell touched in stage $r$ itself.

Expose each subset only when it is first needed in the probability calculation. For $0<i<r$ the required cells are determined by the preceding history, before the stage-$i$ subset has any physical effect. In stage $r$ first expose the gates and all pre-fault outcomes of its single layer. Its subset is still independent of everything exposed since the schedule is hidden and the fault slot has yet to occur. Thus even the cells touched in the last layer may be included in the requirement. In either case the total number of required cells is $u_i\le 2s(h_{i-1}+h_i)\le6s h_i$. If $v_i<n$, then $u_i\le v_i/2$ and the conditional inclusion probability is at least

$$
 \prod_{j=0}^{u_i-1}\frac{v_i-j}{n-j}
 \ge \left(\frac{v_i}{2n}\right)^{u_i}
 \ge 2^{-(i+1)6s h_i}.
$$

The same lower bound holds when the subset is the entire partition. Since $h_i\le32L/2^i$ for $i\le r$, multiplication gives $\exp(-O(sL))$. This exposure order is a proof of probability for a schedule that can be drawn completely in advance.

On a successful history each cell has been depolarized in full at or after the last extra gate touching it. Choose one such slot $t_C$ per cell $C$, using any complete depolarization if it was never touched. Assign every gate internal to $C$ through layer $t_C$ to the input side, and all its subsequent internal gates to the output side. Assign every extra gate and every ordinary gate between different cells to the input side. All extra gates agree with the time assignments of both operands. A cross-cell ordinary gate has both operands on a seam, so any mismatched incoming or outgoing segment is depolarized. At the first slot the incoming state is already on the input side. Internal time transitions are severed by the complete depolarization at $t_C$. With the terminal identities on the output side, no quantum index remains. $\square$

Under the lemma's assumption, [(E3)](#eq-e3) gives $R\lesssim sL$ and [(E2)](#eq-e2) gives $k\le8sL$, hence $s\gtrsim A$. Outside that range $s>2^{-20}b/L^2$. This gives the first minimum in [(E1)](#eq-e1). The second lower bound in [(E1)](#eq-e1) is [Eq. (5)](#eq-5).

<a id="installed-cut"></a>

<a id="sec-e-3"></a>

### E.3. Sweeping a private matching

A matching installed once has at most $2s$ distinct endpoints throughout a window. The same proof works for any private graph using at most $2s$ possible endpoints, provided at most $s$ extra gates occur per layer. Condition for analysis on that graph. The random schedules below do not use its identity.

**A general bound.** For $s\le b/16$, choose a fresh uniform set of $\lfloor b/2\rfloor$ sites at the beginning of a window of $\lceil4L\rceil$ slots. Depolarize this same set at every slot, in addition to the grid sweep of [(E2)](#eq-e2). Its probability of containing every endpoint is at least $(1/(4L))^{2s}$. On this event all shortcut crossings are guarded on both adjacent segments. Equations [(E2)](#eq-e2) and [(E3)](#eq-e3) therefore give $R\lesssim s\log(eL)$. A more selective sweep improves this when the width is large.

**Lemma E.2.** Suppose $1\le s\le b/4096$ and [(E2)](#eq-e2) holds at the full logical width $k$. Define

$$
 q=\min\left\{\lfloor L\rfloor,\ 1+\left\lfloor\frac{k_0-1}{1024s}\right\rfloor\right\}.
$$

In a window of at most $64L$ slots a random attack gives a cut with fewer than $k_0$ surviving indices with probability at least $(q/(1024L))^{2s}$, uniformly in the installed matching.

**Proof.** We have $2s(q-1)<k_0$ and $sq\le s+k_0/1024\le5b/4096$. Since $k_0\le k\le8sL$, both entries of the minimum are $\gtrsim 1+k_0/s$ and $q\asymp 1+k_0/s$. Tile the grid by cells of side $q$, shortening the final intervals as in Lemma E.1. Choose a uniform subset of $u=\lfloor b/(64q)\rfloor$ among $n=\lceil m/q\rceil^2$ cells and denote its union by $U$. We have $u\ge b/(128q)$, $4s\le u\le n$ and $n\le4N/q^2$. The endpoints occupy at most $2s$ cells. Their joint containment probability is at least $(u/(2n))^{2s}\ge(q/(1024L))^{2s}$.

Order the sites of the complement of $U$ first in grid column order, then those of $U$ in grid column order. At either part of the order, edges within the part contribute at most $m$ sites to the inner boundary of a prefix, by restriction of the full grid order. Edges between the parts contribute at most $4qu\le b/16$ sites. Advance through the first part in $\lceil4L\rceil$ slots by balanced increments and through the second part in $q$ slots, also by balanced increments. Since $|U|\le uq^2\le bq/64$, the maximum increment in either part is at most $\lceil b/4\rceil$. Depolarize the new sites and the old ordinary inner boundary. This fits within $b$.

On containment no installed edge crosses the old prefix before the second part or in its first layer. Only the remaining $q-1$ layers can have crossings. Their total contribution is at most $2s(q-1)<k_0\le k$ binary indices as in [(E2)](#eq-e2). $\square$

In particular, under the lemma's hypotheses,

<a id="eq-e4"></a>

$$
 R\lesssim s\log\left(e+\frac{L}{1+k_0/s}\right).
 \tag{E4}
$$

The diameter of an installed link does not enter this argument. The saving in the probability estimate comes from allowing a small number of quantum indices to survive during the sweep of $U$.

<a id="installed-construction"></a>

<a id="sec-e-4"></a>

### E.4. A secret matching with one independently selected path per group

**Lemma E.3.** There are absolute constants $x_0\ge1$, $\eta>0$, $c_1>0$ and $C_1\ge1$ with the following property. For a real design parameter $x\ge x_0$ let $w=1+k/x$. If $xw\le\eta N$ and $w\le\eta L$, a public encoded input independent of a secret installation and a single secret matching of at most $C_1x$ edges suffice for half diamond error at most

<a id="eq-e5"></a>

$$
 C_1(1+T/w)\exp[-c_1 x\log(L/w)].
 \tag{E5}
$$

The controller knows the installed matching and keeps the path choices and gates private. There is no switching of the installed edges.

**Grouping the correction circuit.** We use the algebraic and decoder inputs of [Theorem 2](#theorem-2), specifically the [quotient construction](#sec-b-5) and the [deviation argument](#sec-b-6). Here we choose the two group orders directly, without imposing that a link allowance exceed the square root of the *inner* area. Write $G_i$ for the congruence groups there. Their orders grow by a fixed factor, and the fibers of $G_h\to G_i$ for $h\ge i$ have equal size. Choose $i$ least with $B=|G_i|\ge x$ and $h\ge i$ least with $D_0^2|G_h|\ge 4k$, where $D_0^2$ is the fixed number of data positions per group element. Put

$$
 Z=C_{\rm slot}|G_h|/B,\qquad M=B Z.
$$

Then $B\asymp x$, $Z\asymp w$ and $M\asymp x+k$. All hidden constants are absolute even when $i=h$. Increasing $x_0$ ensures the inner block and deviation radius are above their finite cutoffs. The block stores $k$ qubits since its rate on the data positions is at least $1/4$. The group graph has fixed maximum degree $\Delta$, and we take $C_{\rm slot}\ge\Delta+1$ to allow the later addition of one transfer port. All virtual gates are within a group or along this graph. The $Z$ slots of a group fit on one path of $Z$ physical sites. Assign a distinct port on it to each incident edge. The paired ports give a matching of at most $\Delta B/2$ edges. The path routing in Appendix C implements each of a constant number $g$ of virtual unitary layers in $O(Z)$ ticks, restoring every position after a virtual layer. Pad by idles if necessary to give a period of length $\ell\asymp Z$, including the scratch reset. Use the same abstract sequence of ports, permutations and ticks for every installation, even when a specified port pair happens to be adjacent on the grid. Thus all interval boundaries are fixed independently of the selected paths.

**Placement and input.** Cut a grid snake path into $B$ pools of $a=\lfloor N/M\rfloor$ disjoint candidate paths each of length $Z$, leaving any unused sites idle. Decrease $\eta$ so that $M\le N/2$, whence $aM\ge N/2$. Independently for each group choose one uniform candidate. Install its port edges to the chosen paths of its neighbors before the run. The number of possible installations is unrestricted. Only the indicated edges are present in one device.

At each data position use the public repetition isometry $|z\rangle\mapsto |z\rangle^{\otimes a}$ for $z\in\{0,1\}$ on its $a$ candidate wires, applied to the public inner encoding. Scratch and padding start at zero. In the first tick measure all unselected copies in the $X$ basis. The selected copy has a known $Z$ byproduct given by their parity. The measured signs have uniform probabilities independent of the logical state, as follows by taking the inner product of each repetition word with the measured signs. This remains true for entangled data positions by linearity. Apply the correcting $Z$ on the surviving copy in that same layer, or fold it into the next tick using the delayed correction of [Sec. 6.1](#cat). The [private loading](#cat) and [fresh Pauli frames](#paths) therefore reduce the analysis to a fixed Pauli path independent of all selected paths. The same installation is used in every period. No averaging over fresh placements between periods is needed.

**A bound on errors contributed by one path.** For an aligned period, also allowing a final prefix, let $f_j$ count all fault occurrences on the selected path of group $j$ in that interval, with multiplicity in time. In the loading tick count its faults separately in the same way. A constant $K$ suffices so that, for each interval, the combined new error propagated to the end of the period, or pulled back under the inverse prefix at interruption, has support at most

<a id="eq-e6"></a>

$$
 K\sum_{j=1}^B \min(f_j,Z). \tag{E6}
$$

To see the first bound for a single group, one occurrence reaches at most $2^g$ wires under any forward suffix or backward prefix of the unitary circuit, by the routing property. Union over its $f_j$ occurrences gives at most $2^g f_j$ wires. To see the second bound, divide each virtual layer into its bounded number of edge-color stages and local stages. During an edge-color stage all routing and gates stay within disjoint pairs of neighboring paths. A token can travel arbitrarily far *along* a path, but its group can change only to the paired neighbor in that stage. Thus every support propagated from group $j$, at any time and in either direction, stays within a ball of constant radius in the bounded-degree group graph. This ball contains at most a constant times $Z$ sites. Taking the better bound for each group and then the union proves [(E6)](#eq-e6), including the post-reset slot. For the initial loading tick the bound follows directly from the number of selected wires. Unselected paths never participate in the memory after loading.

The inner deviation proof uses only an upper bound on the support of the product of the propagated errors, before its expansion in Paulis. With $n=D_0^2|G_h|$ proportional to $M$ and the same fixed contraction and distance constants, there is a fixed $\delta>0$ such that $\sum_j\min(f_j,Z)\le\delta M$ in every interval suffices for exact recovery of this path. Explicitly, take the inner radius $t=\lfloor\tau' M\rfloor$ with $\tau'>0$ small enough for the distance and contraction estimates there. Choose $K\delta\le\tau'/8$. Loading then gives radius at most $t$, a full period maps radius $t$ to at most $t/4+K\delta M\le t$, and an inverse prefix leaves at most $t+K\delta M\le2t$ for sufficiently large $M$. This applies also to faults on intermediate routing wires and scratch. Non-Clifford gates are handled by expanding an operator on its resulting support.

**Concentration over the installation.** For each fixed interval define $X_j=\min(f_j,Z)/Z$. Conditional on the fixed Pauli path these variables are independent in $j$, lie in $[0,1]$, and satisfy

$$
 \mu=\sum_j \mathbb E X_j
 \le \frac{b\ell}{aZ}
 \le C B\frac{w}{L}.
$$

Indeed the sum of the untruncated counts over *all* candidates is at most $b\ell$, and each candidate in its pool has probability $1/a$. This estimate includes the one-tick loading interval. For $u>0$, convexity on $[0,1]$ gives $\mathbb E e^{u\sum X_j}\le\exp((e^u-1)\mu)$. When $0<\mu<\delta B$, choosing $e^u=\delta B/\mu$ yields

$$
 \Pr\left[\sum_j X_j>\delta B\right]
 \le\left(\frac{e\mu}{\delta B}\right)^{\delta B}
 \le\exp[-c_1 x\log(L/w)].
$$

The last step uses $w\le\eta L$ for a sufficiently small fixed $\eta$. For $\mu=0$ the failure probability is zero. There are at most $1+\lceil T/\ell\rceil$ intervals including loading. A union bound and convexity of half diamond distance give [(E5)](#eq-e5) for arbitrary coherent attacks in the model. $\square$

<a id="inverse"></a>

<a id="sec-e-5"></a>

### E.5. Elimination of the design parameters

Let $a(x)=1+k_0/x$ and $w(x)=1+k/x$. [Lemma F.1](#routing-lemma) strengthens [(E5)](#eq-e5) to

$$
 C_1(1+T/w(x))\exp[-c_1x\log(L/a(x))].
$$

The assumptions remain $x\ge x_0$, $x+k\le\eta N$ and $w(x)\le\eta L$, with possibly different absolute constants. When $k\le b$ the entire estimate follows already from Lemma E.3.

**Inverting the exponent.** The following calculation will also be used for a source region. For $D\ge1$ and $r>0$ define

$$
 y=D\min\{1,r/k_0\},\qquad d_*=\log(e+y),\qquad
 h(D,r)=\max\{1,k/D,r/d_*\}.
$$

If $r\lesssim s\log(e+D/a(s))$, then $s\gtrsim r/d_*$. Indeed this is immediate when $s\ge r$. Otherwise $D/a(s)\le y$. Conversely if $x\ge K h(D,r)$, $K\ge1$ and $D/w(x)\ge e$, then

$$
 \frac{D}{a(x)}\ge \frac12\min\{D,Dx/k_0\}\ge\frac{y}{2d_*},
 \qquad x\log(D/a(x))\gtrsim K r.
$$

For large $y$, $\log(y/(2\log(e+y)))\sim\log y$. For bounded $y$ use $\log(D/a(x))\ge1$. The constants are uniform in $K$.

**Applying the calculation.** For $s\le b/4096$, use [(E4)](#eq-e4) with $D=L$, $r=R$, and combine it with [(E2)](#eq-e2) at the full logical width. This gives $s\gtrsim H$. Larger $s$ give the cap. For achievability choose $x=K H$ with $K$ a sufficiently large absolute constant. If $x\ge b$ the [exact public construction](#theorem-2) costs $O(b)=O(\min\{b,H\})$. Otherwise $x+k\le(\beta_0+\rho_0)N$ and $w(x)\le1+L/K$. Choose $K$ large and $\rho_0,\beta_0$ small so that Lemma F.1 applies with $L/w(x)\ge e$. The prefactor costs only

$$
 \log\frac{C_1(1+T/w(x))}{\varepsilon}
 \le R+\log(L/w(x))+\log(2C_1).
$$

Indeed $T/w(x)\ge1$. The exponent pays for $R$ by the preceding calculation. It also pays for $\log(L/w(x))$ since $x\ge K$ and $a(x)\le w(x)$. Assigning half the exponent to each bound and increasing $K$ absorbs the fixed prefactor. This proves [(E1)](#eq-e1). The actual period and space constraint depend on the full width $k$. Only the exponent uses the truncated width $k_0$.

<a id="bounded-disclosure"></a>

<a id="sec-e-6"></a>

### E.6. A bounded disclosure about the installation

**Fixed fault fraction.** We first give the proof of [Corollary 2](#leakage) under the hypotheses of Theorem 1, including durations as short as $\lceil4L\rceil$.

For each possible message consider the associated attack strategy run without any disclosure. The construction bounds the probability of a bad Pauli path and placement under that strategy. Retaining only the placements giving that message can only decrease this nonnegative mass. Summing over the messages increases the bound by at most $2^\ell$. Thus one can design for error $\varepsilon/2^\ell$.

For the reverse inequality, prepare a table with one independently drawn attack schedule per message. Each schedule has independent windows. The attacker can use the disclosure to select a row in which at least one window covers the installed endpoints, whenever such a row exists. Coverage in this argument is a property of the matching and the table alone. For the fixed-fraction case take a window of $\lceil4N/b\rceil$ ticks. Use the ordinary sweep and repeatedly depolarize the same uniform set of $\lfloor b/2\rfloor$ sites in the window. For $s\le b/128$ the probability of including every endpoint is at least $(b/(4N))^{2s}$. With $J_0=\lfloor T/\lceil4N/b\rceil\rfloor$ windows in each row, the chance of no cover over the table is bounded by $\exp[-2^\ell J_0(b/(4N))^{2s}]$. Each fixed table defines an allowed function and strategy, so the guarantee survives averaging over tables. A cover leaves no quantum index. As in Section 3, this forces $\log(T/\varepsilon)+\ell=O_{\beta,\varepsilon_0}(1+s)$, and the width bound is unchanged. Larger $s$ already give the linear cap. $\square$

**Corollary E.4 (variable-budget part of Corollary 2).** Under [the one-message rule](#leakage) let $s_{\rm sec}^{(\ell)}$ be the minimum size of the matching. Put

$$
 R_\ell=R+\ell\log 2,\qquad
 H_\ell=\max\left\{1,\frac{k}{L},
 \frac{R_\ell}{\log(e+L\min\{1,R_\ell/k_0\})}\right\}.
$$

Then

<a id="eq-e7"></a>

$$
 s_{\rm sec}^{(\ell)}\asymp\min\{b,H_\ell\}. \tag{E7}
$$

The exact-storage cost remains of order $b$ for all disclosures.

**Proof of the upper bound.** Use the design of [Sec. E.5](#sec-e-5) with error target $\varepsilon 2^{-\ell}$. For each disclosure value $z$, fix the entire attack strategy that would be used on that value, including its adaptive response to subsequent outcomes. Run this strategy hypothetically on all placements, without conditioning the installation. The probability of a bad interval somewhere in the run, averaged over the Pauli paths and placements, is at most $\varepsilon 2^{-\ell}$ by [Lemma F.1](#routing-lemma), or zero for the public exact construction. This is a bound on a nonnegative failure probability. For the actual strategy using value $z$, restrict this measure to the placements giving $z$. The measure can only decrease. The masks are independent of the disclosure, so the same Pauli-path representation applies on that restriction. Summing over all $z$ gives failure probability at most $\varepsilon$. On the complementary paths the logical action is exactly the identity, proving the claimed half diamond bound.

**Proof of the lower bound.** The constant disclosure still implies [(E2)](#eq-e2). Suppose $s\le b/4096$, since larger $s$ suffice. In Lemma E.2 take the prescribed $q$ based on $k_0$, and put $W=\lceil4L\rceil+q$, $J_W=\lfloor T/W\rfloor$ and $d=(q/(1024L))^{2s}$.

Independently draw $2^\ell$ complete schedules, each containing $J_W$ independent windows. For any fixed matching, the probability that none of their $2^\ell J_W$ windows contains all endpoints in its designated final region is at most $\exp(-2^\ell J_W d)$. Averaging over the matching shows that some deterministic list of schedules has this same upper bound on the measure of missed installations. Fix such a list. Disclose the index of the first schedule with a containing window, taking the first index also if none exists. The index depends only on the matching. The adversary implements that schedule. On a hit the rank bound applies to every processor history, irrespective of which of the installed gates are used. Every slot of every schedule is within budget.

The argument of [(E3)](#eq-e3) now gives $2^\ell J_W d\le 2\varepsilon/(1-2\varepsilon_0)$. Hence

$$
 R_\ell\lesssim s\log\left(e+\frac{L}{1+k_0/s}\right).
$$

The inversion in [Sec. E.5](#sec-e-5) with $k_0$ inside the logarithm, together with [(E2)](#eq-e2) at the original $k$, gives [(E7)](#eq-e7). $\square$

This conclusion concerns the worst disclosure of a given bit length. A particular sensor that reports, for example, only a predetermined subset of port labels need not realize the schedule index in this proof.

<a id="source-cut"></a>

<a id="sec-e-7"></a>

### E.7. Transfer from a prescribed input region

<a id="first-slot"></a>

**Proof of Proposition 1.** We use only the hypotheses in [Sec. 7.1](#sec-7-1) for this first-slot bound. Depolarize $U^+$ after the first layer. On a refined history, gates meeting $U$ have at most $r$ outputs outside $U^+$. Each such output requires an extra pair and a different site in $U$. The untouched exterior inputs supply product vectors, so no other output can carry a quantum index from the input. Lemma 1 proves the first claim. In a known matching all possible distant mates together occupy at most $F$ sites and can be erased as well.

For [(12)](#eq-12), also depolarize a fresh uniform set of $b-|U^+|$ sites outside $U^+$. Fix the pre-fault record. If $h\le r$ outputs can escape, erasing any designated $\max\{0,h-k+1\}$ of them leaves fewer than $k$ indices. Each conditional inclusion probability is at least $(b-5F-F)/N\ge1/(4L)$. The sample is independent of the record. The corresponding branches have fidelity at most $1/2$. Average and use the Pauli mixture as in Lemma 1. $\square$

<a id="small-source"></a>

**Direct relocation for small sources.** With $D_*$ and $C'$ as in [Sec. 7.1](#sec-7-1), Proposition 1 gives $s\ge k$ and $s\ge k-1+\log(1/(2\varepsilon))/\log(4L)$. Together these imply $s=\Omega(D_*)$.

For the upper bound decrease $\beta_0$ so that the base in [(9)](#eq-9) is at most $(eL)^{-1/2}$. Take the next admissible square $M$ above $\max\{k/\rho,2\log(T/\varepsilon)/(\theta\log(eL))\}$. The duration assumption gives $M=O_{C'}(D_*)$. Choose $C_*$ large enough that any $M$ sites in $U$ can serve as sources and $M\le N/32$. Deleting these sites from a grid snake leaves at most $M+1$ paths. Cutting the paths into six-site cells loses at most $5(M+1)$ sites. Equalizing the $M$ pools then discards fewer than $M$ cells, so the number of retained cells is $MD\ge (N-12M-5)/6\ge N/16$ for large $N$. This verifies the sampling hypothesis of [(9)](#eq-9) for arbitrary source geometry. The same construction gives $\Theta(k)$ for $C_* k\le F\le b/8$ whenever $R\le k\log(eL)$, since $\log(T/\varepsilon)=R+\log L$.

<a id="switch-source"></a>

**Switching in Theorem 4.** Assume $R\le k$, $P_U\le b/16$ and $C_*k\le F\le N$ as in [Theorem 4](#theorem-4). The constant $C_*$ here is absolute.

In [(13)](#eq-13) take $d=\lceil F/(b-m-P_U)\rceil\le T$. Then $d=O(\lambda)$, so $k\ge1$ forces $s\gtrsim\max\{1,k/\lambda\}$. For the construction take an admissible square $M\asymp k$ large enough for the rate and the error estimates below. This is possible since $E\le R\le k$. Increase $C_*$ so that $M\le F/32$. If $F<Kb$ for a sufficiently large fixed $K$, [direct relocation](#small-source) from any $M$ source sites costs $O(k)$, of the required order because $\lambda\le K$. Otherwise reserve $\min(F,\lfloor N/3\rfloor)$ sites of $U$ for source pools and the rest of the grid for target pools. Within each family form $M$ equal pools, discarding fewer than $M$ sites. The families use at least $F/8$ and $N/4$ sites respectively.

Choose a site uniformly and independently in each pool of both families. Load only the sources by the public repetition isometry and first-layer measurements of [Sec. 6.1](#sec-6-1). Swap the $M$ survivors to the selected targets in $Q=\lfloor\eta F/b\rfloor$ further ticks using at most $\lceil M/Q\rceil$ pairs per tick in a predetermined batch order. Choose $\eta$ small, then $K$ large enough that $Q\ge2$ and $Q+1\le T$. On a fixed Pauli path the union of the faults in these ticks, including loading, has size at most $(Q+1)b\le2\eta F$. Count all hits on a selected site, including target hits before transfer. SWAPs only permute supports. If fewer than $h=\lfloor\theta M/2\rfloor+1$ sites of each family are hit, the transferred block has at most $2(h-1)\le\theta M$ deviations. By [(8)](#eq-8) the failure probability is at most $2(32e\eta/\theta)^h$.

Use the schedule of [Sec. 6.2](#sec-6-2) on the targets, with a smaller constant in the length of a simulated layer because the pools occupy at least $N/4$. Its peak is $O(1+M/L)$ and its error bound is $O((T/L)\exp(-\Omega(M)))$ by [(11)](#eq-11). Both estimates are on the same placement-independent Pauli path. Sum them without conditioning on a successful transfer. Taking $\eta$ small and the constant in $M\asymp k$ large gives half diamond error at most $\varepsilon$. The peak including transfer is $O(1+Mb/F)$. All extra pairs can be chosen before the run, so this construction also gives the upper bound for $s_{\rm pre}(U)$. $\square$

**The additional lower bound for a secret matching.** Use the hypotheses of [Theorem 4](#theorem-4). In particular $R\le k$, $E=\log(1/\varepsilon)\le R$, $U$ is a public set of $F$ sites and $P_U\le b/16$ counts its edges to the rest of the grid. Write $\lambda=\max\{1,F/b\}$, so $H_U=h(\lambda,E)$ in the notation of [Sec. E.5](#sec-e-5). [Equation (13)](#eq-13) gives $s\ge1$ and $k\le 6\lambda s$ by taking $d=\lceil F/(b-m-P_U)\rceil$. We prove that a secret matching also satisfies

<a id="eq-e8"></a>

$$
 s\gtrsim \min\{b,H_U\}. \tag{E8}
$$

If $s\ge k_0/16384$ this follows from $\min\{b,H_U\}\le k_0$. Otherwise set

$$
 q=\left\lfloor\frac{k_0}{4096s}\right\rfloor.
$$

Thus $q\ge4$, $q\asymp 1+k_0/s$, $sq\le b/4096$, $2sq<k$, and $q\le6\lambda/4096$. In particular $\lambda=F/b>1$.

**A partition with two bounds.** We need pieces of area $O(q^2)$ whose edges to the rest of $U$ number only $O(q)$ each. Intersect a partition of the infinite grid into $q\times q$ squares with $U$, discarding empty intersections. Average over the $q^2$ integer offsets. Each internal edge of $U$ crosses squares with probability $1/q$, so some offset cuts at most $2F/q$ such edges. Fix this offset. For each intersection $V$ assign weight

$$
 |V|/q^2+e(V,U\setminus V)/q,
$$

where $e$ counts undirected grid edges. Each weight is at most $5$, since all the edges charged to an intersection leave its square. The total is at most $5F/q^2$. In any fixed order collect intersections until their weight first reaches one, then begin a new piece. Retain any final remainder. There are $n\le 1+5F/q^2\le6F/q^2$ pieces since $q\le F/b$ and $q\le b$. Each has area at most $6q^2$ and at most $6q$ edges to other pieces. The entire source boundary $P_U$ will be paid for separately. Connectivity of a piece is immaterial.

**Covering the endpoints.** Sample $u=\min\{n,\lfloor b/(128q)\rfloor\}$ pieces uniformly without replacement and let $V$ be their union. When $u<n$ we have $u\ge b/(256q)\ge16s$. Any fixed matching has at most $2s$ endpoints in $U$. Thus the probability that $V$ contains them all is at least

<a id="eq-e9"></a>

$$
 \left(\frac{q}{3072\lambda}\right)^{2s}. \tag{E9}
$$

For $u<n$ this follows by bounding each inclusion factor below by $u/(2n)$, and for $u=n$ containment is certain. The schedule uses no knowledge of the matching.

Start at $I_0=U^c$. Sweep $V$ in $q$ balanced increments and then $U\setminus V$ in $\lceil4\lambda\rceil$ balanced increments, each part in column order. The old inner boundary has at most $m+P_U+6qu$ sites. Within the part being swept the restriction of the ordinary order contributes at most $m$. All remaining boundary edges go across $U$ or between selected and unselected pieces. Since $6qu\le3b/64$ and $|V|\le 3bq/64$, the boundary and an increment of at most $\lceil b/4\rceil$ fit within $b$. The sweep finishes by tick $T$.

On containment, all endpoints belong to $I_q$. No later installed edge crosses the cut. The product exterior permits the first-layer assignment of [Sec. 7.1](#sec-7-1). Even counting two indices per extra crossing throughout the first $q$ layers leaves at most $2sq<k$ indices. Thus [(E9)](#eq-e9) times $1/2$ is a lower bound on the infidelity of the random attack. This use of a single initial window gives

$$
 E\le\log 2+2s\log(3072\lambda/q)
 \lesssim s\log(e+\lambda/a(s)).
$$

[Sec. E.5](#sec-e-5) and the source width bound now prove [(E8)](#eq-e8). Combining it with the unrestricted installation converse gives the lower bound in [(14)](#eq-14), by $\max\{\min(b,H),\min(b,H_U)\}=\min\{b,\max(H,H_U)\}$. $\square$

<a id="source-construction"></a>

<a id="sec-e-8"></a>

### E.8. Transferring the input over a fixed matching

For the matching upper bound put $H_*=\max\{H,H_U\}$. We show that $O(\min\{b,H_*\})$ installed pairs suffice. A transfer from a source group to its target uses a single edge between spare ports. All subsequent correction uses only the edges between target groups.

**Bounded $F/b$.** Choose a sufficiently large absolute constant $\Lambda$. When $F/b\le\Lambda$, we have $k/\Lambda\le H_*\le k$ and $k\le b$ by choosing $C_*\ge\Lambda$. Use the [direct relocation above](#small-source), which takes $M=O(k)$ input positions since $R\le k$. It works for arbitrary choices of those positions. This costs $O(\min\{b,H_*\})$.

**The cap for larger sources.** For $F/b>\Lambda$ we first construct an exact memory using only $U$ and $O(b)$ public pairs. This is needed because a code occupying the full grid at time zero need not fit the source. In the notation of [Appendix B](#sec-b), choose $h$ maximal with $C_{\rm slot}|G_h|\le F/4$, and $i$ least with $B=|G_i|\ge K_0 b$ for a sufficiently large fixed $K_0$. Successive orders have constant ratio $q_{\rm fld}^3$, with $q_{\rm fld}$ the field size. Taking $\Lambda$ large gives $i\le h$. Then $B\asymp K_0 b$, $Z=C_{\rm slot}|G_h|/B$, and $M=BZ\asymp F$. The block has rate bounded below relative to $F$, so $k$ fits by the choice of $C_*$.

Restrict a snake path to $U$ and cut each of the at most $1+P_U$ surviving runs into paths of $Z$ sites. Fewer than $(1+P_U)Z$ sites are lost, leaving at least $M$ sites in complete paths. The routing of [Sec. E.4](#sec-e-4) uses $O(B)$ fixed links and takes at most $C Z$ ticks per period. The sum of the fault allowances per period is at most $CbZ\le CM/K_0$. Choose $K_0$ large enough for the aligned period bound of [Sec. B.6](#sec-b-6) at block size $M$. The propagation and contraction estimates use $n/M=D_0^2/C_{\rm slot}$, a fixed positive ratio. Unused exterior wires never interact with the block, so faults there can be included in the auxiliary system. This proves the cap with the source restriction intact.

**Design below the cap.** Choose $x=K H_*$ for a sufficiently large constant $K$. If $x\ge b$ the exact construction just given costs $O(\min\{b,H_*\})$. Otherwise use $B\asymp x$, $Z\asymp w(x)$ and $M=BZ$ from [Sec. E.4](#sec-e-4) with one additional port per target group. We can ensure

$$
 x+k\le (1/\Lambda+1/C_*)F,\qquad
 w(x)\le 1+\lambda/K,\qquad
 M\le\eta' F,\qquad Z\le\eta'\lambda
$$

for any fixed sufficiently small $\eta'>0$ by taking the constants large enough. Here we use $H_U\ge k/\lambda$. The constants implicit in the group sizes were fixed before this choice. We next verify the geometric hypotheses of [Lemma F.2](#source-transfer).

**Placing both sets of groups.** Split the array into two rectangles along the middle column boundary. Take as source rectangle the half containing at least $F/2$ sites of $U$. Its dimensions are at least $m/3$. Within this rectangle a snake path restricted to $U$ has at most $1+P_U$ runs. In the other half reserve a target square of side $\lfloor m/3\rfloor$. Thus the available target area is a constant fraction of $N$, regardless of $F$.

Let $p$ be the fixed tile parameter of Appendix F. Choose even integers $D,D'$ with $D^2\asymp F/B$, $(D')^2\asymp N/B$ and $D\le D'$. For example use the largest even integers at most $\alpha\sqrt{F/B}$ and $\alpha\sqrt{N/B}$ respectively, with a fixed small $\alpha>0$. They are sufficiently large since $B\le M\le\eta' F$. Choose $\alpha$ so that $B$ squares of side $pD'$ fit in the target square. Whenever $Z\le D$ on the source side, take candidate paths of length $Z$ from the runs in $U$ instead. Their total length before equalizing the pools is at least $F/2-(1+P_U)Z\ge F/3$. They give $B$ pools of $\Omega(F/(BZ))$ paths. For $Z\le D'$ the target square similarly supplies $B$ pools of $\Omega(N/(BZ))$ paths. Only one layout is used on each side.

When $Z>D$ we need $B$ disjoint squares of side $h=pD$ in the source rectangle, each with at least three quarters of its sites in $U$. These squares may contain holes in $U$. Cover each axis of the rectangle by consecutive length-$h$ intervals and, if needed, a final interval ending at the last site and overlapping its predecessor. The resulting squares have multiplicity at most four and split into four classes of disjoint squares. Call a square sparse if it contains fewer than $3h^2/4$ sites of $U$. In such a square with $v$ occupied sites, route each ordered occupied-to-unoccupied pair first along a row and then along a column. There are at least $vh^2/4$ paths, and an edge lies on at most $h^3$ of them. Every path crosses a boundary edge of $U$ inside that square. Thus $v\le4h$ times the number of these edges. Summed over sparse squares the loss is at most $16hP_U\le F/4$, since $h<pZ\le p\eta' F/b$. The other squares cover at least $F/4$ occupied sites. One disjoint class contains at least $F/(16h^2)\ge B$ such squares for the chosen small $\alpha$. Only their sites in $U$ may participate in the initial encoding. This is why the density version of Lemma F.2 is needed.

**Accuracy on the full run.** The loading and transfer in Lemma F.2 take $O(w(x))$ ticks. Choose the constants so the transfer finishes before $T$ since $w(x)\le\eta L$ for sufficiently small $\eta$. It uses at most $B$ additional installed edges. The target matching has $O(B)$ edges and the spare ports keep the union a matching. On any fixed Pauli path, the probability of excessive incoming deviation or a bad correction interval is at most

<a id="eq-e10"></a>

$$
 C_2\exp[-c_2x\log(\lambda/a(x))]
 + C_2(1+T/w(x))\exp[-c_2x\log(L/a(x))]. \tag{E10}
$$

The second term follows from the interval estimates of Lemma F.1 on the target square, with constant losses in the available area. Replacing $L$ by a fixed fraction of $L$ only changes the exponent by a constant factor because $w(x)/L$ is sufficiently small. In the mixed case $D<Z\le D'$ the target uses the path construction. Its exponent suffices by the short-group calculation in [Sec. F.1](#sec-f-1). All cutoffs and scheduling intervals are determined in advance. The random target layout used for transfer is the one used for correction. We union bound the bad events under their original law, without conditioning on a successful arrival.

Apply [Sec. E.5](#sec-e-5) with $(D,r)=(\lambda,E)$ and $(L,R)$, respectively. The first term is at most $\varepsilon/2$ by the choice of $K$ and $E\ge\log 2$. The second is at most $\varepsilon/2$ by the same prefactor calculation as for [(E1)](#eq-e1). On the complement the incoming deviation fits the initial radius of the target code and the common terminal decoder succeeds, including for a final partial correction period. The distribution of the Pauli path is independent of the entire placement by [Lemma 3](#lemma-3). Thus [(E10)](#eq-e10) bounds half diamond distance for each admissible attack. This proves [(14)](#eq-14). $\square$

<a id="source-precision"></a>

**Extension to arbitrary positive error in Theorem 3.** To prove [equation (15)](#eq-15) assume $P_U\le b/16$ and $F\ge C_*(k+\min\{b,H\})$. Write

$$
 D_{\rm src}=\min\{b,\max\{H,\min\{k,H_U\}\}\}.
$$

The unrestricted converse supplies $\min\{b,H\}$. For the other term repeat [Sec. E.7](#sec-e-7). If $s\ge k_0/16384$ this already pays for $\min\{b,k,H_U\}$ up to a constant. For smaller $s$ the argument from the choice of $q$ through [(E9)](#eq-e9) and the inversion uses no comparison between $E$ and $k$. Thus $s\gtrsim D_{\rm src}$.

If $D_{\rm src}=b$, then $H\ge b$ or $k\ge b$. Hence $F/b\ge C_*>\Lambda$, so the exact construction inside $U$ applies. Otherwise $H<b$. We distinguish two cases.

- If $F/b\le\Lambda$ or $H_U\ge k$, then $k+H=O_\Lambda(D_{\rm src})$. Indeed in the first case $k\le\Lambda b/C_*<b$ and $\min\{k,H_U\}\ge k/\Lambda$. In the second case $D_{\rm src}\ge k$. Use [(9)](#eq-9) with the next admissible square $M$ above $\max\{k/\rho,2(R+\log L)/(\theta\log(eL))\}$. Its size is $O(k+H)$ since $H\ge R/\log(e+L)$. By increasing $C_*$ we have $M\le F/32$, so the [small-source construction](#small-source) permits any $M$ source positions in $U$. This gives the required order.
- If $F/b>\Lambda$ and $H_U<k$, take $x=K\max\{H,H_U\}=K D_{\rm src}$. For $x\ge b$ use the exact construction at cost $O(D_{\rm src})$. Otherwise $x+k\le(K+1)F/C_*$, so all the placement estimates in [Sec. E.8](#sec-e-8) hold for large enough $C_*$. The two exponent estimates in [(E10)](#eq-e10) apply separately to $E$ and $R$ without a width restriction on either. This completes the proof. $\square$

<a id="feedback"></a>

<a id="sec-e-9"></a>

### E.9. How many gates can a controller locate in advance?

The upper bound of [Lemma G.1](#switching) uses only a private schedule sampled before storage. We give a matching converse for this construction class and a quantitative inequality for arbitrary feedback. The predictor need only name tiles. Times, partners and individual sites may remain undecided.

Take the stages $h_i$ of [Sec. E.2](#sec-e-2) and put $W=\sum_i h_i\le64L$. Consider the first $\lfloor T/W\rfloor$ disjoint windows of that length. Given a protocol of peak $s\ge1$, tile the array by squares of side

$$
 q=\max\left\{1,\left\lfloor\frac{b}{2^{24}sL}\right\rfloor\right\},
$$

shortening the final intervals. A predictor at a window start may use the processor's past record and its independent private tape, including coins to be used later. It names at most $2sW$ tiles. Count a miss for an extra gate if either endpoint is outside these tiles. Suppose a rule guarantees at most $aW$ misses **in each window on every continuation**, with $0\le a\le s$. An almost-sure bound under every allowed attack suffices. The empty prediction gives $a=s$. For a schedule chosen in advance, listing every tile containing a reserved endpoint gives $a=0$. This last condition also permits changes of partner and time within the predicted tiles. The attacker receives no prediction.

**Proposition E.5 (feedback).** For $1\le s\le b/128$, every protocol with such a predictor that achieves $F_{\rm e}\ge1-\varepsilon$ against every admissible attack satisfies

<a id="eq-e11"></a>

$$
 R\ \lesssim\ sL\log(e+L\sqrt{s/b})+aL\log(eL). \tag{E11}
$$

*Proof.* For $s\le 2^{-20} b/L^2$, [Sec. E.2](#sec-e-2) gives $R\lesssim sL$. For $s\ge 2^{-24} b/L$, the inequality $L\sqrt{s/b}\ge2^{-12}\sqrt L$ makes the first logarithm at least a constant times $\log(eL)$, so the [hidden-guard bound](#sweeps) suffices. In the remaining range $q\asymp b/(sL)$ and $1\le q\le L/16$. In particular $sq^2\le 2^{-48}b^2/(sL^2)\le 2^{-28}b$. The attacker uses three independent sources of randomness in the window. All can be sampled in advance. For analysis condition on the past and the prediction, which are independent of these fresh choices.

**Isolating a random set of tiles.** Of $n_0=\lceil m/q\rceil^2\le4N/q^2$ tiles choose $n=\min\{4sW,n_0\}$ uniformly without replacement. The probability that they include the entire prediction is at least

$$
 \exp[-C sL\log(e+L\sqrt{s/b})].
$$

Indeed for $n<n_0$ the prediction names at most $n/2$ tiles. Each required inclusion has conditional probability at least $n/(2n_0)\gtrsim sLq^2/N\gtrsim b/(sL^2)$ since $W\ge16L$. There are at most $2sW$ factors, and $\log(e+sL^2/b)\le2\log(e+L\sqrt{s/b})$. We have conditioned only on information available at the window start. Conditioning on the realized future gates could change the sampling law.

At every slot depolarize both sides of the grid seams around the selected tiles, including their mutual seams. These use at most $8qn\le 32qsW\le b/64$ sites. Sweep the complement in $W$ balanced increments in restricted column order. Its increment costs at most $\lceil N/W\rceil$, and its own old boundary at most $m$ further sites. We have room for both of the following attacks in parallel.

**Cutting selected tiles.** Devote at most $b/4$ sites per slot to the stages of Lemma E.1 within the selected tiles. The capacity is $v=\lfloor b/(4q^2)\rfloor\ge b/(8q^2)\ge12s$. Also $n/v\le32sW q^2/b\le16L$. Use independent samples of size $\min\{n,vh_i\}$ in the respective stages. For this step count only extra gates with both endpoints in selected tiles. Require the coverage conditions of [Sec. E.2](#sec-e-2) for those gates. They guarantee a full depolarization of each selected tile at or after its last such contact. Sequential exposure as in Lemma E.1 gives probability at least $\exp(-C sL)$, even if the controller observes the effects of earlier faults. In particular the last layer's gates are exposed before its one-slot sample.

**Guarding deviations.** At each slot also depolarize an independent uniform set of $v_0=\lfloor b/4\rfloor$ sites in the whole array. Call a gate external if it is an extra gate with at least one endpoint outside the selected tiles. On inclusion of the prediction there are at most $aW$ such gates, regardless of the subsequent response to the attack. Require both endpoints of each external gate in the random guard sets at its own slot and the preceding slot, omitting the incoming requirement in the first layer of the window. There are at most $4s$ required sites per slot and at most $4aW$ in total.

The order of exposure matters. After drawing the tiles, expose the Pauli words of the extra guards, leaving the identity sites hidden as in [Lemma 2](#lemma-2). With probability at least $1/2$ all $W$ slots have at least $v_0/8$ spare sites, since the failure probability is at most $W e^{-v_0/32}$. For any such words the stage samples remain fresh. We may therefore apply the stage estimate with the words fixed.

Next fix the stage samples and the processor record through the window. This determines the required guard sites. The words alone determined the physical effect of the guards, so by Lemma 2 the remaining sites are still independent uniform samples outside the respective nonidentity supports. There are at most $4s\le v_0/16$ requests per slot in the intermediate range, including requests from the next layer. After ignoring sites already covered by a nonidentity, each inclusion has conditional probability at least $v_0/(16N)$. Thus the conditional probability of all required inclusions is at least

$$
 \left(\frac{v_0}{16N}\right)^{4aW}.
$$

When $a=0$ and the prediction is included there are no external gates. One may omit the extra guards and the spare-site test. In general, having lower-bounded the probability, discard the Pauli labels and require only prediction inclusion, stage coverage and guard coverage. These events depend on sampled sets and processor history alone, so their joint probability transfers to the rank-one representation.

On success assign all extra gates to the input side. At an external gate both adjacent segments of each operand are cut, with the incoming segment unnecessary at the window start. The other extra gates precede or coincide with both tiles' cuts. Apply the time assignments of [Sec. E.2](#sec-e-2) within selected tiles and the ordinary sweep on their complement. Assign all grid gates between these regions or between selected tiles to the input side, using the permanent seam guards. No quantum index survives.

The product of the three probability bounds, including the factor $1/2$, holds conditionally at the start of each window. Apply [(E3)](#eq-e3) with this product, without conditioning on the record of a future window. The resulting inequality is [(E11)](#eq-e11). $\square$

**Corollary E.6.** Among protocols whose pair locations are drawn before storage, the optimal private peak has order

<a id="eq-e12"></a>

$$
 \min\left\{b,\max\left\{1,\frac{k}{L},
 \frac{R}{L\log(e+L\sqrt{R/N})}\right\}\right\}. \tag{E12}
$$

Indeed [Lemma G.1](#switching) samples the location schedule in advance. For the converse take $a=0$. If $s\ge R/L$ the precision term is immediate. Otherwise $L\sqrt{s/b}\le L\sqrt{R/N}$ and [(E11)](#eq-e11) suffices, together with [(E2)](#eq-e2) and the cap for large $s$. The same converse allows all pair choices to adapt within the predicted tiles. In general the controller may learn which tiles are isolated by observing the effects of earlier faults. A prediction made after seeing those effects would invalidate the initial inclusion probability.

<a id="private-bits"></a>

<a id="sec-e-10"></a>

### E.10. A finite supply of private bits

**Installation randomness.** Under the hypotheses of [Corollary 2](#leakage), suppose $1\le s\le b/128$. Let $p_1,p_2,\ldots$ be the probabilities of distinct matchings in decreasing order, followed by zeros. Set

$$
 G=2^\ell\left\lfloor\frac{T}{\lceil4L\rceil}\right\rfloor
          \left\lfloor\frac{b}{4s}\right\rfloor.
$$

Then $\sum_{i=1}^G p_i\le2\varepsilon$. Assign these matchings to message rows and sweep windows, with at most $\lfloor b/(4s)\rfloor$ in each window. Depolarize the union of their endpoints in every slot of that window, in addition to the ordinary sweep. This costs at most $b/2$ extra sites. The disclosure supplies the row for each assigned matching and an arbitrary row otherwise. Every assigned installation loses all quantum indices on its window, with fidelity at most $1/2$. The guarantee against this attack proves the inequality, including at $\ell=0$.

Consequently the support size is at least $G/(2\varepsilon)$ because the mean of the first $G$ probabilities dominates the overall mean. The Shannon entropy in bits is at least $(1-2\varepsilon)\log_2(G/(2\varepsilon))$, since each remaining probability is at most $2\varepsilon/G$. This argument concerns the hardware draw alone. It allows nonuniform sampling.

**Upper bound on all private coins.** For the private constructions of Sections 5–7, including the [adaptive controller](#adaptive), a worst-case supply of $O(T b\log(eL))$ independent fair bits suffices. This count includes masks, placements, tests, schedules and any choices needed to finish an interrupted layer in ideal recovery. It concerns the constructions in the experiment without a stream of address reports.

The exact masks of [Sec. 5.1](#mask-cost) already fit the stated supply. For the other private choices first consider the ideal law. Independent choices of cells, paths, positions or rows have total log-cardinality $O(N)$ since the pools are disjoint within a family and $\log_2 d\le d$ for each pool size $d$. Translations cost at most $O(N)$ bits of log-cardinality for each virtual layer, by summing the areas of the allocated squares. They can be reused wherever the analysis already uses one fixed installation. Lemma G.1 uses $O(1+T/L)$ virtual layers. Its $qv$ numbered places per layer can be filled with the jobs and distinct dummy jobs. After forgetting the order within each start tick, the resulting full schedules are uniform because each has $(v!)^q$ preimages. There are at most $q^{qv}$ schedules, with $q=O(L)$ and $qv\le M+q=O(N)$. Therefore the log-cardinality of the joint uniform law before discarding any dummy information is $O((1+T/L)N\log(eL))=O(Tb\log(eL))$.

**Test coins in the adaptive construction.** One cannot simply count independent test choices at every site in every round. On a fixed Pauli path a prospective preparation round in [Appendix H](#adaptive) has at most $t=C b$ elementary edges with a defective copy, for an absolute integer $C$. This includes all squares, even the hypothetical attempts at already served jobs. The fixed preparation schedule both determines this set independently of the coins and bounds its size by the number of Pauli occurrences in a constant number of ticks. All other tests pass with certainty.

It therefore suffices to generate $t$-wise independent test choices over the $d=O(N)$ edge and network indices in one round. Use separate matrices over $\mathbb F_2$ for the copy and $\mathbb F_3$ for the basis. For $p=2,3$ take a matrix with $d$ columns and

$$
 r_p=\left\lceil\log_p\left(\sum_{j=0}^{\min\{d,t\}}(p-1)^j\binom dj\right)\right\rceil
$$

rows. The random matrix argument of [Sec. A.4](#sec-a-4) gives a fixed choice with every set of at most $t$ columns independent. Indeed each nonzero vector supported on at most $t$ positions lies in the kernel with probability $p^{-r_p}$. Multiply a fresh uniform row vector by that matrix. Both seeds together have log-cardinality $O(b\log(eL))$. For each path the full vector of prospective test flags has exactly its previous joint law. Test choices on perfect edges may change the physical endpoints within a tile. The bounds in Secs. H.4–H.6 charge entire defective lines and enlarged tiles, independently of those choices. In particular the bad events used in that proof depend on the test coins only through the flags. All internal Bell outcomes are corrected as before. This preserves the probability estimates, despite possible correlations between the choices on perfect edges.

The [parallel protocol](#deferred-feedback) draws prospective columns and interval starts independently of the test seeds. The next tick uses only the proposals and flags to qualify pending jobs. Thus in the ideal seed law the flags retain the independence used to bound defective lines, and the proposals retain their product law conditional on all flags.

The remaining adaptive choices fit as well. In [(H1)](#eq-h1) there are $M=O(xL)=O(b)$ squares and $D=O(L)$. Each round costs at most $M$ bits of log-cardinality to choose a subset of qualifying pending jobs and $O(M\log(eL))$ for the prospective destinations. Home choices cost $O(N)$ once. Hence on every branch the sum of the base-two logarithms of the numbers of available choices is $O(Tb\log(eL))$, since $T\ge L$.

**From uniform choices to a bounded number of fair bits.** Keep the exact masks independent. For all other choices take an integer upper bound $B=O(Tb\log(eL))$ on the sum of the base-two logarithms above. Starting with $[0,1)$, divide the current interval into equal half-open subintervals for each successive uniform choice and follow the one containing a single initial point. Use a uniform point on the $2^B$-point dyadic grid in $[0,1)$.

Fix a Pauli path. The flags are deterministic given the test seeds, and no other measurement outcomes enter the choices governing the bad events. Hence each leaf of this decision tree has interval length $p\ge2^{-B}$, its probability under exact uniform sampling. Its dyadic probability is at most $p+2^{-B}\le2p$. This comparison applies to the entire bad event even though the rounded choices need no longer be independent. The initial point is private and independent of the masks, so Lemma 3 applies to this causal rule. In the disclosure argument the comparison applies separately to each nonnegative summand.

Designing for half the target error absorbs the factor two. In the source constructions one may increase the fixed constants in [(9)](#eq-9), the transfer and storage estimates in [Sec. E.7](#switch-source), or [(E10)](#eq-e10), using $E+\log 2\le2E$ and $R+\log 2\le2R$. The hypotheses of Theorem 4 are checked at the original value of $R$.

<a id="sec-f"></a>

## Appendix F. Routing a secret matching for wide inputs

In the [path construction](#installed-construction), a single random choice places all $Z$ wires of a group. A successful guess can damage the whole group. We now distribute a wide group over independently chosen rows of a square while retaining the same ports for every correction period. The proof separates the short time when a batch uses a port from the longer time when it waits in its row.

<a id="routing-lemma"></a>

<a id="sec-f-1"></a>

### F.1. The bound and the two length scales

**Lemma F.1 (one fixed matching).** Under the storage model of [Section 2](#model), put $L=N/b$. There are absolute constants $x_0\ge1$, $\eta,c_1>0$ and $C_1\ge1$ with the following property. Let $x\ge x_0$, $w=1+k/x$, $xw\le\eta N$ and $w\le\eta L$. A public encoding independent of the draw and one secret matching of at most $C_1x$ pairs give half diamond error at most

<a id="eq-f1"></a>

$$
 C_1(1+T/w)\exp\left[-c_1 x\log\frac{L}{1+\min\{k,b\}/x}\right].
 \tag{F1}
$$

The bound also holds for the probability of a bad interval on each fixed Pauli path of [Lemma 3](#lemma-3). The design parameters and the boundaries of the intervals are public. Each interval after the loading tick has length $\asymp w$, except possibly the last.

*Proof.* Use exactly the quotient groups of [Sec. E.4](#installed-construction). There are $B\asymp x$ groups of $Z\asymp w$ slots each and $M=BZ$ total slots. We take $C_{\rm slot}$ there at least $\Delta+1$, where $\Delta$ bounds the degree of the simple group graph. This leaves room for one additional port per group in [Sec. F.5](#source-transfer). A constant number of virtual layers suffices per correction period. In each layer a group operates locally and interacts with at most one neighbor per edge color. There are a bounded number of colors. The code length is proportional to $M$.

Fix an even integer $p$ large enough for the constant amount of local routing space in [Sec. F.2](#sec-f-2). Choose an even $D$ with

$$
 D^2\asymp N/B
$$

so that $B$ disjoint squares of side $pD$ fit on the grid. For instance take the largest even integer at most $m/(p\lceil\sqrt B\rceil)$. Decreasing $\eta$ makes $D$ sufficiently large and $Z/D^2$ sufficiently small because $BZ=O(xw)$. All hidden constants are independent of $T,k,b,N,x$. The physical period must accommodate all $k$ inputs. In the reliability exponent we seek the shorter scale

$$
 a_*=1+\min\{k,b\}/x=\min\{w,1+b/x\}.
$$

If $Z\le D$, use [Lemma E.3](#installed-construction). Indeed $w\lesssim D$ and $D^2\asymp Lb/x$, so

$$
 \frac{L}{1+b/x}\lesssim (L/D)^2\lesssim (L/w)^2.
$$

Since $L/a_*=\max\{L/w,L/(1+b/x)\}$ and $L/w\ge1/\eta$, we obtain $\log(L/w)\gtrsim\log(L/a_*)$. This proves [(F1)](#eq-f1) for short groups.

Suppose henceforth that $Z>D$. Then $D/L<Z/L\le C\eta$ and

<a id="eq-f2"></a>

$$
 \log(L/a_*)\lesssim \log(L/D).
 \tag{F2}
$$

Indeed $L/w\lesssim L/D$ and $L/(1+b/x)\lesssim(L/D)^2$. We will obtain an exponent of order $B\log(L/D)$. The following distinction is useful. An arbitrary rearrangement in a square takes $O(D)$ ticks. The much longer schedule of length $O(Z)$ serves one batch at a time through a port. We count the errors accumulated by waiting batches separately.

<a id="folded-grid"></a>

<a id="sec-f-2"></a>

### F.2. Physical layout and a public input

Each group has a square of side $pD$. We describe its routes in coordinates $(u,v)\in(\mathbb Z/D\mathbb Z)^2$ with neighboring coordinates joined cyclically. Each coordinate has a constant number of separate slots, including a storage slot, a buffer for shifts and a port slot for each incident edge, with a spare for transfer. A slot type used at every coordinate will be called a lane. All slots are ordinary qubits of the square.

**Realizing the cyclic coordinates.** Write $D=2d$. Fold a cyclic coordinate in the order $0,1,\ldots,d-1,d-1,\ldots,1,0$, retaining the choice of half as a binary label. Consecutive cyclic values then have equal or adjacent folded coordinates. Folding both axes leaves four labels per location of a $d\times d$ square. Give each location a $2p\times2p$ tile with distinct sites for all four labels and all lanes. Extra sites are unused. The parameter $p$ is a fixed constant large enough for these sites.

A disjoint layer within or between neighboring cyclic coordinates costs a constant number of physical ticks. In a tile or the union of two neighboring tiles, move an operand by nearest-neighbor SWAPs, perform the prescribed operation and reverse the approach. Each tile is used by only a bounded number of such operations, so a greedy coloring of overlapping tile sets serializes them in a constant number of rounds. Installed pairs act directly between designated sites in different groups. Give each cyclic layer the same constant number of physical ticks independently of the draw, reserving separate substeps for installed pairs. Include a fault slot for every tick. Within each square the short rearrangements depend only on its own layout and the public timetable. During service through a port the detailed permutation may depend on both layouts. We therefore charge the entire active row and port column throughout a public batch interval ([Sec. F.3](#sec-f-3)).

For error counting enlarge each physical Pauli occurrence to all cyclic coordinates in tiles within two tile steps of its tile in the same group. This deterministic enlargement costs a constant factor. A label can move one tile in its assigned gate and one more during a temporary displacement by another gate. Each approach is reversed before that tile is reused. Consequently the enlargement covers the position of the affected label at the start of the cyclic layer, even for a fault in the middle of a physical implementation. Use separate ticks for gates across installed pairs and count their output sites in their own groups. We always count occurrences with multiplicity in time. In $h$ physical ticks the enlarged counts sum to at most $Cbh$ over all groups.

**Home positions.** Set $h_0=D/2$ and $r=\lceil Z/h_0\rceil$. Split the $Z$ virtual slots into $r$ batches, filling the first $r-1$ to size $h_0$ and putting the remainder in the last batch, so $r\asymp Z/D$. There is room for $r\le D/4$. Divide the rows into $r$ disjoint pools of size at least $\lfloor D/r\rfloor$. Independently choose a uniform row in each pool, independently across groups as well. Put a batch at fixed distinct storage positions in its row. Their columns may depend on the row, according to a public table. Unused positions hold no virtual slot.

Encode every data position by the public repetition isometry on its candidate positions, one per row of its pool. These candidate sets are pairwise disjoint. The loading tick of [Sec. 6.1](#cat) measures unchosen copies in the $X$ basis, masks the device before the first fault and defers the parity correction to the next layer. Scratch starts at zero. The input requires no knowledge of which rows will be used. Only the $Z$ virtual slots per group have to be followed through the routing. Call their labels marked. No unmarked label participates in a gate other than a routing SWAP, an idle or an operation local to that label. In particular its initial state is immaterial to all marked outputs. Throughout the proof we work in the unmasked coordinates of Lemma 3.

**Fixed ports and shifts.** Independently for each group draw a uniform cyclic translation $\xi=(\xi_1,\xi_2)$, independent of all row choices. Place all its ports at coordinate $\xi$, in distinct lanes. Join paired ports according to the group graph. This is a matching with at most $\Delta B/2$ edges. Its positions never change.

The translated storage positions are obtained from the home positions by moving the entire storage lane by $\xi$. To shift one step, swap each storage slot with the buffer at its successor, then swap the two lanes at each coordinate. The marked labels advance one step. Perform the two coordinates successively in $O(D)$ ticks, padding with idles. At any intermediate step, conditional on $\xi$, a specified coordinate contains a marked label with probability at most $Cr/D$. Indeed the mark must have come from one particular row, up to a bounded number of possibilities, and each row has selection probability at most $Cr/D$. The inverse shift has the same property when it starts from the translated home positions. We keep all shifts and their inverses within the charged periods.

<a id="port-schedule"></a>

<a id="sec-f-3"></a>

### F.3. A charged correction period

Reset the virtual scratch at home, and shift to the translated positions. Use the following schedules for each virtual layer. In the shifted part of the period all routes are first specified in the original cyclic coordinates with the port at $(0,0)$, then translated by $\xi$. The path choices internal to a group in these coordinates are independent of $\xi$.

1. **Short rearrangements.** For local gates permute the storage lane to place operands of disjoint gates at neighboring pairs, apply the gates and undo the permutation. For a given edge color, order the cross-group gates on each participating edge and split them into successive batches of at most $h_0$ gates. Their number is at most $r$ per edge. Within each participating group permute the operands of these gates to corresponding rows and columns in batch order, filling the remaining home positions with the other marked labels. The marked positions in the last row suffice since there are at most $Z$ gates on that edge. Complete the assignment arbitrarily to a full permutation, using tie breaking independent of translations. The row, column, row schedule of [Sec. C.1](#sec-c-1) takes $O(D)$ ticks. The same bound applies to undoing it after all batches of that color. For every internal layer of a short permutation, conditional on the row choices, all $Z$ marked positions have undergone the same uniform translation. Thus a prescribed coordinate has probability at most $CZ/D^2$ of containing a mark. This argument counts labels during a permutation even when they leave every selected row.
2. **Service through the port.** The active row of batch interval $i$ is the $i$th selected row of its group. Reserve this row and the port column for that entire interval, even when service finishes early. Serve the batches in order, in parallel on the disjoint edges of a color. For each batch use a chain from the port along column zero in its port lane to the selected row. Step to the storage lane at that row and continue along the entire row. The chain has between $D+1$ and $2D$ slots. All other selected rows can wait at their storage positions, since only the port lane is used to traverse them. The two chains on an edge form one path of length at most $4D$ sites. Permute along that path to place the designated operands in adjacent pairs, execute the prescribed gates and reverse the permutation. [Sec. C.1](#sec-c-1) gives a time bound of $O(D)$ for the batch, including all exchanges across the port. Other marked labels on that row are restored as well. Use $r$ equally long batch intervals, padding unused times by idles.

After all layers, shift back to the original home positions. A bounded number of short rearrangements and color stages gives period length $O(D+rD)=O(Z)$. Pad to a fixed length $\asymp Z$ with the marks at home. The schedule is chosen before storage. There is no need for a fault-free local permutation at any time during storage.

During port service charge **the whole active row and the whole port column** in translated coordinates for the public time interval of the batch. A given coordinate belongs to this union with probability at most $2/D$ conditional on the row choices, by uniformity of the translation. The charge uses only the layout of that group. The exact tick when a particular label crosses the port may depend on the layout of its neighbor. Charging the entire interval removes this dependence from the event used for concentration.

<a id="routing-tail"></a>

<a id="sec-f-4"></a>

### F.4. Error support and probability

Fix the entire sequence of Pauli words using [Lemma 3](#lemma-3). All physical error locations, including their constant-size enlargements in [Sec. F.2](#sec-f-2), are now fixed independently of the choices of rows and translations. A marked label means a virtual tensor factor, with its name carried along every routing SWAP. Even a SWAP with a faulty unmarked slot simply moves that factor. Product Pauli faults on unmarked factors drop out after tracing those factors. A fault on a marked factor at any intermediate tick counts, including the ticks which implement a tile operation.

For a period or final prefix let $A_j$ count the following charges in group $j$.

- In the short parts count enlarged occurrences intersecting marked positions at the start of the corresponding cyclic layer. These parts include the two shifts, all short rearrangements and their inverses, and the local gate layers.
- During port service count enlarged occurrences on the translated active row or port column. Count the whole indicated set, independently of the detailed route on the neighboring chain.

For the waiting count $W_{ji}$ charge all enlarged occurrences on the selected row of batch $i$ in group $j$ throughout every long stage, even during that row's own service. Use the translated row while shifted and the original row for home idles and reset. Treat loading as a separate interval with only home row counts. Including active intervals makes the list of times in $W_{ji}$ independent of every row choice. It is harmless to charge an occurrence twice.

**Deterministic support bound.** The new error after a complete period, or after undoing the unitary prefix at interruption, has support on at most

<a id="eq-f3"></a>

$$
 K\left(\sum_{j=1}^{B}\min\{A_j,Z\}
       +\sum_{j=1}^{B}\sum_{i=1}^{r}\min\{W_{ji},D\}\right)
 \tag{F3}
$$

marked factors, for an absolute constant $K$. To check this, propagate each single occurrence under the remaining ideal gates, or backwards through the preceding ones. It reaches at most $2^g$ virtual factors when there are $g$ virtual layers. Each marked label participates in at most one nonrouting gate in each such layer. The assertion holds through a partial permutation and through a partial tile implementation. All errors charged to one group can affect only labels of groups at bounded graph distance, since each color stage is confined to disjoint neighboring pairs. At a completed boundary or after inversion there are at most $O(Z)$ marked factors in that neighborhood. This proves the first truncation.

For the second truncation, in any one color stage the waiting marks of a row belong to a fixed set of at most $D$ labels. They are stationary except during that row's own service, which is already charged in $A_j$. One can split their wait into the pieces before and after service. During each piece the labels undergo no virtual gate, and the set of all their forward images, or all their inverse images, has size at most $2^g D$. Physical SWAPs used to compile nearby operations only transport those labels. There are a bounded number of color stages and home intervals. This proves the second truncation even if faults repeatedly hit the same row. Taking the union of supports proves [(F3)](#eq-f3). The loading interval satisfies the same bound directly.

As in [Sec. E.4](#installed-construction) there exists a fixed $\delta>0$ such that the sum in parentheses in [(F3)](#eq-f3) being at most $\delta M$ in every interval ensures exact recovery. In detail choose the same inner radius $t=\lfloor\tau' M\rfloor$ and decrease $\delta$ so $K\delta M\le t/4$. Loading then starts within radius $t$. A full period maps an incoming radius $v\le t$ to at most $v/4+K\delta M$. An inverse prefix gives radius at most $v+K\delta M\le2t$. The inverse uses all physical sites, including temporarily displaced unmarked labels. Only after inversion may the decoder discard the unused sites. The expansion into Paulis on the resulting support and the single recovery map are those of [Sec. B.6](#sec-b-6). No Clifford restriction on the virtual gates is needed.

**Active charges.** The variables $\min\{A_j,Z\}/Z$ are independent across groups. The upper bounds on the counts were defined using only local schedules, whole active rows and columns, and a fixed enlargement. The short parts have $O(bD)$ occurrences in total with hit probability at most $Cr/D$ each. The long parts have $O(bZ)$ occurrences with probability at most $2/D$ each. Hence

<a id="eq-f4"></a>

$$
 \sum_j \mathbb E\frac{\min\{A_j,Z\}}{Z}
 \le C\left(\frac{bDr}{DZ}+\frac{bZ}{DZ}\right)
 \le C'\frac bD\le C''B\,\frac DL.
 \tag{F4}
$$

For independent variables in $[0,1]$ with total mean at most $\mu$, their sum exceeds $u>\mu$ with probability at most $(e\mu/u)^u$, by convexity of the exponential and Markov's inequality. With $u=\delta B/2$ and $\eta$ sufficiently small, [(F4)](#eq-f4) bounds the active tail by $\exp[-cB\log(L/D)]$.

**Waiting charges.** Fix all translations. The enlargement, the public time intervals and the shift status within each interval are now fixed, so $W_{ji}$ depends only on its own independent row choice. At any charged time an occurrence specifies at most one candidate row in exactly one of the disjoint pools. Its chance of hitting a selected row is at most $Cr/D$. Thus uniformly in the translations,

<a id="eq-f5"></a>

$$
 \sum_{j,i}\mathbb E\left[\left.\frac{\min\{W_{ji},D\}}D\right|\text{translations}\right]
 \le C\frac{bZr}{D^2}\le C'Br\,\frac ZL.
 \tag{F5}
$$

The threshold $\delta M/(2D)$ is at least $c_\delta Br$. The same tail bound now gives $\exp[-cBr\log(L/Z)]$. Since $Z/D>1$, $r\ge Z/D$ and $\log(L/Z)\ge1$,

$$
 r\log(L/Z)\ge\log(L/Z)+\log(Z/D)=\log(L/D).
$$

This estimate accounts for the entire wait behind a single shared port. No independence between active and waiting errors is needed.

Use a union bound over the two tails and the $O(1+T/w)$ intervals on the **same** fixed Pauli path. No conditioning on success in earlier intervals occurs. By [(F2)](#eq-f2) the result is [(F1)](#eq-f1) after changing the constants. The common decoder is exact on every good realization. Averaging by Lemma 3 and convexity of half diamond distance proves the channel guarantee. $\square$

<a id="source-transfer"></a>

<a id="sec-f-5"></a>

### F.5. Moving a public input to the storage groups

**Lemma F.2 (one extra bridge per group).** Let $U$ be the permitted public source, $F=|U|$, $\lambda=F/b$. Use $x,w,B,Z$ as in Lemma F.1. Suppose $xw\le\eta F$ and $w\le\eta\lambda$. Set $(P,d)=(F,D)$ on the source side and $(P,d)=(N,D')$ on the target side, with even $d$ satisfying $d^2\asymp P/B$. Use disjoint source and target regions. On each side use the applicable layout below.

- For $Z\le d$, give each of the $B$ groups at least $cP/(BZ)$ candidate paths of $Z$ sites each. All paths are disjoint. Source paths lie in $U$.
- For $Z>d$, use $B$ disjoint squares of side $pd$ as in [Sec. F.2](#sec-f-2). At least three quarters of the physical sites of each source square belong to $U$.

Here $c>0$ and the geometric comparison constants are fixed. The remaining constants can be chosen in terms of them. An encoding on $U$ with product exterior, one fixed secret matching of $O(x)$ pairs, and $O(Z)$ charged ticks including loading suffice for transfer to the target. On every fixed Pauli path the probability that the transfer exceeds the inner error allowance is at most

<a id="eq-f6"></a>

$$
 C_1\exp\left[-c_1x\log\frac{\lambda}{1+\min\{k,b\}/x}\right].
 \tag{F6}
$$

The target then supports [(F1)](#eq-f1) for subsequent storage. The two error bounds add.

*Proof.* Choose the two layouts independently. On a path side select one uniform path independently per group. Its first site serves as a bridge port, leaving at least $\Delta$ other sites for storage ports. On a square side use the spare port of [Sec. F.2](#sec-f-2). Install the $B$ bridges between corresponding groups before storage together with the target storage edges. All installed pairs are disjoint. The source needs no correction edges.

In a source square, $p^2$ lanes partition the physical sites, one site per cyclic coordinate in each lane. Some lane contains at least $3d^2/4$ sites in $U$. Designate it for storage and assign the other roles to distinct remaining lanes. At least $d/2$ rows offer at least $d/2$ usable positions each. Otherwise the total would be less than $(d/2)d+(d/2)(d/2)$. Partition the usable rows into $r=\lceil Z/(d/2)\rceil$ balanced pools and take any $d/2$ usable columns per row. Since $r\le d/4$, every pool has size at least $d/(4r)$. The lanes, pools and usable columns are public. Apply the repetition isometry of [Sec. F.2](#sec-f-2) or its path version in [Sec. E.4](#installed-construction) on the source. Every candidate data site belongs to $U$ and all remaining sites start in product states.

After the loading tick shift the marked source slots if the source uses squares. A target square receives labels at its translated home positions and undoes its shift after receipt. All transfer operations after loading are SWAPs.

**Two chains of unequal length.** On a path side use the whole path as a chain. On a square side use the chain of [Sec. F.3](#sec-f-3) for the current batch. Number each chain from its port, starting at $1$. One step exchanges the ports over the installed bridge, then swaps pairs $(1,2),(3,4),\ldots$ on each chain, then pairs $(2,3),(4,5),\ldots$. The two local layers induce a cycle $\pi$ on any chain of length $J$. Starting at $1$, a label visits odd positions in increasing order, then even positions in decreasing order, then returns to $1$. The $j$th exchange therefore sees the original label from $\pi^{-(j-1)}(1)$ for $1\le j\le J$. A label received at the first exchange cannot be sent back before exchange $J+1$. Thus any block of $h\le J$ steps sends $h$ distinct original labels in known order and retains all $h$ receipts.

Each group sends the $Z$ marked labels in a prescribed order. At the source permute the chain to present the next $h$ marks in order. At the target start with an unmarked chain and after $h$ receipts permute the incoming marks to their assigned slots. Both permutations cost $O(J)$ ticks on the corresponding chain. A square uses $h\le d/2$ and $d+1\le J\le2d$. The next target chain contains no earlier receipts because all received marks have moved off the port lane into distinct storage rows. A path uses one batch with $h=J=Z$. Every label returned to the source is unmarked.

Perform exactly $Z$ exchanges. If only one side changes batches, pause the other chain in place. The two cycles need agree only on the exchange count. Pad preparation and completion to a public length of order $d$ per square batch or $Z$ for the single path batch. Each side spends $O(Z)$ ticks in total since $rd=O(Z)$ on a square side. Allowing both sets of pauses preserves this order. Each paused chain stays inside its charged row and column or on its selected path.

**Error accounting.** Count sites separately on each side, including the output of each exchange on the side where it lands. On a path side charge every occurrence on the selected path over the entire transfer, including times before receipt and after dispatch. If $f_j$ is this count in group $j$, at most $\min\{f_j,Z\}$ marked labels can be affected by it. All $Z$ labels move only within that pair of groups. The normalized truncated counts are independent across groups with total mean at most

$$
 \frac{CbZ}{Z}\frac{BZ}{P}=CB\,\frac{Z}{P/b}.
$$

The chance of the contribution exceeding any fixed small fraction of $M$ is at most $\exp[-cB\log((P/b)/Z)]$.

On a square side each initial or final shift takes $O(d)$ ticks. Charge the active row and port column for the full batch, including preparation, completion and pauses. All waiting labels stay on fixed rows before departure or after receipt. Each such row holds at most $d$ marks over its entire wait. The pause times depend only on the public batch sizes. Hence the active charges remain local to one group, and the waiting charges remain independent across rows conditional on translations. Equations [(F3)](#eq-f3)–[(F5)](#eq-f5) apply with $d$ in place of $D$ and $P/b$ in place of $L$, since $Bd^2\asymp P$. Each pair of groups carries only $Z$ marks, giving the same group truncation through the exchange. The resulting probability bound for that side is $\exp[-cB\log((P/b)/d)]$.

In both cases the logarithm in the exponent is at least a constant times $\log((P/b)/a_*)$, by [Sec. F.1](#sec-f-1) with $N$ replaced by $P$. Here $(P/b)/a_*\ge\lambda/a_*$. A union bound over sides gives [(F6)](#eq-f6). Choose the support thresholds so their sum is at most $t/4$ for the radius of [Sec. F.4](#sec-f-4). The completed transfer lies within radius $t$. After undoing a partial transfer on all physical wires at terminal recovery, the same allowance suffices. An unmarked target state damaged before use is simply exchanged out under a SWAP.

The target now has the home layout of Lemma F.1 or its path case. In the latter case the candidate count lower bound gives the same mean estimate as [Sec. E.4](#sec-e-4) up to a fixed factor. The target layout has its original marginal law in the unconditional experiment. Apply the storage estimate without conditioning on successful transfer, then add [(F6)](#eq-f6) on the same Pauli path. Averaging as in [Sec. F.4](#sec-f-4) proves the assertion. $\square$

<a id="sec-g"></a>

## Appendix G. Scheduling short services in advance

A single hidden location can accumulate faults throughout the wait for its next gate. Encoding a virtual wire across several hidden sites makes the wait more robust. The wire is most vulnerable during a shorter interval when the controller decodes, operates and re-encodes it. We hide both the time and the location of this interval while imposing a deterministic bound on the peak use of pairs.

<a id="switching"></a>

<a id="sec-g-1"></a>

### G.1. Statement and scales

**Lemma G.1.** Under the positive-error hypotheses of [Theorem 3](#theorem-3),

<a id="eq-g1"></a>

$$
 s_{\rm pre}\ \lesssim\
 \min\left\{b,\ \max\left\{1,\frac{k}{L},
        \frac{R}{L\log(e+L\sqrt{R/N})}\right\}\right\}.
 \tag{G1}
$$

In particular, if $L\sqrt{R/N}\ge L^\alpha$ for any fixed $\alpha>0$, the bound matches the [hidden-guard lower bound](#eq-5) up to constants depending on $\alpha$. For $R=O(N/L^2)$ it matches the combination of the width bound and [Lemma E.1](#sparse).

We prove a parameterized estimate. For $1\le x\le c_0 b$, $k\le xL$ and a sufficiently small fixed $c_0$, a private schedule with pair locations chosen before storage and peak $O(x)$ achieves half diamond error at most

<a id="eq-g2"></a>

$$
 C(1+T/L)\exp[-c xL\log(e+L\sqrt{x/b})].
 \tag{G2}
$$

All constants in [(G2)](#eq-g2) are absolute. The controller uses the ordinary interfaces and private information of [Section 2](#model). In particular the public encoding is independent of the draw. The scheme has three scales.

- The outer memory has $M\asymp xL$ virtual wires. A virtual layer lasts $Q\asymp L$ physical ticks.
- One virtual wire occupies a square with side of order $D\asymp\sqrt{N/M}\asymp\sqrt{b/x}$. Its quantum state is encoded on $n$ selected sites inside that square.
- During a short part of the layer, called its service interval, the controller corrects the local code, decodes the virtual wire, performs its gate and encodes it again. The only operation between different squares is the virtual gate itself.

<a id="sec-g-2"></a>

### G.2. Public encoding and local operations

Take the outer memory of [Theorem 2](#theorem-2) with a full allowance of $M$ links on $M$ virtual wires. Choose the next square above $C_M xL$ for a large enough constant $C_M$, increasing the minimum $L$ if necessary. The rate suffices for $k$ and the outer memory tolerates arbitrary faults of weight at most $c_{\rm out} M$ after each virtual layer. It uses single-wire resets in the reset layer and unitary gates elsewhere.

Fit $M$ disjoint squares of side $pD$ into the physical grid using the even $D$ and constant $p$ of [Appendix F, Sec. F.2](#folded-grid), with $M$ in place of the number of groups. Thus $D^2\asymp N/M$. By decreasing $c_0$ we can require $D$ to exceed any fixed cutoff. Put $z=L/D$. When $z$ is bounded above by a fixed large constant, the single-site construction of [Sec. 6.2](#sec-6-2) on the same outer memory already proves [(G2)](#eq-g2), since $\log(e+L\sqrt{x/b})=O(1)$. Henceforth assume $z$ exceeds that constant.

Choose a stabilizer code encoding one qubit on

$$
 n\asymp\min\{D^2,\log z\},\qquad n\le D^2/2,
$$

correcting all Pauli errors of weight at most $\kappa n$ for a fixed $\kappa>0$. Use the family of [Secs. B.2–B.3](#sec-b-2). Its data lengths have bounded successive ratios and its relative distance is bounded below. Fixing all but one logical input to zero adds commuting stabilizers and preserves the distance lower bound. Choose the largest available length below $\min\{D^2/2,\log z\}$, increasing both cutoffs as necessary. Only distance is needed from this inner code.

For each square divide the $D^2$ storage positions of its folded cyclic coordinates into $n$ disjoint pools of sizes at least $\lfloor D^2/n\rfloor$. Independently select a uniform position in each pool. At the input encode each outer wire by the inner code and each inner code position by the public repetition isometry over its pool. The first tick of [Sec. 6.1](#cat) leaves the encoded states at their selected home positions, with masks on all physical wires. The same home positions are used throughout. These $n$ positions per square are the marked labels. Waiting consists of masked identities.

**One local procedure.** During service move the storage lane by an independent uniform cyclic translation as in [Sec. F.2](#sec-f-2). Measure the inner stabilizer generators, apply a minimum-weight correction for the measured syndrome and decode to one qubit. Each generator can be measured with one freshly reset meter and $O(n)$ one- and two-wire gates as in [Sec. B.4](#sec-b-4). Use instantaneous classical computation to choose a correction. Reserve a fixed single-site step for every factor of the correction, using identities as needed.

An encoding Clifford and its inverse cost $O(n^2)$ gates by stabilizer elimination \[[60](#ref-60), Secs. 4.1–4.3\]. Take one independent stabilizer, turn its nonidentity factors into $Z$ by single-site Cliffords and reduce the resulting product to a single $Z$ by controlled NOT gates, fixing its sign by $X$ if necessary. Commutation leaves only $I,Z$ there in the other generators, so row operations clear that site. Continue on the remaining sites. The final free qubit defines the inner logical basis. Use the inverse circuit to encode in this basis. The distance ensures that minimum-weight correction succeeds on all errors of weight at most $\kappa n$ for sufficiently small $\kappa$.

Apply the prescribed virtual gate to the decoded qubit or pair of decoded qubits. Then reset the other $n-1$ encoding inputs to zero, encode and undo the translation. A service for an idle wire uses the identity gate. For an outer scratch reset, discard all $n$ marked inputs by direct single-site resets and encode zero, with no dependence on prior states. Pad the pre-gate and post-gate parts to common lengths. The steps on the two sides of a pair have the same gate time.

The meter is reset before use in a separate lane. All routes internal to a square use SWAPs to approach a gate and return. Any two marked labels or a label and the meter are at distance $O(D)$, so the total service length $H$ may be taken to satisfy

<a id="eq-g3"></a>

$$
 H\le C Dn^2.
 \tag{G3}
$$

No unmarked input state is needed for routing. Reset each temporary work label before any use beyond SWAPs. Schedule each internal operation in untranslated coordinates and translate the entire route. As in [Sec. F.2](#sec-f-2), pad every cyclic layer to the same constant number of physical ticks for every draw. The single cross-square gate uses a pair determined by the two placements and routes. The syndrome controls only the single-wire recovery operations inside each square. In particular it never changes the start time, endpoints or duration of the cross-square gate.

**Counting a hit during service.** At any fixed offset of a scheduled service, a prescribed physical occurrence is charged to a marked label or a meter in use with probability at most $Cn/D^2$. During either shift, condition on the translation. Each position of a mark has undergone a partial shift of its home position. A prescribed coordinate had selection probability at most $2n/D^2$ there. During the intervening procedure condition instead on the home choices. At the start of any cyclic layer at most $n+1$ relevant labels have undergone a common uniform translation. The fixed tile enlargement of [Sec. F.2](#sec-f-2) makes these counts valid through the physical SWAP implementations, including temporarily displaced marks. For the cross-square gate use the output sites in their respective squares. The charged positions may be chosen independently of syndrome outcomes, by the fixed routes and padded corrections. A single hit anywhere in this interval will be counted as a possible failure of the entire service.

<a id="sec-g-3"></a>

### G.3. A hard peak bound and two tail estimates

Choose a small constant $\gamma>0$ and take $Q=\lfloor\gamma L\rfloor$ ticks per outer layer. Since $H/L\le C(\log z)^2/z$, increasing the lower cutoff on $z$ gives $H\le Q/2$. Partition the layer into jobs, one per pair and one per remaining wire, including idles. Each square belongs to exactly one job. For each of the $q=Q-H+1$ possible start times create $v=\lceil M/q\rceil$ numbered places. Inject the jobs uniformly into the $qv$ places without replacement, independently of positions and translations. Draw the entire schedule before storage. Services on disjoint squares may overlap. Every two-wire job uses its pair at the same offset from its start, so only jobs starting together can use links simultaneously. Thus the peak is at most $v=O(x)$ for every realization.

Fix the full physical Pauli path of [Lemma 3](#lemma-3), including the loading fault. The lemma applies with the entire schedule and the choices of positions and translations included in the private draw. For counting purposes extend any unexecuted slots by identity faults. We will allow at most $\delta M$ failures of each of the following two types per layer, with $\delta>0$ a sufficiently small fixed constant determined by $c_{\rm out}$.

**Waiting.** Charge a square for every selected home position hit in the current or preceding layer, including the loading slot for the first layer. This deterministic interval covers the entire wait between successive services whatever their start times. A square with more than $\kappa n$ such positions is bad for waiting. When $D^2\le\log z$, we have $n\asymp D^2$. The total count is deterministically at most $(2Q+1)b\le C\gamma Mn$, which precludes more than $\delta M$ bad squares for small enough $\gamma$.

When $D^2>\log z$, each of the $Mn$ independent chosen positions has a hit indicator. Their total mean is at most

$$
 \frac{2n}{D^2}(2Q+1)b\le C\gamma Mn.
$$

By the exponential tail estimate of [Sec. F.4](#routing-tail), the probability of exceeding $\delta\kappa Mn$ is at most $\exp(-cMn)\le\exp(-c'M\log z)$ for small $\gamma$. Both estimates also apply to the final wait before terminal decoding.

**Service.** For job $i$ let $f_i$ count all occurrences in its one or two squares in the entire layer. Thus $\sum_i f_i\le bQ$. For a given start $u$ let $p_{iu}$ be the probability of a charged hit in its service, over its local layout choices. By the fixed-offset bound in [Sec. G.2](#sec-g-2) and the fact that each occurrence belongs to at most $H$ possible service windows,

<a id="eq-g4"></a>

$$
 \bar p_i=\frac1q\sum_{u=1}^q p_{iu}
 \le \frac{CnH}{D^2 q} f_i,\qquad
 \sum_i\bar p_i\le C'\frac{nH b}{D^2}
 \le C''M\,\frac{n^3}{z}.
 \tag{G4}
$$

Indeed $b/D^2=O(M/L)$. The layout events for distinct jobs are independent conditional on the start times, since their squares are disjoint.

Set $h=\lfloor\delta M\rfloor+1\le M/2$. For any set $I$ of $h$ jobs, the chance that all are hit is at most

$$
 \frac{(qv)^h}{(qv)(qv-1)\cdots(qv-h+1)}
 \prod_{i\in I}\bar p_i\le 2^h\prod_{i\in I}\bar p_i.
$$

To see this, sum the products of the conditional hit probabilities over injections of $I$ into numbered places. Dropping the distinctness constraint increases the numerator to at most $\prod_{i\in I}(v\sum_u p_{iu})$. The denominator remains the falling factorial for the original injection, at least $(qv/2)^h$ since $h\le M/2\le qv/2$. Summing over all $I$ and using [(G4)](#eq-g4) gives

<a id="eq-g5"></a>

$$
 \Pr(\text{at least }h\text{ hit jobs})
 \le \frac{(2\sum_i\bar p_i)^h}{h!}
 \le \left(\frac{C_\delta n^3}{z}\right)^h
 \le \exp(-cM\log z).
 \tag{G5}
$$

The last inequality follows from $n\le\log z$ by increasing the cutoff on $z$. This is a single-layer estimate without conditioning on earlier layers. It permits reuse of the home positions. The same injections for layers of the same type and the same translations may also be reused, since only their individual marginal laws enter.

<a id="sec-g-4"></a>

### G.4. Faulty services as faults of the outer memory

Work on a fixed unmasked Pauli path and a fixed draw. A square's $n$ home labels can be identified unitarily with one logical factor and $n-1$ auxiliary factors by the inner decoding Clifford. A clean encoding has all these auxiliary factors in the zero state.

Record the state of each square just after its own service and assign all later waiting Paulis to its next service. This gives a consistent virtual layer boundary. Distinct jobs in the layer use disjoint squares. Their operations commute on this fixed path since the fault words factor across the squares and no job uses another job's outcomes. The only coupling between squares is within a common job. A routing SWAP moves a marked factor without importing the state of an unmarked one, and the meter is reset before use.

Call a job exceptional if any of the following holds.

1. Its own service interval is hit.
2. Any of its operands is bad for waiting.
3. Any of its operands belonged to a job whose service interval was hit in the preceding layer.

The third condition is unnecessary in the first layer. A service with no hit always outputs a fresh encoding, even when its input is uncorrectable. This follows from the unconditional resets of the other encoding inputs before re-encoding. Consequently only a service hit can leave nonzero auxiliary factors at a boundary. There is no recursive propagation of the exceptional status in item 3.

A nonexceptional job starts its wait with a clean encoding. The waiting Paulis are correctable. The job implements the ideal virtual operation on arbitrary entangled inputs and restores the auxiliary factors to zero. Extend this action from the clean subspace by the ideal gate and a reset on the auxiliary factors alone.

Let $\mathcal A$ be an exceptional job's entire channel, including the wait and with the syndrome records discarded. For an ideal unitary $G$ the noise following that gate can be taken to be $\mathcal A\circ(\operatorname{Ad}_{G^\dagger}\otimes\mathrm{id}_{\rm aux})$. This identity is local to the one or two operands and their auxiliary factors. For a reset one cannot use an inverse. Instead the routine discards every marked input, and the SWAPs and Pauli hits before that discard only move and locally disturb the inputs. The output is therefore a state preparation independent of the old square, which can be applied following the ideal reset.

Thus the logical dynamics are those of the outer circuit with a fault channel at each layer on the union of exceptional operands, with all auxiliary systems treated as private memory. This representation holds by induction on the reachable states. Any channel supported on that set has Kraus operators of the form [(1)](#eq-1) by expansion in Paulis on the virtual operands. If neither tail in [Sec. G.3](#sec-g-3) occurs in any layer, at most $\delta M+\delta M+2\delta M$ jobs per layer are exceptional. At most $8\delta M$ logical wires are involved. Fix $8\delta<c_{\rm out}$. Theorem 2 now applies.

**Stopping within a layer.** Remove the masks and complete the unexecuted part of the layer without faults, using the controller's record, including all measurements of ongoing services. This is precisely the identity extension of the path used in the estimates. Perform one last ideal inner correction and decoding in each square to account for the final wait. This is an identity job on each virtual wire with no service hits. Its possible faults and those at the last virtual boundary compose on the union of their supports, of size at most $16\delta M$. Choose $16\delta<c_{\rm out}$ from the outset. The common outer recovery then applies at that boundary. Neither completion nor decoding requires identifying a hit job.

Finally take a union bound over $O(1+T/L)$ layers, including the terminal wait, on the same Pauli path. On every good draw the logical action is exact. The half diamond bound follows by Lemma 3 and convexity. Since $M\asymp xL$ and $z\asymp L\sqrt{x/b}$, this proves [(G2)](#eq-g2).

<a id="sec-g-5"></a>

### G.5. Choosing the peak

Set $y=L\sqrt{R/N}$, $D_*=\log(e+y)$ and

$$
 x=K\max\{1,k/L,R/(LD_*)\}
$$

for a large absolute constant $K$. If $x>c_0 b$, use the exact public solution with $O(b)$ pairs. Otherwise

$$
 L\sqrt{x/b}\ge y/\sqrt{D_*},
 \qquad \log(e+L\sqrt{x/b})\gtrsim D_*.
$$

For bounded $y$ use the lower bound one on the logarithm. For large $y$ use $\log(y/\sqrt{\log(e+y)})\sim\log y$. Thus the exponent in [(G2)](#eq-g2) is at least a constant times $KR$, while $\log(C(1+T/L)/\varepsilon)\le R+O(1)$. This proves [(G1)](#eq-g1).

If $y\ge L^\alpha$ for fixed $\alpha>0$, then $D_*\gtrsim_\alpha\log(eL)$, so [(G1)](#eq-g1) agrees in order with the hidden-guard converse. If $y=O(1)$, then $R/L=O(b/L^2)$. The width and unit bounds suffice when $R\le k+L$. Otherwise Lemma E.1 gives the required lower bound of order $R/L$ up to constants. The [converse for schedules chosen in advance](#feedback) matches [(G1)](#eq-g1) throughout. When $y$ is unbounded but smaller than every fixed power of $L$, feedback can improve the peak. [Appendix H](#adaptive) supplies the remaining construction for the [full switching law](#adaptive-switch). $\square$

<a id="sec-h"></a>

## Appendix H. Choosing pairs after testing local routes

In [Appendix G](#switching) the controller moves a qubit across its square in $O(D)$ ticks. As $D$ approaches $L$, there may be too few disjoint time intervals in which to hide this operation. Here the controller prepares and tests candidate Bell routes while the data remain at home. At the next tick it chooses which proposals to use. A test can miss a defect, and unmeasured endpoints face a fault slot before selection. We bound these two risks separately.

<a id="adaptive"></a>

<a id="sec-h-1"></a>

### H.1. A bound for parallel layers

**Lemma H.1.** Under the hypotheses of [Theorem 3](#theorem-3), take a real $x$ satisfying

<a id="eq-h1"></a>

$$
 x\ge C_0\max\{1,k/L,b/L^2\},\qquad
 \sqrt{b/x}\ge L^{1/2}.
 \tag{H1}
$$

For an absolute constant $C_0$ sufficiently large, private switching with parallel layers and peak $O(x)$ achieves half diamond error at most

<a id="eq-h2"></a>

$$
 C(1+T/L)\exp[-c xL\log(eL)].
 \tag{H2}
$$

We may increase the lower cutoff on $L$ by decreasing $\beta_0$. The construction uses only the [storage experiment](#model) of this article. All local tests are physical measurements on the grid. A rejected job has no contact with its stored state during a test, except for reversible routing. No error locations are supplied to the controller.

<a id="sec-h-2"></a>

### H.2. Squares, home positions and jobs

*Proof.* Use the outer construction of [Sec. G.2](#sec-g-2) on $M\asymp xL$ virtual wires, one per square. Give each square a folded cyclic grid of side $D$ as in [Sec. F.2](#folded-grid), with a sufficiently large constant tile size. Then

<a id="eq-h3"></a>

$$
 D^2\asymp N/M\asymp b/x,\qquad
 D\gtrsim L^{1/2},\qquad D/L\lesssim C_0^{-1/2}.
 \tag{H3}
$$

Here the constants relating $M$ to $xL$ and the tile size are chosen independently of $C_0$. The number of ticks per virtual layer will be at most $\gamma L$ for a small constant $\gamma$.

Use the one-qubit inner stabilizer code family of [Sec. G.2](#sec-g-2), here with $n\asymp K_1\log L$ sites, correcting $\kappa n$ errors. We take $n\ge K_1\log L$ by choosing the next available length, with $K_1$ a sufficiently large constant. In particular $n\ll D$. Divide the columns of each square into $n$ balanced disjoint pools. For each code position choose independently one uniform column in its pool and one uniform row among all $D$ rows. Its home site is a designated storage slot at that coordinate. The $n$ columns are distinct. As in [Sec. G.2](#sec-g-2), use the public repetition isometry over all candidate home sites of each code position followed by the [loading tick](#cat). This encodes the state independently of the choices and leaves it at the selected sites before the first fault.

Each virtual layer has one job per gate, reset or idle, on disjoint sets of one or two squares as in [Sec. G.3](#sec-g-3). A job that runs will bring the inner labels of each operand into a short column segment inside its own square, correct and decode, perform the virtual operation, re-encode and return the labels. Only a two-wire virtual gate requires a switch. A job that does not run in the layer will be charged to the outer fault allowance.

Fix one full Pauli path of [Lemma 3](#lemma-3), padding the last virtual layer by identity faults beyond the stopping time. For analysis draw local proposals and test coins for every square and round, including rounds in which the square may already have been served. Also provide independent randomness for the scheduling lotteries. Lemma 3 preserves the law of these draws on the fixed path. The decisions made with their aid may depend on faults. We will neither condition on past success nor use the value of any logical datum.

<a id="sec-h-3"></a>

### H.3. What a single round measures

A round begins with the following constant-time preparation in every square of a pending job. An elementary edge joins two successive coordinates along one cyclic row or column. Provide separate networks for horizontal travel and vertical travel, each in two versions for the trip to the gate and the return trip. In every network prepare **two** independent copies of $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt 2$ on every elementary edge. Distinct copies, networks and edges have disjoint endpoint slots. There are a constant number per coordinate. All these operations take a bounded number of physical ticks by the folded-grid compilation. Preparation uses a fixed schedule, irrespective of which edges will be used.

**A physical vertex.** For each network at each coordinate reserve one $2\times2$ square of physical sites entirely within the tile. The two endpoint halves arriving from the preceding coordinate are at opposite corners. The two departing toward the next coordinate occupy the other corners. Every incoming choice is adjacent to every outgoing choice. These four-site squares for all networks and coordinates are disjoint. They can be used as the endpoint slots themselves. To create a pair between its prescribed slots use the bounded local SWAP approach and reversal of [Sec. F.2](#sec-f-2). All temporary positions are restored at the end of preparation, including the storage slots.

Use a two-wire instrument replacing its input by $|\Phi^+\rangle$ at the meeting of the endpoints, so the reset is included in that operation. Elsewhere the approach and reversal use only SWAPs. On the fixed Pauli path, each pair at the end of preparation is a Bell state and all pairs are in product with one another and with the stored data. A copy is defective when its state is orthogonal to $|\Phi^+\rangle$. A single Pauli occurrence can affect at most one copy. A storage label temporarily moved by SWAPs can suffer a local Pauli, counted as a waiting error below. The locations of the defective copies are independent of the home positions, since the preparation schedule treats every possible storage slot in the same way.

**Proposals.** In each pending square, before testing, choose a uniform start among all $D$ possibilities for a cyclic interval of $n$ consecutive rows and independently choose a uniform destination column. Use fresh independent choices in each square and round, independent also of home positions and test coins. The intersections of those rows with the column form the destination segment. Inner position $i$ travels along its home column to the $i$th destination row, then along that row to the destination column. Use increasing cyclic order and omit a segment when its ends coincide. The return uses the same undirected segments in separate networks. Distinct positions have distinct vertical lines and distinct horizontal lines. The two directions use separate slots at a crossing.

**The measurement tick.** After the last preparation fault, choose one of the two copies on each elementary edge of each network by an independent fair coin. Test the chosen copy by measuring both halves separately in the same uniformly random Pauli basis. This is the local Bell test of Pallister, Linden and Montanaro \[[35](#ref-35), Eq. (8)\]. The product of the signs should be $+1$ for $X$ and $Z$, and $-1$ for $Y$. Every other Bell state violates two of these three tests. Thus when either copy is defective the probability of a reported failure is at least $1/3$. A perfect pair never fails. The tests on distinct edges or networks use independent coins. Only the pass or fail indicators are used. On a fixed path these indicators are functions of the coins and the preparation faults. A passing test allows a defective retained copy. The stored labels play no role in the tests.

<a id="deferred-feedback"></a>

In the same parallel layer perform a Bell measurement at every interior vertex of each proposed straight segment using the two untested halves there. Their sites are fixed by the copy choices before the layer starts. The diagonal arrangement in the $2\times2$ square ensures adjacency for every choice. Distinct segments use separate lines or networks. Leave both ends of each segment unmeasured, including both halves at a turn. No operation touches a data label. If this is layer $t$, all remaining endpoints of both trips and the waiting data face fault slot $t$. Layer $t+1$ is the first that can use the outcomes.

Contracting two perfect Bell pairs against $\langle\Phi^+|$ on their middle halves leaves $|\Phi^+\rangle/2$ at the ends. Each other Bell outcome inserts a known Pauli because $(P\otimes I)|\Phi^+\rangle=(I\otimes P^{\mathsf T})|\Phi^+\rangle$. Projectors on disjoint middle halves commute, so this calculation applies to an entire segment at once. A defective input contributes at most a Pauli on the resulting pair. These are the identities behind entanglement swapping \[[61](#ref-61)\] and, with a data input, teleportation \[[62](#ref-62)\] with known corrections. The calculation also holds for inputs entangled with a reference. The controller uses all the observed byproducts. It does not know the additional Paulis caused by defects.

<a id="sec-h-4"></a>

### H.4. Qualifying a proposal and serving a job

Fix small constants $a_0,a_1,a_2>0$ with $a_0\ll a_1\ll a_2\ll\kappa$. All thresholds on integer counts are interpreted as inequalities against the displayed real bounds. Call a square eligible if it reports at most $a_0 D$ failed tests. A horizontal row is flagged if any horizontal network test fails on it. In an eligible square at least half the cyclic intervals of $n$ consecutive rows have at most $a_1 n$ flagged rows. Indeed each flagged row belongs to $n$ intervals, so the fraction excluded is at most $a_0/a_1$. Call an interval allowed if it has at most $a_1 n$ flagged rows. A square qualifies when it is eligible and its proposed interval is allowed. A job qualifies if all its squares do. All decisions use outcomes through the preceding tick. [Sec. H.5](#sec-h-5) gives the lottery among qualifying jobs.

Only accepted jobs join the straight segments at turns by local Bell measurements. Teleport the marked labels to the destination segment and, after processing, back to their homes. These operations need only constant-size tiles at homes, turns and destinations. If a straight segment is absent, use the remaining segment directly. If both are absent, move within the tile. The return pairs wait while the gate is executed. Apply teleportation corrections locally in a later tick or fold them into the next local gate. For a scratch reset, discard the marked inputs at home, prepare an encoded zero at the destination and use only the return pairs. A rejected job leaves its data at home. Its unused pairs are in product with the data and can be discarded. No decision to serve a job depends on its data.

On the destination segment perform the inner correction, decoding, virtual operation and re-encoding of [Sec. G.2](#sec-g-2). The $O(n^2)$ local elementary gates, including syndrome extraction with one reset meter, each take $O(n)$ ticks by SWAP routing along the segment and within its tiles. All internal routes stay on the segment up to the constant tile enlargement. Include storage for the arriving states, return pairs and meter in the fixed tile size. Use a fixed time

$$
 H=C_2 n^3
$$

per round with $C_2$ a sufficiently large integer. This accommodates preparation, the measurement tick and all local processing. Reserve $n^3$ distinct central ticks for virtual gates, padding jobs before and after their gate by idles as needed. Every tick, including this padding, has its fault slot.

**How many inner positions can the straight segments damage?** Call a column defective if either vertical network has any defective copy there, and define defective rows similarly for horizontal networks. For a given set of $m_0$ defective lines of one direction, the independent tests flag at least one edge on each such line with probability at least $1/3$ per line independently. The probability that fewer than $m_0/6$ lines are flagged is at most $\exp(-c m_0)$ by the binomial lower tail. Thus except with probability at most

<a id="eq-h4"></a>

$$
 e^{-c a_2 D}+D e^{-c a_2 n},
 \tag{H4}
$$

an eligible square has at most $a_2D$ defective columns and **every** allowed interval has at most $a_2 n$ defective rows. Indeed, if there are more than $a_2D$ defective columns, eligibility requires fewer than a sixth of them to be flagged since $a_0<a_2/6$. In any interval with more than $a_2n$ defective rows the analogous implication follows from $a_1<a_2/6$. Take a union bound over all $D$ intervals. This bounds the joint event of acceptance by a test and excessive defects without conditioning on the test result.

For any fixed defective set of at most $a_2D$ columns the number of home columns in it is a sum of independent indicators. The disjoint pools give total mean at most $2a_2n$. This calculation applies to the actual defective set since it depends only on the Pauli path and fixed preparations. Choose $a_2$ small enough that exceeding $\kappa n/16$ has probability at most $\exp(-c_\kappa n)$, with $a_2\le\kappa/16$. Together the defective columns and rows can then damage at most $\kappa n/8$ labels on each trip. Each line serves at most one inner position per direction of travel.

A prospective preparation starts with fresh Bell pairs. Its flags depend only on the test coins and the fixed Pauli path, irrespective of whether the job is actually pending. Take a union bound over at most $L$ rounds per square in one virtual layer. Since $D=O(L)$ and $D\gtrsim L^{1/2}$, choosing $K_1$ sufficiently large makes the probability of any violation of these route bounds at most $L^{-3}$ per square. Violations are independent across squares under the ideal coin law. The probability of more than $\delta M$ affected squares is at most $\exp[-c_\delta M\log L]$ for any fixed small $\delta>0$.

<a id="sec-h-5"></a>

### H.5. Capacity, rejected rounds and endpoint faults

Take $J_0=\lfloor\gamma L/H\rfloor$ complete rounds per layer. Thus $J_0 H\asymp L$. At the next tick after measurement, apply the following rule using the qualification reports. Stop accepting jobs once fewer than $3\delta M$ jobs remain. Otherwise, if at least $2\delta M$ pending jobs qualify, choose

$$
 v=\lceil 2M/J_0\rceil
$$

of them uniformly without replacement using fresh coins. With fewer candidates choose none. For large $L$, $v\le\delta M$. Assign the accepted jobs in balanced groups to the $n^3$ central gate ticks, using a fixed order of job labels. Since $J_0\asymp L/n^3$ and $M\asymp xL$, the peak is at most $\lceil v/n^3\rceil=O(x)$ on every realization. If a job remains unserved at the end of a layer, leave its data idle. For an unserved scratch reset, physically reset its marked sites to zero on the final tick of the layer. Reserve this tick in all squares by including it in the padding in $H$. A valid encoding is unnecessary on the skipped square.

**Enough successful rounds.** Analyze prospective flags and proposals in every square and round, even for jobs already served. They coincide with the actual ones whenever a job is pending. At most $Cb$ tests can fail per preparation round because each failure requires a defective pair and a Pauli occurrence affects at most one pair. By [(H3)](#eq-h3), choosing $C_0$ sufficiently large bounds the number of ineligible squares by

$$
 \frac{Cb}{a_0D}\le\frac{C'}{a_0} M\frac{D}{L}\le\delta M/2.
$$

**Conditioning for rejection.** Fix all prospective flags in this layer. The interval starts remain independent across squares and rounds. For each eligible square at most a fraction $a_0/a_1$ of starts fail the interval test by [Sec. H.4](#sec-h-4). Count every square, even if it may already have been served. Call a round bad if more than $\delta M/2$ eligible squares fail this test. For $a_0/a_1\le\delta/(4e)$ and $h=\lfloor\delta M/2\rfloor+1$, its conditional probability is at most

$$
 \binom Mh(a_0/a_1)^h\le 2^{-h}.
$$

These prospective bad rounds are conditionally independent. Thus the probability of at least $\lceil J_0/2\rceil$ bad rounds is at most

$$
 2^{J_0-h\lceil J_0/2\rceil}\le \exp(-c_\delta M J_0)
 \le \exp(-c'_\delta M\log L),
$$

since $J_0\asymp L/(\log L)^3$. In a round outside this bad set, at most $\delta M$ squares are disqualified. Each belongs to just one job, so whenever at least $3\delta M$ jobs remain pending, at least $2\delta M$ qualify and a full batch runs. Outside the tail there are at least $\lceil J_0/2\rceil$ such rounds. Their combined capacity is at least $M$, whence fewer than $3\delta M$ jobs can be left unserved. The count used no independence of the actual pending sets.

**Exposure from the measurement slot onward.** Let $B_{iu}$ be the prospective event that job $i$ qualifies in round $u$ and at least one Pauli occurrence hits the constant tile enlargement of its homes, turns or destination segment from the measurement slot through the end of the round. Use this whole interval independently of the central gate time. It covers both trips, local processing and waits, including exposed endpoints before selection. Measured interiors can be discarded immediately. We charge every such hit on a selected job as a failure.

A prescribed coordinate is included with probability at most $Cn/D^2$. To upper bound the joint event we can drop the qualification test.

- The home columns lie in disjoint pools. Each chosen column has probability at most $2n/D$ at a prescribed member of its pool, and the home row is uniform.
- At a turn the column has the same law and the corresponding destination row is uniform, independently of the homes.
- The destination column is uniform and each row belongs to the interval with probability $n/D$.

A fixed tile enlargement changes only the constant. Therefore, summing over all jobs and rounds of the layer,

<a id="eq-h5"></a>

$$
 \sum_{i,u}\Pr(B_{iu})\le \frac{Cn}{D^2}\, b J_0 H\le C' nM.
 \tag{H5}
$$

This sum alone would not give the required tail. The additional factor comes from the controller's choice among qualifying jobs.

<a id="lottery"></a>

**Conditioning for endpoint hits.** Fix **all** prospective local draws $\mathcal D$, leaving only the lotteries random. Prescribe a round for each of $h$ distinct jobs. Expose lotteries in time order. A round with no prescribed job contributes a factor of one. Conditional on the previous lotteries, suppose $j>0$ of the prescribed jobs are required in this round. If any is unavailable or no lottery takes place, success is impossible. Otherwise the uniform sample from $m'\ge2\delta M$ qualifying pending jobs includes all $j$ with probability

$$
 \frac{\binom{m'-j}{v-j}}{\binom{m'}v}
 =\prod_{r=0}^{j-1}\frac{v-r}{m'-r}
 \le\left(\frac{v}{2\delta M}\right)^j
$$

for $j\le v$, and with probability zero for $j>v$. The bound is uniform in the past. Multiplying in time order gives a bound with exponent $h$. Since the events $B_{iu}$ are fixed by $\mathcal D$, for the acceptance indicators $I_{iu}$ and distinct $i_j$ with arbitrary $u_j$ we obtain

$$
 \mathbb E\!\left[\prod_{j=1}^{h} I_{i_j u_j}\mathbf 1_{B_{i_j u_j}}
 \,\middle|\,\mathcal D\right]
 \le \left(\frac{v}{2\delta M}\right)^h
 \prod_{j=1}^{h}\mathbf 1_{B_{i_j u_j}}.
$$

Average over $\mathcal D$ now. The events $B_{i_j u_j}$ are independent across distinct jobs since their squares are disjoint. Write $Y=\sum_{i,u} I_{iu}\mathbf1_{B_{iu}}$ for the number of accepted jobs hit from the measurement slot onward. Each job wins at most once, so $Y\ge h$ requires $h$ distinct jobs. Sum over ordered choices of these jobs and their rounds and divide by $h!$. Dropping the distinctness constraint in the resulting sum of nonnegative products only increases it. For $h=\lfloor\delta M\rfloor+1$, [(H5)](#eq-h5) gives

<a id="eq-h6"></a>

$$
 \begin{aligned}
 \Pr(Y\ge h)
 &\le\frac1{h!}\left(\frac{v}{2\delta M}\sum_{i,u}\Pr(B_{iu})\right)^h\\
 &\le \left(\frac{C_\delta nH}{L}\right)^h
 \le e^{-c_\delta M\log L}.
 \end{aligned}\tag{H6}
$$

Here $v/M=O(H/L)$, $h!\ge(h/e)^h$ and $nH=O((\log L)^4)$. The rejection estimate fixed only the flags to preserve randomness in the proposals. The endpoint estimate fixed even the proposals and used a lottery bound uniform in them. Conditioning first on the winners could bias their locations.

<a id="sec-h-6"></a>

### H.6. Returning to the outer memory

**Waiting errors.** Over two adjacent layers, including loading at the first layer, mark every home coordinate in the fixed tile enlargement of a fault. A waiting label can temporarily move within this enlargement during a preparation, but it is restored after the approach and reversal. The deterministic list has at most $Cb(2J_0H+1)$ coordinates with multiplicity. The independent home choices have hit indicators with total mean at most $C'\gamma Mn$. Thus the probability that more than $\delta M$ squares suffer hits on more than $\kappa n/4$ distinct chosen home positions is at most $\exp(-c_\delta Mn)$ by the argument of [Sec. G.3](#sec-g-3), taking $\gamma$ small enough. Use the same estimate for the last wait.

**Boundaries.** Declare a job failed for this count if it was skipped, if either operand violated the segment bounds in [Sec. H.4](#sec-h-4), or if its accepted round incurred a hit as defined in [Sec. H.5](#sec-h-5). Outside the indicated tails there are at most $5\delta M$ such jobs per layer. A job with no such failure produces a fresh encoding up to a return Pauli of weight at most $\kappa n/8$ on each operand, even if its input was uncorrectable. This follows from the unconditional resets and re-encoding in [Sec. G.2](#sec-g-2). The return trip is through its own stored Bell pairs. Each damaged segment can affect only its one assigned label on this trip. On an incoming trip at most $\kappa n/8$ additional positions are damaged before inner correction.

In the outer simulation declare exceptional the failed jobs, the jobs touching a square with excessive waiting errors and the jobs touching an operand of a failed job from the preceding layer. At the first layer this last condition is vacuous. Even after a skipped job the wait assigned to the *following* service consists only of faults since the skipped layer boundary. Earlier damage is included in the skipped job’s arbitrary output. A nonexceptional operand has at most

$$
 \kappa n/8+\kappa n/4+\kappa n/8\le\kappa n
$$

errors at inner correction, counting the preceding return, the wait and the new outward trip. Its logical action is therefore exact. In applying [Sec. G.4](#sec-g-4) assign a successful return Pauli to the start of the next wait. This is a factorization of the channel on the fixed path. For an accepted job, endpoint hits from the measurement slot through the end of its service round are already counted in [(H6)](#eq-h6). Unused pairs in a rejected round are discarded. Hits on the waiting data in that round are covered by the waiting estimate. For a Bell pair with a Pauli defect the corrected teleportation channel is a fixed Pauli independent of its measurement outcome, as shown in [Sec. H.3](#sec-h-3). Hence the idealized layer boundary has clean auxiliary factors outside the failed jobs. The physical protocol leaves these Paulis in place until the next correction.

For an exceptional job, including one that is skipped, represent the actual channel by the ideal virtual gate followed by arbitrary noise on its operands and auxiliary factors exactly as in [Sec. G.4](#sec-g-4). An exceptional reset still discards the old inputs. For a served reset one can discard the home inputs outright, prepare a fresh encoding in the destination segment and use only the return pairs. For a skipped reset one uses the physical reset at the end of the layer. For a fixed path and private tape, the sign products in the Bell tests are deterministic even though the individual outcomes are random. The flags and scheduling decisions are independent of the data. Once the lotteries are fixed, disjoint jobs can be reordered as in [Sec. G.4](#sec-g-4). Teleportation outcomes only prescribe local byproducts. They never affect the lottery. The number of exceptional jobs is at most $5\delta M+\delta M+10\delta M$. Thus at most $32\delta M$ virtual wires are affected.

**Stopping between measurement and selection.** If the run ends at slot $t$ immediately after the parallel measurements, the proposals, flags and Bell outcomes are recorded but the lottery is still pending. The ideal terminal decoder removes the masks, applies the ordinary qualification rule, conducts the lottery using the private tape and completes the layer without further faults. The hits in slot $t$ itself remain in $B_{iu}$ for accepted jobs and in the waiting estimate for the others. Thus this completion implements exactly the extension by identity faults used in the counting argument. No measurement is inverted and no job is selected on the basis of a hidden fault location.

At any other interruption use the same rule, resuming the unfinished operations from the available record. Complete only the interrupted layer. A final ideal correction and decoding in each square accounts for the last return Pauli and wait. As in [Sec. G.4](#sec-g-4) combine its exceptions with those at the last virtual boundary. The union involves at most $64\delta M$ wires, so choose $64\delta<c_{\rm out}$. Only the original $T$ ticks are exposed. This recovery uses the same instructions on good and bad histories.

To fix constants, choose $\delta$ and then $a_2,a_1,a_0$ sufficiently small for the preceding bounds. Choose $\gamma$ small for the waiting estimate, $C_0$ large for eligibility and $K_1$ large for [(H4)](#eq-h4) and the union over rounds. A sufficiently large lower cutoff on $L$ then gives $J_0H\asymp L$, $v\le\delta M$ and the last inequality of [(H6)](#eq-h6). All constants are absolute.

Sum the four tails (route defects, rejected rounds, endpoint hits and waits) over $O(1+T/L)$ virtual layers on the same fixed Pauli path. The outer memory is exact on every good draw. Averaging the nonnegative failure bound over the paths of Lemma 3 and using convexity of half diamond distance proves [(H2)](#eq-h2). $\square$

The test coins need only preserve the joint law of the flags on each fixed Pauli path. The [finite private tape construction in Sec. E.10](#private-bits) gives the full protocol, including its exact masks, with $O(Tb\log(eL))$ independent fair bits.

## References

<a id="ref-1"></a>

**[1]** P. W. Shor, [Scheme for reducing decoherence in quantum computer memory](https://doi.org/10.1103/PhysRevA.52.R2493), Phys. Rev. A **52**, R2493–R2496 (1995).

<a id="ref-2"></a>

**[2]** E. Dennis, A. Kitaev, A. Landahl, and J. Preskill, [Topological quantum memory](https://doi.org/10.1063/1.1499754), J. Math. Phys. **43**, 4452–4505 (2002).

<a id="ref-3"></a>

**[3]** S. Bravyi, D. Poulin, and B. Terhal, [Tradeoffs for reliable quantum information storage in 2D systems](https://doi.org/10.1103/PhysRevLett.104.050503), Phys. Rev. Lett. **104**, 050503 (2010), [arXiv:0909.5200v1](https://arxiv.org/abs/0909.5200v1).

<a id="ref-4"></a>

**[4]** S. Dai and R. Li, [Locality vs quantum codes](https://doi.org/10.1145/3717823.3718113), in *Proceedings of the 57th Annual ACM Symposium on Theory of Computing* (ACM, 2025), pp. 677–688, [arXiv:2409.15203v1](https://arxiv.org/abs/2409.15203v1).

<a id="ref-5"></a>

**[5]** N. Delfosse, M. E. Beverland, and M. A. Tremblay, Bounds on stabilizer measurement circuits and obstructions to local implementations of quantum LDPC codes, [arXiv:2109.14599v1](https://arxiv.org/abs/2109.14599v1) (2021).

<a id="ref-6"></a>

**[6]** N. Baspin, O. Fawzi, and A. Shayeghi, A lower bound on the overhead of quantum error correction in low dimensions, [arXiv:2302.04317v1](https://arxiv.org/abs/2302.04317v1) (2023).

<a id="ref-7"></a>

**[7]** M. A. Tremblay, N. Delfosse, and M. E. Beverland, [Constant-overhead quantum error correction with thin planar connectivity](https://doi.org/10.1103/PhysRevLett.129.050504), Phys. Rev. Lett. **129**, 050504 (2022).

<a id="ref-8"></a>

**[8]** S. H. Choe and R. König, [How to fault-tolerantly realize any quantum circuit with local operations](https://doi.org/10.1103/PRXQuantum.6.010357), PRX Quantum **6**, 010357 (2025).

<a id="ref-9"></a>

**[9]** O. Fawzi, A. Grospellier, and A. Leverrier, [Constant overhead quantum fault tolerance with quantum expander codes](https://doi.org/10.1145/3434163), Commun. ACM **64**, 106–114 (2021).

<a id="ref-10"></a>

**[10]** P. Panteleev and G. Kalachev, [Asymptotically good quantum and locally testable classical LDPC codes](https://doi.org/10.1145/3519935.3520017), in *Proceedings of the 54th Annual ACM SIGACT Symposium on Theory of Computing* (ACM, 2022), pp. 375–388.

<a id="ref-11"></a>

**[11]** A. Leverrier and G. Zémor, [Quantum Tanner codes](https://doi.org/10.1109/FOCS54457.2022.00117), in *2022 IEEE 63rd Annual Symposium on Foundations of Computer Science* (IEEE, 2022), pp. 872–883, [arXiv:2202.13641v3](https://arxiv.org/abs/2202.13641v3).

<a id="ref-12"></a>

**[12]** I. Dinur, M.-H. Hsieh, T.-C. Lin, and T. Vidick, [Good quantum LDPC codes with linear time decoders](https://doi.org/10.1145/3564246.3585101), in *Proceedings of the 55th Annual ACM Symposium on Theory of Computing* (ACM, 2023), pp. 905–918, [arXiv:2206.07750v1](https://arxiv.org/abs/2206.07750v1).

<a id="ref-13"></a>

**[13]** S. Bravyi, A. W. Cross, J. M. Gambetta, D. Maslov, P. Rall, and T. J. Yoder, [High-threshold and low-overhead fault-tolerant quantum memory](https://doi.org/10.1038/s41586-024-07107-7), Nature **627**, 778–782 (2024).

<a id="ref-14"></a>

**[14]** D. Aharonov and M. Ben-Or, [Fault-tolerant quantum computation with constant error rate](https://doi.org/10.1137/S0097539799359385), SIAM J. Comput. **38**, 1207–1282 (2008).

<a id="ref-15"></a>

**[15]** D. Aharonov, A. Kitaev, and J. Preskill, [Fault-tolerant quantum computation with long-range correlated noise](https://doi.org/10.1103/PhysRevLett.96.050504), Phys. Rev. Lett. **96**, 050504 (2006).

<a id="ref-16"></a>

**[16]** M. Christandl, O. Fawzi, and A. Goswami, [Fault-tolerant quantum computation with constant overhead for general noise](https://doi.org/10.1103/k4cm-pp9p), PRX Quantum **6**, 040334 (2025).

<a id="ref-17"></a>

**[17]** C. Gidney and T. Bergamaschi, A constant rate quantum computer on a line, [arXiv:2502.16132v1](https://arxiv.org/abs/2502.16132v1) (2025).

<a id="ref-18"></a>

**[18]** N. P. Breuckmann, L. Golowich, and U. Vazirani, Fault-tolerant quantum computation with adversarial errors, [arXiv:2608.16857v2](https://arxiv.org/abs/2608.16857v2) (2026).

<a id="ref-19"></a>

**[19]** Q. Zhang and W. Liu, [Optimal adversarial fault tolerance on a square grid with fixed links](https://doi.org/10.5281/zenodo.25131620), Zenodo preprint **25131620** (2026), [manuscript at commit `89ebd16`](https://github.com/wildfew/fixed-link-qec/blob/89ebd1676010490349f0cbc1dca97f65a8fa54f8/Manuscript.md).

<a id="ref-20"></a>

**[20]** D. Leung and G. Smith, [Communicating over adversarial quantum channels using quantum list codes](https://doi.org/10.1109/TIT.2007.913433), IEEE Trans. Inf. Theory **54**, 883–887 (2008), [arXiv:quant-ph/0605086v2](https://arxiv.org/abs/quant-ph/0605086v2).

<a id="ref-21"></a>

**[21]** H. Barnum, C. Crépeau, D. Gottesman, A. Smith, and A. Tapp, [Authentication of quantum messages](https://doi.org/10.1109/SFCS.2002.1181969), in *Proceedings of the 43rd Annual IEEE Symposium on Foundations of Computer Science* (IEEE, 2002), pp. 449–458.

<a id="ref-22"></a>

**[22]** A. Broadbent, G. Gutoski, and D. Stebila, [Quantum one-time programs](https://doi.org/10.1007/978-3-642-40084-1_20), in *Advances in Cryptology – CRYPTO 2013*, Lecture Notes in Computer Science **8043** (Springer, 2013), pp. 344–360, [arXiv:1211.1080v1](https://arxiv.org/abs/1211.1080v1).

<a id="ref-23"></a>

**[23]** A. Broadbent and E. Wainewright, [Efficient simulation for quantum message authentication](https://doi.org/10.1007/978-3-319-49175-2_4), in *Information Theoretic Security – ICITS 2016*, Lecture Notes in Computer Science **10015** (Springer, 2016), pp. 72–91, [arXiv:1607.03075v1](https://arxiv.org/abs/1607.03075v1).

<a id="ref-24"></a>

**[24]** Z. Liu, Y. Xiao, and Z. Cai, Non-Markovian noise suppression simplified through channel representation, [arXiv:2412.11220v2](https://arxiv.org/abs/2412.11220v2) (2026).

<a id="ref-25"></a>

**[25]** J. F. Kam, A. Southwell, S. Gicev, M. Usman, and K. Modi, Spatiotemporal Pauli processes: Quantum combs for modeling correlated noise in quantum error correction, [arXiv:2603.05474v3](https://arxiv.org/abs/2603.05474v3) (2026).

<a id="ref-26"></a>

**[26]** K. Bharti, T. Haug, and A. Tanggara, Fault-tolerant quantum computation cannot be achieved with constant spacetime overhead, [arXiv:2608.26272v1](https://arxiv.org/abs/2608.26272v1) (2026).

<a id="ref-27"></a>

**[27]** K. Bharti, T. Haug, D. Khu, and A. Tanggara, Single-shot error correction at optimal spacetime cost, [arXiv:2610.03684v1](https://arxiv.org/abs/2610.03684v1) (2026).

<a id="ref-28"></a>

**[28]** B. M. Terhal and P. Horodecki, [Schmidt number for density matrices](https://doi.org/10.1103/PhysRevA.61.040301), Phys. Rev. A **61**, 040301(R) (2000), [arXiv:quant-ph/9911117v4](https://arxiv.org/abs/quant-ph/9911117v4).

<a id="ref-29"></a>

**[29]** H. Bombín, [Single-shot fault-tolerant quantum error correction](https://doi.org/10.1103/PhysRevX.5.031043), Phys. Rev. X **5**, 031043 (2015).

<a id="ref-30"></a>

**[30]** E. T. Campbell, [A theory of single-shot error correction for adversarial noise](https://doi.org/10.1088/2058-9565/aafc8f), Quantum Sci. Technol. **4**, 025006 (2019).

<a id="ref-31"></a>

**[31]** S. Gu, E. Tang, L. Caha, S. H. Choe, Z. He, and A. Kubica, [Single-shot decoding of good quantum LDPC codes](https://doi.org/10.1007/s00220-024-04951-6), Commun. Math. Phys. **405**, 85 (2024), [arXiv:2306.12470v2](https://arxiv.org/abs/2306.12470v2).

<a id="ref-32"></a>

**[32]** A. Ambainis, M. Mosca, A. Tapp, and R. de Wolf, [Private quantum channels](https://doi.org/10.1109/SFCS.2000.892142), in *Proceedings of the 41st Annual Symposium on Foundations of Computer Science* (IEEE, 2000), pp. 547–553.

<a id="ref-33"></a>

**[33]** M. Christandl and S. Wehner, [Quantum anonymous transmissions](https://doi.org/10.1007/11593447_12), in *Advances in Cryptology – ASIACRYPT 2005*, Lecture Notes in Computer Science **3788** (Springer, 2005), pp. 217–235, [arXiv:quant-ph/0409201v2](https://arxiv.org/abs/quant-ph/0409201v2).

<a id="ref-34"></a>

**[34]** Q. Zhang and W. Liu, [Verification code for *Optimal long-range link counts for quantum memories with secret matchings*](https://github.com/wildfew/quantum-memory-links/blob/6327f5b3f7b8167318cada4b6313c83c620270e5/code/README.md), GitHub, commit `6327f5b` (2026).

<a id="ref-35"></a>

**[35]** S. Pallister, N. Linden, and A. Montanaro, [Optimal verification of entangled states with local measurements](https://doi.org/10.1103/PhysRevLett.120.170502), Phys. Rev. Lett. **120**, 170502 (2018), [arXiv:1709.03353v3](https://arxiv.org/abs/1709.03353v3).

<a id="ref-36"></a>

**[36]** D. Devulapalli, E. Schoute, A. Bapat, A. M. Childs, and A. V. Gorshkov, [Quantum routing with teleportation](https://doi.org/10.1103/PhysRevResearch.6.033313), Phys. Rev. Res. **6**, 033313 (2024), [arXiv:2204.04185v2](https://arxiv.org/abs/2204.04185v2).

<a id="ref-37"></a>

**[37]** M. Pant, H. Krovi, D. Towsley, L. Tassiulas, L. Jiang, P. Basu, D. Englund, and S. Guha, [Routing entanglement in the quantum internet](https://doi.org/10.1038/s41534-019-0139-x), npj Quantum Inf. **5**, 25 (2019), [arXiv:1708.07142v2](https://arxiv.org/abs/1708.07142v2).

<a id="ref-38"></a>

**[38]** D. Harley and R. König, Fault-tolerant one-shot entanglement generation with constant-sized quantum devices in the plane, [arXiv:2604.05870v1](https://arxiv.org/abs/2604.05870v1) (2026).

<a id="ref-39"></a>

**[39]** T. Götte, V. Ravindran Vijayalakshmi, and C. Scheideler, [Always be two steps ahead of your enemy](https://doi.org/10.1109/IPDPS.2019.00114), in *2019 IEEE International Parallel and Distributed Processing Symposium* (IEEE, 2019), pp. 1073–1082, [arXiv:1810.07077v2](https://arxiv.org/abs/1810.07077v2).

<a id="ref-40"></a>

**[40]** D. Bluvstein *et al.*, [Logical quantum processor based on reconfigurable atom arrays](https://doi.org/10.1038/s41586-023-06927-3), Nature **626**, 58–65 (2024).

<a id="ref-41"></a>

**[41]** C. Chamberland, P. Iyer, and D. Poulin, [Fault-tolerant quantum computing in the Pauli or Clifford frame with slow error diagnostics](https://doi.org/10.22331/q-2018-01-04-43), Quantum **2**, 43 (2018).

<a id="ref-42"></a>

**[42]** Z. Cai and S. C. Benjamin, [Constructing smaller Pauli twirling sets for arbitrary error channels](https://doi.org/10.1038/s41598-019-46722-7), Sci. Rep. **9**, 11281 (2019), [arXiv:1807.04973v3](https://arxiv.org/abs/1807.04973v3).

<a id="ref-43"></a>

**[43]** M. Rötteler and P. Wocjan, [Equivalence of decoupling schemes and orthogonal arrays](https://doi.org/10.1109/TIT.2006.880059), IEEE Trans. Inf. Theory **52**, 4171–4181 (2006), [arXiv:quant-ph/0409135v1](https://arxiv.org/abs/quant-ph/0409135v1).

<a id="ref-44"></a>

**[44]** D. Gavinsky and P. Pudlák, [On the joint entropy of $d$-wise-independent variables](https://doi.org/10.14712/1213-7243.2015.169), Comment. Math. Univ. Carolin. **57**, 333–343 (2016), [arXiv:1503.08154v4](https://arxiv.org/abs/1503.08154v4).

<a id="ref-45"></a>

**[45]** A. Leverrier and G. Zémor, [Decoding quantum Tanner codes](https://doi.org/10.1109/TIT.2023.3267945), IEEE Trans. Inf. Theory **69**, 5100–5115 (2023), [arXiv:2208.05537v3](https://arxiv.org/abs/2208.05537v3).

<a id="ref-46"></a>

**[46]** A. Lubotzky, B. Samuels, and U. Vishne, [Explicit constructions of Ramanujan complexes of type $\widetilde{A}_{d}$](https://doi.org/10.1016/j.ejc.2004.06.007), Eur. J. Combin. **26**, 965–993 (2005), [arXiv:math/0406217v2](https://arxiv.org/abs/math/0406217v2).

<a id="ref-47"></a>

**[47]** A. R. Calderbank and P. W. Shor, [Good quantum error-correcting codes exist](https://doi.org/10.1103/PhysRevA.54.1098), Phys. Rev. A **54**, 1098–1105 (1996).

<a id="ref-48"></a>

**[48]** A. Steane, [Multiple-particle interference and quantum error correction](https://doi.org/10.1098/rspa.1996.0136), Proc. R. Soc. London A **452**, 2551–2577 (1996).

<a id="ref-49"></a>

**[49]** A. Lubotzky, B. Samuels, and U. Vishne, [Ramanujan complexes of type $\widetilde{A}_{d}$](https://doi.org/10.1007/BF02772543), Isr. J. Math. **149**, 267–299 (2005), [arXiv:math/0406208v2](https://arxiv.org/abs/math/0406208v2).

<a id="ref-50"></a>

**[50]** A. I. Badulescu and P. Roche, [Global Jacquet–Langlands correspondence for division algebras in characteristic $p$](https://doi.org/10.1093/imrn/rnw094), Int. Math. Res. Not. **2017**, 2172–2206 (2017), [arXiv:1302.5289v2](https://arxiv.org/abs/1302.5289v2).

<a id="ref-51"></a>

**[51]** A. Barenco, C. H. Bennett, R. Cleve, D. P. DiVincenzo, N. Margolus, P. Shor, T. Sleator, J. A. Smolin, and H. Weinfurter, [Elementary gates for quantum computation](https://doi.org/10.1103/PhysRevA.52.3457), Phys. Rev. A **52**, 3457–3467 (1995), [arXiv:quant-ph/9503016v1](https://arxiv.org/abs/quant-ph/9503016v1).

<a id="ref-52"></a>

**[52]** P. Selinger, [Quantum circuits of $T$-depth one](https://doi.org/10.1103/PhysRevA.87.042302), Phys. Rev. A **87**, 042302 (2013), [arXiv:1210.0974v2](https://arxiv.org/abs/1210.0974v2).

<a id="ref-53"></a>

**[53]** C. H. Bennett, [Logical reversibility of computation](https://doi.org/10.1147/rd.176.0525), IBM J. Res. Dev. **17**, 525–532 (1973).

<a id="ref-54"></a>

**[54]** E. Knill and R. Laflamme, [Theory of quantum error-correcting codes](https://doi.org/10.1103/PhysRevA.55.900), Phys. Rev. A **55**, 900–911 (1997).

<a id="ref-55"></a>

**[55]** N. Alon, F. R. K. Chung, and R. L. Graham, [Routing permutations on graphs via matchings](https://doi.org/10.1137/S0895480192236628), SIAM J. Discrete Math. **7**, 513–530 (1994), [full text](https://fanchung.ucsd.edu/wp/route.pdf#page=7).

<a id="ref-56"></a>

**[56]** A. M. Childs, E. Schoute, and C. M. Unsal, [Circuit transformations for quantum architectures](https://doi.org/10.4230/LIPIcs.TQC.2019.3), in *14th Conference on the Theory of Quantum Computation, Communication and Cryptography*, LIPIcs **135** (Schloss Dagstuhl, 2019), pp. 3:1–3:24.

<a id="ref-57"></a>

**[57]** R. Beals, S. Brierley, O. Gray, A. W. Harrow, S. Kutin, N. Linden, D. J. Shepherd, and M. Stather, [Efficient distributed quantum computing](https://doi.org/10.1098/rspa.2012.0686), Proc. R. Soc. A **469**, 20120686 (2013).

<a id="ref-58"></a>

**[58]** P. Hall, [On representatives of subsets](https://doi.org/10.1112/jlms/s1-10.37.26), J. London Math. Soc. **10**, 26–30 (1935).

<a id="ref-59"></a>

**[59]** D. Gottesman and I. L. Chuang, [Demonstrating the viability of universal quantum computation using teleportation and single-qubit operations](https://doi.org/10.1038/46503), Nature **402**, 390–393 (1999).

<a id="ref-60"></a>

**[60]** D. Gottesman, [Stabilizer codes and quantum error correction](https://doi.org/10.7907/rzr7-dt72), Ph.D. thesis, California Institute of Technology (1997), [arXiv:quant-ph/9705052v1](https://arxiv.org/abs/quant-ph/9705052v1).

<a id="ref-61"></a>

**[61]** M. Żukowski, A. Zeilinger, M. A. Horne, and A. K. Ekert, [“Event-ready-detectors” Bell experiment via entanglement swapping](https://doi.org/10.1103/PhysRevLett.71.4287), Phys. Rev. Lett. **71**, 4287–4290 (1993).

<a id="ref-62"></a>

**[62]** C. H. Bennett, G. Brassard, C. Crépeau, R. Jozsa, A. Peres, and W. K. Wootters, [Teleporting an unknown quantum state via dual classical and Einstein-Podolsky-Rosen channels](https://doi.org/10.1103/PhysRevLett.70.1895), Phys. Rev. Lett. **70**, 1895–1899 (1993).
