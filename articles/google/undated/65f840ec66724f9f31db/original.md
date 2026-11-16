# Pathways: Asynchronous Distributed Dataflow for ML

Source: https://arxiv.org/pdf/2203.12533

## Page 1

PATHWAYS : A SYNCHRONOUS D ISTRIBUTED DATAFLOW FOR ML


                                               Paul Barham 1 Aakanksha Chowdhery 1 Jeff Dean 1 Sanjay Ghemawat 1 Steven Hand 1 Dan Hurt 1
                                                Michael Isard 1 Hyeontaek Lim 1 Ruoming Pang 1 Sudip Roy 1 Brennan Saeta 1 Parker Schuh 1
                                                        Ryan Sepassi 1 Laurent El Shafey 1 Chandramohan A. Thekkath 1 Yonghui Wu 1


                                                                                                 A BSTRACT




arXiv:2203.12533v1 [cs.DC] 23 Mar 2022
                                              We present the design of a new large scale orchestration layer for accelerators. Our system, PATHWAYS, is
                                              explicitly designed to enable exploration of new systems and ML research ideas, while retaining state of the
                                              art performance for current models. PATHWAYS uses a sharded dataflow graph of asynchronous operators that
                                              consume and produce futures, and efficiently gang-schedules heterogeneous parallel computations on thousands of
                                              accelerators while coordinating data transfers over their dedicated interconnects. PATHWAYS makes use of a novel
                                              asynchronous distributed dataflow design that lets the control plane execute in parallel despite dependencies in the
                                              data plane. This design, with careful engineering, allows PATHWAYS to adopt a single-controller model that makes
                                              it easier to express complex new parallelism patterns. We demonstrate that PATHWAYS can achieve performance
                                              parity (∼ 100% accelerator utilization) with state-of-the-art systems when running SPMD computations over
                                              2048 TPUs, while also delivering throughput comparable to the SPMD case for Transformer models that are
                                              pipelined across 16 stages, or sharded across two islands of accelerators connected over a data center network.

                                         1    I NTRODUCTION                                                of SPMD for ML computations. Very large language mod-
                                                                                                           els have been scaled up using pipelining rather than pure
                                         Deep learning has seen remarkable achievements over               data-parallelism (Narayanan et al., 2019; Rasley et al., 2020;
                                         the last decade, across domains from image understand-            Narayanan et al., 2021), and models such as Mixture of Ex-
                                         ing (Krizhevsky et al., 2012; He et al., 2016) to natural lan-    perts (MoE) (Shazeer et al., 2017) have started to explore
                                         guage processing (Devlin et al., 2019; Brown et al., 2020).       computational sparsity that is most naturally expressed us-
                                         This rapid recent progress of machine learning (ML) has           ing fine-grain control flow and heterogeneous computation
                                         been characterized by the co-evolution of ML models, ac-          across accelerators. System designers have adopted inge-
                                         celerator hardware, and the software systems that tie the         nious techniques to execute pipelined (Narayanan et al.,
                                         two together. This co-evolution poses a danger that systems       2021; Rasley et al., 2020; Narayanan et al., 2019; Huang
                                         become over-specialized to current workloads and fail to          et al., 2019) and homogeneous MoE (Lepikhin et al., 2020;
                                         anticipate future needs. In this paper, we describe PATH -        Fedus et al., 2021) models on MPI-style systems, but as we
                                         WAYS, a new system built for distributed ML. PATHWAYS is
                                                                                                           argue in detail later, the MPI programming model is too
                                         designed to target specific capabilities that we believe will     restrictive both for users and for the underlying system.
                                         be needed by future ML workloads (Dean, 2021) – and are
                                         therefore needed today to support research into those work-       On the other hand, with each new generation of accelerators,
                                         loads – but which are poorly supported by state-of-the-art        ML clusters are becoming increasingly heterogeneous (Jeon
                                         systems.                                                          et al., 2019; Chaudhary et al., 2020; Weng et al., 2022). Pro-
                                                                                                           viding exclusive access to large “islands” of homogeneous
                                         For example, most of today’s state-of-the-art ML workloads        accelerators connected over high-bandwidth interconnects
                                         use a “single program multiple data” (SPMD) model, in-            is expensive, and often wasteful as a single user program
                                         spired by MPI (Clarke et al., 1994), where all accelerators       must try to keep all of the accelerators continuously busy.
                                         run the same computation in lockstep and communication            Such constraints are further driving researchers towards
                                         between accelerators is described by collectives like AllRe-      “multiple program multiple data” (MPMD) computations
                                         duce. Recently, researchers have begun to run into the limits     that allow more flexibility by mapping sub-parts of the over-
                                            1
                                              Google. Correspondence to: PATHWAYS authors <pathways-       all computation to a collection of more readily available
                                         mlsys@google.com>.                                                smaller islands of accelerators. To increase utilization, some
                                                                                                           ML hardware resource management researchers (Xiao et al.,
                                         Proceedings of the 5 th MLSys Conference, Santa Clara, CA, USA,   2020; Bai et al., 2020; Yu and Chowdhury, 2020; Wang et al.,
                                         2022. Copyright 2022 by the author(s).
                                                                                                           2021; Lim et al., 2021; Zhao et al., 2022; Weng et al., 2022)

## Page 2

Pathways: Asynchronous Distributed Dataflow for ML

multiplex hardware in a fine-grained manner between work-        sion on some of these properties and how they typically
loads, enabling workload elasticity, and improving fault         influence distributed ML systems. Here, we focus on how
tolerance.                                                       some of the design and implementation choices of existing
                                                                 distributed ML systems make it hard for them to support
Finally, researchers are beginning to standardize on a set
                                                                 large, sparse or irregular models.
of foundation models (Bommasani and et. al., 2021; Dean,
2021) that are trained on large data at scale and are adapt-     Distributed ML systems for training state-of-the-art SPMD
able to multiple downstream tasks. Training and inference        models often adopt a multi-controller architecture where the
for such models offers opportunities for improving clus-         same client executable is run directly on all the hosts in the
ter utilization by multiplexing resources across many tasks,     system, taking exclusive ownership of the resources on those
and efficiently sharing state between them. For example,         hosts for the duration of the program execution. Examples
several researchers might concurrently fine-tune (Houlsby        of this architecture include MPI (Clarke et al., 1994), Py-
et al., 2019; Zhang et al., 2021) a foundation model for         Torch (Paszke et al., 2019), JAX (Bradbury et al., 2018), and
different tasks, using the same accelerators to hold the fixed   more recent configurations of TensorFlow (Shazeer et al.,
foundation model layers. Training or inference over shared       2018; Agrawal et al., 2019). The key advantage of this
sub-models can benefit from techniques that allow examples       architecture is the low latency for dispatching accelerator
from different tasks to be combined in a single vectorized       computations (see Figure 1a) since an identical copy of the
batch to get better accelerator utilization (Crankshaw et al.,   user’s code runs on each of the accelerator hosts and dis-
2017).                                                           patch involves communication only over (relatively) fast
                                                                 PCIe links. All other communication across hosts only hap-
This paper describes our system, PATHWAYS, which
                                                                 pens through collectives that use dedicated interconnects
matches the functionality and performance of state of the art
                                                                 like NVLink (Foley and Danskin, 2017) and ICI (Jouppi
ML systems, while providing the capabilities needed to sup-
                                                                 et al., 2020) without going via host memory. However, this
port future ML workloads. PATHWAYS uses a client-server
                                                                 architecture is a poor match for modern ML workloads that
architecture that enables PATHWAYS’s runtime to execute
                                                                 use pipelining or computational sparsity. Any communica-
programs on system-managed islands of compute on behalf
                                                                 tion beyond standard collectives in multi-controller systems
of many clients. PATHWAYS is the first system designed
                                                                 requires users to implement their own coordination primi-
to transparently and efficiently execute programs spanning
                                                                 tives. The multi-controller approach also typically assumes
multiple “pods” of TPUs (Google, 2021), and it scales to
                                                                 exclusive ownership of hardware resources. This not only
thousands of accelerators by adopting a new dataflow exe-
                                                                 shifts the responsibility of ensuring high utilization of the
cution model. PATHWAYS’s programming model makes it
                                                                 expensive accelerators on to the user, but also complicates
easy to express non-SPMD computations and enables cen-
                                                                 the design of features like resource virtualization and multi-
tralized resource management and virtualization to improve
                                                                 plexing that are needed to build efficient cluster-wide ML
accelerator utilization.
                                                                 infrastructure.
In the remainder of the paper we first discuss the limitations
                                                                 Single-controller systems such as TensorFlow v1 (Abadi
of current distributed ML systems and motivate our design
                                                                 et al., 2016) offer a very general distributed dataflow model,
choices for PATHWAYS (§2), and next describe the flexible
                                                                 including optimized in-graph control flow (Yu et al., 2018).
programming model that PATHWAYS supports (§3). We de-
                                                                 A TensorFlow (TF) Python client builds a computation
scribe PATHWAYS’s architecture (§4), highlighting how we
                                                                 graph and hands it off to a coordinator runtime, which
have addressed the key limitations of older client-server ML
                                                                 partitions the graph into a subgraph for each worker and
systems using a sharded dataflow model and asynchronous
                                                                 delegates the execution of the subgraphs to local runtimes
gang-scheduling. We present both micro-benchmarks and
                                                                 on workers. Coordination between workers is performed
end-to-end evaluations using real ML models that demon-
                                                                 using data- and control-edges passing messages over the
strate we have met the goal of matching the performance
                                                                 datacenter network (DCN). While the single-controller de-
of state-of-the-art multi-controllers for realistic workloads
                                                                 sign offers a flexible programming model and virtualization
(§5), and validate that PATHWAYS’s mechanisms are well
                                                                 of resources, it presents implementation challenges.
suited to support the features needed for the research and
deployment of novel and efficient ML methods.                    Firstly, while multi-controller systems only require com-
                                                                 munication over PCIe to dispatch accelerator computations
2    D ESIGN M OTIVATION                                         (Figure 1a), clients in single-controller systems are “farther
                                                                 away” and the dispatch latency involves communication
The design choices of distributed ML systems are often           over DCN, typically an order of magnitude slower than PCIe
driven by the properties of the underlying target hardware       (Figure 1b). Secondly, to support concurrent execution of
accelerators. We refer readers to Appendix A for a discus-       MPMD programs with SPMD sub-computations, each span-

## Page 3

Pathways: Asynchronous Distributed Dataflow for ML

           step k   step k+1
   Host                                 Ctrlr     step k           step k+1        Ctrlr                step k
                                 read                                                                                      DCN message
  Ctrlr
                                                                                   Host                              R     Enqueue (PCIe)
    Dev                                 Host      step k            step k+1
                                                                                   Dev                                     Completion (PCIe)
                                        Dev
    Dev                                                                            Host         S                          Host op
  Ctrlr                                 Host      step k           step k+1        Dev                                     Device compute
   Host                          read   Dev                                                         R            S
                                                                                                                         S Send
                                                                                   Host
                                                                                   Dev
                                                                                                                         R Receive
                                                                                                                           Wait
                                                                                                                           Collective operation
          (a) JAX/PyTorch SPMD                      (b) TF1 SPMD                           (c) TF1 non-SPMD

Figure 1. Comparison of dispatch overheads and communication patterns between multi-controller and single-controller systems. (a) Jax
or PyTorch SPMD independently enqueues accelerator computations asynchronously over fast PCIe; (b) TensorFlow v1 SPMD requires
control messages over slower DCN; (c) TensorFlow v1 non-SPMD programs require cross-host coordination or data transfer through
explicit send (S) and recv (R) ops.

ning a subset of accelerators drawn from a shared cluster,             PATHWAYS combines the flexibility of single-controller
the runtime must have some mechanism to support gang-                  frameworks with the performance of multi-controllers. We
scheduling of accelerator computations. Gang-scheduling is             adopt a single-controller model since we believe it offers
essential in the case of TPUs, since they are single-threaded          much better opportunities than multi-controller for novel and
and only run non-preemptible kernels, so the system will               efficient ML computation, both by exploiting computational
deadlock if communicating computations are not enqueued                sparsity and heterogeneity, and by enabling cluster man-
in a consistent order. Even for GPUs or other accelerators             agement systems that promote sharing and virtualizing re-
that can execute concurrent computations, gang scheduling              sources. Our design differs from older single-controller ML
allows more efficient execution of collectives (Feitelson and          systems in that it uses asynchronous dispatch to match the
Rudolph, 1992). Single-controller systems for ML therefore             performance of multi-controller systems, supports central-
require a distributed scheduling mechanism to order the                ized resource management and scheduling with first-class
computations enqueued on behalf of different programs. Fi-             support for gangs of SPMD accelerator computations, and
nally, a system for modern ML workloads must be designed               uses a sharded dataflow system for efficient coordination.
to run computations distributed over thousands of accelera-
tors, with first class support for sharded representations and         3       PATHWAYS P ROGRAMMING M ODEL
data structures. For instance, a naive dataflow graph repre-
senting an edge between an M-way sharded computation                  We have implemented support to target PATHWAYS from
and an N-way sharded computation would require M + N                  source programs written in TensorFlow and JAX, but we
nodes and M × N edges, rapidly becoming unwieldy.                     concentrate on JAX for the evaluation in this paper. JAX
                                                                      users can explicitly wrap standard Python code with dec-
The implementation choices made by TF v1 were over-
                                                                      orators to indicate fragments that should be compiled into
specialized to assume a single, smallish, exclusively-owned
                                                                      (potentially SPMD) XLA computations. These XLA compu-
island of accelerators. This over-specialization makes it
                                                                      tations are usually characterized by known input and output
practically infeasible to use TF for contemporary or future
                                                                      types and shapes, bounded loops, and with few (if any) con-
ML workloads. While TF can run computations that require
                                                                      ditionals (see Appendix B for more details) making it feasi-
cross-host coordination or data transfer through send and
                                                                      ble to estimate the resource requirements of computations
recv ops (Figure 1c), host side work at the destination like
                                                                      in advance. We refer to these computations with known
dispatching the accelerator computation is triggered only
                                                                      resource requirements as “compiled functions”. Each such
after the transfer is completed. In programs involving many
                                                                      function maps to a single (sharded) computation node in a
cross-host transfers, for example pipelined models with a
                                                                      PATHWAYS program.
large number of stages, these dispatch latencies accumulate,
leading to inefficient accelerator utilization. While TF v1            JAX today cannot scale beyond a single TPU pod since JAX
users can (inefficiently) enforce a consistent ordering for            programs that run in multi-controller configurations transfer
gang-scheduling within a single program, by using control              all data using XLA collectives, and these are only currently
edges, the lack of a centralized scheduler in single-controller        available over ICI on TPU. PATHWAYS can be used as a plug-
systems like TF v1 makes it impossible to ensure consis-               in replacement for the JAX backend, allowing JAX code to
tent ordering between computations across programs. TF                 run unmodified except that SPMD computations now have
also materializes the full sharded computation graph, which            access not just to the locally connected TPU cores, but to
introduces substantial overhead in both graph serialization            as many cores as are provisioned in the system. And since
and execution when the number of shards reaches into the               PATHWAYS can communicate over both ICI and DCN, it
thousands, leading to millions of graph edges between sub-             allows JAX programs to scale for the first time to multiple
computations.                                                          TPU pods, containing many thousands of TPU cores.

## Page 4

Pathways: Asynchronous Distributed Dataflow for ML

def get_devices(n):                                              et al., 2016) to represent and execute distributed CPU com-
  """Allocates `n` virtual TPU devices on an island."""          putations, and Python programming frameworks including
  device_set = pw.make_virtual_device_set()
  return device_set.add_slice(tpu_devices=n).tpus                JAX (Bradbury et al., 2018) and TensorFlow APIs. By lever-
a = jax.pmap(lambda x: x * 2., devices=get_devices(2))
                                                                 aging these building blocks we are able to focus on the novel
b = jax.pmap(lambda x: x + 1., devices=get_devices(2))           coordination aspects of PATHWAYS, while being able to run
c = jax.pmap(lambda x: x / 2., devices=get_devices(2))           existing ML models with minimal code changes.
@pw.program # Program tracing (optional)
def f(v):
  x = a(v)
                                                                 4.1   Resource Manager
  y = b(x)
  z = a(c(x))                                                    A PATHWAYS backend consists of a set of accelerators
  return (y, z)                                                  grouped into tightly-coupled islands that are in turn con-
print(f(numpy.array([1., 2.])))                                  nected to each other over DCN (Figure 3). PATHWAYS has a
# output: (array([3., 5.]), array([2., 4.]))                     “resource manager” which is responsible for the centralized
                                                                 management of devices across all of the islands. A client
Figure 2. Python user code example for PATHWAYS running          may ask for “virtual slices” of the island with specific 2D or
sharded computations across multiple islands of TPU.             3D mesh shapes that suit their communication pattern. Each
                                                                 virtual slice contains “virtual devices“ that allow the client
The ability to run unmodified JAX code is convenient but         to express how computations are laid out on the mesh. The
does not unlock the full performance of PATHWAYS. A              resource manager dynamically assigns physical devices for
PATHWAYS user may request sets of “virtual devices”, with        virtual devices satisfying the desired interconnect topology,
optional constraints on the device types, locations or inter-    memory capacity, etc.
connect topology, and is then able to place specific compiled    Our initial resource manager implementation uses a simple
functions on those devices (Figure 2). The system will auto-     heuristic that attempts to statically balance load by spread-
matically handle all data movement and resharding between        ing computations across all available devices, and keeps a
dependent computations.                                          one to one mapping between virtual and physical devices.
By default, we convert each compiled function into a stan-       If future workloads require it we can adopt a more sophisti-
dalone PATHWAYS program containing just one (sharded)            cated allocation algorithm, for example taking into account
computation, meaning that if a user wants to run many func-      the resource requirements of all client computations and
tions back to back, a separate Python call and RPC from          the current state of the system to approximate an optimal
client to coordinator is required for each function. We there-   allocation of physical devices to computations.
fore also implemented a new program tracer (Figure 2)            PATHWAYS allows backend compute resources to be added
that a user can wrap around a block of Python code that          and removed dynamically, with the resource manager track-
calls many compiled functions. The tracer generates a sin-       ing available devices. The layer of indirection between vir-
gle PATHWAYS program where each compiled function is             tual and physical devices, as enabled by our single-controller
represented by a computation node in a dataflow graph.           design, will allow us in future to support features like trans-
JAX’s philosophy of supporting transforms of traced code         parent suspend/resume and migration, where a client’s vir-
is a good match for the research directions we want to ex-       tual devices are temporarily reclaimed or reassigned without
plore. For example, JAX has a companion library called           the need for cooperation from the user program.
FLAX (Heek et al., 2020) that is used to express layered
DNN models, and we have written a library that automati-         4.2   Client
cally converts a FLAX model into a pipelined PATHWAYS
                                                                 When the user wants to run a traced program, it calls the
program. In addition, JAX supports transforms to vectorize
                                                                 PATHWAYS client library which first assigns virtual devices
“per-example” Python functions, producing efficient batched
                                                                 to any computations that have not been run before, and regis-
code, and such transforms are a good basis for exploring
                                                                 ters the computations with the resource manager, triggering
new forms of data-dependent vectorized control flow, as we
                                                                 the servers to compile the computations in the background.
briefly describe later (§6.3).
                                                                 The client then constructs a device location-agnostic PATH -
                                                                 WAYS intermediate representation (IR) for the program, ex-
4    PATHWAYS S YSTEM A RCHITECTURE                              pressed as a custom MLIR (Lattner et al., 2021) dialect.
                                                                 The IR is progressively “lowered” via a series of standard
                                                                 compiler passes, which eventually output a low-level repre-
PATHWAYS builds extensively on prior systems, including          sentation that includes the physical device locations. This
XLA (TensorFlow, 2019) to represent and execute TPU              low-level program takes into account the network connec-
computations, TensorFlow graphs and executors (Abadi             tivity between physical devices and includes operations to

## Page 5

Pathways: Asynchronous Distributed Dataflow for ML

   Sharded Dataflow Program
           (Plaque)
                                                     Datacenter Network (RDMA)                             Gang scheduling
                                                                                                 Client       run program
              B

   A                       A
                                                                          A
               C                                      B
       Transfer subgraph

       Host (many per island)
       Resource Manager (global)    Accelerator
                                                            C
                                     Slices with
       Scheduler (per island)
                                       private
       Executor (per device)
                                   interconnects
       Collective operations                                                                                                 Time
                                                                  Model Components


Figure 3. PATHWAYS system overview. (Left) Distributed computation expressed as a DAG where each node represents an individual
compiled function, and edges between nodes represent data flows between functions. (Middle) Resource Manager allocates subsets
of an island’s accelerators (”virtual slices”) for each compiled function. (Right) Centralized schedulers for each island gang-schedule
computations that are then dispatched by per-shard executors. Red arrows indicate control messages, blue arrows show data-path transfers.

transfer outputs from a source computation shard to the lo-                output data tuples tagged with a destination shard, so when
cations of its destination shards, including scatter and gather            performing data-parallel execution N data tuples would
operations when a data exchange is required. It is efficient               flow, one between each adjacent pair of IR nodes.
to repeatedly run the low-level program in the common case
                                                                           The coordination runtime must also support sparse data
that the virtual device locations do not change, and the pro-
                                                                           exchanges along sharded edges, in which messages can be
gram can be re-lowered if the resource manager changes the
                                                                           sent between a dynamically chosen subset of shards, using
mapping between virtual and physical devices.
                                                                           standard progress tracking mechanisms (Akidau et al., 2013;
The client in older single controller systems can quickly be-              Murray et al., 2013) to detect when all messages for a shard
come a performance bottleneck as it coordinates thousands                  have been received. Efficient sparse communication is a
of individual computations and data buffers corresponding                  requirement to avoid the DCN becoming a bottleneck for
to each shard of computations spread across thousands of                   data-dependent control flow on accelerators, which is one
accelerators. The PATHWAYS client uses a sharded buffer                    of the key capabilities that we want PATHWAYS to enable.
abstraction to represent a logical buffer that may be dis-
                                                                           The coordination substrate is used to send DCN messages
tributed over multiple devices. This abstraction helps the
                                                                           that are in the critical path for transmitting scheduling mes-
client scale by amortizing the cost of bookkeeping tasks
                                                                           sages and data handles (Figure 4), so it must send critical
(including reference counting) at the granularity of logical
                                                                           messages with low latency, and batch messages destined for
buffers instead of individual shards.
                                                                           the same host when high throughput is required.
4.3    Coordination implementation                                         It is also convenient to use an extensible, general-purpose,
                                                                           dataflow engine to handle DCN communication, since this
PATHWAYS relies on P LAQUE for all cross-host coordination                 means that PATHWAYS can also use it for background house-
that uses DCN. P LAQUE is an existing (closed-source) pro-                 keeping tasks such as distributing configuration information,
duction sharded dataflow system used at Google for many                    monitoring programs, cleaning them up, delivering errors
customer-facing services where high-fanout or high-fanin                   on failures, and so on.
communication is necessary, and both scalability and latency
are important. The low-level PATHWAYS IR is converted                      We believe that it would be feasible to re-implement the full
directly to a P LAQUE program, represented as a dataflow                   PATHWAYS design using other distributed frameworks such
graph. PATHWAYS has stringent requirements for its coordi-                 as Ray (Moritz et al., 2018) rather than P LAQUE to realize
nation substrate, all of which are met by P LAQUE.                         the low-level coordination framework. In such an imple-
                                                                           mentation, PATHWAYS executors and schedulers would be
First, the representation used to describe the PATHWAYS IR                 replaced by long-running Ray actors that would implement
must contain a single node for each sharded computation, to                PATHWAYS scheduling on top of the underlying Ray clus-
ensure a compact representation for computations that span                 ter scheduling, and executors could use PyTorch for GPU
many shards, i.e. a chained execution of 2 computations A                  computation and collectives. Some additions might be re-
and B with N computation shards each should have 4 nodes                   quired to attain comparable performance (see §5) because
in the dataflow representation: Arg −   → Compute(A) −   →                 Ray lacks, for example, an HBM object store, or primi-
Compute(B) −    → Result, regardless of the choice of N . In               tives to efficiently transfer remote objects over the GPU
the P LAQUE runtime implementation each node generates                     interconnect.

## Page 6

Pathways: Asynchronous Distributed Dataflow for ML

      Client                       run program                                 Client                   run program

                           stall
       Host                        send                                         Host                   send

       Dev                                                                      Dev
                                      ICI      stall                                                          ICI
       Host                recv                        send                     Host            recv                send

       Dev                                                                      Dev
                                                          ICI                                                          ICI
       Host                                 recv                                Host            recv

       Dev                                                                      Dev

                      (a) Sequential dispatch                                               (b) Parallel dispatch

Figure 4. Sequential vs. Parallel dispatch for a three-node program. When a computation’s on-device execution time is shorter than the
time spent in scheduling, resource allocation, and coordination, the asynchronous pipeline stalls because of host-side work in sequential
dispatch. Parallel asynchronous dispatch overcomes this bottleneck by running the host-side work in parallel, exploiting the statically
known resource usage of regular compiled functions. Schedulers are omitted for brevity.

4.4   Gang-scheduled dynamic dispatch                                 The above design works well when a predecessor node’s
                                                                      computation takes longer than the time spent in scheduling,
As discussed previously (§2), one requirement for support-
                                                                      resource allocation, and coordination between hosts. How-
ing SPMD computations on a shared set of accelerators is to
                                                                      ever if the computation time is too short, which is the case
support efficient gang-scheduling. The PATHWAYS runtime
                                                                      shown in the figure, the asynchronous pipeline stalls and
includes a centralized scheduler per island that consistently
                                                                      the host-side work becomes the critical bottleneck for exe-
orders all of the computations in the island. As PATHWAYS
                                                                      cuting the overall sequence of computations. Given that the
enqueues a program for execution, the P LAQUE dataflow
                                                                      compiled functions are all regular, a successor node’s input
program is responsible for (i) enqueueing the execution of
                                                                      shapes can in practice be computed before the predecessor
local compiled functions at each accelerator, with buffer
                                                                      computation was even enqueued.
futures as inputs; (ii) enqueueing network sends to remote
accelerators for the buffer futures output by function ex-            We therefore introduce a novel parallel asynchronous dis-
ecutions; and (iii) communicating with the scheduler to               patch design shown in Figure 4b, which exploits the stati-
determine a consistent order of function executions across            cally known resource usage of regular compiled functions
all programs running on the island. The scheduler must                to run most of the host-side work for a computation’s nodes
implement policies for allocating accelerators at a time-             in parallel, rather than serializing the work for a node to hap-
scale of milliseconds. Our current implementation simply              pen after its predecessors have been enqueued. Since work
enqueues work in FIFO order, but more sophisticated sched-            can only be scheduled in parallel when functions are regular,
ulers might for example reorder computations based on                 PATHWAYS treats parallel scheduling as an optimization and
estimated execution times.                                            falls back to the traditional model when a node’s resource
                                                                      requirements are not known until a predecessor computation
4.5   Parallel asynchronous dispatch                                  has completed (e.g., due to data-dependent control flow).
                                                                      When a subgraph of a computation can be scheduled stati-
When running computations on accelerators, systems can                cally, the program sends a single message (describing the
take advantage of asynchronous APIs to overlap computa-               entire subgraph) to the scheduler, which is able to sequence
tion with coordination (Kwon et al., 2020). Consider the              the execution of all the active shards in the subgraph back
three-node graph in Figure 4a, where the squares correspond           to back. The use of a single message is designed to min-
to three nodes A, B, and C running on accelerators attached           imize network traffic, but does not require the scheduler
to hosts A, B, and C. All node computations are regular               to actually enqueue all the subgraph’s shards as a batch:
compiled functions. Host A enqueues node A, receives a                computations may still be interleaved with those submitted
future for A’s outputs, and transmits the future to host B.           by other concurrently executing programs. We evaluate the
Host B allocates B’s inputs, transmits the input buffer ad-           cost of different dispatch mechanisms in §5.
dresses to host A, and performs most of the preparatory
work to launch node B’s function. When node A completes,               4.6   Data management
its outputs are sent via the accelerator interconnect directly
into node B’s input buffers, and then host B starts node B.            Each host manages a sharded object store that is similar to
The latency between one node completing and the next node              Ray’s object stores (Moritz et al., 2018), but extended to also
starting can be made to be little more than the data transfer          track buffers held in accelerator HBM at each shard. Client
time.                                                                  programs can hold references to objects in remote host or

## Page 7

Pathways: Asynchronous Distributed Dataflow for ML

                                                                                                                                                          JAX      [16 hosts (B)]
                                                                                                                                                          JAX      [512 hosts (A)]
                              104                                                                                       103                               Pathways [16 hosts (B)]




    Computations per second                                                                   Computations per second
                                                                                                                                                          Pathways [512 hosts (A)]
                              103

                              102                                                                                       102

                              101
                                        JAX-F       JAX-O       PW-O          Ray-O                                     101            16 host        512 host
                              100       PW-F        Ray-F       Ray-C         TF-O                                                     convergence    convergence
                                        PW-C        TF-C                                                                               at 2.39ms      at 35ms
                                    2     4     8     16   32      64   128    256    512                                       10 1       100            101           102
                                                      Number of hosts                                                                    Computation time (in ms)

Figure 5. Dispatch overhead of PATHWAYS compared to TF, JAX,                                Figure 6. Smallest computation to match throughput between
and Ray. PATHWAYS outperforms single-controller systems like                                PATHWAYS and JAX, masking the single-controller overhead.
TF and Ray on all configurations, and matches the performance of                            PATHWAYS matches JAX throughput for a computation size of at
multi-controller JAX in Fused (-F) and Chained (-C) configurations                          least 2.3 ms for 16 hosts with 128 TPUs on configuration (B), and
for up to 1000 and 256 TPU cores, respectively. Each computation                            for a computation size of at least 35 ms for 512 hosts with 2048
comprises a single scalar AllReduce followed by a scalar addition.                          TPUs on configuration (A).


accelerator memory, and the client and servers refer to them                                specific aspects of PATHWAYS’s distributed system perfor-
using opaque handles that allow the system to migrate them                                  mance, and show pipelined performance of a TF model
if needed. Intermediate program values are also kept in the                                 running on PATHWAYS.
object stores, for example while the system is waiting to
transfer them between accelerators, or pass them to a subse-                                5.1                          Single-controller dispatch overheads
quent computation. The objects are tagged with ownership
labels so that they can be garbage collected if a program                                   Our first experiment is a micro-benchmark to compare the
or client fails. We can use simple back-pressure to stall                                   overheads of JAX multi-controller with single-controller
a computation if it cannot allocate memory because other                                    frameworks. We construct programs that repeatedly run
computations’ buffers are temporarily occupying HBM.                                        a trivial gang-scheduled computation containing a single
                                                                                            AllReduce of a scalar followed by a scalar addition, feeding
                                                                                            the output of one computation to the input of the next. We
5                             E VALUATION                                                   measure the throughput: the number of computations per
For evaluating JAX, PATHWAYS, and TensorFlow on TPU                                         second that execute on the accelerators. We compare three
we use three different configurations. Configuration (A)                                    ways that the user code can enqueue the computations:
has 4 TPUs per host, and the largest instance we report                                     • OpByOp (-O): The user code contains a separate call for
on has 512 hosts, resulting in 2048 total TPUs connected                                      each execution of the computation.
via ICI. Configuration (B) has 8 TPUs per host, and the                                     • Chained (-C): The user code contains a series of calls
largest instance we report on has 64 hosts, and a total 512                                   each of which executes a chain of 128 nodes, where each
TPUs. Configuration (C) uses four islands of TPUs, where                                      node executes the computation. The system executes the
each island has 4 hosts and 32 TPUs. We note in the text                                      entire chain in response to a single client call.
when experiments use a subset of the TPUs of a particular                                   • Fused (-F): The user code contains a series of calls each
configuration.                                                                                of which executes a single computation node, where the
When evaluating Ray on GPU we use Ray v1.3 and PyTorch                                        node contains a chain of 128 computations.
1.8.1 running on p3.2xlarge VMs1 with hosts connected                                       For JAX multi-controller, OpByOp means JIT-compiling
via DCN and scheduled using Amazon placement groups.                                        a function containing one computation and calling it re-
We mostly compare PATHWAYS against multi-controller                                         peatedly from Python, and Fused means JIT-compiling a
JAX, since JAX has demonstrated state of the art perfor-                                    function containing a chain of computations. There is no
mance in industry standard benchmarks (Mattson et al.,                                      analog of Chained for a multi-controller. For PATHWAYS,
2020) and we can easily run JAX and PATHWAYS (PW) on                                        OpByOp and Fused use the same JAX source as for the
identical hardware configurations. We also compare against                                  multi-controller, and Chained uses the PATHWAYS program
TensorFlow (TF) and Ray in micro-benchmarks, to examine                                     tracer to form a multi-node program where each node con-
                                                                                            tains a simple computation. TF is similar to PATHWAYS,
                1
                       These VMs have 1×V100 GPU and 8×CPU cores.                           where we construct the same TPU computations and ex-

## Page 8

Pathways: Asynchronous Distributed Dataflow for ML


                               3000      Parallel                                                mance of Ray and PATHWAYS are not directly comparable
                                         Sequential                                              since they use different hardware, but we interpret the re-
                               2500




     Computations per second
                                                                                                 sults to suggest that, if the full PATHWAYS design were
                               2000                                                              implemented substituting Ray for P LAQUE, it should be pos-
                                                                                                 sible to achieve comparable performance. Out of the box,
                               1500
                                                                                                 Ray shows about an order of magnitude worse performance
                               1000                                                              per computation than PATHWAYS, but that is unsurprising
                               500                                                               since Ray can execute general-purpose Python actors and
                                                                                                 PATHWAYS is specialized to TPU computations launched
                                 0
                                      14 8 16    32             64                  128          from C++. With careful attention to engineering, it might
                                                      Number of pipeline stages
                                                                                                 be possible to add fast paths to Ray, such as an on-GPU
                                                                                                 object store and primitives to transfer objects efficiently over
Figure 7. Parallel vs. Sequential Async Dispatch in PATHWAYS.
                                                                                                 the GPU interconnect, that eliminate most of its additional
Each pipeline stage runs on a different set of 4 TPU cores (different
host) transferring data to next stage via ICI. With parallel async
                                                                                                 overheads. TensorFlow is slow when running over many
dispatch, PATHWAYS amortizes the fixed client overhead and the                                   cores because it uses a centralized barrier, implemented with
scheduling overhead for large number of pipeline stages.                                         control edges, to serialize the gang-scheduled computations.
                                                                                                 Figure 6 varies the amount of time spent in each computa-
ecute them using TF graphs instead of PATHWAYS. For                                              tion to find the smallest computation for which PATHWAYS
Ray, OpByOp means executing a separate actor method                                              matches JAX’s throughput. For 16 hosts with 128 TPUs on
for each computation which executes a PyTorch AllReduce.                                         configuration (B), parity is reached with only 2.3 ms, and
Chained means chaining a sequence of actor methods (by                                           even for 512 hosts with 2048 TPUs on configuration (A),
passing Ray futures), each of which executes a single Py-                                        a computation of at least 35 ms masks all of PATHWAYS’s
Torch AllReduce. Fused means executing a single actor                                            single-controller overhead.
method which runs a chain of PyTorch AllReduce com-
mands in a loop.                                                                                 Our next micro-benchmark, also on configuration (B), evalu-
                                                                                                 ates the benefit of the parallel asynchronous dispatch mech-
Figure shows the result. Note that OpByOp is a worst-case                                        anism described in §4.5. We construct a more realistic
experiment that is not idiomatic for any of the frameworks,                                      pipeline benchmark in which the simple computations from
and it is present merely to stress the underlying systems. As                                    the earlier benchmark are again chained together, but now
expected, for OpByOp the JAX multi-controller throughput                                         each computation runs on a different set of 4 TPU cores,
is much better than the single-controller systems, particu-                                      each on a different host, and data output from one com-
larly as the number of accelerators increases. Most of PATH -                                    putation must be sent via ICI before the next computation
WAYS ’s overhead comes from the fact that the client waits                                       can execute. Figure 7 shows three “phases”: at first the
until the coordinator has enqueued one computation and                                           fixed client overhead is amortized as the number of hosts
returned its output handles before enqueueing the next. We                                       increases; then the increasing transfer costs of adding more
could eliminate most of this overhead by allowing user code                                      stages begin to dominate; finally the system starts to amor-
to proceed in parallel with the enqueue RPC, and opportunis-                                     tize the fixed scheduling overhead. Eventually we expect
tically batching multiple small computations into a single                                       that transfer overheads would dominate again. For compari-
PATHWAYS program. We have not focused on optimizing                                              son, we also show the performance when we force the PATH -
overheads of very small computations since, on real models                                       WAYS dataflow execution to use sequential asynchronous
with computations involving more than scalars, PATHWAYS                                          dispatch, and wait for one computation to be enqueued be-
already matches the performance of multi-controller JAX                                          fore enqueueing the next, to measure the benefit we get from
(see §5.3). Once enough work is Fused into a single node                                         parallel asynchronous dispatch.
PATHWAYS matches JAX’s performance up to 1000 TPU
cores, and PATHWAYS Chained outperforms JAX OpByOp                                               5.2   Multi-tenancy
up to 256 cores, because PATHWAYS can execute back-to-
back accelerator computations directly from C++ while JAX                                        We validate in Figure 8 (performed on configuration (B))
OpByOp transitions to Python for every computation.                                              that PATHWAYS is able to time-multiplex accelerators be-
                                                                                                 tween concurrent programs. PATHWAYS can achieve at
TensorFlow and Ray suffer from their lack of a device ob-                                        least the same aggregated throughput as JAX when multiple
ject store: Ray must transfer the result of a computation                                        clients concurrently submit different PATHWAYS programs,
from GPU to DRAM before returning the object handle to                                           i.e., there is no overhead to context switch between programs
the client, while TensorFlow transfers the data back to the                                      from different clients, at least when their resources concur-
client. This overhead hurts their OpByOp performance but                                         rently fit in HBM (traces in Appendix D). As already shown
is largely amortized for Chained and Fused. The perfor-

## Page 9

Pathways: Asynchronous Distributed Dataflow for ML
                                104




      Computations per second
                                103



                                            PW (0.04)      PW (2.4)            JAX (1.04)
                                            PW (0.33)      JAX (0.04)          JAX (2.4)
                                            PW (1.04)      JAX (0.33)
                                102
                                      1   2      4    8     16      32    64     128        256
                                                      Number of clients

Figure 8. Aggregate throughput of concurrent programs (compute                                    Figure 9. Traces of a sample of cores on PATHWAYS showing inter-
times in ms). PATHWAYS time-multiplexes accelerators between                                      leaving of gang-scheduled concurrent programs with proportional-
programs efficiently incurring no overhead to context switch.                                     share ratios of 1:1:1:1 (Upper) and 1:2:4:8 (Lower) between 4
                                                                                                  clients.

in Figure 6, the degree of concurrency required to match                                          Table 1. Training throughput (tokens/s) of Text-to-text Transformer
the throughput is lower for larger computation sizes since                                        model configurations from (Raffel et al., 2019) on JAX multi-
the TPU cores reach full utilization sooner. It is noteworthy                                     controller and PATHWAYS.
that the maximum throughput of PATHWAYS exceeds that                                                 Model        Params     TPU cores       JAX     PATHWAYS
that of JAX for very small computations, achieving higher                                            T5-Base       270M            32        618k         618k
TPU utilization. This is because a PATHWAYS worker can                                               T5-Large      770M            32       90.4k        90.4k
accept more computations from remote clients than JAX                                                T5-3B            3B          512      282.8k       282.8k
can dispatch using Python locally.                                                                   T5-11B          11B          512       84.8k        84.8k

Figure 9 shows traces of a sample of 128 cores on PATH -
WAYS for the above workload. This experiment highlights                                           of running JAX models on PATHWAYS, which corroborates
that PATHWAYS performs gang-scheduling of programs sub-                                           the finding that the performance of the two systems is com-
mitted by 4 independent clients while controlling allocation                                      parable across a broad range of settings.
of accelerator time for fairness; for example, the scheduler
                                                                                                  Next, we compare the performance of PATHWAYS when
can enforce proportional share in this multi-tenancy setting.
                                                                                                  training a Transformer-based language model with a
                                                                                                  Decoder-only architecture on configurations (B) and (C).
5.3        Large scale model performance
                                                                                                  For this experiment, we use a model expressed in Python
Finally, we show the performance of PATHWAYS in train-                                            using TF. The model consists of 62 Transformer layers with
ing real machine learning models that can be expressed as                                         a model dimension of 2048 and a hidden dimension of 8192,
SPMD programs. We compared JAX and TF models run-                                                 which results in 3 billion parameters in total. We compare an
ning on their native systems to the same models running                                           SPMD configuration to a pipeline using a GPipe-like sched-
on PATHWAYS, and verified that at numerical results are                                           ule (Huang et al., 2019). The pipelined model is split into
identical, so we focus only on performance.                                                       multiple stages with balanced computation in each stage.
                                                                                                  Since the first stage has an extra embedding lookup layer
We first compare to JAX multi-controller running a Trans-                                         and the last stage has an extra softmax layer, we took out
former model with an Encoder-Decoder architecture that                                            one Transformer layer from the first and last stage to balance
is used for several text-to-text natural language processing                                      the amount of compute per stage. Each stage is assigned to
tasks. We use model configurations from (Raffel et al.,                                           a different set of accelerators spanning multiple hosts.
2019) and run the experiments on TPUv3s with 16GB mem-
ory per accelerator. Table 1 shows the training throughput                                        Table 2 shows the training throughput for different numbers
(tokens/second) for Text-to-text Transformer model with                                           of stages (S) and micro-batches (M), while keeping the
various model sizes (up to 11 billion parameters), training                                       global batch size and training hyperparameters fixed.2 The
on different number of accelerators. As expected, since the                                       number of examples per micro-batch is fixed at 4 for all
model code is the same, the models trained on JAX and                                             cases, and, hence, the global batch size per step is 2048 for
PATHWAYS achieve the same perplexity in the same number                                           the 128-core configurations (8192 for the 512-core one).
of steps. Over all tested model sizes, the two systems show                                           2
                                                                                                        Unlike Megatron (Shoeybi et al., 2019), the SPMD-sharded
identical performance since realistic computations are large                                      model evaluated here is similar to GShard (Lepikhin et al., 2020)
enough to mask single-controller overheads. While we do                                           and does not have communication proportional to batch size, so it
not report detailed results, we have substantial experience                                       is fair to evaluate pipelined and SPMD with the same batch size.

## Page 10

Pathways: Asynchronous Distributed Dataflow for ML

Table 2. Training throughput (tokens/s) of 3B Transformer lan-         4 islands of 32 TPUs   16 pipeline stages in each direction,
guage model, using SPMD or multiple pipeline stages, with C                                          assigned 8 TPUs each
TPU cores in PATHWAYS. For pipeline-parallel models, there are
                                                                               DCN             DCN                 DCN
S stages and each batch is split into M µ-batches.
      Model configuration      TPU cores     PATHWAYS               Forward      Pipeline              Backward                Apply
      Model-parallel (SPMD)         128         125.7k               pass        "Bubble"                pass                gradients
      Pipelining, S=4, M=16         128         133.7k
      Pipelining, S=8, M=32         128         132.7k
      Pipelining, S=16, M=64        128         131.4k
      Pipelining, S=16, M=64        512         507.8k                                                   64 microbatches



PATHWAYS’s training throughput increases proportionally
with the number of TPU cores per pipeline stage (Table 2),
                                                                 Figure 10. 3B Transformer model pipelined over 128 TPUs: PATH -
in line with other systems (Rasley et al., 2020; Narayanan       WAYS can efficiently train models over islands of TPUs connected
et al., 2021). This result is consistent with Figure 5 showing   via DCN achieving the same throughput (131.4k tokens/sec) on
that the throughput of PATHWAYS linearly scales with the         4 islands of 32 cores each on configuration (C) as using a single
number of hosts. Increasing the number of pipeline stages        island of 128 cores on configuration (B).
adds minimal overhead, the throughput being reduced from
133.7k tokens/sec to 131.4k tokens/sec when the number of        complex computations can be fused into a single TPU kernel,
stages increases from 4 to 16. We compare the pipelined          because the TPU supports rich control flow and communi-
models’ performance to an equivalent model expressed us-         cation primitives that must instead be executed by driver
ing SPMD, and observe that at least in this instance, the        code on GPU systems. GPUs, by contrast, are more tightly
pipeline has competitive performance to SPMD, since col-         integrated with host memory systems and DCNs (NVIDIA,
lective communication within the SPMD computation incurs         2021) (more details in Appendix A.5). TPUs are a good
higher overhead than pipeline bubble overhead.                   fit for PATHWAYS because XLA can compile high perfor-
We also demonstrate that PATHWAYS can efficiently train          mance functions containing fused collectives, and the large
models over islands of TPUs connected via DCN. In the S =        islands of high-performance TPU interconnects allow flex-
16, M = 64 configuration with 128 cores, we measure the          ible scheduling of computations of many different sizes.
same throughput (131.4k tokens/sec) using a single island of     Nevertheless, we believe that most of the high-level archi-
128 cores on configuration (B), or 4 islands of 32 cores each    tectural choices we made in PATHWAYS and describe in this
on configuration (C). Figure 10 shows a trace of a sample        paper would also be valid for large-scale GPU systems.
of cores when the stages are partitioned into islands. DCN
transfers occur between every group of 8 rows in the trace,      6.2   Resource management
and are not visible in the trace because communication time      PATHWAYS is designed to allow a wide variety of fine-
is effectively overlapped with computation.                      grained dynamic resource-management policies. Our initial
Finally, we scale up training of large Decoder-only Trans-       research has focused on efficient dynamic time-multiplexing
former models to 64B and 136B parameters using two is-           of TPU computations. For more complex future multi-
lands of accelerators. When trained using using PATHWAYS         tenancy use cases, PATHWAYS will need to handle more
over two islands of compute connected over DCN, PATH -           diverse resource types including but not limited to device
WAYS achieves ∼ 97% of the throughput as compared to             and host memory, and ICI, DCN, and PCIe bandwidth.
a single island with twice as many devices. For the 136B         PATHWAYS’s single-controller model grants the system an
(64B) LM model, we train over two islands of 1024 (512)          extensive ability to track available resources and to allocate
cores that uses the fast ICI within island reduction followed    resources at large scale. We are planning to explore common
by DCN transfer across islands (execution trace available in     multi-tenancy requirements such as priorities, performance
Appendix D) of 1030GB (457GB) for global reduction.              isolation, access control, and resource accounting, but at
                                                                 timescales that are significantly smaller than prior work,
                                                                 and for orders-of-magnitude larger pools of resources (e.g.,
6     D ISCUSSION
                                                                 thousands of cores and TBs of accelerator memory).
6.1   PATHWAYS design vs. implementation
                                                                 6.3   Data-dependent vectorized control flow
PATHWAYS was designed to target large collections of TPU
accelerators. The use of TPU instead of GPU affects many         Almost all ML models currently update every model weight
of our low-level design decisions. The biggest difference        based on every training example in every step. We want to
between TPU and GPU is that far longer-running and more          enable research that uses fine-grain control flow so that dif-

## Page 11

Pathways: Asynchronous Distributed Dataflow for ML

ferent model weights can be updated per example, or even         Many works have shown that deviating from SPMD compu-
per sub-example (patch of an image, or word of a sentence).      tations can improve efficiency on large workloads: pipelin-
Models like Mixture of Experts (MoE) (Shazeer et al., 2017)      ing (Huang et al., 2019; Narayanan et al., 2019; Yang et al.,
and routed capsule networks (Hinton et al., 2018; Barham         2021) partitions ML models into static heterogeneous com-
and Isard, 2019) exploit computational sparsity by “routing”     putations across accelerators. Graph neural network train-
different (sub-)examples to the accelerators hosting different   ing (Jia et al., 2020), neural architecture search (Pham et al.,
subsets of model weights based on learned functions that are     2018), and multi-modal multi-task learning systems (Ma
updated as training progresses. This routing requires fine-      et al., 2018; Lepikhin et al., 2020; Zhao et al., 2019) are
grain data-dependent data exchanges between nodes. Our           examples of inherently heterogeneous and dynamic tasks
ML research colleagues have told us that they would like to      that do not fit naturally in the SPMD model. We anticipate
use sparsity more effectively when training ever larger mod-     that upcoming large-scale efficient ML models may form a
els, with ever more tasks, but that current frameworks limit     collection of shared layers and exclusive layers (Bommasani
their ability to experiment with novel model architectures. It   and et. al., 2021), which are natural to express as MPMD.
is the subject of future work to support data-dependent vec-
torized control flow with both a clean programming model         8    C ONCLUSIONS
and good performance.
                                                                 PATHWAYS matches state of the art multi-controller per-
7    R ELATED WORK                                               formance on current ML models which are single-tenant
                                                                 SPMD. We have ensured strict compatibility with multi-
We have examined closely related work in detail in §2.           controller JAX, and as we demonstrate in §5, PATHWAYS
This section expands on related research that addresses ML       matches JAX’s performance across very large system scales,
workloads that need capabilities beyond those offered by         for all but the smallest computations.
SPMD multi-controllers, and validates our PATHWAYS de-
                                                                 At the same time, PATHWAYS upends the execution model
sign choices.
                                                                 of JAX programs, pulling user code back into a single-
Sharing accelerators across multiple tasks is crucial for        controller model, and interposing a centralized resource
achieving high resource utilization. Conventional resource       management and scheduling framework between client and
sharing is performed in a coarse-grained manner. For ex-         accelerators. The single-controller programming model
ample, general-purpose virtualization enables cloud applica-     allows users simple access to much richer computation pat-
tions to efficiently share multi-tenant resources with perfor-   terns. The resource management and scheduling layer per-
mance isolation (Angel et al., 2014; Wentzlaff et al., 2010;     mits the reintroduction of cluster management policies in-
Shahrad and Wentzlaff, 2016; Baumann et al., 2009), but          cluding multi-tenant sharing, virtualization and elasticity,
cloud providers dedicate accelerators to individual users.       all tailored to the requirements of ML workloads and accel-
Cluster schedulers optimize for heterogeneity of ML work-        erators. Our micro-benchmarks show interleaving of con-
loads (Narayanan et al., 2020) and multi-job, multi-user fair-   current client workloads, and efficient pipelined execution,
ness and performance (Xiao et al., 2018; Ren et al., 2015;       convincingly demonstrating that the system mechanisms we
Mahajan et al., 2020; Jeon et al., 2018), but resources are      have built are fast and flexible, and form a solid basis for
still exclusively dedicated to single jobs at long time scales   research into novel policies to make use of them.
(seconds or more).
                                                                 We have shown that careful system design and engineering
Recent work shows that finer-grained sharing can improve         lets us “get the best of both worlds”, matching performance
resource efficiency further: virtualizing accelerators (Yu       on today’s ML models while delivering the features needed
et al., 2020; Gupta et al., 2011; Vijaykumar et al., 2016)       to write the models of tomorrow.
avoids dedicating a whole accelerator to a single user. Large
models (Brown et al., 2020) can be limited by available          ACKNOWLEDGEMENTS
accelerator memory, requiring GPU memory virtualiza-
tion (Rhu et al., 2016; Ausavarungnirun et al., 2018) or         We gratefully acknowledge contributions to the design and
DRAM offload (Rajbhandari et al., 2021). Concurrent (time-       implementation of the PATHWAYS system from many col-
multiplexed or overlapping) ML task execution (Gupta et al.,     leagues at Google, and from members of the wider machine
2018; Xiao et al., 2020; Bai et al., 2020; Yu and Chowd-         learning community. We also thank Martı́n Abadi, James
hury, 2020; Wang et al., 2021; Lim et al., 2021) helps har-      Laudon, Martin Maas, and the anonymous MLSys reviewers
vest idle resources within accelerators. These fine-grained      for their helpful suggestions on the presentation of the work.
sharing techniques demonstrate opportunities for sharing
accelerators that are hard to capitalize on at scale without a
single-controller system like PATHWAYS.

## Page 12

Pathways: Asynchronous Distributed Dataflow for ML

R EFERENCES                                                      multikernel: A new OS architecture for scalable multi-
                                                                 core systems. In Proceedings of the ACM SIGOPS 22nd
Martı́n Abadi, Paul Barham, Jianmin Chen, Zhifeng Chen,
                                                                 symposium on Operating systems principles, 2009.
 Andy Davis, Jeffrey Dean, Matthieu Devin, Sanjay
 Ghemawat, Geoffrey Irving, Michael Isard, Manjunath           Rishi Bommasani and Drew A. Hudson et. al. On the oppor-
 Kudlur, Josh Levenberg, Rajat Monga, Sherry Moore,              tunities and risks of foundation models. arXiv preprint
 Derek G. Murray, Benoit Steiner, Paul Tucker, Vijay Va-         arXiv:2108.07258, 2021.
 sudevan, Pete Warden, Martin Wicke, Yuan Yu, and Xiao-
 qiang Zheng. TensorFlow: A system for large-scale ma-         James Bradbury, Roy Frostig, Peter Hawkins,
 chine learning. In 12th USENIX Symposium on Operating           Matthew James Johnson, Chris Leary, Dougal Maclaurin,
 Systems Design and Implementation (OSDI), Savannah,             George Necula, Adam Paszke, Jake VanderPlas, Skye
 GA, November 2016. USENIX Association.                          Wanderman-Milne, and Qiao Zhang. JAX: Compos-
                                                                 able transformations of Python+NumPy programs.
Akshay Agrawal, Akshay Naresh Modi, Alexandre Pas-               http://github.com/google/jax, 2018.
  sos, Allen Lavoie, Ashish Agarwal, Asim Shankar, Igor
  Ganichev, Josh Levenberg, Mingsheng Hong, Rajat              Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah,
  Monga, et al. TensorFlow Eager: A multi-stage, Python-         Jared D Kaplan, Prafulla Dhariwal, Arvind Neelakantan,
  embedded DSL for machine learning. arXiv preprint              Pranav Shyam, Girish Sastry, Amanda Askell, Sandhini
  arXiv:1903.01855, 2019.                                        Agarwal, Ariel Herbert-Voss, Gretchen Krueger, Tom
                                                                 Henighan, Rewon Child, Aditya Ramesh, Daniel Ziegler,
Tyler Akidau, Alex Balikov, Kaya Bekiroğlu, Slava               Jeffrey Wu, Clemens Winter, Chris Hesse, Mark Chen,
  Chernyak, Josh Haberman, Reuven Lax, Sam McVeety,              Eric Sigler, Mateusz Litwin, Scott Gray, Benjamin Chess,
  Daniel Mills, Paul Nordstrom, and Sam Whittle. Mill-           Jack Clark, Christopher Berner, Sam McCandlish, Alec
  Wheel: Fault-tolerant stream processing at internet scale.     Radford, Ilya Sutskever, and Dario Amodei. Language
  Proc. VLDB Endow., 6(11):1033–1044, August 2013.               models are few-shot learners. In Advances in Neural
                                                                 Information Processing Systems, volume 33, 2020.
Sebastian Angel, Hitesh Ballani, Thomas Karagiannis, Greg
  O’Shea, and Eno Thereska. End-to-end performance             Shubham Chaudhary, Ramachandran Ramjee, Muthian Si-
  isolation through virtual datacenters. In 11th USENIX          vathanu, Nipun Kwatra, and Srinidhi Viswanatha. Balanc-
  Symposium on Operating Systems Design and Implemen-            ing efficiency and fairness in heterogeneous GPU clus-
  tation (OSDI), 2014.                                           ters for deep learning. In Proceedings of the Fifteenth
                                                                 European Conference on Computer Systems (EuroSys).
Rohan Anil, Vineet Gupta, Tomer Koren, Kevin Regan, and          Association for Computing Machinery, 2020.
  Yoram Singer. Scalable second order optimization for
  deep learning. arXiv preprint arXiv:2002.09018, 2021.        Tianqi Chen, Thierry Moreau, Ziheng Jiang, Lianmin Zheng,
                                                                 Eddie Yan, Haichen Shen, Meghan Cowan, Leyuan Wang,
Rachata Ausavarungnirun, Vance Miller, Joshua Landgraf,          Yuwei Hu, Luis Ceze, Carlos Guestrin, and Arvind Krish-
  Saugata Ghose, Jayneel Gandhi, Adwait Jog, Christo-            namurthy. TVM: An automated end-to-end optimizing
  pher J Rossbach, and Onur Mutlu. Mask: Redesigning             compiler for deep learning. In 13th USENIX Sympo-
  the GPU memory hierarchy to support multi-application          sium on Operating Systems Design and Implementation
  concurrency. ACM SIGPLAN Notices, 53(2):503–518,               (OSDI), Carlsbad, CA, October 2018. USENIX Associa-
  2018.                                                          tion.
Zhihao Bai, Zhen Zhang, Yibo Zhu, and Xin Jin.                 Lyndon Clarke, Ian Glendinning, and Rolf Hempel. The
  PipeSwitch: Fast pipelined context switching for deep          MPI message passing interface standard. In Programming
  learning applications. In 14th USENIX Symposium on             Environments for Massively Parallel Distributed Systems,
  Operating Systems Design and Implementation (OSDI).            1994.
  USENIX Association, November 2020.
                                                               Daniel Crankshaw, Xin Wang, Guilio Zhou, Michael J
Paul Barham and Michael Isard. Machine learning systems          Franklin, Joseph E Gonzalez, and Ion Stoica. Clipper:
  are stuck in a rut. In Proceedings of the Workshop on Hot      A low-latency online prediction serving system. In 14th
  Topics in Operating Systems (HotOS), New York, NY,             USENIX Symposium on Networked Systems Design and
  USA, 2019. Association for Computing Machinery.                Implementation (NSDI), 2017.

Andrew Baumann, Paul Barham, Pierre-Evariste Dagand,           Jeff Dean. Introducing Pathways: A next-generation AI
 Tim Harris, Rebecca Isaacs, Simon Peter, Timothy                architecture. https://blog.google/techno
  Roscoe, Adrian Schüpbach, and Akhilesh Singhania. The         logy/ai/introducing-pathways-next-ge

## Page 13

Pathways: Asynchronous Distributed Dataflow for ML

  neration-ai-architecture/, 2021. [Online;                   Neil Houlsby, Andrei Giurgiu, Stanislaw Jastrzebski, Bruna
  accessed October-2021].                                       Morrone, Quentin De Laroussilhe, Andrea Gesmundo,
                                                                Mona Attariyan, and Sylvain Gelly. Parameter-efficient
Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina          transfer learning for NLP. In International Conference
  Toutanova. BERT: Pre-training of deep bidirectional           on Machine Learning. PMLR, 2019.
  transformers for language understanding. In Proceedings
  of the 2019 Conference of the North American Chapter of     Yanping Huang, Youlong Cheng, Ankur Bapna, Orhan Firat,
  the Association for Computational Linguistics: Human          Dehao Chen, Mia Chen, HyoukJoong Lee, Jiquan Ngiam,
  Language Technologies, Volume 1 (Long and Short Pa-           Quoc V Le, Yonghui Wu, et al. GPipe: Efficient training
  pers), Minneapolis, Minnesota, June 2019. Association         of giant neural networks using pipeline parallelism. In
  for Computational Linguistics.                                Advances in neural information processing systems, 2019.
                                                              Myeongjae Jeon, Shivaram Venkataraman, Junjie Qian,
William Fedus, Barret Zoph, and Noam Shazeer. Switch
                                                               Amar Phanishayee, Wencong Xiao, and Fan Yang. Multi-
 Transformers: Scaling to trillion parameter models
                                                               tenant GPU clusters for deep learning workloads: Anal-
 with simple and efficient sparsity. arXiv preprint
                                                               ysis and implications. Technical report, Microsoft Re-
 arXiv:2101.03961, 2021.
                                                               search, 2018.
Dror G. Feitelson and Larry Rudolph. Gang scheduling per-     Myeongjae Jeon, Shivaram Venkataraman, Amar Phan-
  formance benefits for fine-grain synchronization. Journal    ishayee, Junjie Qian, Wencong Xiao, and Fan Yang. Anal-
  of Parallel and Distributed Computing, 16(4):306–318,        ysis of large-scale multi-tenant GPU clusters for DNN
  1992.                                                        training workloads. In 2019 USENIX Annual Techni-
                                                               cal Conference (USENIX ATC), Renton, WA, July 2019.
Denis Foley and John Danskin. Ultra-performance Pascal
                                                               USENIX Association.
  GPU and NVLink interconnect. IEEE Micro, 37(2):7–17,
  March 2017.                                                 Zhihao Jia, Sina Lin, Mingyu Gao, Matei Zaharia, and Alex
                                                                Aiken. Improving the accuracy, scalability, and perfor-
Google. Cloud TPU. https://cloud.google.com                     mance of graph neural networks with Roc. Proceedings
 /tpu, 2021. [Online; accessed March-2021].                     of Machine Learning and Systems, 2:187–198, 2020.
Vineet Gupta, Tomer Koren, and Yoram Singer. Shampoo:         Norman P. Jouppi, Doe Hyun Yoon, George Kurian, Sheng
  Preconditioned stochastic tensor optimization. In Jen-        Li, Nishant Patil, James Laudon, Cliff Young, and
  nifer Dy and Andreas Krause, editors, Proceedings of          David A. Patterson. A domain-specific supercomputer
  the 35th International Conference on Machine Learning,        for training deep neural networks. Commun. ACM, 63(7):
  volume 80 of Proceedings of Machine Learning Research.        67–78, 2020.
  PMLR, 10–15 Jul 2018.
                                                              David Kirk. NVIDIA CUDA software and GPU parallel
Vishakha Gupta, Karsten Schwan, Niraj Tolia, Vanish Tal-        computing architecture. In Proceedings of the 6th Inter-
  war, and Parthasarathy Ranganathan. Pegasus: Coordi-          national Symposium on Memory Management (ISMM),
  nated scheduling for virtualized accelerator-based sys-       New York, NY, USA, 2007. Association for Computing
  tems. In 2011 USENIX Annual Technical Conference              Machinery.
  (USENIX ATC), volume 31, 2011.                              Alex Krizhevsky, Ilya Sutskever, and Geoffrey E Hinton.
                                                                ImageNet classification with deep convolutional neural
Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun.
                                                                networks. In Advances in Neural Information Processing
  Deep residual learning for image recognition. In 2016
                                                                Systems, volume 25. Curran Associates, Inc., 2012.
  IEEE Conference on Computer Vision and Pattern Recog-
  nition (CVPR), 2016.                                        Woosuk Kwon, Gyeong-In Yu, Eunji Jeong, and Byung-
                                                               Gon Chun. Nimble: Lightweight and parallel GPU task
Jonathan Heek, Anselm Levskaya, Avital Oliver, Marvin          scheduling for deep learning. In Advances in Neural
  Ritter, Bertrand Rondepierre, Andreas Steiner, and Marc      Information Processing Systems, 2020.
  van Zee. Flax: A neural network library and ecosystem
  for JAX. http://github.com/google/flax,                     Jack Lanchantin, Arshdeep Sekhon, and Yanjun Qi. Neural
  2020.                                                         message passing for multi-label classification. In Ulf
                                                                Brefeld, Elisa Fromont, Andreas Hotho, Arno Knobbe,
Geoffrey E Hinton, Sara Sabour, and Nicholas Frosst. Ma-        Marloes Maathuis, and Céline Robardet, editors, Machine
  trix capsules with EM routing. In International confer-       Learning and Knowledge Discovery in Databases, Cham,
  ence on learning representations, 2018.                       2020. Springer International Publishing.

## Page 14

Pathways: Asynchronous Distributed Dataflow for ML

Chris Lattner, Mehdi Amini, Uday Bondhugula, Albert Co-         pipeline parallelism for DNN training. In ACM Sympo-
  hen, Andy Davis, Jacques Pienaar, River Riddle, Tatiana       sium on Operating Systems Principles (SOSP), October
  Shpeisman, Nicolas Vasilache, and Oleksandr Zinenko.          2019.
  MLIR: Scaling compiler infrastructure for domain spe-
  cific computation. In 2021 IEEE/ACM International Sym-      Deepak Narayanan, Keshav Santhanam, Fiodar
  posium on Code Generation and Optimization (CGO),             Kazhamiaka, Amar Phanishayee, and Matei Za-
  2021.                                                         haria. Heterogeneity-aware cluster scheduling policies
                                                                for deep learning workloads. In 14th USENIX Sympo-
Dmitry Lepikhin, HyoukJoong Lee, Yuanzhong Xu, De-              sium on Operating Systems Design and Implementation
 hao Chen, Orhan Firat, Yanping Huang, Maxim Krikun,           (OSDI), 2020.
 Noam Shazeer, and Zhifeng Chen. GShard: Scaling gi-
 ant models with conditional computation and automatic        Deepak Narayanan, Mohammad Shoeybi, Jared Casper,
 sharding. arXiv preprint arXiv:2006.16668, 2020.               Patrick LeGresley, Mostofa Patwary, Vijay Korthikanti,
                                                                Dmitri Vainbrand, Prethvi Kashinkunti, Julie Bernauer,
Gangmuk Lim, Jeongseob Ahn, Wencong Xiao, Youngjin              Bryan Catanzaro, Amar Phanishayee, and Matei Za-
  Kwon, and Myeongjae Jeon. Zico: Efficient GPU                 haria. Efficient large-scale language model training
  memory sharing for concurrent DNN training. In 2021           on GPU clusters using Megatron-LM. arXiv preprint
  USENIX Annual Technical Conference (USENIX ATC).              arXiv:2104.04473, 2021.
  USENIX Association, July 2021.
                                                              Maxim Naumov, John Kim, Dheevatsa Mudigere, Srini-
Jiaqi Ma, Zhe Zhao, Xinyang Yi, Jilin Chen, Lichan Hong,       vas Sridharan, Xiaodong Wang, Whitney Zhao, Serhat
   and Ed H Chi. Modeling task relationships in multi-task     Yilmaz, Changkyu Kim, Hector Yuen, Mustafa Ozdal,
   learning with multi-gate mixture-of-experts. In Proceed-    et al. Deep learning training in Facebook data centers:
   ings of the 24th ACM SIGKDD International Conference        Design of scale-up and scale-out systems. arXiv preprint
   on Knowledge Discovery & Data Mining, 2018.                 arXiv:2003.09518, 2020.

Kshiteej Mahajan, Arjun Balasubramanian, Arjun Singhvi,       NVIDIA. NVIDIA GPUDirect technology. http://
  Shivaram Venkataraman, Aditya Akella, Amar Phan-             developer.download.nvidia.com/devzon
  ishayee, and Shuchi Chawla. Themis: Fair and efficient       e/devcenter/cuda/docs/GPUDirect Techn
  GPU cluster scheduling. In 17th USENIX Symposium on          ology Overview.pdf, 2021. [Online; accessed
  Networked Systems Design and Implementation (NSDI),          February-2021].
  2020.
                                                              Adam Paszke, Sam Gross, Francisco Massa, Adam Lerer,
Peter Mattson, Vijay Janapa Reddi, Christine Cheng, Cody       James Bradbury, Gregory Chanan, Trevor Killeen, Zem-
  Coleman, Greg Diamos, David Kanter, Paulius Micike-           ing Lin, Natalia Gimelshein, Luca Antiga, Alban Desmai-
  vicius, David Patterson, Guenther Schmuelling, Hanlin         son, Andreas Köpf, Edward Yang, Zach DeVito, Martin
  Tang, Gu-Yeon Wei, and Carole-Jean Wu. MLPerf: An             Raison, Alykhan Tejani, Sasank Chilamkurthy, Benoit
  industry standard benchmark suite for machine learning        Steiner, Lu Fang, Junjie Bai, and Soumith Chintala. Py-
  performance. IEEE Micro, 40(2):8–16, 2020.                   Torch: An imperative style, high-performance deep learn-
                                                                ing library. In Advances in Neural Information Processing
Philipp Moritz, Robert Nishihara, Stephanie Wang, Alexey       Systems, volume 32. Curran Associates, Inc., 2019.
  Tumanov, Richard Liaw, Eric Liang, Melih Elibol,
  Zongheng Yang, William Paul, Michael I. Jordan, and Ion     Hieu Pham, Melody Guan, Barret Zoph, Quoc Le, and Jeff
  Stoica. Ray: A distributed framework for emerging AI          Dean. Efficient neural architecture search via parame-
  applications. In Proceedings of the 13th USENIX Confer-       ters sharing. In International Conference on Machine
  ence on Operating Systems Design and Implementation           Learning. PMLR, 2018.
  (OSDI). USENIX Association, 2018.
                                                              Colin Raffel, Noam Shazeer, Adam Roberts, Katherine Lee,
Derek Murray, Frank McSherry, Rebecca Isaacs, Michael           Sharan Narang, Michael Matena, Yanqi Zhou, Wei Li,
  Isard, Paul Barham, and Martin Abadi. Naiad: A timely         and Peter J Liu. Exploring the limits of transfer learning
  dataflow system. In Proceedings of the 24th ACM Sym-          with a unified text-to-text Transformer. arXiv preprint
  posium on Operating Systems Principles (SOSP). ACM,           arXiv:1910.10683, 2019.
  November 2013.
                                                              Samyam Rajbhandari, Olatunji Ruwase, Jeff Rasley, Shaden
Deepak Narayanan, Aaron Harlap, Amar Phanishayee,               Smith, and Yuxiong He. ZeRO-Infinity: Breaking the
  Vivek Seshadri, Nikhil Devanur, Greg Granger, Phil            GPU memory wall for extreme scale deep learning. arXiv
  Gibbons, and Matei Zaharia. PipeDream: Generalized            preprint arXiv:2104.07857, 2021.

## Page 15

Pathways: Asynchronous Distributed Dataflow for ML

Jeff Rasley, Samyam Rajbhandari, Olatunji Ruwase, and        Nandita Vijaykumar, Kevin Hsieh, Gennady Pekhimenko,
  Yuxiong He. DeepSpeed: System optimizations enable           Samira Khan, Ashish Shrestha, Saugata Ghose, Adwait
  training deep learning models with over 100 billion pa-      Jog, Phillip B Gibbons, and Onur Mutlu. Zorua: A holis-
  rameters. In Proceedings of the 26th ACM SIGKDD In-          tic approach to resource virtualization in GPUs. In 2016
  ternational Conference on Knowledge Discovery & Data         49th Annual IEEE/ACM International Symposium on Mi-
  Mining (KDD), New York, NY, USA, 2020. Association           croarchitecture (MICRO). IEEE, 2016.
  for Computing Machinery.
                                                             Guanhua Wang, Kehan Wang, Kenan Jiang, Xiangjun Li,
Xiaoqi Ren, Ganesh Ananthanarayanan, Adam Wierman,             and Ion Stoica. Wavelet: Efficient DNN training with
  and Minlan Yu. Hopper: Decentralized speculation-aware      Tick-Tock scheduling. In Proceedings of Machine Learn-
  cluster scheduling at scale. In Proceedings of the 2015      ing and Systems, 2021.
  ACM Conference on Special Interest Group on Data Com-
  munication, 2015.                                          Qizhen Weng, Wencong Xiao, Yinghao Yu, Wei Wang,
                                                               Cheng Wang, Jian He, Yong Li, Liping Zhang, Wei Lin,
Minsoo Rhu, Natalia Gimelshein, Jason Clemons, Arslan          and Yu Ding. MLaaS in the wild: Workload analysis and
 Zulfiqar, and Stephen W Keckler. vDNN: Virtualized            scheduling in large-scale heterogeneous GPU clusters. In
 deep neural networks for scalable, memory-efficient neu-      19th USENIX Symposium on Networked Systems Design
 ral network design. In 2016 49th Annual IEEE/ACM              and Implementation (NSDI), Renton, WA, April 2022.
 International Symposium on Microarchitecture (MICRO).         USENIX Association.
 IEEE, 2016.
                                                             David Wentzlaff, Charles Gruenwald III, Nathan Beckmann,
Mohammad Shahrad and David Wentzlaff. Availability             Kevin Modzelewski, Adam Belay, Lamia Youseff, Jason
 knob: Flexible user-defined availability in the cloud. In     Miller, and Anant Agarwal. An operating system for
 Proceedings of the Seventh ACM Symposium on Cloud             multicore and clouds: Mechanisms and implementation.
 Computing, 2016.                                              In Proceedings of the 1st ACM symposium on Cloud
                                                               computing, 2010.
Christopher J Shallue, Jaehoon Lee, Joseph Antognini,
  Jascha Sohl-Dickstein, Roy Frostig, and George E Dahl.     Wencong Xiao, Romil Bhardwaj, Ramachandran Ram-
  Measuring the effects of data parallelism on neural net-    jee, Muthian Sivathanu, Nipun Kwatra, Zhenhua Han,
  work training. arXiv preprint arXiv:1811.03600, 2018.       Pratyush Patel, Xuan Peng, Hanyu Zhao, Quanlu Zhang,
Noam Shazeer, Azalia Mirhoseini, Krzysztof Maziarz, Andy      et al. Gandiva: Introspective cluster scheduling for deep
  Davis, Quoc Le, Geoffrey Hinton, and Jeff Dean. Out-        learning. In 13th USENIX Symposium on Operating Sys-
  rageously large neural networks: The sparsely-gated         tems Design and Implementation (OSDI), 2018.
  mixture-of-experts layer. In ICLR (Poster), 2017.
                                                             Wencong Xiao, Shiru Ren, Yong Li, Yang Zhang, Pengyang
Noam Shazeer, Youlong Cheng, Niki Parmar, Dustin Tran,        Hou, Zhi Li, Yihui Feng, Wei Lin, and Yangqing Jia.
 Ashish Vaswani, Penporn Koanantakool, Peter Hawkins,         Antman: Dynamic scaling on GPU clusters for deep learn-
  HyoukJoong Lee, Mingsheng Hong, Cliff Young, et al.         ing. In 14th USENIX Symposium on Operating Systems
  Mesh-TensorFlow: Deep learning for supercomputers.          Design and Implementation (OSDI). USENIX Associa-
  In Advances in Neural Information Processing Systems,       tion, November 2020.
  2018.
                                                             Bowen Yang, Jian Zhang, Jonathan Li, Christopher Ré,
Mohammad Shoeybi, Mostofa Patwary, Raul Puri,                  Christopher Aberger, and Christopher De Sa. Pipemare:
 Patrick LeGresley, Jared Casper, and Bryan Catan-             Asynchronous pipeline parallel DNN training. In Pro-
 zaro. Megatron-LM: Training multi-billion parameter           ceedings of Machine Learning and Systems, 2021.
 language models using model parallelism. arXiv preprint
 arXiv:1909.08053, 2019.                                     Yang You, Igor Gitman, and Boris Ginsburg. Large
                                                               batch training of convolutional networks. arXiv preprint
TensorFlow. XLA: Optimizing compiler for TensorFlow.           arXiv:1708.03888, August 2017.
  https://www.tensorflow.org/xla, 2019.
  [Online; accessed September-2019].                         Hangchen Yu, Arthur Michener Peters, Amogh Akshintala,
                                                               and Christopher J Rossbach. AvA: Accelerated virtualiza-
TensorFlow. TensorFlow Datasets: A collection of ready-to-     tion of accelerators. In Proceedings of the Twenty-Fifth
  use datasets. https://www.tensorflow.org/d                   International Conference on Architectural Support for
  atasets, 2021. [Online; accessed May-2021].                  Programming Languages and Operating Systems, 2020.

## Page 16

Pathways: Asynchronous Distributed Dataflow for ML

Peifeng Yu and Mosharaf Chowdhury. Fine-grained GPU
  sharing primitives for deep learning applications. Pro-
  ceedings of Machine Learning and Systems, 2:98–111,
  2020.
Yuan Yu, Martin Abadi, Paul Barham, Eugene Brevdo, Mike
  Burrows, Andy Davis, Jeff Dean, Sanjay Ghemawat, Tim
  Harley, Peter Hawkins, Michael Isard, Manjunath Kud-
  lur, Rajat Monga, Derek Murray, and Xiaoqiang Zheng.
  Dynamic control flow in large-scale machine learning. In
  Proceedings of EuroSys 2018, 2018.
Biao Zhang, Ankur Bapna, Rico Sennrich, and Orhan Firat.
  Share or not? learning to schedule language-specific
  capacity for multilingual translation. In International
  Conference on Learning Representations, 2021.
Shixiong Zhao, Fanxin Li, Xusheng Chen, Xiuxian Guan,
  Jianyu Jiang, Dong Huang, Yuhao Qing, Sen Wang, Peng
  Wang, Gong Zhang, Cheng Li, Ping Luo, and Heming
  Cui. vPipe: A virtualized acceleration system for achiev-
  ing efficient and scalable pipeline parallel DNN training.
  IEEE Transactions on Parallel and Distributed Systems,
  33(3), 2022.
Zhe Zhao, Lichan Hong, Li Wei, Jilin Chen, Aniruddh Nath,
  Shawn Andrews, Aditee Kumthekar, Maheswaran Sathi-
  amoorthy, Xinyang Yi, and Ed Chi. Recommending what
  video to watch next: A multitask ranking system. In Pro-
  ceedings of the 13th ACM Conference on Recommender
  Systems, 2019.

## Page 17

Pathways: Asynchronous Distributed Dataflow for ML

A     ACCELERATOR DESIGN                                        high-speed communication between “islands” of acceler-
      CONSIDERATIONS                                            ators on a small number of hosts (Naumov et al., 2020),
                                                                and use RDMA capabilities of ethernet and Infiniband NICs
Hardware acceleration is critical to modern deep learning;      (GPUDirect) to rapidly communicate between the islands.
unfortunately, achieving high performance with accelerators     TPUs have a custom mesh network built directly into the
is a non-trivial systems exercise. The following subsections    chips, and chips can communicate directly without involv-
list established techniques commonly employed in deep           ing the host or the data-center network. Dedicated GPU and
learning systems to achieve good performance.                   TPU interconnects are typically exposed to applications via
                                                                30 year old MPI primitives (e.g., AllReduce) that must be
A.1   Batching                                                  gang-scheduled so that every program enters the same prim-
                                                                itive at the same time. As larger computations are run (e.g.,
Given the end of Dennard-scaling, accelerators implement
                                                                training a larger neural network, or training a fixed-size neu-
hardware parallelism, often using SIMT (Kirk, 2007) or
                                                                ral network over more accelerators through a form of weak
systolic array (Jouppi et al., 2020) designs. While these
                                                                scaling called data-parallel scaling), faster collective opera-
hardware architectures remove the arithmetic bottleneck,
                                                                tions and thus network bandwidth are required to maintain
memory bandwidth quickly becomes the critical resource,
                                                                efficient utilization of aggregate cluster resources. This has
necessitating high-bandwidth memory (HBM), an expensive
                                                                prompted significant experimentation with alternate chip-
and limited-capacity memory technology. Training schemes
                                                                network topologies including hypercubes, and 2-D and 3-D
for modern neural networks leverage batching to unlock
                                                                mesh tori (Naumov et al., 2020).
parallelism (good for feeding parallel ALUs) and enable
memory re-use (a float is read from memory once and
used for multiple computations, substantially reducing a        A.4   Single-tenancy
computation’s memory bandwidth needs). Nevertheless,            Unlike most resources in a computer, accelerators are not
batching is not a panacea: it puts pressure on the limited      often shared by multiple programs simultaneously. Deep
HBM memory capacity, and very large batch sizes can slow        learning models can be easily scaled to use more memory
model convergence rates (Shallue et al., 2018; You et al.,      by increasing parameter counts or batch sizes, and thus
2017; Lanchantin et al., 2020; Anil et al., 2021). While        programs in practice consume most available accelerator
modern GPUs support unified memory—a capability to              (HBM) memory. PCIe bandwidth is much smaller than
transparently page memory between accelerators, or from         HBM- or accelerator interconnect-bandwidth. This means
HBM to the host’s DRAM—if the user is not careful, an           that fine-grained context-switching (where much of the data
HBM-bandwidth bound computation could slow to PCIe              in HBM is paged out to host DRAM over PCIe) results in
bandwidth, dropping accelerator utilization by an order of      wasting a significant fraction of accelerator cycles. Thus,
magnitude (Lim et al., 2021).                                   when a host program is not fully utilizing an accelerator,
                                                                the computational resources are stranded and cannot be
A.2   Asynchronous programming                                  used productively. Further, preemption of accelerator re-
                                                                sources is minimized in practice, resulting in sub-optimal
Accelerator abstractions rely on an asynchronous program-
                                                                resource scheduling in large, shared clusters serving hetero-
ming model to achieve performance; a synchronous abstrac-
                                                                geneous workloads; it is difficult to allocate large quantities
tion wastes too many accelerator computation resources
                                                                of physically proximate devices to take advantage of net-
between PCIe latency, kernel scheduling overheads, and
                                                                work locality.
interrupt delays. Computations are enqueued on streams to
be executed on the accelerator at some point in the future.
This asynchronous abstraction effectively masks dispatch        A.5   Contrasting GPUs and TPUs
latency for small operations, so long as a sufficiently large   While there are many similarities between GPUs and TPUs,
pipeline of work is maintained.                                 there are some important differences. GPU systems tend
                                                                to have small islands of NVLink-connected devices (e.g., 8
A.3   High performance interconnects                            GPUs within one host), with larger aggregations connected
                                                                over infiniband or data-center networking technology. GPUs
Modern deep neural networks are orders of magnitude larger
                                                                are typically programmed by dispatching many small pre-
than the capacity of accelerator (HBM) memory (Lepikhin
                                                                compiled “kernels” to the accelerator, and because they are
et al., 2020; Huang et al., 2019). The parallelism within
                                                                pre-compiled, the kernels must support dynamic shapes.
these neural networks is amenable to sharding across mul-
                                                                Any communication between GPUs, whether over NVLink
tiple accelerators simultaneously, however high speed in-
                                                                or via DCN, is performed via the NCCL library and initiated
terconnects between accelerators then become critical for
                                                                by the host.
performance. GPUs use interconnects such as NVLink for

## Page 18

Pathways: Asynchronous Distributed Dataflow for ML

TPU systems have thousands of devices connected all-to-              put/output tensors, are known before the input data have
all, with hundreds of hosts per “island” (Figure 3 Middle).          been computed.
TPUs contain a capable “scalar core” that coordinates the
TPU’s vector computation units, allowing a TPU to execute         • Bounds of any loops are either known when the node
long-running functions written in XLA (TensorFlow, 2019)            computation is scheduled, or specified as a maximum
without any host interaction, and these functions may in-           trip count with potential early termination.
clude collective communication across the dedicated ICI net-      • Conditionals are “functional” where both branches have
work. Consequently, on TPU, an ML framework typically               the same output type, and resources are allocated in
constructs a large XLA program, which is just-in-time (JIT)         advance sufficient for either branch.
compiled and dispatched to the accelerator. The fact that a
single XLA computation may run for orders of magnitude           The constraints on compiled functions are mostly due to
longer than a GPU kernel justifies increased optimization        the co-evolution of ML models with hardware, discussed in
effort by the compiler such as static buffer assignment and      detail in §A. Here we discuss some of the implications of the
automatic rematerialization of intermediate program values       fact that the resource requirements of compiled functions
(saving memory capacity). As a consequence of this static        are known in advance.
buffer assignment, TPUs have only limited support for dy-
namic shapes, making them a good fit to the PATHWAYS             Almost all of today’s high performance ML computations
concept of regular compiled functions.                           are expressed as long stretches of compiled functions and
                                                                 only occasionally (if ever) branch based on data that is
TPUs are restricted to run a single program at a time, with no   computed by a compiled function. Since the system can per-
local pre-emption, mostly because their high-performance         form resource allocation for compiled functions in advance,
RDMA communication implementation between devices                contemporary ML frameworks exploit this property by en-
makes safe pre-emption difficult without distributed coor-       queueing compiled functions asynchronously before their
dination. Because computations are not pre-emptible, it          predecessors have run, allowing host-side work to be done
is essential to enqueue communicating computations in a          in parallel with accelerator computations (Bradbury et al.,
consistent order across devices, or the system will deadlock.    2018; Paszke et al., 2019). Wherever possible the frame-
This requirement translates to the necessity for PATHWAYS        works submit graphs of compiled functions to a “just in
to perform centralized gang-scheduling. As noted in the          time” (JIT) compiler (Chen et al., 2018; TensorFlow, 2019)
main text of the paper, however, gang-scheduling is also         that is able to exploit optimizations like layout assignment
highly advantageous for GPU efficiency. For an cluster           and fusion that can substantially improve the efficiency of
prioritizing ML training workloads, where throughput is          the resulting accelerator code.
more important than latency, it is more efficient to dedicate
an entire GPU, or a static fraction of a GPU, to a single        The need to optimize graphs of compiled functions to
carefully sized computation at a time, than to allow the         achieve peak accelerator performance means that frame-
GPU driver and hardware runtime to dynamically multiplex         works typically trace the execution of fragments of high
its computational resources across competing concurrent          level (Python) code that can be lowered to compiled func-
computations. Therefore, even though GPUs can execute            tions. Thus, even though client code may be written in a
concurrent programs without centralized scheduling, there        high level language with complex state bound to the running
is still a benefit from using a design like PATHWAYS to make     context at a host, performance-sensitive node computations
more efficient use of resources.                                 are often lowered to an internal representation (IR) that is
                                                                 serializable and relatively easy to send to a remote host for
                                                                 execution.
B    S TRUCTURE OF A TYPICAL ML
     PROGRAM
                                                                 C    I NPUT DATA P ROCESSING
This subsection describes a typical contemporary ML com-
putation in terms of the high level structure that maps sub-     JAX has deliberately avoided re-implementing data loading
computations to accelerators, and the lowering of a sub-         pipelines, and tensorflow/datasets (TensorFlow,
computation to accelerator kernels.                              2021) are commonly used for JAX input processing, so it is
                                                                 not difficult for JAX programs to be adapted to offload input
The computations that are executed by an accelerator run-        processing to the CPU-based TensorFlow executors run on
ning an ML workload are dominated by what we call “com-          PATHWAYS workers. PATHWAYS instantiates a CPU-based
piled functions”. These are sub-computations with the fol-       TensorFlow executor on each host, so that user programs
lowing characteristics:                                          can serialize input processing into a TensorFlow graph and
                                                                 distribute it across the workers. We plan to support stream-
 • Input and output types, and the shapes of any in-             ing data protocols so that CPU-based computation can be

## Page 19

Pathways: Asynchronous Distributed Dataflow for ML




                              (a) 1 client                                               (b) 4 clients




                              (c) 8 clients                                              (d) 16 clients

Figure 11. Traces of a sample of TPU cores for Figure 8. PATHWAYS showing interleaving of gang-scheduled concurrent programs.




                                                                              Transfers over DCN

Figure 12. 64B Transformer model training data parallel over two islands of 512 TPUs each. The trace highlights the relatively small
overhead of cross-island transfer using DCN.

performed on an independently managed set of servers, thus          compute time of 0.33 ms that is insufficient to saturate ac-
decoupling the expensive TPU-connected hosts from the               celerators. With PATHWAYS’s multi-tenency support, using
CPU resources available for input processing.                       multiple clients increases the device utilization to ∼ 100%.
                                                                    All client programs are gang-scheduled across all cores,
D    E VALUATION W ORKLOAD T RACES                                  and interleaved at a millisecond scale or less, showing little
                                                                    context-switch overhead.
Figure 11 presents the traces for the workload of Figure 8
                                                                    Figure 12 shows a trace profile for multiple training steps
with a varied number of clients submitting programs concur-
                                                                    when the 64B Decoder only Transformer model is trained
rently (§5.2). A single client uses a very small per-program
                                                                    data parallel over two islands of accelerators with 512 chips

## Page 20

Pathways: Asynchronous Distributed Dataflow for ML

each (§5.3). The first eight rows (blue) correspond to TPU
computations on a host in the first island and the next eight
rows (green) correspond to TPU computations on a host in
the second island. In this case, each island computes gradi-
ents and then enqueues the transfers of these gradients to
the other island. When the transfer of gradients is over DCN
completes, each island applies the received gradients and
starts the next training step. DCN transfers incur minimal
overhead even at the scale of pairs of 128 hosts resulting in
97.2% training throughput compared to an SPMD config-
uration that uses ICI communication over total equivalent
number of chips.
