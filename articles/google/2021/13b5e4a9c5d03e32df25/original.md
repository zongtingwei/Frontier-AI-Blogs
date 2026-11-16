# Simulations of Quantum Circuits with Approximate Noise using qsim and Cirq

Source: https://arxiv.org/pdf/2111.02396

## Page 1

Simulations of Quantum Circuits with Approximate Noise
                                                                    using qsim and Cirq
                                                      Sergei V. Isakov,1 Dvir Kafri,1 Orion Martin,1 Catherine Vollgraff Heidweiller,1
                                                    Wojciech Mruczkiewicz,1 Matthew P. Harrigan,1 Nicholas C. Rubin,1 Ross Thomson,1
                                                    Michael Broughton,1 Kevin Kissell,1 Evan Peters,2 Erik Gustafson,2 Andy C. Y. Li,2
                                                      Henry Lamm,2 Gabriel Perdue,2 Alan K. Ho,1 Doug Strain,1 and Sergio Boixo1
                                                                                                1
                                                                                                 Google
                                                                              2
                                                                                  Fermi National Accelerator Laboratory
                                                                                      (Dated: November 4th, 2021)




arXiv:2111.02396v1 [quant-ph] 3 Nov 2021
                                                     We introduce multinode quantum trajectory simulations with qsim, an open source high perfor-
                                                  mance simulator of quantum circuits. qsim can be used as a backend of Cirq, a Python software
                                                  library for writing quantum circuits. We present a novel delayed inner product algorithm for quan-
                                                  tum trajectories which can result in an order of magnitude speedup for low noise simulation. We
                                                  also provide tools to use this framework in Google Cloud Platform, with high performance virtual
                                                  machines in a single mode or multinode setting. Multinode configurations are well suited to simu-
                                                  late noisy quantum circuits with quantum trajectories. Finally, we introduce an approximate noise
                                                  model for Google’s experimental quantum computing platform and compare the results of noisy
                                                  simulations with experiments for several quantum algorithms on Google’s Quantum Computing
                                                  Service.


                                                                Contents                                  C. Examples: simulating experiments on
                                                                                                             GCP with approximate noise                 10
                                                                                                             1. Fermi-Hubbard interacting dynamics      11
                                            I. Introduction                                     1            2. QAOA                                    11
                                                                                                             3. Non-interacting fermion dynamics        11
                                           II. Cirq: a programming framework for
                                               quantum circuits                                 2     VI. Closing remarks                               12

                                           III. qsim: a quantum circuit simulator               2         References                                    12
                                                A. Matrix-vector multiplication                 3
                                                B. Gate fusion                                  3
                                                C. SIMD implementation                          3                         I.   Introduction
                                                D. GPU implementation                           4
                                                E. Quantum trajectories in qsim                 4        Classical software which simulates quantum cir-
                                                F. Main qsim runtime factors                    5     cuits with an approximate noise model of quantum
                                                                                                      hardware enables the study of NISQ quantum algo-
                                           IV. Simulating quantum circuits on the Google              rithms and applications discovery. qsim [1, 2] was
                                               Cloud Platform                                   5     recently launched to allow users of Google Quantum
                                               A. Choosing hardware                             5     AI open source ecosystem of software tools to sim-
                                               B. Simulation on a high memory CPU               6     ulate quantum circuits more efficiently on classical
                                               C. Multinode simulation                          7     processors. These software tools include Cirq [3],
                                               D. A multinode example: Z2 gauge theory                a quantum programming framework, ReCirq [4], a
                                                  quantum circuits                              7     repository of research examples, and application-
                                                                                                      specific libraries such as OpenFermion [5] for quan-
                                           V. Approximate noise simulation                      9     tum chemistry and TensorFlow Quantum [6] for
                                              A. Main QCS error measurements                    9     quantum machine learning. New features have been
                                                 1. Qubit decay and dephasing                   9     added to qsim and Cirq to make quantum circuit
                                                 2. Parallel readout errors                     9     simulations more performant and intuitive, and to
                                                 3. Isolated one-qubit gate RB error            9     make noise simulations more sophisticated.
                                                 4. Two-qubit gate parallel XEB error           9        In this paper, we describe the theory and soft-
                                              B. Approximate noise model                       10     ware routines which underpin qsim’s performance.
                                                 1. Decay and dephasing errors                 10     We outline qsim implementations and workflows for
                                                 2. fSim gate coherent errors                  10     various classical processor types and setups, includ-
                                                 3. Depolarizing errors                        10     ing single and multinode CPU and GPU setups. Fi-

## Page 2

2

nally, we describe a generic noise model which ap-             An individual noise event can be added as a cirq
proximates Google’s Quantum Computing Service                .Channel with corresponding noise parameters to the
(QCS).                                                       Cirq circuit (in the cirq.Circuit argument). Call-
                                                             ing the cirq.kraus protocol on a channel returns the
                                                             Kraus operators corresponding to that channel. All
    II.   Cirq: a programming framework for                  channels are subclasses of cirq.Gate. As such, they
                   quantum circuits                          can act on qubits and be used in circuits in the same
                                                             manner as gates.
                                                                Cirq has multiple common noise channel op-
   Cirq [3] is a Python software library for writing,
                                                             tions built in, such as the depolarizing chan-
manipulating, optimizing and running quantum cir-
                                                             nel cirq.depolarize, the phase damping channel
cuits on quantum computers and quantum simula-
                                                             cirq.phase_damp and the bit flip channel cirq.
tors. Cirq can be used with experimental quan-
                                                             bit_flip.     Channels can be controlled by ap-
tum processors, such as Google’s Quantum Com-
                                                             pending .controlled.       Custom channels can be
puting Service, Alpine, Pasqal, Rigetti and IonQ.
                                                             defined using MixedUnitaryChannel or KrausChannel.
It comes with built-in Python simulators for testing
                                                             MixedUnitaryChannel takes a list of (probability, uni-
small circuits, and supports high performance sim-
                                                             tary) tuples and uses it to define the _mixture_
ulators, such as Qulacs [7] and quimb [8]. Cirq has
                                                             method. KrausChannel takes a list of Kraus opera-
also been integrated with other software libraries,
                                                             tors and uses it to define the _kraus_ method. A
such as QC Ware Forge, Xanadu Pennylane [9], Za-
                                                             measurement key can be used as a parameter in a
pata Orquestra, Sandia National Lab pyGSTi [10],
                                                             custom noise channel. This key will be used to store
CQC t|ket> [11] and Quantum Benchmark True-
                                                             the index of the selected unitary or Kraus operator
Q [12]. Cirq is part of Google Quantum AI open
                                                             in the measurement results.
source ecosystem, which includes ReCirq [4], Open-
                                                                Noise that affects an entire circuit can be de-
Fermion [5] and TensorFlow Quantum [6]. In this
                                                             scribed with the cirq.NoiseModel type. Objects of this
paper, we will focus on the use of Cirq to simulate
                                                             type must define one of three methods to describe
approximate experimental noise with qsim [1, 2].
                                                             how to convert a “clean” circuit into a “noisy” cir-
   A Qubit in Cirq is an abstract object that has an
                                                             cuit: (1) noisy_operation, which mutates each opera-
identifier. The actual state of a qubit or qubits is
                                                             tion independently, (2) noisy_moment, which mutates
maintained in a quantum processor or a simulator.
                                                             each set of simultaneous operations, or “moment”,
A Gate in Cirq is an effect that can be applied to a
                                                             as a group, or (3) noisy_moments, which mutates the
collection of qubits. A Gate can be a unitary gate or a
                                                             entire circuit at once. A simple version of this is pro-
quantum channel. Quantum channels can represent
                                                             vided in cirq.ConstantQubitNoiseModel, which applies
noise, such as amplitude or phase damping channels.
                                                             a specified gate or channel to every qubit in the cir-
   The primary representation of quantum programs            cuit at the start of each moment. For more complex
in Cirq is the Circuit class. A Circuit is a collection of   behavior, users can implement their own NoiseModel
Moments. Each Moment is a collection of Operations that
                                                             type.
all act during the same time slice, but in different            Once constructed, a NoiseModel can be applied to
qubits. An Operation in Cirq is a Gate that has been         a circuit using the Circuit.with_noise method. This
applied to qubits.                                           generates a “noisy” version of the original circuit,
import cirq                                                  which can then be simulated with qsim or one of the
                                                             builtin Cirq simulators.
q0 , q1 , q2 = cirq . LineQubit . range (3)

moment0 = cirq . Moment ([
    cirq . CZ ( q0 , q1 ) , cirq . X ( q2 )                      III.   qsim: a quantum circuit simulator
])
moment1 = cirq . Moment ([ cirq . CZ ( q1 , q2 ) ])
circuit = cirq . Circuit (( moment0 , moment1 ) )               qsim is a full state vector quantum circuit simula-
                                                             tor: it computes all the 2n amplitudes of the state-
   Cirq also includes tools to transform circuits, in-       vector, where n is the number of qubits. Essentially,
cluding adding quantum channels after unitary gates          in order to apply gates or operators to the state vec-
in a circuit to simulate noisy experimental quan-            tor, the simulator performs matrix-vector multipli-
tum processors. Noise can be added to a Cirq cir-            cations repeatedly. We use single precision arith-
cuit before constructing a simulator object and sim-         metic and gate fusion [13, 14] to speed up the simu-
ulating the circuit. There are two procedures for            lation. In addition, we use SIMD (single instruc-
adding noise to a Cirq circuit: adding individual            tion/multiple data) instructions for vectorization
noise events, or defining a global noise model.              and OpenMP for multi-threading on CPUs. Three

## Page 3

3

SIMD versions are available: SSE, AVX2/FMA, and           time. Essentially, this works as follows. All the re-
AVX512. We also have a GPU implementation using           sulting gates from the first step are unmarked. The
CUDA.                                                     unmarked gates are picked for processing in increas-
                                                          ing time order. The first unmarked gate is picked
                                                          and marked. The nearest (unmarked) neighbors (the
        A.   Matrix-vector multiplication                 gates that share qubits with the picked gate) forth in
                                                          time and the next nearest unmarked neighbors back
   For a q-qubit gate and an n-qubit state vector,        in time (if they do not have unmarked neighbors
the full matrix-vector multiplication can be block        further back in time) are added while the resulting
diagonalized into 2n−q (gate matrix)-subvector mul-       fused gate is no greater than the specified maximum
tiplications, where the gate matrix is of size 2q × 2q    fuse size f . All added gates are marked. This pro-
and each subvector is of size 2q as depicted in Algo-     cedure is repeated until all the unmarked gates are
rithm 1.                                                  exhausted.
                                                             Typically the optimal value of the maximum fuse
Algorithm 1 Matrix-vector multiplication algo-            size f is 4 for large numbers of threads (or on GPUs)
rithm.                                                    and large circuits. Smaller fuse size, f = 2 or f = 3,
 1: for i ← 0, 2n−q − 1 do                                can be optimal for small numbers of threads and/or
 2:    M ← 2q                                             small circuits. However, this might depend on the
 3:    w                  . temporary vector of size M    circuit structure and the user is advised to try out
 4:    v ← subvector(state, gate_qubits)         . read   different values.
    subvector from memory
 5:    for j ← 0,P M − 1 do
                      −1
 6:        wj ← M   k=0 Ujk vk
 7:    end for                                                        C.   SIMD implementation
 8:    subvector(state, gate_qubits) ← w        . write
    results back to memory                                   We use SIMD instructions (single instruction/-
 9: end for
                                                          multiple data) to make the most of the compute
                                                          power of CPUs. We avoid the usage of horizontal
   The total number of flops is approximately equal       SIMD instructions by keeping the real and imagi-
to 2q+2 · 2n+1 and the total number of bytes to read      nary parts of k state-vector amplitudes in separate
and write is 2n+4 (single precision). The arithmetic      SIMD registers, where k is the SIMD register size in
intensity (the ratio of the number of flops to the        floats. In single precision, k = 4 for SSE, k = 8 for
number of bytes to read and write) is 2q−1 . The          AVX, and k = 16 for AVX512. The real and imag-
arithmetic intensity is small for small values of q and   inary parts can be stored in memory separately in
the performance is usually limited by the memory          blocks of size k (k real parts are followed by k imag-
bandwidth. It is beneficial to fuse small gates into      inary parts and so on) or alternatively they can be
larger gates to increase the arithmetic intensity and     stored conventionally (one real part is followed by
better utilize the compute power of modern CPUs           one imaginary part and so on). In the former case,
and GPUs [13, 14].                                        the real and imaginary parts can be loaded immedi-
                                                          ately into two SIMD registers. In the latter case, the
                                                          amplitudes have to be reshuffled. This technique al-
                  B.   Gate fusion                        lows us to perform the (gate matrix)-subvector mul-
                                                          tiplications in parallel for up to k subvectors.
   A quantum circuit can be considered as a lattice          We denote the qubit indices that are larger than
structure that has spatial and time directions. The       or equal to log2 (k) as “high” qubit indices and the
time direction corresponds to the order in which          qubit indices that are smaller than log2 (k) as “low”
gates are applied. The core idea of gate fusion is        qubit indices. It is straightforward to generalize Al-
to combine gates that are close in space and time         gorithm 1 to make use of SIMD instructions if all the
into larger gates [13, 14]. Gate fusion increases the     gate qubits are high. In this case, the first loop runs
arithmetic intensity, decreases the number of gates,      from 0 to 2n−q−log2 (k) − 1. k2q state-vector ampli-
and typically leads to a significant speedup.             tudes are loaded into 2 · 2q SIMD registers (the addi-
   There are two steps in the fusion algorithm that       tional factor of two is because of real and imaginary
is employed in qsim. First, large gates and small         parts) and SIMD arithmetic instructions are used to
gates that are neighbors in time and act on the same      calculate k matrix-vector products simultaneously.
qubits are combined (say, 2-qubit gates are com-             If some of the gate qubits (or all) are low then
bined with 1-qubit gates). Second, the algorithm          the algorithm is more involved. Let h be the num-
greedily combines gates that are close in space and       ber of high qubits and l a number of low qubits

## Page 4

4

(h + l = q). Now the first loop in Algorithm 1                      E.   Quantum trajectories in qsim
runs from 0 to 2n−h−log2 (k) − 1 and the second loop
runs from 0 to 2h − 1. k2h state-vector amplitudes             qsim supports noisy circuit simulations using
are loaded into 2 · 2h SIMD registers. We calcu-            quantum trajectories. A quantum trajectory is im-
late k/2l matrix-vector products simultaneously. To         plemented by choosing one Kraus operator Ki for
do that, k2h state-vector amplitudes are rearranged         each quantum channel with Kraus operators {Ki }.
into 2·(2q −2h ) additional SIMD registers (2l −1 ad-       The probability to sample the Kraus operator Ki
ditional registers for each register loaded from mem-       is pi = hΨ|Ki† Ki |Ψi. The
ory). We use the following specific permutations                                     P probabilities pi sum to
                                                            unity for each channel,     pi = 1. A Kraus operator
                                                            is sampled and applied to the state vector for each
                  pk,i = (i ⊕ k)|(i&m̃).                    channel sequentially. This procedure is typically re-
                                                            peated many times, once per quantum trajectory.
Here the ith data element of the register loaded from       The Monte Carlo statistical error for an observable
memory goes to the position pk,i into the kth addi-                                                            √
                                                            estimated with quantum trajectories goes like 1/ r,
tional register (k runs from 1 to 2l − 1), m is the         where r is the number of trajectories. Therefore the
low qubit binary mask, m̃ is the one’s complement           number of trajectories is typically in the thousands
of m and ⊕ denotes the summation of masked bits.            or higher.
An example for AVX (k = 8) and l = 2 with low
                                                               We present a novel delayed inner product algo-
qubit indices equal to 0 and 1 (m = 3) follows. Each
                                                            rithm for quantum trajectories which can result in
register loaded from memory
                                                            an order of magnitude speedup for low noise simula-
                   a7 a6 a5 a4 a3 a2 a1 a0                  tion. In the conventional quantum trajectory algo-
                                                            rithm, at least one Kraus operator is applied imme-
is rearranged into three additional registers as            diately for each channel. The corresponding prob-
                                                            ability pi , the norm of the resulting state vector, is
                   a4 a7 a6 a5 a0 a3 a2 a1                  calculated. Sometimes multiple probabilities have
                                                            to be calculated for the same quantum channel to
                   a5 a4 a7 a6 a1 a0 a3 a2
                                                            sample with probabilities {pi }.
                   a6 a5 a4 a7 a2 a1 a0 a3 .                   Our improved delayed inner product algorithm
                                                            uses a lower bound p̄i for each sampling probabil-
The matrix elements to calculate the sum in line 6 in
                                                            ity pi . The lower bound p̄i is given by the smallest
Algorithm 1 are loaded into SIMD registers accord-
                                                            singular value (squared) of the operator matrix Ki .
ingly. Ūjk,i = Uj 0 k0 , where Ūjk,i denotes the matrix
                                                            Note that in general, the bounds p̄i sum to a value s
element that is loaded into ith position in the (jk)th
                                                            that is smaller than unity. To sample the Kraus op-
SIMD register, j runs from 0 to 2h − 1, k runs from
                                                            erator, we draw a random number r from the range
0 to 2q − 1, j 0 = s/2q , k 0 = s mod 2q and s is given
                                                            [0, 1). If r < s then there is no need to apply any
by j2l+q + ri 2q + 2l (k/2l ) + (ri + k) mod 2l , where
                                                            Kraus operator immediately and we avoid comput-
ri is equal to i compressed with respect to m.
                                                            ing any inner product hΨ|Ki† Ki |Ψi. The operator
                                                            can be sampled just by using the lower bounds. In
                                                            this case, the application of the picked operator can
             D.    GPU implementation                       be deferred. Deferring the operator application al-
                                                            lows us to make use of gate fusion, see Sec. III B. If
   The GPU implementation is very similar to the            r ≥ s then, first, we fuse and apply all the operators
SIMD implementation. The GPU implementation                 that were deferred in the previous steps. Second,
uses CUDA. 32-thread warps are used instead of              we use the conventional sampling procedure. The
SIMD registers and SIMD instructions, i.e. k = 32           algorithm is depicted in Algorithm 2. Note that the
in this case. A single thread in a warp basically           expectation value in step 14 can be calculated in
performs the same role as a single data element in          place without copying the state vector to a tempo-
a SIMD register. k/2l matrix-vector products are            rary vector. This reduces the memory usage.
calculated in parallel by a single warp, where l is            Note that, in the case of weak noise, the sum s of
the number of low qubits. The implementation ef-            lower bounds is typically close to one and the opera-
ficiently utilizes the GPU compute resources and            tors get deferred with a high probability. This gives
memory bandwidth, especially, in the case of l = 0.         rise to a significant speedup. We observe that the
   We compare the runtime between the CPU and               runtime is linear in noise strength for typical noise
GPU implementations for several CPU and GPU                 values, see Fig. 2. The runtime of the conventional
families available in Google Cloud Platform in              algorithm is weakly dependent on the noise probabil-
Sec. III F (see Figs. 1 and 2).                             ity, so the runtime at a noise probability of 0.1 gives

## Page 5

5

a lower bound for the runtime of the conventional al-
gorithm. We observe an order of magnitude runtime
speedup for low noise with 27 qubits. Furthermore,                              c2-standard-4
                                                                       102      c2-standard-60
if all Kraus operators in a channel are proportional
                                                                                NVIDIA T4
to unitary matrices (like in the depolarizing channel                           NVIDIA A100
or other mixtures of unitaries), then s = 1 and we                     101
always defer the application of such a channel.
                                                           time (s)    100
Algorithm 2 Quantum trajectory algorithm.
 1: for all channels do
 2:    k ← size(channel)                                              10 1
 3:    r ← random([0,1))
 4:    for i ← 1, k do . iterate over Kraus operators                 10 2
 5:        if r < p̄i then
 6:            defer applying Ki      . pick ith Kraus                       16 18 20 22 24 26 28 30 32 34
      operator                                                                            qubits
 7:            go to next channel
 8:        else                                               Figure 1. The qsim runtime versus the number of qubits
 9:            r ← r − p̄i                                    is exponential for large circuits. We used random circuits
10:        end if                                             with depth 20. The different labels correspond to differ-
11:    end for                                                ent machines in Google Cloud Platform. The maximum
12:    fuse and apply all deferred Kraus operators            fuse size is set to 4 and the number of threads is equal
13:    for i ← 1, k do . iterate over Kraus operators         to the number of cores in the machine. The speedup
14:        pi ← hΨ|Ki† Ki |Ψi                                 between the different machines is roughly a factor of 7.
15:        if r < (pi − p̄i ) then
                          √
16:            |Ψi ← (1/ pi )Ki |Ψi    . pick ith Kraus
    operator
                                                              applied to random circuits on 20 qubits (Fig. 2a)
17:            go to next channel
18:        else
                                                              and 27 qubits (Fig. 2b). For 20 qubit circuits, the
19:            r ← r − (pi − p̄i )                            c2-standard-60 CPU outperforms an NVIDIA T4
20:        end if                                             GPU as noise increases, likely because the whole
21:    end for                                                wave function fits in CPU cache. For 24 or more
22: end for                                                   qubits, the T4 GPU outperforms the c2-standard-
                                                              60 CPU, likely because the CPU runtime is limited
                                                              by RAM access time as the wave function does not
           F.    Main qsim runtime factors                    fit in cache. Furthermore, high noise prevents gate
                                                              fusion and limits the arithmetic intensity. The per-
                                                              formance does not depend on the noise strength if all
   The main factor in the runtime of a circuit simu-
                                                              Kraus operators in the quantum channel are propor-
lation is the number of qubits. The size of the state
                                                              tional to unitary matrices (like in the depolarizing
vector for n qubits is 2n , and therefore the runtime is
                                                              channel), see Sec. III E.
also exponential in the number of qubits (for large
circuits), as seen in Fig. 1. For best performance,
we set the number of threads equal to the number
                                                                        IV.   Simulating quantum circuits on the
of cores in the machine. If the maximum number of
                                                                                   Google Cloud Platform
threads is not used on multi-socket machines, then
it is advisable to distribute threads evenly to all
sockets or to run all threads within a single socket.                            A.     Choosing hardware
Separate simulations on each socket can be run si-
multaneously in the latter case. Note that, due to              The first thing to take into consideration when
OpenMP overhead, the number of CPU threads does               choosing hardware for a qsim simulation, is the
not affect the performance for circuits smaller than          memory required to simulate the circuit. The mem-
17 qubits (when is better to use one thread). The             ory required to simulate an n qubit circuit is 8 · 2n
runtime is linear in the circuit depth, as the num-           bytes. The maximum number of qubits that can be
ber of matrix-vector multiplications is linear in the         simulated on a given machine is limited by its RAM
depth.                                                        memory. Currently, this maximum is 32 qubits in a
   Figure 2 shows that the runtime increases linearly         Google cloud GPU (on an NVIDIA A100 GPU with
with the noise strength for a quantum trajectory.             40GB of memory), and 40 qubits on a virtual ma-
In this example, we used a phase damping channel              chine (on an m2-ultramem-416), see Sec. IV B. Note

## Page 6

6




           0.07          c2-standard-60                                                    c2-standard-60
                         NVIDIA T4                                             10          NVIDIA T4
           0.06          NVIDIA A100                                                       NVIDIA A100
                                                                               8
           0.05

time (s)                                                            time (s)
                                                                               6
           0.04
           0.03                                                                4

           0.02                                                                2

           0.01                                                                0
                  0.00     0.02     0.04      0.06   0.08    0.10                   0.00     0.02     0.04      0.06   0.08    0.10
                                      noise prob.                                                       noise prob.
                         (a) Time versus noise, 20 qubits.                                 (b) Time versus noise, 27 qubits.

Figure 2. The qsim runtime (for a quantum trajectory) increases linearly with the noise strength for a phase damping
channel. The maximum fuse size was set to 4. Different lines correspond to different machines in Google cloud.


that memory bandwidth affects qsim performance.                     VM on GCP behaves like a real computer with user-
qsim performs best when it can use the maximum                      defined specifications, such as CPU type and avail-
number of threads, and multi-threaded simulation                    able memory, but without being tied to a specific
benefits from high-bandwidth memory.                                physical device. This allows VMs to take advantage
   Simulations of noise can require more memory (by                 of available resources fluidly, without requiring the
a factor of two). Extra memory is not required for                  user to manage hardware details. GCP VMs also
noise models that can be represented with Kraus op-                 provide users access to more powerful devices than
erators proportional to unitary matrices (see section               most desktop machines; these include high-memory
III E). An example is a noise model which contains                  devices which can support up to 40 qubits in noise-
only depolarizing channels.                                         less simulations.
   For circuits that contain fewer than 20 qubits, the                 A single GCP VM is sufficient for noiseless qsim
qsimcirq translation layer performance overhead cur-                simulations, or for qsim quantum trajectory simu-
rently tends to dominate the runtime of the simula-                 lations of up to around 23 qubits. A step-by-step
tion. In addition to this, qsim is currently not opti-              workflow for configuring such a simulation on either
mized for small circuits.                                           CPU or GPU is provided on the Quantum AI web-
   Performance is the key differentiator between                    site.1 The outline of the CPU workflow is as follows:
CPUs and GPUs. GPU hardware outperforms CPU
hardware significantly (see Fig. 1) when the simu-                             1. Create a VM with the necessary specifications
lated circuit contains more than 20 qubits. Perfor-                               for the simulation, see Sec. IV A.
mance is particularly important in a noise simulation
with many trajectories. The run time of a quan-                                2. Establish an ssh connection from your com-
tum trajectory simulation increases linearly with the                             puter to the VM.
number of trajectories. Another case where perfor-
mance is particularly important is when simulating                             3. Start the provided qsim Docker container on
parametrized circuits for many different choices of                               the VM. The qsim Docker container is a self-
parameters. These simulations are embarrassingly                                  contained environment with qsim and its de-
parallelizable and well suited for multinode simula-                              pendencies already installed.
tions in Google Cloud Platform, see Sec. IV C.
                                                                               4. Run qsim simulations on the VM. The three
                                                                                  main options for how to run qsim simulations:
            B.      Simulation on a high memory CPU

  qsim simulations on Google Cloud Platform
                                                                     1 https://quantumai.google/qsim/tutorials/gcp_cpu
(GCP) take place in virtual machines (VMs). A

## Page 7

7

      via Google Colab,2 Jupyter,3 or directly in the   the nodes that are part of the HTCondor cluster
      terminal.                                         (also referred to as a pool ). All HTCondor com-
                                                        pute nodes are registered by the controller. Com-
                                                        pute nodes can be added or removed from the Col-
             C.    Multinode simulation                 lector. In the cluster created by the Terraform in the
                                                        provided repository, the default configuration does
   Quantum trajectories of noisy quantum circuits       not create compute nodes. Only when the work is
are embarrassingly parallelizable. Therefore a sim-     detected in the submit queue are compute nodes cre-
ulation can be distributed over multiple compute        ated. This is the function of the autoscaler.
nodes to finish it linearly faster in the number of        The autoscaler runs on a 60 second schedule, de-
nodes. One way to do this in GCP is using Ten-          tecting if jobs are idle in the submit queue, due to
sorFlow Quantum and Kubernetes with qsim as the         a lack of compute resources. If a lack of resources
simulation backend [15]. This is particularly natural   are detected, the autoscaler will send a signal to
for research in quantum machine learning applica-       the MIG to increase the number of nodes. The au-
tions. In this section, we explain a different work-    toscaler will request new resources in this way until
flow for configuring multinode simulations on GCP       the defined limit is reached (defaults to 20 nodes,
using a more traditional job scheduler. We provide      which can be changed as needed). The MIG re-
a complete tutorial on the Google Quantum AI web-       sponds by creating new VMs (compute nodes) from
site.4 The scripts initialize a cluster and include a   the Instance Template created by the Terraform.
job submit file that can be modified to call a custom   The template includes the HTCondor system pro-
Python script.                                          cesses for the compute node. These processes con-
   The multinode simulation workflow creates the        nect to the Central Manager and are subsequently
virtual machines required for the simulation using      registered with the Collector process.
autoscaling. The autoscaler is able to cope with           The Negotiator process is now responsible to con-
heterogeneous clusters (containing multiple machine     nect the idle jobs in the queue with the newly cre-
types in multiple regions), using HTCondor match-       ated and registered resources created by the MIG.
making algorithms to require or prefer co-locating      The Negotiator makes use of matching algorithms to
compute and storage for optimal performance.            determine which jobs should be run on which com-
   The workflow provides Terraform[16] scripts to       pute nodes. In the default case, all compute nodes
create the HTCondor[17] cluster. Terraform is           are created from the same template, and thus have
an Infrastructure as Code platform which allows         homogeneous configurations, but in the case of het-
cloud infrastructure to be created, managed and de-     erogeneous configurations, the Negotiator will assign
stroyed using a well defined programming model.         jobs to nodes with appropriate resources.
When called, the Terraform code interacts with the         Finally, jobs are executed on their assigned com-
Google Cloud APIs to create several components          pute nodes. When completed, the job results are (in
(also known as resources) of the cluster, see Fig. 3:   the default case) returned to the out directory on
                                                        the submit node. At this point, the job is removed
   1. A Managed Instance Group (MIG), which rep-        from the queue and a waiting idle job may take over
      resents a group of Virtual Machines (VM)          the resources of the now idle compute node.
      based on a template                                  At the end of the multinode simulation, it is a sim-
   2. An Instance Template, which provides the def-     ple matter to destroy the HTCondor cluster with all
      inition of the VMs used in the MIG                assigned resources, using a terraform destroy com-
                                                        mand.
   3. A controller node (or Central Manager) which
      manages all aspects of the cluster
                                                          D.   A multinode example: Z2 gauge theory
   4. A submit node, which allows users to login and                     quantum circuits
      interact with the cluster
   The controller node runs a Negotiator and a Col-        Obtaining predictions from quantum field the-
lector process. These processes maintain lists of all   ory (QFT) requires overcoming a doubly infinite-
                                                        dimensional problem to use finite computational re-
                                                        sources. The first is that QFTs are defined in the in-
                                                        finite, continuous volume. This obstacle is overcome
2 https://colab.research.google.com/                    by computing the theory on a lattice and extrapo-
3 https://jupyter.org/
                                                        lating to the continuum. The second infinity is the
4 https://quantumai.google/qsim/tutorials/multinode
                                                        quantum fields at each point can take any value and

## Page 8

8


        HTCondor
                                                        Management Nodes                                              Managed Instance Group

                                                                            Central Manager                                       Autoscale.py
                                                                            Compute Engine                                        Monitoring
                             User Node

                                                                            Submit
                                                                                                                                  Execute Nodes
                                                                            Compute Engine
                                                                                                                                  Compute Engine




                                   Figure 3. HTCondor workflow for simulations on multiple compute nodes


               100 %
                                                               Theory
                                                                                                     tum computer. We simulated lattices of increasing
                                      2 , ζ = (1 × 10−3 , 1.5 × 105 )                               N = 3, 4, 5, 6. A full state vector simulation for a
               80 %                   2 , ζ = (2 × 10−3 , 1.5 × 105 )                               N 2 = 72 lattice is infeasible on existing supercom-
                                         2 , ζ = (1 × 10−3 , 3 × 105 )
                                                                                                     puters while simulation of an 82 lattice is completely

Theory Error                                                                           Noise Error
               60 %                                                                                  out of reach. By harnessing the computational capa-
                                                                                                     bilities of GCP, and a special TPU implementation,
               40 %                                                                                  we simulated quantum circuits of 36 qubits to see
                                                                                                     if it could compute our benchmark. The resulting
               20 %                                                                                  computation showed very poorly controlled uncer-
                                                                                                     tainties, implying we require at least the 72 lattice,
                0%                                                                                   and possibly more (there is no way to be sure with-
                       1.3   1.4    1.5        1.6          1.7           1.8    1.9                 out seeing results from the 49 qubit machine). These
                                               βH                                                    circuits are essentially out of reach for exact circuit
                                                                                                     simulation, although approximate quantum simula-
Figure 4. Sources of relative systematic error in com-                                               tion may produce results with acceptable uncertain-
puted mass as a function of βH , which for increasing                                                ties.
value decreases errors lattice errors (at the cost of finite                                            Another important aspect of this research was to
volume errors), see Ref. 18. The gray band indicates
                                                                                                     understand how noise on a quantum computer im-
the estimated theoretical errors from extrapolating with
N = 3, 4, 5, 6 classical lattices. The error from noise are                                          pacts our results. Currently available quantum com-
shown for different fiducial noise models. 2 is the two-                                            puters cannot execute the large circuits required for
qubit depolarizing noise parameter, and ζ is the control                                             QFT - typically tens of thousands of single and two-
error scaling parameter.                                                                             qubit gate operations – with high fidelity. To better
                                                                                                     understand the feasibility of QFT simulations on the
                                                                                                     next generation of improved NISQ devices we stud-
                                                                                                     ied a simple noise model based on local, uncorre-
thus must be truncated. Limitations in the effective                                                 lated errors. For each n-qubit gate we implemented
qubit connectivity of near-term quantum computers                                                    a depolarizing channel on the corresponding n-qubit
constrain the choice of models. In Ref. 18, we chose                                                 subsystem,
to simulate the Z2 gauge theory – a simple lattice
                                                                                                                                           
theory with 1 qubit per link on a two-dimensional                                                                  Dn [](ρ) = (1 − )ρ + n I            (1)
lattice with length N ; this allows for mapping to a                                                                                      2
square arrangement of N 2 qubits. This theory rep-                                                   where ρ is the density
                                                                                                                          √    matrix, and also modelled
resents a low rung on a “ladder” of theories we can                                                  control errors for iSWAP gates according to the
                                                                                                                                        †
climb to approach nature.                                                                            unitary map ΛZZ (ρ) = UZZ ρUZZ        on each 2-qubit
  Our goal was to begin to define the boundary                                                       subsystem, with a unitary error term scaled by a
for a beyond-classical calculation in lattice field the-                                             parameter ζ as:
ory. We chose a property - the lightest mass of a                                                              UZZ [ζ] = exp (−i2πζT |11ih11|) ,        (2)
particle - of the theory we could calculate classi-
cally as a benchmark — our assumption is uncer-                                                      where T is the gate time (roughly 10 ns). Under this
tainties on this quantity will look similar to uncer-                                                assumed model for device noise, we found that hard-
tainties on other quantities computed on the quan-                                                   ware errors dominate the theory error arising from

## Page 9

9

the discretization of the QFT (Fig. 4). Improve-                         2.   Parallel readout errors
ments of this magnitude will require significant engi-
neering breakthroughs, but as quantum error correc-          Readout errors correspond to a qubit being mea-
tion becomes more widely available, studying QFT          sured in computational state |notbi with b ∈ {0, 1}
problems of scientific interest may become possible,      while actually being in state |bi. The readout error
perhaps without even requiring fully fault-tolerant       probabilities are measured in parallel for all qubits
devices.                                                  in parallel, to account for readout crosstalk. These
                                                          values are measured by preparing all qubits in ran-
                                                          dom computational basis states, then reading their
                                                          value. The value parallel_p00_error is estimated as
       V.    Approximate noise simulation                 the fraction of the time that state |0i is measured as
                                                          |1i. The value parallel_p11_error is estimated as the
                                                          fraction of the time that state |1i is measured as |0i
       A.   Main QCS error measurements
                                                             Readout error is affected by several error mech-
                                                          anisms. First, the signal used to infer the qubit
  We describe here some of the main error mea-            state is subject to classical noise, which can cause
surements in Google’s Quantum Computing Service           the qubit state to be misidentified. Additionally, the
(QCS). Although not comprehensive, they capture           qubit may decay from |1i to |0i during the measure-
the dominant error mechanisms for superconducting         ment process. The probability parallel_p11_error
qubits.                                                     is hence generally expected to be higher than
                                                          parallel_p00_error. In addition to this, there is po-
                                                          tential for additional errors caused by unintended
                                                          readout line crosstalk or interactions with other
            1.   Qubit decay and dephasing                qubits.


   Incoherent errors represents error that cannot be               3.   Isolated one-qubit gate RB error
compensated by improved qubit control or unitary
operations. Typically they are associated with in-           Average one-qubit gate error is estimated by
teractions with an external environment. The first        a technique known as randomized benchmarking
incoherent error mechanism is decay of the qubit          (RB) [20, 21]. This is done by applying gate se-
from the excited state |1i to the ground state |0i.       quences of varying length composed of randomly
This process is characterized by preparing the ex-        chosen one-qubit Clifford operations (i.e. the group
cited state with a microwave pulse (a.k.a. an X           of unitaries that preserve the Pauli group under con-
gate), then measuring the survival probability as a       jugation). The final operation in each sequence is
function of time t. This probability is fit to an expo-   chosen to invert the product of all predecessors, so
nential decay e−t/T1 to determine the characteristic      the result of the total sequence should always be the
decay time T1 (reported in microseconds).                 identity. The success probability (i.e. probability
   The second incoherent error mechanism is dephas-       of measuring the initial state |0i) is averaged over
ing. Unlike decay, it does not cause transitions be-      many sequences of increasing lenghts and is fitted to
tween the qubit’s energy states. Rather it causes         an exponential decay. The average one-qubit gate
coherent superpositions of |0i and |1i to “collapse”      error is extracted from this fit. This isolated error
into one state or the other. Typically dephasing is       is calculated for one qubit at a time while all other
characterized by a dephasing rate 1/Tφ , usually ex-      qubits on the device are idle.
tracted through Ramsey or spin echo experiments.
The dephasing rates extracted by these experiments
vary since they probe the noise at different frequency            4.    Two-qubit gate parallel XEB error
scales. For simplicity we instead choose to infer the
dephasing rate through a measurement of the total           Two-qubit gate error is primarily characterized
incoherent error inc . For one-qubit gates inc can      by applying cross-entropy benchmarking (XEB) [22–
be measured using purity benchmarking [19]. The           24]. This procedure repeatedly performs a “cycle” of
white noise dephasing time Tφ is estimated to lead-       a random one-qubit gate on each qubit followed by
ing order from the incoherent error inc as               the two-qubit entangling gate. The resulting distri-
                                                          bution is analyzed and compared to the expected
                      t     t                             distribution using cross entropy. This is averaged
            inc =       +     + O(t2 ) .
                     3T1   3Tφ                            over many sequences of increasing lenghts, as in RB.

## Page 10

10

The value reported is the error rate of multiple par-                   2.    fSim gate coherent errors
allel 2-qubit cycles at a time. Four different dis-
crete patterns of 2-qubits are used, with each pair of       As described in Ref. 26, a Fermionic Simulation or
qubits in only one pattern.                               fSim gate can be represented as the following matrix
   Since there are many different possible layouts of
parallel two-qubit gates and each layout may have                          1
                                                                             
                                                                                 0       0      0
                                                                                                    
different cross-talk effects, users may want to per-                     0 cos(θ) −i sin(θ) 0 
form this experiment on their own if they have a            fSim(θ, φ) =                                   (4)
                                                                           0 −i sin(θ) cos(θ)   0 
specific layout commonly used in their experiment.                                              −iφ
                                                                           0     0       0    e

                                                          Where θ represents the |01i ↔ |10i SWAP angle
          B.     Approximate noise model                  and the phase φ on state |11i is the CPhase angle.
                                                          Particular choices of fSim angles √produce a variety
                                                          of gates such as CZ, iSWAP, and iSWAP.
   To approximate the QCS hardware noise in a
                                                             fSim angles are optimized to maximize the paral-
quantum circuit simulation, we add four types of
                                                          lel cross entropy benchmarking (XEB) fidelity. To
noise to the circuit: decay and dephasing errors,
                                                          model the deviations δθ and δφ from the desired an-
readout errors, entangling gate errors and depolar-
                                                          gles, we simply apply the gate fSim(δθ, δφ) after each
izing errors. The noise channels corresponding to
                                                          fSim gate. Additionally, we also include single qubit
these noise categories consume processor specific cal-
                                                          Z phase errors eiϕZ before and after the fSim gate.
ibration data (see Sec. V A).
                                                          The Z phase angle errors can be obtained by sam-
                                                          pling a typical distribution obtained with Floquet
                                                          calibration (see Ref. 28).
           1.    Decay and dephasing errors

  A decay rate 1/T1 and a pure dephasing rate 1/Tφ ,                         3.   Depolarizing errors
both occurring over time t, result in the quantum
channel [25]                                                 We use the depolarizing channel to account for
                                                          any additional error not explicitly included above.
                     1 − ρ11 e−t/T1 ρ01 e−t/T2
                                                
                                                          The amount of depolarizing error added is chosen
        E(ρ) =
                       ρ10 e−t/T2   ρ11 e−t/T1            so that the total Pauli error matches values mea-
                                                          sured in either one-qubit RB or two-qubit XEB. See
where                                                     Ref. 29 for formulas on the conversion between dif-
                                                          ferent error rate standards. The depolarizing error is
                     1     1     1                        represented using the standard depolarizing channel
                        =     +
                     T2   2T1   Tφ
                                                                                            rdep X
                                                               Edep (ρ) = (1 − rdep )ρ +           Pµ ρPµ   (5)
The channel E can be written using three Kraus op-                                         D2 − 1
                                                                                                   µ6=0
erators,
                                                        where D is the dimension of the system (2 or 4,
                 1    0                                   depending on qubit number) and the sum is taken
         K0 =
                 0 e−t/T2                                 over all Pauli operators excluding the identity.
                √
                                                            For-two qubit gates, we infer the depolarizing
                                 
                 0 1 − e−t/T1
         K1 =                                  (3)        Pauli error rdep from the total XEB Pauli error rptot
                 0       0
                                                        by subtracting the incoherent error rinc (on each
                 1 √        0                             qubit) and the entangling error rent (from the co-
         K2 =
                 0 e−t/T1 − e−2t/T2                       herent errors on the fSim gate)
The channel E is applied on each qubit after every                    rptot = rinc
                                                                               0      1
                                                                                   + rinc + rent + rdep .   (6)
gate or idle time. Sample data for gate durations
and qubit decay times can be found in the QCS
datasheet5 , in [26] and in [27].                         C.    Examples: simulating experiments on GCP
                                                                         with approximate noise

                                                           We compare experimental implementations in
5 https://quantumai.google/hardware/datasheet/weber.pdf
                                                          QCS of several quantum algorithms with numerical

## Page 11

11

simulations using the approximate noise model de-
tailed in Sec. V B. We also do numerical simulations
using a simpler noise model consisting of a depo-                                   depolarizing
                                                                        2.5         approx. noise
larizing channel after each gate. The depolarization
strength is set to give the RB fidelity for one-qubit
gates or the XEB fidelity for two-qubit gates (see                      2.0
above). We see that the approximate noise model

                                                           1 distance
is closer to the experimental data than the simpler                     1.5
depolarizing noise.
                                                                        1.0

       1.   Fermi-Hubbard interacting dynamics
                                                                        0.5

   We compare the dynamical evolution of four in-                             0         2           4          6      8            10
teracting fermions as described in Ref. 28 between a                                                    step
experimental GCP implementation and simulations.
The specific noise parameters for each one-qubit and       Figure 5. Fermi Hubbard model dynamics evolution ex-
each two-qubit gate are obtained from the device’s         periment in Ref. 28 on a quantum experimental proces-
characterization performed at the same day of the          sor compared against an approximate noise simulation.
experiment.                                                The instance used for this benchmark is the 4 fermionic
   Figure 5 shows the result of this comparison. At        interacting instance from Ref. 28 with 8 spin-up and
each Trotter step, we measure the fermionic particle       spin down sites, 2 fermions at each site and interaction
densities, that is the probability of measuring the        strength u = 4. The distance between the experimental
Z up state |1i at each site. We repeat the exper-          device and noisy simulation is calculated as the `1 dis-
                                                           tance between fermionic distributions at each site. Mul-
iment on both the quantum device and the simu-
                                                           tiple experiments were performed on 16 different qubit
lator with approximate noise for 16 different qubit        configurations leading to the standard deviation shown.
arrangements and calculate the `1 distance
                       X
                  `1 =    |qj − pj | ,            (7)      optimum: hCi/Cmin . In Fig. 6, we plot the differ-
                           j                               ence in this metric between noise simulations and
                                                           hardware results for “Hardware Grid" problems [30]
where qj is the experimental fermionic density dis-
                                                           of varying problem sizes (i.e. qubit number). The
tribution (probability of |1i), pj is the numerically
                                                           QAOA depth hyperparameter p is set to three. The
simulated one, and the sum is over all qubits or sites.
                                                           approximate noise model results closely match those
Each qubit arrangement is characterized by differ-
                                                           from the hardware, while a simple depolarizing noise
ent noise parameters, which leads to a distribution
                                                           model is overly optimistic.
of measured distances.
   Contrary to the experiments in Ref. 28, the ex-
periments used for this comparison do not use post-
                                                                              3.    Non-interacting fermion dynamics
selected and re-scaled results. Floquet calibration
was used on both device experiment and simulation.
The results are averaged over many qubit configura-           As a third example, we implement non-interacting
tions after calculating the `1 distance between them.      fermion dynamics on a line of qubits. These cir-
                                                           cuits are the basis of many fermionic simulation algo-
                                                           rithms and compilation strategies [31–34]. We start
                      2.       QAOA                        with a simpler problem of evolving a fermionic sys-
                                                           tem with a nearest-neighbor hopping Hamiltonian:
   Figure 6 shows a comparison between a GCP                                                   L−1
                                                                                               X                              
experimental implemenation and simulations for                                    Hn.n. = −1             a†i ai+1 + a†i+1 ai            (8)
the quantum approximate optimization algorithm                                                  i=1
(QAOA). This algorithm aims to solve combinatorial
optimization problems with a heuristic application         where L is the total number of qubits. The uni-
of Z-basis entangling operations and X-basis mixing        tary U (t) that is generated by e−itHn.n. can always
operations. Following the experiment described in          be implemented in linear depth and quadratic num-
Ref. 30, we measure its performance using the aver-        ber of gates for arbitrary time t [35–37]. Specifi-
age fraction of satisfied clauses relative to the global   cally, each U (t) is decomposed into a sequence of

## Page 12

12

                                                                                                           nearest-neighbor two-qubit gates called Givens ro-
                             0.15                                                      depolarizing        tation
                                                                                       approx. noise            √ gates, which can in turn be synthesized with
                                                                                                           two iSWAP gates and two Z-rotations each. The
                                                                                                           Givens rotation synthesis of U (t) will always result




normalized cost difference
                             0.10                                                                          in a quadratic number of two-qubit gates regardless
                                                                                                           of the magnitude of t. This is an instance of so-called
                             0.05                                                                          "fast-forwardable" dynamics.
                                                                                                              We evolved a five electron wave function in a
                                                                                                           thirteen orbital product state using U (t) for t ∈
                             0.00                                                                          [0, 20) with time steps of δt = 1/5 (arbitrary units).
                                                                                                           The initial product state we used was a determi-
                                                                                                           nant corresponding to a computational basis state
                             0.05                                                                          |1001001001001i. After each computation, all qubits
                                        4       6          8        10 12         14    16      18         were measured. Along with running these computa-
                                                                     qubits                                tions on the device, we also simulated them with
                                                                                                           the approximate noise model, the ideal unitary, and
                                                                                                           a simple noise model with one-qubit 1% depolariz-
Figure 6. Difference between quantum hardware and                                                          ing channel applied to all qubits after each time slice
noise simulation with QAOA on “Hardware Grid" prob-
                                                                                                           of the circuit. In Fig. 7, we plot the expectation
lems over a variety of sizes with depth p = 3.
                                                                                                           value of finding the qubit in the |1i state for the last
                                                                                                           qubit, and the difference with the simulations. It
                                                                                                           is apparent that the approximate noise model pro-
                             1.0                                                                           vides a better representation of the device than the
                                                                     experiment         depolarizing
                             0.8                                     noiseless          approx. noise      generic depolarizing noise model.

a12a12
                             0.6
                             0.4
                             0.2
                                    0         20               40          60          80            100                  VI.   Closing remarks

 a12a12 |
                             0.3            exp.-approx.             exp.-noiseless         exp.-depol.
                             0.2                                                                              We have provided, as part of Google’s Quan-
                                                                                                           tum AI open source ecosystem, a high performance
                             0.1
 | a12a12
                                                                                                           quantum trajectory simulator. Quantum trajectory
                             0.0                                                                           simulations are embarrassingly parallelizable, and
                                    0         20               40          60          80            100   therefore well suited for a GCP multinode work-
                                                    evolution time [a.u.]                                  flow. We provide the necessary tools to manage
                                                                                                           an autoscaling pool of VMs with HTCondor. Fi-
Figure 7. Top: Local occupation of the twelfth qubit in                                                    nally, we explain the dominant errors of supercon-
a linear array implementing unitary dynamics of Hn.n.                                                      ducting qubits, and provide an approximate error
for time t ∈ [0, 20), in arbitrary units, with (blue) the                                                  model for Google’s QCS. We compare experimental
Sycamore device (QC), (orange) noiseless simulation,                                                       implementations in QCS and approximate simula-
(red) noise simulation with a 1% 1-qubit depolarizing
                                                                                                           tions for three quantum algorithms.
channel applied after each layer of qubits, and (green)
the approximate noise model. Bottom: Absolute differ-                                                        Simulation with approximate noise is expected to
ence between the experimental QCS data (QC) and each                                                       advance NISQ applications research, by allowing re-
corresponding simulation method (see top panel). Lower                                                     searchers to account for the dominant hardware er-
values for the approximate noise model indicates a better                                                  ror mechanisms in real NISQ devices when proto-
approximate to the experimental device.                                                                    typing algorithms.




     [1] Quantum AI team and collaborators, “qsim,”                                                             list of authors on Github:        https://github
         (2020), https://github.com/quantumlib/qsim.                                                            .com/quantumlib/Cirq/graphs/contributors,
     [2] Sergei Isakov, Researchers can use qsim to explore                                                     https://github.com/quantumlib/Cirq.
         quantum algorithms, Blog Post (2020).                                                              [4] Quantum AI team and collaborators, “Recirq,”
     [3] Cirq Developers, “Cirq,”        (2021), See full                                                       (2020).

## Page 13

13

 [5] Jarrod R McClean, Nicholas C Rubin, Kevin J                   Henry Lamm, Andy C. Y. Li, Gabriel Perdue, Sergio
     Sung, Ian D Kivlichan, Xavier Bonet-Monroig,                  Boixo, Sergei V. Isakov, Orion Martin, Ross Thom-
     Yudong Cao, Chengyu Dai, E Schuyler Fried, Craig              son, Catherine Vollgraff Heidweiller, Jackson Beall,
     Gidney, Brendan Gimby, et al., “Openfermion: the              Martin Ganahl, Guifre Vidal, and Evan Peters,
     electronic structure package for quantum comput-              “Large scale multi-node simulations of Z2 gauge the-
     ers,” Quantum Science and Technology 5, 034014                ory quantum circuits using google cloud platform,”
     (2020).                                                       (2021), arXiv:2110.07482 [quant-ph].
 [6] Michael Broughton, Guillaume Verdon, Trevor Mc-          [19] Guanru Feng, Joel J Wallman, Brandon Buonacorsi,
     Court, Antonio J Martinez, Jae Hyeon Yoo, Sergei V            Franklin H Cho, Daniel K Park, Tao Xin, Dawei Lu,
     Isakov, Philip Massey, Ramin Halavati, Mur-                   Jonathan Baugh, and Raymond Laflamme, “Esti-
     phy Yuezhen Niu, Alexander Zlokapa, et al., “Ten-             mating the coherence of noise in quantum control of
     sorflow quantum: A software framework for quan-               a solid-state qubit,” Physical Review Letters 117,
     tum machine learning,” (2020), arXiv:2003.02989               260501 (2016).
     [quant-ph].                                              [20] Easwar Magesan, Jay M Gambetta, and Joseph
 [7] Yasunari Suzuki, Yoshiaki Kawase, Yuya Ma-                    Emerson, “Scalable and robust randomized bench-
     sumura, Yuria Hiraga, Masahiro Nakadai, Jiabao                marking of quantum processes,” Physical review let-
     Chen, Ken M Nakanishi, Kosuke Mitarai, Ryosuke                ters 106, 180504 (2011).
     Imai, Shiro Tamiya, et al., “Qulacs: a fast and versa-   [21] Easwar Magesan, Jay M Gambetta, and Joseph
     tile quantum circuit simulator for research purpose,”         Emerson, “Characterizing quantum gates via ran-
     Quantum 5, 559 (2021).                                        domized benchmarking,” Physical Review A 85,
 [8] Johnnie Gray, “quimb: A python package for                    042311 (2012).
     quantum information and many-body calculations,”         [22] Sergio Boixo, Sergei V Isakov, Vadim N Smelyan-
     Journal of Open Source Software 3, 819 (2018).                skiy, Ryan Babbush, Nan Ding, Zhang Jiang,
 [9] Ville Bergholm, Josh Izaac, Maria Schuld, Chris-              Michael J Bremner, John M Martinis, and Hart-
     tian Gogolin, M Sohaib Alam, Shahnawaz Ahmed,                 mut Neven, “Characterizing quantum supremacy
     Juan Miguel Arrazola, Carsten Blank, Alain Del-               in near-term devices,” Nature Physics 14, 595–600
     gado, Soran Jahangiri, et al., “Pennylane: Au-                (2018).
     tomatic differentiation of hybrid quantum-classical      [23] Charles Neill, Pedran Roushan, K Kechedzhi, Sergio
     computations,” (2018), arXiv:1811.04968 [quant-               Boixo, Sergei V Isakov, V Smelyanskiy, A Megrant,
     ph].                                                          B Chiaro, A Dunsworth, K Arya, et al., “A blueprint
[10] Erik Nielsen, Kenneth Rudinger, Timothy Proctor,              for demonstrating quantum supremacy with super-
     Antonio Russo, Kevin Young, and Robin Blume-                  conducting qubits,” Science 360, 195–199 (2018).
     Kohout, “Probing quantum processor performance           [24] Frank Arute, Kunal Arya, Ryan Babbush, Dave
     with pygsti,” Quantum Science and Technology 5,               Bacon, Joseph C Bardin, Rami Barends, Rupak
     044002 (2020).                                                Biswas, Sergio Boixo, Fernando GSL Brandao,
[11] Seyon Sivarajah, Silas Dilkes, Alexander Cowtan,              David A Buell, et al., “Quantum supremacy using a
     Will Simmons, Alec Edgington, and Ross Duncan,                programmable superconducting processor,” Nature
     “t| ket>: a retargetable compiler for nisq devices,”          574, 505–510 (2019).
     Quantum Science and Technology 6, 014003 (2020).         [25] Michael A Nielsen and Isaac Chuang, “Quantum
[12] Stefanie J. Beale, Arnaud Carignan-Dugas, Dar                 computation and quantum information,” (2002).
     Dahlen, Joseph Emerson, Ian Hincks, Pavithran            [26] B. Foxen, C. Neill, A. Dunsworth, P. Roushan,
     Iyer, Aditya Jain, David Hufnagel, Egor Ospadov,              B. Chiaro, A. Megrant, J. Kelly, Zijun Chen,
     Jordan Saunders, Andrew Stasiuk, Joel J. Wallman,             K. Satzinger, R. Barends, and et al., “Demonstrat-
     and Adam Winick, “True-q,” (2020).                            ing a continuous set of two-qubit gates for near-term
[13] Mikhail Smelyanskiy, Nicolas P. D. Sawaya, and                quantum algorithms,” Physical Review Letters 125
     Alán Aspuru-Guzik, “qhipster: The quantum high                (2020).
     performance software testing environment,” (2016),       [27] M. McEwen, D. Kafri, Z. Chen, J. Atalaya, K. J.
     arXiv:1601.07195 [quant-ph].                                  Satzinger, C. Quintana, P. V. Klimov, D. Sank,
[14] Thomas Häner and Damian S. Steiger, “0.5 petabyte             C. Gidney, A. G. Fowler, F. Arute, K. Arya,
     simulation of a 45-qubit quantum circuit,” (2017),            B. Buckley, B. Burkett, N. Bushnell, B. Chiaro,
     arXiv:1704.01127 [quant-ph].                                  R. Collins, S. Demura, A. Dunsworth, C. Erickson,
[15] Cheng Xing and Michael Broughton, Training with               B. Foxen, M. Giustina, T. Huang, S. Hong, E. Jef-
     Multiple Workers using TensorFlow Quantum, Blog               frey, S. Kim, K. Kechedzhi, F. Kostritsa, P. Laptev,
     Post (2021).                                                  A. Megrant, X. Mi, J. Mutus, O. Naaman, M. Nee-
[16] Hashicorp Inc., “Terraform by hashicorp,” (2021),             ley, C. Neill, M. Niu, A. Paler, N. Redd, P. Roushan,
     https://www.terraform.io/.                                    T. C. White, J. Yao, P. Yeh, A. Zalcman, Yu Chen,
[17] Douglas Thain, Todd Tannenbaum, and Miron                     V. N. Smelyanskiy, John M. Martinis, H. Neven,
     Livny, “Distributed computing in practice: the con-           J. Kelly, A. N. Korotkov, A. G. Petukhov, and
     dor experience.” Concurrency - Practice and Expe-             R. Barends, “Removing leakage-induced correlated
     rience 17, 323–356 (2005).                                    errors in superconducting quantum error correc-
[18] Erik Gustafson, Burt Holzman, James Kowalkowski,              tion,” 12 (2021), 10.1038/s41467-021-21982-y.

## Page 14

14

[28] Frank Arute, Kunal Arya, Ryan Babbush, Dave                rian Neukart, Murphy Yuezhen Niu, Thomas E.
     Bacon, Joseph C. Bardin, Rami Barends, An-                 O’Brien, Bryan O’Gorman, Eric Ostby, Andre
     dreas Bengtsson, Sergio Boixo, Michael Broughton,          Petukhov, Harald Putterman, Chris Quintana, Pe-
     Bob B. Buckley, David A. Buell, Brian Burkett,             dram Roushan, Nicholas C. Rubin, Daniel Sank,
     Nicholas Bushnell, Yu Chen, Zijun Chen, Yu-An              Andrea Skolik, Vadim Smelyanskiy, Doug Strain,
     Chen, Ben Chiaro, Roberto Collins, Stephen J.              Michael Streif, Marco Szalay, Amit Vainsencher,
     Cotton, William Courtney, Sean Demura, Alan                Theodore White, Z. Jamie Yao, Ping Yeh, Adam
     Derk, Andrew Dunsworth, Daniel Eppens, Thomas              Zalcman, Leo Zhou, Hartmut Neven, Dave Bacon,
     Eckl, Catherine Erickson, Edward Farhi, Austin             Erik Lucero, Edward Farhi, and Ryan Babbush,
     Fowler, Brooks Foxen, Craig Gidney, Marissa                “Quantum approximate optimization of non-planar
     Giustina, Rob Graff, Jonathan A. Gross, Steve              graph problems on a planar superconducting pro-
     Habegger, Matthew P. Harrigan, Alan Ho, Sab-               cessor,” 17, 332–336 (2021).
     rina Hong, Trent Huang, William Huggins, Lev B.       [31] Ian D. Kivlichan, Jarrod McClean, Nathan Wiebe,
     Ioffe, Sergei V. Isakov, Evan Jeffrey, Zhang Jiang,        Craig Gidney, Alán Aspuru-Guzik, Garnet Kin-Lic
     Cody Jones, Dvir Kafri, Kostyantyn Kechedzhi, Ju-          Chan, and Ryan Babbush, “Quantum simulation
     lian Kelly, Seon Kim, Paul V. Klimov, Alexan-              of electronic structure with linear depth and con-
     der N. Korotkov, Fedor Kostritsa, David Land-              nectivity,” Phys. Rev. Lett. 120, 110501 (2018).
     huis, Pavel Laptev, Mike Lindmark, Erik Lucero,       [32] Frank Arute, Kunal Arya, Ryan Babbush, Dave
     Michael Marthaler, Orion Martin, John M. Marti-            Bacon, Joseph C. Bardin, Rami Barends, Ser-
     nis, Anika Marusczyk, Sam McArdle, Jarrod R. Mc-           gio Boixo, Michael Broughton, Bob B. Buckley,
     Clean, Trevor McCourt, Matt McEwen, Anthony                David A. Buell, Brian Burkett, Nicholas Bush-
     Megrant, Carlos Mejuto-Zaera, Xiao Mi, Masoud              nell, Yu Chen, Zijun Chen, Benjamin Chiaro,
     Mohseni, Wojciech Mruczkiewicz, Josh Mutus, Ofer           Roberto Collins, William Courtney, Sean Demura,
     Naaman, Matthew Neeley, Charles Neill, Hartmut             Andrew Dunsworth, Edward Farhi, Austin Fowler,
     Neven, Michael Newman, Murphy Yuezhen Niu,                 Brooks Foxen, Craig Gidney, Marissa Giustina,
     Thomas E. O’Brien, Eric Ostby, Bálint Pató, An-            Rob Graff, Steve Habegger, Matthew P. Har-
     dre Petukhov, Harald Putterman, Chris Quintana,            rigan, Alan Ho, Sabrina Hong, Trent Huang,
     Jan-Michael Reiner, Pedram Roushan, Nicholas C.            William J. Huggins, Lev Ioffe, Sergei V. Isakov,
     Rubin, Daniel Sank, Kevin J. Satzinger, Vadim              Evan Jeffrey, Zhang Jiang, Cody Jones, Dvir
     Smelyanskiy, Doug Strain, Kevin J. Sung, Peter             Kafri, Kostyantyn Kechedzhi, Julian Kelly, Seon
     Schmitteckert, Marco Szalay, Norm M. Tubman,               Kim, Paul V. Klimov, Alexander Korotkov, Fe-
     Amit Vainsencher, Theodore White, Nicolas Vogt,            dor Kostritsa, David Landhuis, Pavel Laptev, Mike
     Z. Jamie Yao, Ping Yeh, Adam Zalcman, and Se-              Lindmark, Erik Lucero, Orion Martin, John M.
     bastian Zanker, “Observation of separated dynam-           Martinis, Jarrod R. McClean, Matt McEwen, An-
     ics of charge and spin in the fermi-hubbard model,”        thony Megrant, Xiao Mi, Masoud Mohseni, Wo-
     (2020), arXiv:2010.07965 [quant-ph].                       jciech Mruczkiewicz, Josh Mutus, Ofer Naaman,
[29] Frank Arute, Kunal Arya, Ryan Babbush, Dave                Matthew Neeley, Charles Neill, Hartmut Neven,
     Bacon, Joseph C. Bardin, Rami Barends, Rupak               Murphy Yuezhen Niu, Thomas E. O’Brien, Eric
     Biswas, Sergio Boixo, Fernando G. S. L. Brandao,           Ostby, Andre Petukhov, Harald Putterman, Chris
     David A. Buell, and et al., “Quantum supremacy             Quintana, Pedram Roushan, Nicholas C. Rubin,
     using a programmable superconducting processor,”           Daniel Sank, Kevin J. Satzinger, Vadim Smelyan-
     Nature 574, 505–510 (2019).                                skiy, Doug Strain, Kevin J. Sung, Marco Szalay,
[30] Matthew P. Harrigan, Kevin J. Sung, Matthew Nee-           Tyler Y. Takeshita, Amit Vainsencher, Theodore
     ley, Kevin J. Satzinger, Frank Arute, Kunal Arya,          White, Nathan Wiebe, Z. Jamie Yao, Ping Yeh, and
     Juan Atalaya, Joseph C. Bardin, Rami Barends,              Adam Zalcman, “Hartree-fock on a superconducting
     Sergio Boixo, Michael Broughton, Bob B. Buck-              qubit quantum computer,” Science 369, 1084–1089
     ley, David A. Buell, Brian Burkett, Nicholas Bush-         (2020).
     nell, Yu Chen, Zijun Chen, Ben Chiaro, Roberto        [33] Zhang Jiang, Kevin J. Sung, Kostyantyn Kechedzhi,
     Collins, William Courtney, Sean Demura, Andrew             Vadim N. Smelyanskiy, and Sergio Boixo, “Quan-
     Dunsworth, Daniel Eppens, Austin Fowler, Brooks            tum algorithms to simulate many-body physics of
     Foxen, Craig Gidney, Marissa Giustina, Rob Graff,          correlated fermions,” Phys. Rev. Applied 9, 044036
     Steve Habegger, Alan Ho, Sabrina Hong, Trent               (2018).
     Huang, L. B. Ioffe, Sergei V. Isakov, Evan Jef-       [34] Nicholas C Rubin, Joonho Lee, and Ryan Babbush,
     frey, Zhang Jiang, Cody Jones, Dvir Kafri, Kostyan-        “Compressing many-body fermion operators un-
     tyn Kechedzhi, Julian Kelly, Seon Kim, Paul V.             der unitary constraints,” (2021), arXiv:2109.05010
     Klimov, Alexander N. Korotkov, Fedor Kostritsa,            [quant-ph].
     David Landhuis, Pavel Laptev, Mike Lindmark,          [35] Richard Jozsa and Akimasa Miyake, “Matchgates
     Martin Leib, Orion Martin, John M. Martinis, Jar-          and classical simulation of quantum circuits,” Pro-
     rod R. McClean, Matt McEwen, Anthony Megrant,              ceedings of the Royal Society A: Mathematical,
     Xiao Mi, Masoud Mohseni, Wojciech Mruczkiewicz,            Physical and Engineering Sciences 464, 3089–3106
     Josh Mutus, Ofer Naaman, Charles Neill, Flo-               (2008).

## Page 15

15

[36] William R Clements, Peter C Humphreys, Ben-         [37] Michael Reck, Anton Zeilinger, Herbert J. Bern-
     jamin J Metcalf, W Steven Kolthammer, and Ian A          stein, and Philip Bertani, “Experimental realization
     Walmsley, “Optimal design for universal multiport        of any discrete unitary operator,” Phys. Rev. Lett.
     interferometers,” Optica 3, 1460–1465 (2016).            73, 58–61 (1994).
