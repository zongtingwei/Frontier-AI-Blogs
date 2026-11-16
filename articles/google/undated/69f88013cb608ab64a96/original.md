# Decoupled DiLoCo for Resilient Distributed Pre-training

Source: https://arxiv.org/pdf/2604.21428v1

## Page 1

Decoupled DiLoCo for Resilient Distributed Pre-training
                                          Decoupled DiLoCo Team1,2
                                          1 Google DeepMind, 2 Google Research




                                          Modern large-scale language model pre-training relies heavily on the single program multiple data
                                          (SPMD) paradigm, which requires tight coupling across accelerators. Due to this coupling, transient
                                          slowdowns, hardware failures, and synchronization overhead stall the entire computation, wasting
                                          significant compute time at scale. While recent distributed methods like DiLoCo reduced communication
                                          bandwidth, they remained fundamentally synchronous and vulnerable to these system stalls. To address
                                          this, we introduce Decoupled DiLoCo, an evolution of the DiLoCo framework designed to break the
                                          lock-step synchronization barrier and go beyond SPMD to maximize training goodput. Decoupled DiLoCo




arXiv:2604.21428v1 [cs.CL] 23 Apr 2026
                                          partitions compute across multiple independent “learners” that execute local inner optimization steps.
                                          These learners asynchronously communicate parameter fragments to a central synchronizer, which
                                          circumvents failed or straggling learners by aggregating updates using a minimum quorum, an adaptive
                                          grace window, and dynamic token-weighted merging. Inspired by “chaos engineering”, we achieve
                                          significantly improved training efficiency in failure-prone environments with millions of simulated chips
                                          with strictly zero global downtime, while maintaining competitive model performance across text and
                                          vision tasks, for both dense and mixture-of-expert architectures.


                                          1. Introduction                                         spite interconnect instability or communication
                                                                                                  delays.
                                          Modern LLM pre-training relies on the tightly
                                          coupled single program, multiple data (SPMD)           Under this view, SPMD pre-training prioritizes
                                          paradigm (e.g., data, tensor, and sequence par-        consistency over all else: it sacrifices availabil-
                                          allelism) that requires global synchronization at      ity and partition tolerance to ensure every ac-
                                          every step. This “monolithic” approach creates a       celerator maintains a view of the global model
                                          major reliability bottleneck: a single hardware        state. While recent slice-granular “elastic” meth-
                                          failure or straggler can stall the entire system. As   ods (Gemini Team, Google, 2025) can reconfig-
                                          compute scales, the sheer number of components         ure the SPMD computation to run on a smaller
                                          transforms rare hardware failures into routine         subset of healthy accelerators, the global over-
                                          occurrences. This is exacerbated by the long du-       head of fault detection and cluster-wide resizing
                                          ration of pre-training regimes, where frequent         still incurs significant downtime, as illustrated in
                                          interruptions lead to significant downtime and         Figure 1 (top).
                                          wasted compute.                                           Recent      distributed   alternatives     like
                                             Framing this analogously to the CAP theo-           DiLoCo (Douillard et al., 2024) and its
                                          rem (Brewer, 2000), we argue the primary bottle-       streaming variant (Douillard et al., 2025)
                                          neck of modern pre-training is a rigid adherence       have successfully addressed communication
                                          to parameter consistency. To reason about this         bottlenecks by reducing bandwidth requirements
                                          trade-off, we define an analog of the “CAP prop-       through intermittent synchronization. However,
                                          erties” for the pre-training setting as follows:       because previous iterations of DiLoCo remained
                                                                                                 fundamentally synchronous, they still enforced
                                         • Consistency (C): Every accelerator maintains          strict consistency across the cluster, leaving the
                                           a view of a globally synchronized set of model        system just as vulnerable to localized hardware
                                           weights.                                              failures and straggler penalties.
                                         • Availability (A): Training continues in the pres-
                                           ence of hardware failures.                              Inspired by the Pathways vision (Barham et al.,
                                         • Partition Tolerance (P): Training continues de-       2022), we argue that pre-training should priori-


                                          © 2026 Google. All rights reserved

## Page 2

Decoupled DiLoCo

                       Step
                                                                                                       Elastic Data-Parallel

     (data replicas)
Slices

                                         💣


                              Stepping       Stopped   Stepping with fewer slices         Stopped         Stepping


                                                                                                    Decoupled DiLoCo M=4
Learner




                                         💣



                              Stepping                 Stepping with fewer slices                          Stepping


  Figure 1 | Slice-granularity elasticity vs decoupling: the system continues training with fewer
 “slices” of TPU chips when there is a localized failure. When a failure occurs affecting 1 of the 𝑀
replicas, the decoupling approach allows the other 𝑀 −1/𝑀 replicas in the system to continue stepping.


tize availability and partition tolerance over con-                         • Scalable System Architecture: We design a
sistency by moving beyond the present tightly-                                system architecture featuring a central syn-
coupled paradigm. We propose Decoupled                                        chronizer to facilitate asynchronous param-
DiLoCo, a distributed training framework that de-                             eter reconciliation, enabling the framework
composes a global cluster into independent, asyn-                             to operate efficiently at pre-training scales.
chronous “learners”. By evolving DiLoCo’s inter-                            • Empirical Validation: We provide extensive
mittent synchronization into a fully asynchronous                             empirical evidence that Decoupled DiLoCo
communication protocol, we limit the “blast ra-                               achieves comparable downstream perfor-
dius” of a hardware failure to a single learner.                              mance to standard data-parallel training
This allows the majority of the system to con-                                across various model and compute scales for
tinue training uninterrupted during local failures                            both dense and Mixture-of-Experts (MoE)
or reconfigurations (Figure 1). Through careful                               architectures on text and multi-modal evalu-
system and algorithm co-design, we demonstrate                                ations. Moreover we show that pre-training
that maximum training goodput can be achieved                                 with our asynchronous framework doesn’t
in chaotic environments without sacrificing final                             hinder later post-training capabilities.
model quality.                                                              • Robustness via Chaos Engineering: We ap-
                                                                              ply chaos engineering (Basiri et al., 2016)
                                                                              principles to LLM pre-training, demonstrat-
Contributions Our core contributions are:
                                                                              ing that our framework maintains high avail-
    • Decoupled DiLoCo: We introduce a dis-                                   ability and model quality, even under aggres-
      tributed training framework that evolves pre-                           sive, continuous hardware failures.
      vious bandwidth-focused methods by decom-
      posing monolithic SPMD clusters into inde-
      pendent, asynchronous learners. This priori-
      tizes availability and partition tolerance over
      strict consistency.

                                                                                                                           2

## Page 3

Decoupled DiLoCo


2. Preliminaries                                                                    𝑡 mod 𝐻 = 𝑡 𝑝 , we compute

                                                                                                   𝑀                      𝑀
Let 𝜃 ( 𝑡 ) denote the model parameters at step 𝑡 .                                     (𝑡 )   1 ∑︁       (𝑡 )       1 ∑︁  ( 𝑡 − 𝐻 )      (𝑡 )
                                                                                                                                                  
                                                                                      Δ𝑝 =               Δ𝑚,𝑝 =                 𝜃𝑚,𝑝    − 𝜃𝑚,𝑝
We wish to train a model across 𝑀 compute clus-                                                𝑀                     𝑀                                (2)
                                                                                                   𝑚=1                    𝑚=1
ters (called learners for brevity), each of which                                      (𝑡 )
has its own model replica 𝜃𝑚( 𝑡 ) , for 𝑚 ∈ [ 𝑀 ]. In                                 𝜃𝑚,𝑝 = OuterOpt            ( 𝜃𝑚,𝑝 , Δ 𝑝( 𝑡 ) )
                                                                                                                    (𝑡 − 𝐻 )

SPMD data-parallel training, each learner com-                                      As written, (2) is blocking - the learners can’t
putes a batched gradient, and a global gradient is                                  continue training until they send Δ𝑚,𝑝   (𝑡 )
                                                                                                                                  and re-
aggregated across learners. This requires synchro-                                          (𝑡 )
                                                                                    ceive Δ 𝑝 . However, Douillard et al. (2025) show
nization across the learners at every step, incur-
                                                                                    that this communication and training can be over-
ring potentially high amounts of communication                                                                         (𝑡 )
                                                                                    lapped - the learners can send Δ𝑚,𝑝     and receive
and bandwidth. It also means that a slowdown                                          (𝑡 )
in a single learner delays the entire computation,                                  Δ 𝑝 𝜏 steps later with little change in model qual-
and a failure requires, in principle, a replay of                                   ity for small values of 𝜏.
the partially-completed step.                                                         Streaming DiLoCo offers a number of benefits,
  In DiLoCo (Douillard et al., 2024), each of the                                   including significant reductions in bandwidth us-
𝑀 learners trains in parallel using an inner opti-                                  age (total and peak) and the ability to make com-
mizer (e.g. AdamW) on distinct data shards, and                                     munication across steps asynchronous. However,
only synchronize weights every 𝐻 steps. Rather                                      Streaming DiLoCo still requires lock-step train-
than averaging the weights, DiLoCo applies an                                       ing across learners. Thus, when using Streaming
outer optimization step (Reddi et al., 2021) when                                   DiLoCo with all-reduce, issues such as stragglers
𝑡 mod 𝐻 = 0 by treating differences in parameter                                    and learner failures can significantly slow down
space as gradient estimates:                                                        or halt training entirely.


                      𝑀                         𝑀                                   3. Decoupled DiLoCo
       (𝑡 )       1 ∑︁       (𝑡 )        1 ∑︁  ( 𝑡 − 𝐻 )          (𝑡 )
                                                                          
   Δ          =             Δ𝑚 =                      𝜃𝑚        − 𝜃𝑚
                  𝑀
                      𝑚=1
                                        𝑀
                                              𝑚=1                             (1)   To break this lock-step barrier, we completely de-
       (𝑡 )                                                                         couple the learners from one another. We now
   𝜃𝑚 = OuterOpt                    ( 𝜃𝑚( 𝑡 − 𝐻 ) , Δ ( 𝑡 ) )
                                                                                    describe Decoupled DiLoCo in full. We train
                                                                                    across 𝑀 learners, each with their own model
                                                                                    copy 𝜃𝑚 . As in Streaming DiLoCo, we parti-
   We refer to Δ𝑚( 𝑡 ) as an outer gradient. Douil-                                 tion the model across non-overlapping fragments
lard et al. (2024) found that letting OuterOpt be                                   {𝜃𝑚,𝑝 } 𝑝 ∈ P , where 𝑃 = |P |. We employ the same
SGD with Nesterov momentum (Sutskever et al.,                                       fragment-wise outer optimization as in (2). How-
2013) greatly improves model quality compared                                       ever, instead of a blocking global exchange, this
to weight averaging (which corresponds to an                                        optimization is performed by a central synchro-
outer optimizer of SGD with learning rate 1).                                       nizer (the syncer), which asynchronously receives
                                                                                    and sends updates to learners. We discuss the
  While DiLoCo reduces total bandwidth us-
                                                                                    learners and syncer in detail below.
age by a factor of 𝐻 , it does not reduce peak
bandwidth. This can be achieved by Stream-
ing DiLoCo (Douillard et al., 2025). Partition                                      3.1. The Learner: Local Optimization
the model weights 𝜃 into 𝑃 sets (called frag-
                      (𝑡 )                                                          In Algorithm 1, each learner 𝑚 operates indepen-
ments), and let 𝜃𝑚,𝑝       denote the 𝑝-th fragment
                                                                                    dently on its own data shard D𝑚 (L8), without
held by learner 𝑚 at step 𝑡 . Let 𝑡1 , 𝑡2 , . . . , 𝑡 𝑃 ∈
                                                                                    waiting for its peers. A learner continuously ex-
{0, . . . , 𝐻 − 1} be distinct offsets. Then, at step 𝑡
                                                                                    ecutes inner optimization steps (L11) using its
we only synchronize a fragment 𝑝 if 𝑡 mod 𝐻 = 𝑡 𝑝 .
                                                                                    inner optimizer (e.g., AdamW). Because learners
  Since (1) requires no actual gradient, the outer                                  are decoupled, they operate at varying speeds and
gradients can be computed fragment-wise. For                                        may encounter transient failures. To account for

                                                                                                                                                       3

## Page 4

Decoupled DiLoCo




Figure 2 | Decoupled DiLoCo. For illustrative purposes, a simple example with 𝑀 = 2 learners, 𝑃 = 3
fragments, synchronized at every step ( 𝐻 = 3), and overlapped over 𝜏 = 2 steps. The second learner
stalls for three steps, but the overall training never stops. All missed updates are applied to the faulty
                                 learner’s state once it continues training.


this, we track the local progress by maintaining                    3.2. The Syncer: Global Aggregation
local counters for the number of steps 𝑡𝑚 taken
                                       steps
by the learner, the number of steps 𝑐𝑚,𝑝 taken                      The syncer is responsible for reconciling the di-
since it received an update to fragment 𝑝, and                      vergent states of the asynchronous learners via
the number of tokens 𝑐𝑚,𝑝tokens processed since it                  an outer optimization step. Crucially, this is
received an update to fragment 𝑝.                                   where our approach diverges from standard data-
                                                                    parallel or synchronous DiLoCo methods: to guar-
   At each step, the learner sends its metadata                     antee high availability and maximize global good-
          steps            tokens }
( 𝑡𝑚 , { 𝑐𝑚,𝑝 } 𝑝 ∈ P , { 𝑐𝑚,𝑝      𝑝 ∈ P ) to the syncer (L13).    put, the syncer does not wait for a synchronized
The syncer uses this to drive the merging of                        consensus from all 𝑀 learners.
fragments across learners, pulling fragments as
needed. Crucially, this communication occurs in                         We outline the syncer’s operations in Algo-
the background, while the learner continues to                      rithm 2. The syncer maintains a global step count
perform optimization steps. By never waiting for                    𝑡 . As in (2), when 𝑡 matches a predetermined
the syncer or its peers, the learner maintains high                 offset 𝑡 𝑝 mod 𝐻 for fragment 𝑝 (L2), it will aggre-
local goodput and completely isolates the blast                     gate this fragment across learners and apply outer
radius of any localized hardware failure. Concur-                   optimization. Rather than waiting for all 𝑀 learn-
rently, the learner listens for updates from the                    ers, the syncer only waits for a minimum thresh-
syncer. Upon receiving an updated fragment Θ 𝑝                      old 𝐾 ≤ 𝑀 learners that successfully send their
(L15), the learner overwrites its local weights for                 metadata (L4). Let M𝑡 denote the subset of learn-
that fragment and resets 𝑐𝑚,𝑝 and 𝑐𝑚,𝑝
                                         steps      tokens (L16),   ers that successfully reported. The syncer then
partially resynchronizing with the global trajec-                   pulls the corresponding model fragment from all
tory without halting its progress. To determine                     learners in M𝑡 . Any offline or straggling learners
when training is complete, the learner uses a                       are excluded from the aggregation for that step,
global step count 𝑡 that is updated by the syncer                   ensuring that localized hardware failures do not
(L17). This is necessary because learners may                       stall global training progress.
proceed at variable speeds, so by the time the                        In a fully asynchronous system, fast learn-
desired number of global steps is reached, the                      ers naturally process more data between syncs
learners will have completed different numbers                      than slow or recovering learners. To prevent the
of local steps.                                                     outer optimization from being disproportionately


                                                                                                                      4

## Page 5

Decoupled DiLoCo


Algorithm 1 Decoupled DiLoCo: Learner                                      Algorithm 2 Decoupled DiLoCo: Syncer
                                                    (0)
Require: Fragmented initial weights { Θ 𝑝 } 𝑝 ∈ P , Data                   Require: Fragmented initial weights { Θ 𝑝(0) } 𝑝 ∈ P , 𝑀
    shard D𝑚                                                                   learners
Require: Per-fragment sync interval 𝐻 , Offsets 𝑡 𝑝                        Require: Per-fragment sync interval 𝐻
Require: Optimizer InnerOpt                                                Require: Minimum learners 𝐾
            (0)    (0)                                                     Require: Optimizer OuterOpt
 1: ∀ 𝑝 : 𝜃𝑚,𝑝 ← Θ 𝑝
           steps      tokens ← 0
 2: ∀ 𝑝 : 𝑐𝑚,𝑝 ← 0, 𝑐𝑚,𝑝                                                    1: for step 𝑡 = 1 . . . 𝑇 do
 3: 𝑡𝑚 = 0                                                                  2:     if ∃ 𝑝 s.t. 𝑡 mod 𝐻 = 𝑡 𝑝 then
 4: 𝑡 = 0
 5: while step 𝑡 ≤ 𝑇 do                                                     3:        ⊲ 1. Communication learner → syncer
                                                                            4:        U𝑡 ← Recv (Learners, at least 𝐾 )
                                                                                             steps tokens
 6:       ⊲ 1. Inner optimization                                           5:        {𝑡𝑚 , 𝑐𝑚,𝑝 , 𝑐𝑚,𝑝   } 𝑚 ∈ M𝑡 ← U𝑡
 7:       𝑡𝑚 = 𝑡𝑚 + 1                                                       6:        for 𝑚 ∈ M𝑡 do
                                                                                             (𝑡 )
 8:       𝑥 ∼ D𝑚                                                            7:            𝜃𝑚,𝑝 = Pull (Learner𝑚 , 𝑡𝑚 , 𝑝)
                 steps  steps     tokens ← 𝑐tokens + | 𝑥 |
 9:       ∀ 𝑝 : 𝑐𝑚,𝑝 ← 𝑐𝑚,𝑝 + 1, 𝑐𝑚,𝑝       𝑚,𝑝
                                                                            8:        end for
10:       L ← 𝑓 ( 𝑥, 𝜃𝑚( 𝑡𝑚 −1) )                                                                            steps
                                                                                                               tokens }
           (𝑡 )                   ( 𝑡 −1)                                   9:        𝑤𝑚,𝑝 ← Weight ({ 𝑐𝑚,𝑝 , 𝑐𝑚,𝑝      𝑚 ∈ M𝑡 )
11:       𝜃𝑚 𝑚 ← InnerOpt ( 𝜃𝑚 𝑚 , ∇ L )
                                                                           10:        ⊲ 2. All-reduce across syncer shards
12:       ⊲ 2. Metadata learner → syncer                                                                                                        
                                                                                        (𝑡 )               (𝑡 )                       (𝑡 − 𝐻 )
                                  steps
                                              , { 𝑐tokens }                11:        Δ 𝑝 ← Merge {𝜃𝑚,𝑝 , 𝑤𝑚,𝑝 } 𝑚 ∈ M𝑡 , Θ 𝑝
13:       Send (Syncer, 𝑡𝑚 , { 𝑐𝑚,𝑝 } 𝑝 ∈ P       𝑚,𝑝         𝑝∈ P )


14:       ⊲ 3. Communication syncer → learner                              12:        ⊲ 3. Outer optimization
                                                                                        (𝑡 )                      (𝑡 − 𝐻 )     (𝑡 )
15:       for ( Θ 𝑝 , 𝑡𝑠 ) ∈ RecvAllPending (Syncer) do                    13:        Θ 𝑝 ← OuterOpt ( Θ 𝑝                   , Δ𝑝 )
               (𝑡 )
16:           𝜃𝑚,𝑝 ← Θ 𝑝
               steps     tokens ← 0                                        14:        ⊲ 4. Communication syncer → learner
17:           𝑐𝑚,𝑝 ← 0, 𝑐𝑚,𝑝
                                                                                                           (𝑡 )
18:           𝑡 = 𝑡𝑠                                                       15:       Send (Learners, Θ 𝑝 , 𝑡)
19:    end for                                                             16:    end if
20: end while                                                              17: end for


skewed by slower learners, the syncer calculates                           rive an updated global fragment Θ 𝑝( 𝑡 ) which is
a dynamic weight 𝑤𝑚,𝑝 for each learner using a                             asynchronously broadcasted back to the active
weighting function Weight, derived from the re-                            learners (L15).
ported per-learner 𝑐steps and 𝑐tokens . Throughout,
we use the following weighting function
                                                                           Adaptive Quorum Window. When syncer op-
                                                                 !         erations outpace learner compute steps, over-
                                                      tokens
                tokens    steps    tokens
                                                     𝑐𝑚,𝑝                  lapping communication and computation over
      Weight ( 𝑐𝑚,𝑝    , 𝑐𝑚,𝑝 ) = 𝑐𝑚,𝑝    ×             steps          .
                                                      𝑐𝑚,𝑝                 𝜏 steps creates a natural slack. Instead of pro-
                                                                           ceeding immediately once the minimum quorum
   Intuitively, this corresponds to 𝑤𝑚,𝑝 =                                 𝐾 is met, we use this idle time to introduce an
(quantity) × (quality), where a learner’s                                  adaptive grace window, 𝜉grace . This purposefully
contribution is of higher quality if it is amor-                           trades available network slack for improved sam-
tized over fewer steps. The syncer then computes                           ple efficiency by incorporating more learners into
the outer gradient Δ 𝑝( 𝑡 ) using a merge function                         the global update, all without stalling the system
(mergeFn, L11). This function determines the                               or degrading goodput.
aggregated shift by comparing the previous global                             In our setting, setting 𝐻 = 𝑃 and 𝜏 = 2 effec-
state Θ 𝑝( 𝑡 − 𝐻 ) against the weighted combination of                     tively double-buffers the training process. Our
                                             (𝑡 )
the newly received learner fragments {𝜃𝑚,𝑝        } 𝑚 ∈ M𝑡 .               primary constraint is that gathering a quorum,
Finally, the syncer applies the outer optimizer                            the grace window, and synchronizing a fragment
(e.g., SGD with Nesterov momentum, L13) to de-                             must fit within 𝜏 compute steps. The available

                                                                                                                                                     5

## Page 6

Decoupled DiLoCo


slack is defined as:                                                                                                   processing speed variance per chip, the duration
                                                                                                                       required for elastic downscaling and upscaling,
              𝜉slack = 𝜏 × 𝜉step − ( 𝜉quorum + 𝜉sync )                                                        (3)      and the time needed for a failed chip to return
                                                                                                                       online. Crucially, for a fixed interruption rate per
where 𝜉step , 𝜉quorum , and 𝜉sync are the durations                                                                    chip, the mean time between failures (MTBF) of
for a compute step, reaching quorum, and syn-                                                                          the entire cluster decreases proportionally as the
chronization, respectively. To prevent bottlenecks,                                                                    number of chips increases:
the grace window 𝜉grace ≤ 𝛾 · 𝜉slack is bounded by a
safety margin 𝛾 < 1. In practice, 𝜉step and 𝜉quorum
can be tracked via exponential moving averages                                                                                                      MTBIchip
                                                                                                                                    MTBFcluster =              .       (4)
to adapt to changing speeds and bandwidth.                                                                                                           𝑁chip
                         Step 𝑇 = 0                   Step 𝑇 = 1                     Step 𝑇 = 2
                           𝜉step                        𝜉step                          𝜉step
      Learners

                  𝜉quorum       𝜉grace                 𝜉sync        Slack
                                                                            Frag 1
                                                                            Received
                                                                                                            Frag 2
                                                                                                                          We experiment with strategies for resilience by
Syncer (Frag 1)
                      𝐾 ready            + 𝐾Δ ready                                                         Received
                                                                                                                       generating tapes of events that would be logged
                                          𝜉quorum              𝜉grace                  𝜉sync        Slack
Syncer (Frag 2)
                                                𝐾 ready                 + 𝐾Δ ready                                     during a system execution that encountered the
Syncer (Frag 3)
                                                                         𝜉quorum
                                                                               𝐾 ready
                                                                                               𝜉grace
                                                                                                        + 𝐾Δ ready
                                                                                                                       failures of interest (detailed in Section E.1). The
                                                                                                                       number of chips failing at any given step is sam-
Figure 3 | Illustration of the adaptive quorum                                                                         pled from a Poisson distribution parameterized
grace window fitting within the available slack.                                                                       by the inverse of MTBFcluster . When a chip fails,
                                                                                                                       its entire slice is temporarily removed and only
   Illustrated in Figure 3, this brief wait trades                                                                     returns after a delay sampled from an exponenti-
excess bandwidth for sample efficiency by incor-                                                                       ated Weibull distribution. The subsequent elastic
porating more learners. Combined with token-                                                                           downscaling and upscaling operations consume
based weighting 𝑤𝑚,𝑝 , slightly delayed updates                                                                        a user-configurable, fixed amount of time.
can still contribute to the global update, reducing                                                                       This simulation yields a goodput metric (Wong-
outer gradient variance while naturally handling                                                                       panich et al., 2025): the percentage of allocated
hardware speed discrepancies. We also found that                                                                       cluster time actually spent executing useful steps;
in practice, when learner steps vary in speed or                                                                       a training run that executes some of the steps with
are not aligned, an adaptive grace window works                                                                        less slices available than expected will have lower
better than setting higher 𝐾 for maintaining a con-                                                                    goodput. While we omit Model Flops Utilization
sistent sync frequency without introducing gaps                                                                        (MFU) for simplicity, our decoupled framework
in utilization.                                                                                                        introduces no MFU regression.
                                                                                                                          Table 1 reports goodput across 𝑀            ∈
3.3. Chaos engineering for LLMs                                                                                        {1, 2, 4, 8, 16} learners (where 𝑀 = 1 is
                                                                                                                       standard data parallelism) under various amount
Chaos engineering (Basiri et al., 2016) tests sys-
                                                                                                                       of simulated chips. Assuming an MTBIchip of
tem resilience by simulating failures, a practice
                                                                                                                       1 year and a number of chips 𝑁chip chosen
originally designed for general infrastructure. We
                                                                                                                       arbitrarily for this paper and reconfiguration
apply this principle to LLM training, anchoring
                                                                                                                       times of tens of seconds, standard data-parallel
in the observation that determinism and repro-
                                                                                                                       training without elasticity responds poorly to
ducibility are critical for enhancing system re-
                                                                                                                       failures. Even with elasticity, goodput plummets
silience, debugging, and algorithmic scaling prop-
                                                                                                                       to 40% for 𝑁chip = 2.4m chips. Conversely,
erties.
                                                                                                                       decoupling training across multiple learners
   We distill the wide range of possible hardware                                                                      ( 𝑀 > 1) maintains consistently high goodput. We
failures during LLM training (Llama Team, Meta,                                                                        also report in Table 1b, the system uptime (e.g.
2024) into five key parameters: the mean time be-                                                                      how often the system is stepping): notably, with
tween interruptions (MTBI) per chip (MTBIchip ),                                                                       sufficiently large 𝑀 , the uptime can be 100%,
the total number of simulated chips ( 𝑁chip ), the                                                                     with not a single downtime.

                                                                                                                                                                         6

## Page 7

Decoupled DiLoCo


       Goodput             Number of chips 𝑁chip             System Uptime              Number of chips 𝑁chip
   # Learners 𝑀     150k   300k    600k   1.2m      2.4m       # Learners 𝑀      150k   300k    600k    1.2m    2.4m
(no elasticity) 1   72%     57%     38%    27%       18%     (no elasticity) 1   72%     57%     38%     27%    18%
               1    88%     80%     69%    58%       40%                    1     88%    81%     69%     59%    42%
               2    94%     88%     80%    70%       54%                    2    100%    97%     96%     90%    80%
               4    96%     93%     89%    82%       73%                    4    100%   100%     99%     99%    99%
               8    98%     96%     94%    88%       80%                    8    100%   100%    100%    100%    99%
              16    99%     98%     96%    93%       86%                   16    100%   100%    100%    100%    99%

(a) Goodput: % of the cluster doing useful work.            (b) System Uptime: % of the time a cluster is stepping.

Table 1 | Modeled goodput and system uptime for hypothetical configurations across number
of decoupled learners 𝑀 and number of simulated chips 𝑁chip for a fixed MTBIchip = 1 year level of
simulated hardware failures. Here we assume all chips have constant speed. Note that 𝑀 = 1 learner
is equivalent to data-parallel.


   Goodput Rule of Thumb: An 𝑀 -learner sys-                naturally leads to a parameter server architecture,
   tem matches the goodput of a single-learner              inspired by (Dean et al., 2012).
   system using 𝑀 times fewer chips.                          All workers are orchestrated by Path-
   goodput ( 𝑀, 𝑁chip ) ≈ goodput ( 𝑘 × 𝑀, 𝑘 × 𝑁chip )      ways (Barham et al., 2022), which manages the
                                                            resource allocation, device mesh construction,
  For simulation purposes, we simulate a signifi-           and inter-worker dataflow. Each of the workers
cantly larger number of chips (O (1m)) than we              described in the following section is driven by
physically deploy (O (1k)). When a simulated                a separate Pathways client, in order to prevent
chip fails, its corresponding slice is discarded, re-       a single multi-threaded client from becoming a
ducing the effective batch size, similar to the slice-      bottleneck.
granularity elasticity described by Gemini Team,
Google (2025). During our ML experiments, we
proportionally scale down our real batch size to
match what would occur at the larger simulated              Learner workers. The system consists of 𝑀
scale.                                                      learner workers, each of which runs an indepen-
                                                            dent training loop. A learner worker can be
                                                            viewed as a scaled-down version of a conventional
4. System design                                            DP job: if the full cluster provides capacity for
                                                            𝑅 data-parallel replicas, each learner worker op-
Current model pretraining relies on a globally syn-         erates with 𝑅/ 𝑀 replicas. Each learner worker
chronized execution model. While devices contin-            independently compiles and initializes its model,
uously execute computation and communication                loads training data from its assigned shard, and
primitives, they are bound by strict synchroniza-           executes inner optimization steps (e.g., AdamW)
tion barriers: a failure or slowdown in any single          without coordination with the other learners. Cru-
device stalls the entire cluster. The outermost             cially, the learner workers are isolated from one
parallelism level in standard pretraining is dis-           another—they share no accelerator resources and
tributed data parallelism (DP), where multiple              do not communicate directly except in the spe-
model replicas compute gradients with respect to            cial case of recovery, the process by which one
the shared parameters, which are then averaged              learner obtains up-to-date state from another
via collective communication. A critical constraint         learner in order to rejoin after a long failure (see
of this paradigm is that all replicas must succeed          Section E.3). This isolation is the foundation for
and participate on every step. Our system design            both decoupling and failure domain containment:
removes this tight coupling by allowing replicas            a hardware failure or straggler machine in one
to take steps independently of one another. This            learner has no effect on the others.

                                                                                                                      7

## Page 8

Decoupled DiLoCo


       Learner #0                 Learner #1                 Learner #2


         TPUs                       TPUs                                       Learners run here

          HBM                        HBM                                       Learners states live here



     CPUs (hosts)               CPUs (hosts)




          RAM                        RAM                        RAM            Synchronizer state lives here

         CPUs                       CPUs                       CPUs            Synchronizer runs here


Figure 4 | Overview of the Decoupled DiLoCo system architecture. Each learner worker runs
an independent data-parallel training loop on a partition of the accelerator mesh. Learner workers
communicate with the syncer by sending parameter fragments and receiving outer-optimized updates
over the data-center network (DCN). The syncer is 𝑀 -way sharded across CPU-only replicas and
performs the outer optimization step. Learner workers may be temporarily absent (here learner #2),
but their corresponding syncer shards persist, enabling dynamic adjustment of the number of active
learners. After each step, the updated learner model is copied to RAM of the host CPUs colocated
with learner TPUs. This allows the syncer to select the fragment to transmit over the data-center
network while the learner continues performing inner optimization steps, without requiring extra
model copies on HBM.
Syncer worker. The learner workers are con-           State coordination. Each worker locally main-
nected to a syncer worker, which instantiates the     tains a vector clock (Mattern, 1989) keeping track
role described in Section 3.2. The syncer worker      of its own step as well as its latest knowledge of
maintains the global model parameters and outer       the step for each of the other workers in the sys-
optimizer state, and is responsible for aggregat-     tem. Learner and syncer workers communicate
ing the learner updates and broadcasting the          training progress via message passing over FIFO
outer-optimized parameters back to the learners.      channels where the sender attaches its current
Since it only holds parameters and optimizer state    vector clock to each message, as shown in Fig-
(no activations) and performs relatively simple       ure 11. These vector clocks are the basis for many
element-wise operations, its computational and        operations critical to reliable system operation,
memory footprint is significantly smaller than that   including watermarking of channels to garbage-
of any learner worker. Accordingly, the syncer        collect old state, creating consistent global check-
worker runs on CPU-only resources, partitioned        points via the Chandy-Lamport distributed snap-
into 𝑀 shards—one corresponding to each learner       shotting algorithm (Chandy and Lamport, 1985)
worker.                                               as discussed in Section E.2, and logging of a non-
                                                      deterministic training run to enable deterministic
   As illustrated in Figure 4, a learner worker may
                                                      replay as discussed in Section E.1.
be temporarily absent (e.g., due to a hardware
failure), yet its corresponding syncer shard per-
sists. Thus, when a learner is unavailable, the       Summary of benefits. This architecture yields
syncer worker can execute the same Merge com-         several advantages over monolithic data-parallel
putation as usual, with that learner’s weight set     training. First, it ensures a reduced synchronous
to 0. This design enables the system to dynami-       footprint with isolated failure domains: by par-
cally adjust the number of active learners without    titioning the cluster into 𝑀 smaller accelerator
modifying the syncer worker’s configuration or        groups, the MTBF of each group improves propor-
requiring a restart.                                  tionally (see Table 1), and the blast radius of any

                                                                                                           8

## Page 9

Decoupled DiLoCo


hardware failure is strictly contained, preventing                         Elastic DP        Decoupled 𝑀 = 8
it from propagating to the rest of the system. Sec-    # chips           –     150k 1.2m      –     150k 1.2m
ond, it enables resilient coordination by running      MTBIchip         +∞      1y   1y      +∞      1y   1y
the syncer worker on highly stable, CPU-only re-       Goodput          100% 88% 58% 100% 98% 88%
sources with a minimal failure surface. While not      Text (Avg)       70.1 70.1 69.7 69.8 70.1 69.8
the primary objective of this design, the system       Arc-Chall.       61.2 60.4 60.4 59.0 60.3 59.2
inherently retains the massive bandwidth re-           Arc-Easy         81.9 81.2 80.9 81.2 81.4 81.6
duction properties of its predecessor, Streaming       BoolQ            76.8 78.7 78.4 76.8 79.4 78.1
                                                       HellaSwag        74.4 74.40 73.7 74.2 74.5 74.2
DiLoCo (Douillard et al., 2025), due to the fact
                                                       Piqa             79.8 79.5 79.2 79.9 79.5 79.1
that learners and syncer exchange parameter frag-      Siqa             50.3 50.7 49.6 49.9 49.9 49.5
ments over the data-center network, and at each        Winogrande       66.6 65.6 65.5 67.7 65.6 67.2
outer optimization step the syncer shards perform      Vision (Avg)     58.7   58.5   59.4   58.8   59.4 58.6
an all-reduce over only a single fragment rather       MMMU             33.9   32.4   36.2   33.4   32.4 33.2
than the whole model (see Section E.4). Finally,       COCO-Cap.        90.1   89.9   92.2   88.2   90.8 89.5
training across heterogeneous resources (e.g.          ChartQA          25.1   25.0   26.6   24.8   24.8 27.4
                                                       DocVQA           79.6   78.3   77.8   80.9   80.0 76.7
chips of different generations) becomes straight-      DocVQA-Hard      56.6   56.9   56.9   59.7   59.8 55.7
forward in this setting: the decoupled learners are    InfographicVQA   48.3   48.5   47.7   48.1   50.4 48.9
free to choose their own hardware, and the loose       TextVQA          77.0   78.4   78.3   76.7   77.6 78.4
nature of the synchronization mitigates speed
differences inherent from attempts to balance         Table 2 | Simulated hardware failure impact on
workload across heterogeneous compute. A com-         ML performance of a 5B dense with 1T tokens.
bination of all those advantages also enables us      Given a fixed MTBI per chip, we increase the
to scavenge pre-emptible heterogeneous compute        number of simulated chips, lowering the cluster
resources distributed across far apart locations.     MTBF and leading to more frequent hardware
                                                      failures. Decoupled DiLoCo’s ML performance
                                                      is not degraded by the algorithmic changes to
5. Experiments                                        achieve significantly higher goodput.

We now detail the experiments we conducted
to validate our framework. For all experiments,       which we refer to as balanced tensor fragmen-
we use Gemma 4 (Google DeepMind, 2026) cus-           tation, maintained model quality compared to
tomized for a lighter training footprint, and train   layer-based fragmentation strategies (Douillard
on a mixture of text and vision data.                 et al., 2025), while significantly reducing peak
                                                      bandwidth. See Section C for details.
                                                        We do not just use direct averaging for the
5.1. Experimental Setup
                                                      Merge operation in Algorithm 2. We propose
In all experiments, we use 𝑃 = 24 fragments.          a modified merging operation, Radial-Directional
Each fragment is synchronized once every 𝐻 = 24       Averaging (RDA) in which we separately average
steps. The synchronization is overlapped over         the norms and directions of outer gradients. This
𝜏 = 2 steps. As a consequence, at every step a        leads to greater hyperparameter stability in the
fragment is sent and received, and there are two      outer optimizer and boosts performance when
fragments in flight. Unless stated otherwise, we      scaling the number of learners 𝑀 . For details, see
use the minimal quorum size 𝐾 = 1 and use a           Section D.2.
grace window (see Section 3.2) that can extend
up to a step.
                                                      5.2. Resilience to hardware failures
  We form the fragments via a greedy bin-
packing algorithm, applied to individual tensors      In order to test the ML performance of Decoupled
in the model. This results in approximately bal-      DiLoCo under heavy rates of failure, we simulate
anced fragments. We found that this strategy,         different scenarios. We choose to set an aggres-

                                                                                                               9

## Page 10

Decoupled DiLoCo




Figure 5 | Hardware failures resilience of Decoupled DiLoCo vs elastic data-parallel with a dense
5B model trained on 1T tokens. Compared to elastic data-parallel, Decoupled DiLoCo requires two
orders of magnitude less bandwidth, observes significantly superior goodput under a heavy rate of
hardware failures, and yet performs equivalently on pure ML performance.


                       Elastic DP Decoupled 𝑀 = 8         evaluation results in Table 2.
      # chips             –        –     1.2m
      MTBIchip           +∞       +∞      1y
                                                             Note that in the elastic data-parallel baseline,
                                                          ML performance remains invariant to the hard-
      Goodput           100%     100%     88%
                                                          ware failure rate, but goodput degrades drasti-
      Text (Avg)         68.4    67.9     68.4
                                                          cally, resulting in significantly longer wall-clock
      Arc-Chall.         59.1    55.5     59.4
      Arc-Easy           81.7    80.6     81.4            training times. The impact of hardware failures
      BoolQ              71.1    72.5     71.8            on training dynamics is twofold: (1) for both
      HellaSwag          73.5    73.4     73.1            data-parallel and Decoupled DiLoCo, the loss of
      Piqa               79.8    79.3     79.8
                                                          chips and their corresponding slices reduces the
      Siqa               49.1    50.3     49.3
      Winogrande         64.6    63.7     64.2            effective batch size, and (2) specific to Decou-
      Vision (Avg)       54.9    55.1     54.3
                                                          pled DiLoCo, recovering learners rejoin the sys-
      MMMU               30.4    29.8     31.1            tem with stale parameters and optimizer states.
      COCO-Cap.          89.0    84.5     84.9
      ChartQA            20.9    21.9     20.6              Notice that with 𝑀 = 8, the goodput degrades
      DocVQA             74.7    76.9     74.0            gracefully as the number of chips is increased
      DocVQA-Hard        51.1    51.6     51.3            (and thus the cluster MTBF is lowered) up to 88%
      InfographicVQA     43.4    46.9     43.1            while data-parallel, even with elasticity, reaches
      TextVQA            74.8    74.2     75.0
                                                          58% goodput. The downstream evaluations on
Table 3 | Simulated hardware failures impact              both text and vision remain competitive, showing
on ML performance of a 2.8B activated Mixture-            both the resiliency to hardware failures and ML
of-Experts model trained on 170B tokens, using            robustness of our framework.
the same setup as in Table 2.                                We also validate that the downstream perfor-
                                                          mance, in the event of frequent hardware failures,
                                                          has similar impacts on mixture-of-experts models.
sive MTBIchip = 1 year and we vary the amount             In Table 3, we compare downstream performance
of chips from 𝑁chip = 150k (1×) to 𝑁chip = 1.2m           of Data-Parallel and Decoupled DiLoCo 𝑀 = 8
(8×). The latter leads to a MTBFcluster of less than      with no hardware failures to that of Decoupled
a minute. We display in Figure 5 the downstream           DiLoCo with MTBIchip = 1 year and 𝑁chip = 1.2m
performance of both Data-Parallel (DP) and De-            (8×). We find that the evaluation results are all
coupled DiLoCo 𝑀 = 8 on text and vision tasks             essentially comparable, with minor differences
alongside the observed goodput at various hard-           likely attributable to an ambient noise floor ver-
ware failures rate. We also detailed the individual

                                                                                                         10

## Page 11

Decoupled DiLoCo


sus any algorithmic or system issue.                     as the time taken to transfer the current model
                                                         state to the new learners during batch upsize,
 Model   Scavenging Text (Avg) Vision (Avg) Train Time   and the increased step time when all-reducing
         +0%           60.1        46.4       1.00×      gradients over increasingly geo-separated com-
         +25%          60.5        46.6       1.07×
 DP      +50%          60.0        45.9       1.09×
                                                         pute that has no pre-allocated bandwidth due to
         +100%         60.1        47.0       1.02×      the opportunistic nature of scavenging.
         +300%         60.4        46.4       0.80×
                                                            We run our experiments in an iso-FLOPs regime
        +0%            60.6        46.2       1.00×
        +25%           60.8        47.2       0.90×      where total compute usage is fixed; the goal of
 DiLoCo +50%           61.3        45.2       0.83×      this style of scavenging is therefore to accelerate
        +100%          60.7        46.4       0.75×      training by reducing steps taken and wall-clock
        +300%          60.7        46.1       0.62×
                                                         time. Table 4 shows Decoupled DiLoCo is able
Table 4 | Iso-FLOPs scavenging experiments with          to reap the benefits of ad hoc training acceler-
a 2B dense trained on 128B tokens as more TPUs           ation without degrading ML performance, and
are scavenged across distributed locations for De-       does so more time-efficiently than the DP baseline
coupled DiLoCo and data-parallel. All runs share         which needs to more than double the number of
the same flops & token budget, thus scavenging           learners to see any benefit. Section F.4 contains a
allows finishing earlier. Scavenged compute is           full breakdown of the downstream performance
available for half the FLOPS in each run, so the         metrics.
lower bound on relative training time is 0.5×.
                                                         5.4. Heterogeneous hardware
5.3. Scavenging                                          We evaluate Decoupled DiLoCo on a heteroge-
                                                         neous cluster comprising four learners on TPUv5e
We exploit our decoupled framework to dynami-
                                                         and four on TPUv5p, adjusting the device count
cally add compute resources, “scavenge”, on the
fly during training. While slice-granular elasticity
(Gemini Team, Google, 2025) allows for scaling             Quorum ( 𝐾 )              8       1        1
up the slice count, it incurs a non-negligible good-       Grace Window (𝜉grace )   Off     Off      On
put penalty during system reconfiguration. De-
                                                           Goodput                  84%    100%    100%
coupled DiLoCo, however, seamlessly integrates
any temporarily available extra FLOPS by dynam-            Text (avg)               54.4   51.4     55.3
ically acquiring (and releasing) extra learners us-        Arc-Challenge            36.3   31.6     35.6
                                                           Arc-Easy                 64.0   60.2     65.3
ing the learner recovery procedure described in
                                                           BoolQ                    55.8   59.8     61.3
Section E.3 .                                              HellaSwag                51.4   42.6     51.8
   For the duration that more learners are avail-          Piqa                     72.5   69.3     72.0
able the system runs with a temporarily higher             Siqa                     46.5   44.7     46.0
                                                           Winogrande               54.1   51.9     55.2
𝑀 than baseline training. In these experiments
                                                           Vision (avg)             37.6   25.7     37.0
we use 𝑀 = 4 learners as a base level of always            COCO-Captions            62.9   43.4     62.6
available compute, and increase the number of              ChartQA                  13.3    8.4     13.6
learners to 𝑀 = 5, 6, 8 or 16 intermittently during        DocVQA                   48.1   33.0     50.6
training to simulate a day-night cycle of increased        DocVQA-Hard              30.8   18.5     32.6
availability. For a point of comparison we simu-           InfographicVQA           24.4   19.4     24.4
late Data-Parallel training being used in identical        MMMU                     19.3    9.4     12.2
scavenging patterns, by increasing the batch size          TextVQA                  64.5   47.9     63.2
during periods of high 𝑀 to match Decoupled
DiLoCo’s step-by-step compute and token usage.           Table 5 | Heterogeneous hardware ML perfor-
This gives a strong baseline for an ML perfor-           mance of a 2B dense model with 26B tokens using
mance target but incurs the practical downsides of       Decoupled DiLoCo ( 𝑀 = 8) with a mix of TPUv6e
using distributed DP training for scavenging, such       and TPUv5p.


                                                                                                          11

## Page 12

Decoupled DiLoCo




Figure 6 | XLA operations when learners have varying step times for quorum sizes of 𝐾 = 8, 𝐾 = 1,
and 𝐾 = 1 with an adaptive grace window. Notice that despite variable bandwidth and hardware
heterogeneity there is always a learner stepping, achieving maximum availability.


per learner to account for differences in HBM size.    learner finishes its step (bearing similarity with
Due to these hardware and scaling differences,         Liu et al. (2024)’s setting). On the bottom row,
the slowest learners natively trailed the fastest by   we use the minimal quorum 𝐾 = 1 but with the
18%. To rigorously stress-test the system, we fur-     adaptive grace window, which allows the syncer
ther artificially injected an additional 10% speed     to fetch a significant number of learners on each
variance across all learners. By employing a min-      synchronization round despite learners running
imal quorum size ( 𝐾 = 1) alongside the adaptive       at different speeds.
grace window, we maximized compute utiliza-
                                                         Overall, by seamlessly integrating heteroge-
tion while matching the machine learning perfor-
                                                       neous hardware into a single training run, Decou-
mance of a fully blocking, synchronous training
                                                       pled DiLoCo empowers practitioners to scavenge
setup ( 𝐾 = 𝑀 = 8).
                                                       older chip generations for extra compute and en-
   Table 5 compares the downstream performance         ables smoother transitions during new hardware
of this asynchronous, low-quorum approach ( 𝐾 =        rollouts.
1) against the fully synchronous baseline ( 𝐾 = 8).
We demonstrate that the adaptive quorum and
its grace window effectively mask the speed dis-       5.5. Scalability
crepancies between the two TPU architectures.
Consequently, the system achieves the same ML          Building on Bergsma et al. (2025); Qiu et al.
performance as a synchronous baseline without          (2025), we tune to ensure predictable scaling
being bottlenecked by the speed of its slowest         of Decoupled DiLoCo across model scales. Cru-
chips. Moreover, we display the XProf (OpenXLA         cially, mirroring the observations of Charles
Contributors, 2026) of the XLA operations of train-    et al. (2025), we observe that Decoupled DiLoCo
ing on learners of heterogeneous speeds in Fig-        exhibits predictable, improved performance as
ure 6. On the top row, notice that with a quorum       model size, batch size, and token budgets in-
of 𝐾 = 𝑀 = 8 the decoupled algorithm becomes           crease. Aligning with the “bitter lesson” (Sut-
blocking, resulting in gap where learners are idle.    ton, 2019), that methods designed to exploit mas-
On the middle row, with a minimal quorum of            sive compute will prevail, our algorithm is ideally
𝐾 = 1, there is no gap, but more often than not,
                                                       suited for large-scale pre-training environments
the syncer only collects a quorum of 1 learner         where robust fault tolerance is a critical necessity.
at a time. This results in the syncer performing          Figure 7a reports the downstream performance
much more frequent synchronizations as each            of a standard data-parallel (DP) baseline versus

                                                                                                        12

## Page 13

Decoupled DiLoCo




(a) Dense: 2B, 5B, and 9B parameters models using 26B, 72B, and 141B tokens.

                                                   Text Benchmarks                                                                                         Vision Benchmarks
                 100                                                                                              95.7
                                                                                                                         89.0
                                                                                                                           91.1
                          83.0
                         81.7     80.6                                                                                            84.5
                          83.3   79.8                                                                                                       78.2
                        80.6      80.6
                 80              79.3       75.9
                                          73.5         71.1
                                                           75.2                                                                          74.7
                                                                                                                                             78.8
                                                                                                                                                       76.0
                                                                                                                                                      74.8
                                                                                                                                                       75.6
                                            75.5
                                          73.4           73.9                                                                              76.9       74.2
                                                        72.5         66.9
                                                                   64.6
                                                                     66.8            62.1
                                                                  63.7
                                                                                  59.1
                 60

  Accuracy (%)
                                                                                    60.9                                                                             56.8          56.4
                                                                               55.5
                                                                                              50.2
                                                                                             49.1                                                                           51.1          51.6
                                                                                              50.2
                                                                                              50.3                                                                                               48.2           48.6
                                                                                                                                                                                                               46.9
                                                                                                                                                                                                        43.4

                 40                                                                                                                                                                                                    30.4
                                                                                                                                                                                                                            34.3
                                                                                                                                                                                                                             35.2
                                                                                                                                                                                                                       29.8
                                                                                                                                                                                                                                      23.5
                                                                                                                                                                                                                                    20.9
                                                                                                                                                                                                                                      22.9
                                                                                                                                                                                                                                     21.9
                 20



                  0
                         sy      Piq a        ag       olQ         nde          ge              a
                                                                                              Siq                  ons                   cVQA       Tex                rd                         VQA                  MM           art
                        -Ea               Sw          Bo                       en                                 pti                                   tVQ     cV                                                       MU            QA
                       Arc               lla                      gra       all                              -Ca                         Do                 A     QA-Ha
                                                                                                                                                                                                 hic                                Ch
                                         He                  Wi no        -Ch                                CO                                                                             rap
                                                                         Arc                                CO                                                  Do                   Infog
                                                                               Data-Parallel (3.8B, 2.8B)        Decoupled DiLoCo (3.8B, 2.8B)


(b) Mixture-of-Experts: 2.8B and 3.8B activated parameters models, using 170B and 233B tokens.

Figure 7 | Downstream performances for Dense (a) and Mixture-of-Experts (b) architectures.


Decoupled DiLoCo ( 𝑀 = 8 learners) at scales of                                                             learners use a load-balancing loss (Shazeer et al.,
2B, 5B, and 9B parameters dense models, trained                                                             2017), but can only optimize this loss locally, not
for 26B, 72B, and 141B tokens, respectively. At                                                             globally. Despite this, with sufficient scale we
every scale, Decoupled DiLoCo matches the per-                                                              see that Decoupled DiLoCo with 𝑀 = 8 performs
formance of the centralized monolithic DP base-                                                             comparably to SPMD data-parallel training.
line.
   Figure 7b extends this evaluation to a Mixture-                                                          6. Conclusion
of-Experts (MoE) architecture (Fedus et al., 2022;
Shazeer et al., 2017) with 2.8B and 3.8B active                                                             Decoupled DiLoCo allows us to decompose mono-
parameters trained on 170B and 233B tokens, re-                                                             lithic SPMD pre-training into independent asyn-
spectively, once again demonstrating comparable                                                             chronous learners coordinated by a lightweight
downstream performance. We note that the suc-                                                               synchronizer. By using minimum-quorum ag-
cess in this setting is potentially surprising - the                                                        gregation, token-weighted merging via Radial-

                                                                                                                                                                                                                                             13

## Page 14

Decoupled DiLoCo


Directional Averaging, balanced tensor fragmen-
tation, and an adaptive grace window, the sys-
tem prioritizes availability and partition toler-
ance without sacrificing downstream model qual-
ity. Our extensive experiments above show that
Decoupled DiLoCo matches data-parallel perfor-
mance on text and vision benchmarks across
dense and MoE architectures at scales up to 9B
parameters, while maintaining 88% goodput un-
der aggressive simulated failures (versus 58% for
elastic data-parallel) and perfect uptime. The
framework further enables seamless scavenging
of opportunistic compute and integration of het-
erogeneous hardware, unlocking the next frontier
of cluster, distributed across geo-locations and
chip generations.
   We believe that Decoupled DiLoCo points at a
new direction that upends the SPMD pre-training
paradigm. If we relax model synchronization re-
quirements, we can extract more useful computa-
tion from failure-prone hardware. This vision for
non-SPMD pre-training mirrors that presented by
Pathways (Barham et al., 2022), and in fact uses
the capabilities of Pathways to make it a reality.
   Decoupled DiLoCo performs better with scale
relative to data-parallel training in both model
quality and goodput. This observation is cru-
cial: the pre-training settings that most benefit
from Decoupled DiLoCo for system reasons (band-
width and hardware reliability, exacerbated by
the number of chips involved) are exactly the set-
tings in which model quality is most comparable
to SPMD training.
   As pre-training expands to geo-distributed
clusters and environments where both band-
width and hardware reliability are severely con-
strained (Agüera y Arcas et al., 2025), we believe
availability-first training will shift from advanta-
geous to necessary.




                                                              14

## Page 15

Decoupled DiLoCo




Acknowledgements
This work was done by a team of members across Google DeepMind and Google Research.

Leads                     Core Contributors           Partial Contributors      Advisors & Sponsors
Arthur Douillard          Ayush Dubey                 Arthur Szlam              Brendan McMahan
Keith Rush                Blake Woodworth             Edouard Yvinec            Chase Hensel
Yani Donchev              Ionel Gog                   Henry Prior               Daniel Ramage
Zachary Charles           Jenny Bishop                                          Jeff Dean
                          Josef Dean                                            Lechao Xiao
                          Nate Keating                                          Marc’Aurelio Ranzato
                          Nova Fallen                                           Michael Isard
                          Zachary Garrett                                       Paul Barham
                                                                                Raia Hadsell
                                                                                Zoltan Egyed



References                                              sgd via gradient quantization and encod-
                                                        ing. Neural information processing systems
A. Acker, S. Becker, S. Nedelkoski, D. Scheinert,       (NeurIPS), 2017. URL https://arxiv.org/
  O. Kao, and P. Wiesner. What happens when             abs/1610.02132. (Cited on page 23.)
  nanochat meets diloco?, 2025. URL https:
  //arxiv.org/abs/2511.13761. (Cited on               P. Barham, A. Chowdhery, J. Dean, S. Ghemawat,
  page 24.)                                              S. Hand, D. Hurt, M. Isard, H. Lim, R. Pang,
                                                         S. Roy, et al. Pathways: Asynchronous dis-
B. Agüera y Arcas, T. Beals, M. Biggs, J. V. Bloom,      tributed dataflow for ml. Proceedings of Ma-
  T. Fischbacher, K. Gromov, U. Köster, R. Prava-        chine Learning and Systems, 2022. URL https:
  han, and J. Manyika. Towards a future space-           //arxiv.org/abs/2203.12533. (Cited on
  based, highly scalable ai infrastructure system        pages 1, 7, and 14.)
  design, 2025. URL https://arxiv.org/
  abs/2511.19468. (Cited on page 14.)                 A. Basiri, N. Behnam, R. de Rooij, L. Hochstein,
                                                        L. Kosewski, J. Reynolds, and C. Rosen-
K. Ahn and B. Myung. Dion: A communication-             thal. Chaos engineering. IEEE Software,
  efficient optimizer for large models. arXiv           2016. URL https://arxiv.org/abs/1702.
  preprint arXiv:2504.05295, 2025. URL https:           05843. (Cited on pages 2 and 6.)
  //arxiv.org/abs/2504.05295. (Cited on
  page 23.)                                           S. Bergsma, B. C. Zhang, N. Dey, S. Muhammad,
                                                         G. Gosal, and J. Hestness. Scaling with col-
T. Ajanthan, S. Ramasinghe, G. Avraham,                  lapse: Efficient and predictable training of llm
  Y. Zuo, and A. Long.      Momentum look-               families, 2025. URL https://arxiv.org/
  ahead for asynchronous distributed low-                abs/2509.25087. (Cited on page 12.)
  communication training.      In ICLR 2025
  Workshop on Modularity for Collaborative,           M. Beton, S. Howes, A. Cheema, and M. Baioumy.
  Decentralized, and Continual Deep Learning,           Improving the efficiency of distributed train-
  2025.    URL https://openreview.net/                  ing using sparse parameter averaging. In ICLR
  forum?id=4O8nzTkHPI. (Cited on page 24.)              2025 Workshop on Modularity for Collabora-
                                                        tive, Decentralized, and Continual Deep Learn-
D. Alistarh, D. Grubic, J. Li, R. Tomioka, and          ing, 2025. URL https://openreview.net/
  M. Vojnovic. Qsgd: Communication-efficient            forum?id=stFPf3gzq1. (Cited on page 23.)

                                                                                                     15

## Page 16

Decoupled DiLoCo


Y. Bisk, R. Zellers, J. Gao, and Y. Choi. Piqa: Rea-M. Chen, J. Tworek, H. Jun, Q. Yuan, H. P.
   soning about physical commonsense in natural      de Oliveira Pinto, J. Kaplan, H. Edwards,
   language. In Proceedings of the AAAI conference   Y. Burda, N. Joseph, G. Brockman, A. Ray,
   on artificial intelligence, 2020. URL https:      R. Puri, G. Krueger, M. Petrov, H. Khlaaf,
   //arxiv.org/abs/1911.11641. (Cited on             G. Sastry, P. Mishkin, B. Chan, S. Gray, N. Ry-
   page 35.)                                         der, M. Pavlov, A. Power, L. Kaiser, M. Bavar-
                                                     ian, C. Winter, P. Tillet, F. P. Such, D. Cum-
K. Bonawitz, H. Eichner, W. Grieskamp, D. Huba,      mings, M. Plappert, F. Chantzis, E. Barnes,
   A. Ingerman, V. Ivanov, C. Kiddon, J. Konečnỳ,   A. Herbert-Voss, W. H. Guss, A. Nichol, A. Paino,
   S. Mazzocchi, B. McMahan, et al. Towards          N. Tezak, J. Tang, I. Babuschkin, S. Balaji,
   federated learning at scale: System design.       S. Jain, W. Saunders, C. Hesse, A. N. Carr,
   Proceedings of machine learning and systems,      J. Leike, J. Achiam, V. Misra, E. Morikawa,
   2019. URL https://arxiv.org/abs/1902.             A. Radford, M. Knight, M. Brundage, M. Murati,
   01046. (Cited on page 23.)                        K. Mayer, P. Welinder, B. McGrew, D. Amodei,
                                                     S. McCandlish, I. Sutskever, and W. Zaremba.
A. Borzunov, M. Ryabinin, A. Chumachenko,
                                                     Evaluating large language models trained on
   D. Baranchuk, T. Dettmers, Y. Belkada, P. Samy-
                                                     code. 2021. URL https://arxiv.org/abs/
   gin, and C. A. Raffel. Distributed inference
                                                     2107.03374. (Cited on page 24.)
   and fine-tuning of large language models over
   the internet. In Advances in Neural Informa- X. Chen, H. Fang, T.-Y. Lin, R. Vedantam,
   tion Processing Systems, 2023. URL https:         S. Gupta, P. Dollár, and C. L. Zitnick. Mi-
   //arxiv.org/abs/2312.08361. (Cited on             crosoft coco captions: Data collection and eval-
   page 23.)                                         uation server. arXiv preprint arXiv:1504.00325,
                                                     2015. URL https://arxiv.org/abs/1504.
E. A. Brewer. Towards robust distributed sys-        00325. (Cited on page 35.)
   tems. In PODC, 2000. URL https://dl.acm.
   org/doi/10.1145/343477.343502. (Cited C. Clark, K. Lee, M.-W. Chang, T. Kwiatkowski,
   on page 1.)                                       M. Collins, and K. Toutanova. Boolq: Exploring
                                                     the surprising difficulty of natural yes/no ques-
S. R. Buss and J. P. Fillmore. Spherical averages    tions. In Proceedings of the 2019 Conference of
   and applications to spherical splines and inter-  the North American Chapter of the Association
   polation. ACM Transactions on Graphics (TOG),     for Computational Linguistics: Human Language
   20(2):95–126, 2001. URL https://dl.acm.           Technologies, Volume 1 (Long and Short Papers),
   org/doi/10.1145/502122.502124. (Cited             2019. URL https://arxiv.org/abs/1905.
   on page 28.)                                      10044. (Cited on page 35.)
K. M. Chandy and L. Lamport. Distributed               P. Clark, I. Cowhey, O. Etzioni, T. Khot, A. Sab-
  snapshots: Determining global states of                 harwal, C. Schoenick, and O. Tafjord. Think
  a distributed system. ACM Transactions                  you have solved question answering? try arc,
  on Computer Systems, 3(1):63–75, 1985.                  the ai2 reasoning challenge. arXiv preprint
  URL https://dl.acm.org/doi/10.1145/                     arXiv:1803.05457, 2018. URL https://
  214451.214456. (Cited on pages 8, 31,                   arxiv.org/abs/1803.05457. (Cited on
  and 32.)                                                page 34.)

Z. Charles, G. Teston, L. Dery, K. Rush, N. Fallen,    K. Cobbe, V. Kosaraju, M. Bavarian, M. Chen,
   Z. Garrett, A. Szlam, and A. Douillard.               H. Jun, L. Kaiser, M. Plappert, J. Tworek,
  Communication-efficient language model train-          J. Hilton, R. Nakano, C. Hesse, and J. Schul-
   ing scales reliably and robustly: Scaling laws        man. Training verifiers to solve math word
   for diloco. In NeurIPS, 2025. URL https:              problems. arXiv preprint arXiv:2110.14168,
  //arxiv.org/abs/2503.09799. (Cited on                  2021. URL https://arxiv.org/abs/2110.
   pages 12 and 23.)                                     14168. (Cited on page 24.)

                                                                                                     16

## Page 17

Decoupled DiLoCo


J. Dean, G. Corrado, R. Monga, K. Chen,                2025. URL https://arxiv.org/abs/2511.
  M. Devin, M. Mao, A. Senior, P. Tucker,              17849. (Cited on page 23.)
  K. Yang, Q. V. Le, and A. Y. Ng. Large scale
  distributed deep networks. In Advances in         W. Fedus, B. Zoph, and N. Shazeer. Switch trans-
  Neural Information Processing Systems, 2012.        formers: Scaling to trillion parameter models
  URL https://dl.acm.org/doi/10.5555/                with simple and efficient sparsity. Journal of
  2999134.2999271. (Cited on pages 7, 23,             Machine Learning Research, 2022. URL https:
  and 24.)                                           //arxiv.org/abs/2101.03961. (Cited on
                                                      page 13.)
A. Douillard, Q. Feng, A. A. Rusu, R. Chhaparia,
  Y. Donchev, A. Kuncoro, M. Ranzato, A. Szlam,     Gemini Team, Google. Gemini 2.5: Pushing the
  and J. Shen.      DiLoCo: Distributed low-          frontier with advanced reasoning, multimodal-
  communication training of language models.          ity, long context, and next generation agen-
  arXiv preprint arXiv:2311.08105, 2023. URL          tic capabilities, 2025. URL https://arxiv.
  https://arxiv.org/abs/2311.08105.                   org/abs/2507.06261. (Cited on pages 1, 7,
  (Cited on page 23.)                                 and 11.)

A. Douillard, Q. Feng, A. A. Rusu, R. Chha-         Google DeepMind.       Gemma 4, 2026.        URL
  paria, Y. Donchev, A. Kuncoro, M. Ranzato,           https://deepmind.google/models/
  A. Szlam, and J. Shen. Diloco: Distributed           gemma/gemma-4/. Accessed: 2026-04-21.
  low-communication training of language mod-         (Cited on page 9.)
  els. In ICML workshop, 2024. URL https:
                                                    R. L. Graham. Bounds on multiprocessing timing
  //arxiv.org/abs/2311.08105. (Cited on
                                                      anomalies. SIAM journal on Applied Mathemat-
  pages 1, 3, and 27.)
                                                      ics, 1969. URL https://www.jstor.org/
A. Douillard, Y. Donchev, K. Rush, S. Kale,           stable/2099572. (Cited on page 25.)
   Z. Charles, Z. Garrett, G. Teston, D. Lacey,
                                                    J. Hoffmann, S. Borgeaud, A. Mensch,
   R. McIlroy, J. Shen, A. Ramé, A. Szlam,
                                                       E. Buchatskaya, T. Cai, E. Rutherford,
   M. Ranzato, and P. Barham.            Streaming
                                                       D. de Las Casas, L. A. Hendricks, J. Welbl,
   diloco with overlapping communication: To-
                                                      A. Clark, T. Hennigan, E. Noland, K. Millican,
   wards a distributed free lunch. In COLM,
                                                      G. van den Driessche, B. Damoc, A. Guy,
   2025. URL https://arxiv.org/abs/2501.
                                                       S. Osindero, K. Simonyan, E. Elsen, J. W. Rae,
   18512. (Cited on pages 1, 3, 9, 23, 25, 27, 29,
                                                      O. Vinyals, and L. Sifre. Training compute-
   and 33.)
                                                       optimal large language models, 2022. URL
E. Elnozahy, L. Alvisi, Y.-m. Wang, and D. John-       https://arxiv.org/abs/2203.15556.
   son. A survey of rollback-recovery protocols       (Cited on page 34.)
   in message-passing systems. ACM Computing
                                                    T.-M. H. Hsu, H. Qi, and M. Brown. Measur-
   Surveys, 34, 06 2002. doi: 10.1145/568522.
                                                       ing the effects of non-identical data distribu-
   568525. URL https://dl.acm.org/doi/
                                                       tion for federated visual classification. arXiv
   10.1145/568522.568525. (Cited on page
                                                       preprint arXiv:1909.06335, 2019. URL https:
   31.)
                                                      //arxiv.org/abs/1909.06335. (Cited on
FairScale authors. Fairscale: A general purpose        page 23.)
   modular pytorch library for high performance
   and large scale training. https://github. Y. Huang, Y. Cheng, A. Bapna, O. Firat, M. X.
   com/facebookresearch/fairscale,                    Chen, D. Chen, H. Lee, J. Ngiam, Q. V. Le, Y. Wu,
   2021. (Cited on page 23.)                           et al. GPipe: Easy scaling with micro-batch
                                                       pipeline parallelism. proceeding of Computer
S. Fan and Z. Zhang. Pier: Efficient large language   Science Computer Vision and Pattern Recogni-
   model pretraining with relaxed global com-          tion, 2019. URL https://arxiv.org/abs/
   munication. arXiv preprint arXiv:2511.17849,       1811.06965. (Cited on page 23.)

                                                                                                   17

## Page 18

Decoupled DiLoCo


D. Huba, J. Nguyen, K. Malik, R. Zhu, M. Rab- V. A. Korthikanti, J. Casper, S. Lym, L. McAfee,
  bat, A. Yousefpour, C.-J. Wu, H. Zhan, P. Usti-  M. Andersch, M. Shoeybi, and B. Catanzaro.
  nov, H. Srinivas, et al. Papaya: Practical, pri- Reducing activation recomputation in large
  vate, and scalable federated learning. Pro-      transformer models. Proceedings of Machine
  ceedings of Machine Learning and Systems,        Learning and Systems, 2023. URL https:
  2022. URL https://arxiv.org/abs/2111.            //arxiv.org/abs/2205.05198. (Cited on
  04877. (Cited on page 23.)                       page 23.)

I. Jang, Z. Yang, Z. Zhang, X. Jin, and M. Chowd-      D. Lepikhin, H. Lee, Y. Xu, D. Chen, O. Firat,
   hury. Oobleck: Resilient distributed training         Y. Huang, M. Krikun, N. Shazeer, and Z. Chen.
   of large models using pipeline templates. In          Gshard: Scaling giant models with conditional
   Proceedings of the 29th Symposium on Oper-            computation and automatic sharding. In In-
   ating Systems Principles, 2023. URL https:            ternational Conference on Learning Representa-
   //arxiv.org/abs/2309.08125. (Cited on                 tions, 2021. URL https://arxiv.org/abs/
   page 23.)                                             2006.16668. (Cited on page 23.)
A. Jovanović, A. Iacob, M. Safaryan, I.-V. Modor-      S. Li, Y. Zhao, R. Varma, O. Salpekar, P. Noord-
  anu, L. Sani, W. F. Shen, X. Qiu, D. Alistarh, and      huis, T. Li, A. Paszke, J. Smith, B. Vaughan,
  N. D. Lane. Lordo: Distributed low-rank opti-           P. Damania, et al. PyTorch distributed: Expe-
  mization with infrequent communication. arXiv           riences on accelerating data parallel training.
  preprint arXiv:2602.04396, 2026. URL https:             Very Large Data Base (VLDB), 2020. URL
  //arxiv.org/abs/2602.04396. (Cited on                  https://www.vldb.org/pvldb/vol13/
  page 23.)                                              p3005-li.pdf. (Cited on page 23.)

S. Kale, A. Douillard, and Y. Donchev. Ea-             J. Lidin, A. Sarfi, E. Miahi, Q. Anthony,
  ger updates for overlapped communication               S. Chauhan, E. Pappas, B. Thérien, E. Belilovsky,
  and computation in diloco. arXiv preprint              and S. Dare. Covenant-72b: Pre-training a
  arXiv:2502.12996, 2025. URL https://                   72b llm with trustless peers over-the-internet,
  arxiv.org/abs/2502.12996. (Cited on                    2026. URL https://arxiv.org/abs/2603.
  page 23.)                                              08163. (Cited on page 23.)

G.-W. Kim, J. Li, S. Gandham, O. Baldonado,            B. Liu, R. Chhaparia, A. Douillard, S. Kale,
  A. Gangidi, P. Balaji, Z. Wang, and A. Akella.         A. A. Rusu, J. Shen, A. Szlam, and M. Ran-
  Halos: Hierarchical asynchronous local sgd             zato. Asynchronous local-sgd training for lan-
  over slow networks for geo-distributed large           guage modeling. In ICML 2024 Workshop,
  language model training.       arXiv preprint          2024. URL https://arxiv.org/abs/2401.
  arXiv:2506.04531, 2025. URL https://                   09135. (Cited on pages 12, 23, and 24.)
  arxiv.org/abs/2506.04531. (Cited on                  Llama Team, Meta. The llama 3 herd of mod-
  pages 23 and 24.)                                      els. arXiv, 2024. URL https://arxiv.org/
                                                         abs/2407.21783. (Cited on page 6.)
D. P. Kingma and J. Ba. Adam: A method for
   stochastic optimization. International Con- O. L. Mangasarian and M. V. Solodov. Back-
   ference on Learning Representations (ICLR),   propagation convergence via deterministic non-
   2015. URL https://arxiv.org/abs/1412.         monotone perturbed minimization. Advances
   6980. (Cited on page 23.)                     in Neural Information Processing Systems, 1993.
                                                 URL https://dl.acm.org/doi/10.5555/
J. Kolehmainen, N. Blagoev, J. Donaghy, O. Er-
                                                 2987189.2987238. (Cited on page 23.)
   soy, and C. Nies. Noloco: No-all-reduce
   low communication training method for large D. Marczak, S. Magistri, S. Cygert, B. Twar-
   models. arXiv preprint arXiv:2506.10911,      dowski, A. D. Bagdanov, and J. van de Wei-
   2025. URL https://arxiv.org/abs/2506.         jer. No task left behind: Isotropic model merg-
   10911. (Cited on page 23.)                    ing with common and task-specific subspaces.

                                                                                                      18

## Page 19

Decoupled DiLoCo


  International Conference on Machine Learning,        papers/2019/sosp_pipedream.pdf.
  2025. URL https://arxiv.org/abs/2502.                (Cited on page 23.)
  04959. (Cited on page 28.)
                                                     D. Narayanan, M. Shoeybi, J. Casper, P. LeGres-
A. Masry, D. X. Long, J. Q. Tan, S. Joty, and          ley, M. Patwary, V. Korthikanti, D. Vainbrand,
  E. Hoque. Chartqa: A benchmark for ques-             P. Kashinkunti, J. Bernauer, B. Catanzaro, et al.
  tion answering about charts with visual and          Efficient large-scale language model training
  logical reasoning. In Findings of the Associa-       on gpu clusters using megatron-lm. In Proceed-
  tion for Computational Linguistics: ACL 2022,        ings of the international conference for high per-
  2022. URL https://arxiv.org/abs/2203.                formance computing, networking, storage and
  10244. (Cited on page 35.)                           analysis, 2021. URL https://arxiv.org/
                                                       abs/2104.04473. (Cited on page 23.)
M. Mathew, D. Karatzas, and C. Jawahar.
 Docvqa:     A dataset for vqa on docu-              F. Niu, B. Recht, C. Re, and S. J. Wright. HOG-
 ment images.         In Proceedings of the             WILD: A lock-free approach to parallelizing
 IEEE/CVF winter conference on applica-                 stochastic gradient descent, 2011. URL https:
 tions of computer vision, 2021. URL https:             //arxiv.org/abs/1106.5730. (Cited on
  //openaccess.thecvf.com/content/                      page 24.)
  WACV2021/papers/Mathew_DocVQA_
                                                     OpenXLA Contributors.    Xprof: A profiling
  A_Dataset_for_VQA_on_Document_
                                                      and performance analysis tool for machine
  Images_WACV_2021_paper.pdf. (Cited on
                                                      learning. https://github.com/openxla/
  page 35.)
                                                      xprof, 2026. (Cited on pages 12 and 34.)
M. Mathew, V. Bagal, R. Tito, D. Karatzas, A. Petrowski, G. Dreyfus, and C. Girault. Perfor-
 E. Valveny, and C. Jawahar. Infographicvqa. mance analysis of a pipelined backpropagation
 In Proceedings of the IEEE/CVF Winter Con-  parallel algorithm. IEEE Transactions on Neural
 ference on Applications of Computer Vision, Networks, 1993. URL https://ieeexplore.
 2022. URL https://arxiv.org/abs/2104.       ieee.org/document/286892/. (Cited on
 12756. (Cited on page 35.)                  page 23.)
F. Mattern. Virtual time and global states           J. Qi, W. Zhu, L. Li, M. Wu, Y. Wu, W. He,
  of distributed systems.    In Parallel and            X. Gao, J. Zeng, and M. Heinrich. Dilo-
  Distributed Algorithms, 1989. URL https:              cox: A low-communication large-scale train-
  //homes.cs.washington.edu/~arvind/                    ing framework for decentralized cluster. arXiv
  cs425/doc/mattern89virtual.pdf.                       preprint arXiv:2506.21263, 2025. URL https:
  (Cited on pages 8, 30, and 31.)                       //arxiv.org/abs/2506.21263. (Cited on
                                                        page 23.)
B. McMahan, E. Moore, D. Ramage, S. Hampson,
  and B. A. y Arcas. Communication-efficient         S. Qiu, L. Xiao, A. G. Wilson, J. Pennington, and
  learning of deep networks from decentralized          A. Agarwala. Scaling collapse reveals universal
  data. In Artificial intelligence and statistics.      dynamics in compute-optimally trained neural
  PMLR, 2017. URL https://arxiv.org/                    networks, 2025. URL https://arxiv.org/
  abs/1602.05629. (Cited on page 23.)                   abs/2507.02119. (Cited on page 12.)
D. Narayanan, A. Harlap, A. Phanishayee,             S. Rajbhandari, J. Rasley, O. Ruwase, and Y. He.
  V. Seshadri, N. R. Devanur, G. R. Ganger, P. B.       Zero: Memory optimizations toward training
  Gibbons, and M. Zaharia. PipeDream: Gener-            trillion parameter models. In SC20: Interna-
  alized pipeline parallelism for DNN training.         tional Conference for High Performance Comput-
  In Proceedings of the 27th ACM symposium on           ing, Networking, Storage and Analysis, 2020.
  operating systems principles, 2019. URL https:        URL https://dl.acm.org/doi/10.5555/
  //people.eecs.berkeley.edu/~matei/                    3433701.3433727. (Cited on page 23.)

                                                                                                     19

## Page 20

Decoupled DiLoCo


A. Ramé, J. Ferret, N. Vieillard, R. Dadashi,          2026. URL https://arxiv.org/abs/2602.
  L. Hussenot, P.-L. Cedoz, P. G. Sessa, S. Gir-       00277. (Cited on page 24.)
  gin, A. Douillard, and O. Bachem. Warp: On
  the benefits of weight averaged rewarded poli-     L. Sani, A. Iacob, Z. Cao, R. Lee, B. Marino,
  cies, 2024. URL https://arxiv.org/abs/               Y. Gao, D. Cai, Z. Li, W. Zhao, X. Qiu, et al.
  2406.16768. (Cited on page 28.)                      Photon: Federated LLM pre-training. arXiv
                                                       preprint arXiv:2411.02908, 2024. URL https:
S. J. Reddi, Z. Charles, M. Zaheer, Z. Garrett,        //arxiv.org/abs/2411.02908. (Cited on
  K. Rush, J. Konečn                                   page 23.)
  ’y, S. Kumar, and H. B. McMahan. Adap-
                                                     M. Sap, H. Rashkin, D. Chen, R. Le Bras, and
  tive federated optimization.      In Interna-
                                                      Y. Choi. Social iqa: Commonsense reasoning
  tional Conference on Learning Representations,
                                                      about social interactions. In Proceedings of the
  2021.     URL https://openreview.net/
                                                      2019 Conference on Empirical Methods in Nat-
  forum?id=LkFG3lB13U5. (Cited on pages 3
                                                      ural Language Processing and the 9th Interna-
  and 23.)
                                                      tional Joint Conference on Natural Language Pro-
J. Ren, S. Rajbhandari, R. Y. Aminabadi,              cessing (EMNLP-IJCNLP), 2019. URL https:
  O. Ruwase, S. Yang, M. Zhang, D. Li, and            //arxiv.org/abs/1904.09728. (Cited on
  Y. He. {Zero-offload}: Democratizing {billion-      page 35.)
  scale} model training. In 2021 USENIX An-
                                                 A. Sarfi, B. Thérien, J. Lidin, and E. Belilovsky.
  nual Technical Conference (USENIX ATC 21),
                                                   Communication efficient llm pre-training with
  2021. URL https://arxiv.org/abs/2101.
                                                   sparseloco. arXiv preprint arXiv:2508.15706,
  06840. (Cited on page 23.)
                                                   2025. URL https://arxiv.org/abs/2508.
M. Ryabinin, E. Gorbunov, V. Plokhotnyuk, and      15706. (Cited on page 23.)
  G. Pekhimenko. Moshpit sgd: Communication-         N. Shazeer, A. Mirhoseini, K. Maziarz, A. Davis,
  efficient decentralized training on heteroge-        Q. Le, G. Hinton, and J. Dean. Outrageously
  neous unreliable devices. Advances in Neural         large neural networks: The sparsely-gated
  Information Processing Systems, 2021. URL            mixture-of-experts layer, 2017. URL https://
  https://arxiv.org/abs/2103.03239.                    openreview.net/forum?id=B1ckMDqlg.
  (Cited on page 24.)                                  (Cited on page 13.)
M. Ryabinin, T. Dettmers, M. Diskin, and N. Shazeer, Y. Cheng, N. Parmar, D. Tran,
 A. Borzunov. Swarm parallelism: Training large A. Vaswani, P. Koanantakool, P. Hawkins,
 models can be surprisingly communication-      H. Lee, M. Hong, C. Young, et al. Mesh-
 efficient. In International Conference on Ma-  TensorFlow: Deep learning for supercomputers.
 chine Learning, pages 29416–29440. PMLR,       Advances in neural information processing sys-
 2023. URL https://arxiv.org/abs/2301.          tems, 31, 2018. URL https://arxiv.org/
 11913. (Cited on page 23.)                     abs/1811.02084. (Cited on page 23.)
K. Sakaguchi, R. L. Bras, C. Bhagavatula, and K. Shoemake. Animating rotation with quater-
  Y. Choi. Winogrande: An adversarial wino-          nion curves. In Proceedings of the 12th an-
  grad schema challenge at scale. In Proceedings     nual conference on Computer graphics and in-
  of the AAAI conference on artificial intelligence, teractive techniques, pages 245–254, 1985.
  2020. URL https://arxiv.org/abs/1907.              URL https://dl.acm.org/doi/10.1145/
  10641. (Cited on page 35.)                         325165.325242. (Cited on page 28.)
O. Salpekar, R. Varma, K. Yu, V. Ivanov, Y. Wang,    A. Singh, R. Hu, V. Goswami, G. Couprie,
  A. Sharif, M. Si, S. Xu, F. Tian, S. Zheng,          W. Galuba, M. Rohrbach, and D. Kiela.
  et al. Training llms with fault tolerant hsdp on     Towards vqa models that can read.      In
  100,000 gpus. arXiv preprint arXiv:2602.00277,       Proceedings of the IEEE/CVF conference on

                                                                                                  20

## Page 21

Decoupled DiLoCo


  computer vision and pattern recognition, 2019.          in heterogeneous federated optimization. Ad-
  URL https://openaccess.thecvf.com/                      vances in neural information processing systems,
  content_CVPR_2019/papers/Singh_                         2020. URL https://arxiv.org/abs/2007.
  Towards_VQA_Models_That_Can_Read_                       07481. (Cited on page 23.)
  CVPR_2019_paper.pdf. (Cited on page 35.)
                                                        J. Wang, Z. Charles, Z. Xu, G. Joshi, H. B. McMa-
S. Singh, A. Romanou, C. Fourrier, D. I. Adelani,          han, M. Al-Shedivat, G. Andrew, S. Avestimehr,
   J. G. Ngui, D. Vila-Suero, P. Limkonchotiwat,           K. Daly, D. Data, et al. A field guide to federated
   K. Marchisio, W. Q. Leong, Y. Susanto, R. Ng,           optimization. arXiv preprint arXiv:2107.06917,
   S. Longpre, W.-Y. Ko, M. Smith, A. Bosselut,            2021. URL https://arxiv.org/abs/2107.
   A. Oh, A. F. T. Martins, L. Choshen, D. Ippolito,       06917. (Cited on page 23.)
   E. Ferrante, M. Fadaee, B. Ermis, and S. Hooker.
                                                        J. Wang, Y. Lu, B. Yuan, B. Chen, P. Liang,
   Global mmlu: Understanding and addressing
                                                           C. De Sa, C. Re, and C. Zhang. CocktailSGD:
   cultural and linguistic biases in multilingual
                                                           fine-tuning foundation models over 500mbps
   evaluation, 2024. URL https://arxiv.org/
                                                           networks. International Conference on Machine
   abs/2412.03304. (Cited on page 24.)
                                                           Learning (ICML), 2023.       URL https://
S. U. Stich. Local SGD converges fast and commu-           openreview.net/forum?id=w2Vrl0zlzA.
   nicates little. International Conference on Learn-     (Cited on page 23.)
   ing Representations (ICLR), 2018. URL https:
                                                        Y. Wang, X. Ma, G. Zhang, Y. Ni, A. Chandra,
   //arxiv.org/abs/1805.09767. (Cited on
                                                          S. Guo, W. Ren, A. Arulraj, X. He, Z. Jiang,
   page 23.)
                                                          T. Li, M. Ku, K. Wang, A. Zhuang, R. Fan,
F. Strati, Z. Zhang, G. Manos, I. S. Périz, Q. Hu,        X. Yue, and W. Chen. Mmlu-pro: A more ro-
   T. Chen, B. Buzcu, S. Han, P. Delgado, and             bust and challenging multi-task language un-
   A. Klimovic. Sailor: Automating distributed            derstanding benchmark, 2024. URL https:
   training over dynamic, heterogeneous, and              //arxiv.org/abs/2406.01574. (Cited on
   geo-distributed clusters, 2025. URL https:             page 24.)
   //arxiv.org/abs/2504.17096. (Cited on
                                                     A. Wongpanich, T. Oguntebi, J. B. Paredes, Y. E.
   page 23.)
                                                       Wang, P. M. Phothilimthana, R. Mitra, Z. Zhou,
I. Sutskever, J. Martens, G. Dahl, and G. Hin-         N. Kumar, and V. J. Reddi. Machine learn-
   ton. On the importance of initialization            ing fleet efficiency: Analyzing and optimizing
   and momentum in deep learning. Interna-             large-scale google tpu systems with ml produc-
   tional Conference on Machine Learning (ICML),       tivity goodput, 2025. URL https://arxiv.
   2013. URL https://proceedings.mlr.                  org/abs/2502.06982. (Cited on page 6.)
   press/v28/sutskever13.html. (Cited on M. Wortsman, G. Ilharco, S. Y. Gadre, R. Roelofs,
   page 3.)
                                                       R. Gontijo-Lopes, A. S. Morcos, H. Namkoong,
R. S. Sutton.               The bitter lesson.         A.  Farhadi, Y. Carmon, S. Kornblith, and
   http://www.incompleteideas.net/                     L. Schmidt. Model soups: averaging weights
   IncIdeas/BitterLesson.html,               2019.     of multiple fine-tuned models improves accu-
   Incomplete Ideas (blog). (Cited on page 12.)        racy without increasing inference time. In-
                                                       ternational Conference on Machine Learning,
B. Thérien, X. Huang, I. Rish, and E. Belilovsky.      2022. URL https://arxiv.org/abs/2203.
   Muloco: Muon is a practical inner optimizer         05482. (Cited on page 29.)
   for diloco. arXiv preprint arXiv:2505.23725,
   2025. URL https://arxiv.org/abs/2505. P. Yadav, D. Tam, L. Choshen, C. A. Raffel, and
   23725. (Cited on pages 23 and 29.)                  M. Bansal. Ties-merging: Resolving interfer-
                                                       ence when merging models. Advances in neu-
J. Wang, Q. Liu, H. Liang, G. Joshi, and H. V. Poor.   ral information processing systems, 36:7093–
   Tackling the objective inconsistency problem        7115, 2023. URL https://openreview.

                                                                                                          21

## Page 22

Decoupled DiLoCo


  net/forum?id=xtaX3WyCj1. (Cited on page
  28.)

X. Yue, Y. Ni, K. Zhang, T. Zheng, L. Ruoqi,
  G. Zhang, S. Stevens, D. Jiang, W. Ren, Y. Sun,
  et al. Mmmu: A massive multi-discipline mul-
  timodal understanding and reasoning bench-
  mark for expert agi. In Proceedings of the
  IEEE/CVF Conference on Computer Vision and
  Pattern Recognition, 2024. URL https://
  arxiv.org/abs/2410.19168. (Cited on
  page 35.)

R. Zellers, A. Holtzman, Y. Bisk, A. Farhadi, and
  Y. Choi. Hellaswag: Can a machine really fin-
  ish your sentence? In Proceedings of the 57th
  Annual Meeting of the Association for Computa-
  tional Linguistics, 2019. URL https://arxiv.
  org/abs/1905.07830. (Cited on page 35.)
W. Zhang, S. Gupta, X. Lian, and J. Liu. Staleness-
  aware async-sgd for distributed deep learning.
  In Proceedings of the Twenty-Fifth International
  Joint Conference on Artificial Intelligence, IJ-
 CAI’16, page 2350–2356. AAAI Press, 2016.
  ISBN 9781577357704. (Cited on page 24.)

Y. Zhao, A. Gu, R. Varma, L. Luo, C.-C. Huang,
   M. b. Xu, L. Wright, H. Shojanazeri, M. Ott,
   S. Shleifer, et al. Pytorch FSDP: experiences
   on scaling fully sharded data parallel. Very
   Large Data Base (VLDB), 2023. URL https:
  //arxiv.org/abs/2304.11277. (Cited on
   page 23.)

M. Zinkevich, M. Weimer, L. Li, and A. Smola. Par-
  allelized stochastic gradient descent. Advances
  in neural information processing systems, 2010.
  URL https://dl.acm.org/doi/10.5555/
  2997046.2997185. (Cited on page 23.)




                                                             22

## Page 23

Decoupled DiLoCo


A. Related Work                                        Sarfi et al., 2025), empirical scaling-oriented anal-
                                                       yses of DiLoCo (Charles et al., 2025; Thérien
Distributed training at scale. The scale of LLM        et al., 2025), and other algorithmic variants of
pre-training has necessitated advancements in          DiLoCo (Fan and Zhang, 2025; Kolehmainen
distributed training methods. One such line of         et al., 2025; Lidin et al., 2026; Sani et al., 2024;
work focuses on more efficient ways to shard           Sarfi et al., 2025; Thérien et al., 2025).
data-parallel training across large numbers of
accelerators. This includes work on distributed           As discussed above, DiLoCo shares a conceptu-
data-parallel training (Li et al., 2020; Shazeer       ally similar underpinning to many optimization
et al., 2018), ZeRO and fully-sharded data par-        algorithms in federated learning, especially the
allelism (FairScale authors, 2021; Rajbhandari         FedOpt framework (Reddi et al., 2021). While
et al., 2020; Ren et al., 2021; Zhao et al.,           we defer to (Wang et al., 2021) for an overview
2023), pipeline parallelism (Huang et al., 2019;       of federated optimization, we highlight a num-
Narayanan et al., 2019; Petrowski et al., 1993),       ber of connections particularly relevant to De-
model parallelism (Dean et al., 2012), tensor          coupled DiLoCo. First, we note that our token-
parallelism (Korthikanti et al., 2023; Narayanan       based weighting strategy to account for variable
et al., 2021), sequence parallelism (Korthikanti       speeds is similar to the step-weighting schema
et al., 2023), and (for mixture-of-experts mod-        proposed by Wang et al. (2020). Second, we note
els) expert parallelism (Lepikhin et al., 2021). To    that the idea of minimum quorum is analogous
adapt these synchronous methods to heteroge-           to over-provisioning client sampling in federated
neous hardware, systems like Sailor (Strati et al.,    learning, something used in production settings
2025) automate the search for load-balanced par-       by Bonawitz et al. (2019). Last, we note that
allelization configurations.                           many of the asynchrony-aware techniques used
                                                       by Decoupled DiLoCo are conceptually similar
                                                       to the Papaya framework (Huba et al., 2022) for
DiLoCo and related methods. An alternative             federated learning.
approach to pre-training involves using periodic          DiLoCo shares many similarities with work on
synchronization across accelerators, reducing net-     communication-efficient training and optimiza-
work bottlenecks in training. This idea has existed    tion methods for LLMs. These include techniques
for decades (Mangasarian and Solodov, 1993),           like quantization (Alistarh et al., 2017), sparsifi-
and has been periodically re-purposed (or re-          cation (Wang et al., 2023), and communication-
discovered) in a variety of settings, including fed-   efficient optimizers (Ahn and Myung, 2025; Jo-
erated learning (McMahan et al., 2017; Stich,          vanović et al., 2026) though these approaches are
2018; Zinkevich et al., 2010). The use of inner        typically orthogonal and can be combined with
and outer optimizers was first proposed by Hsu         DiLoCo (Douillard et al., 2025).
et al. (2019) and Reddi et al. (2021) in the con-
text of federated learning, focusing on SGD as
the inner optimizer and SGDM or Adam (Kingma           Asynchrony and fault-tolerance at LLM scales.
and Ba, 2015) as the outer optimizer. This type        Parallel to DiLoCo, there are a number of works
of approach was used by Douillard et al. (2023)        that that provide robustness to hardware fail-
for language model pre-training, where it was          ures and stragglers at LLM scales by employing
adapted specifically for this setting by using Adam    forms of asynchrony and fault tolerance. There
as the inner optimizer and SGDM with Nesterov          are largely two axes to parallelize over when
momentum in the outer. Since then, there has           employing such techniques: the layer/pipeline
been a large amount of work building on this,          axis, or the data axis. For the former, Borzunov
including versions of DiLoCo with better system        et al. (2023) and Ryabinin et al. (2023) train
properties (Kale et al., 2025; Kim et al., 2025;       LLMs over unreliable networks by dynamically
Liu et al., 2024; Qi et al., 2025), variants of        re-routing computations through the model in
DiLoCo that further reduce bandwidth consump-          the event of stragglers and failures. Similarly,
tion (Beton et al., 2025; Douillard et al., 2025;      Jang et al. (2023) provide resilience by reconfig-

                                                                                                        23

## Page 24

Decoupled DiLoCo


uring pipeline templates in after node failures.       itive post-training performance. We note that this
Such approaches have also sparked research on          finding is contrary to that of Acker et al. (2025),
designing optimizers for asynchronous pipeline         where their iteration on DiLoCo was worse than
parallelism (Ajanthan et al., 2025).                   data-parallel training even in the pre-training
                                                       phase. We believe that this indicates the impor-
   On the data axis, much of the work (includ-
                                                       tance of making DiLoCo work as well as data-
ing our own) is similar in spirit to Hogwild! (Niu
                                                       parallel in pre-training phases, and that post-
et al., 2011). Building on the parameter server
                                                       training does not close any gaps in model quality
based formulation of asynchronous stochastic gra-
                                                       at this phase.
dient descent in Dean et al. (2012), Zhang et al.
(2016) adapt learning rates based on staleness           Across evaluations spanning knowledge
metrics. Unlike variants of asynchronous SGD, the      (MMLU-Pro (Wang et al., 2024)), multi-lingual
Decoupled DiLoCo approach to asynchrony never          understanding (GMMLU-lite (Singh et al., 2024)),
requires updating the model using a stale gradient     mathematical reasoning (GSM8K (Cobbe et al.,
computed on a previous version of the parame-          2021)), and coding (HumanEval (Chen et al.,
ters. Other works introduce fault-tolerant imple-      2021)), the models pre-trained with Decoupled
mentations of all-reduce. Ryabinin et al. (2021)       DiLoCo perform comparably to, and in several
utilize a butterfly all-reduce to handle unreliable    cases, noticeably exceed, the monolithic DP
devices, and more recently, Salpekar et al. (2026)     baseline. Crucially, this parity holds even for the
use fault-tolerant sharded data-parallelism for re-    model pre-trained under chaotic, asynchronous
silience in large-scale distributed jobs. The use of   hardware failures, confirming that the relaxed
asynchrony in tandem with DiLoCo was first pro-        synchronization and failure recovery mechanisms
posed by Liu et al. (2024), and was extended to        of Decoupled DiLoCo do not compromise the
reduce inter-region communication by Kim et al.        model’s capacity for post-training.
(2025).
                                                       C. Fragmentation strategies
B. Post-training                                       Recall the fragmented nature of Algorithm 1 and
                                                       Algorithm 2. Communication to and from the
To ensure that the benefits of Decoupled DiLoCo        syncer operates on fragments of the model. Thus,
during pre-training do not come at the cost of         the fragmentation strategy (how we partition the
downstream capabilities, we evaluate the impact        model weights into 𝑃 fragments) has two distinct
of our framework on the post-training phase. We        potential forms of impact on the performance of
take the 5B parameter models trained on 1T to-         these algorithms.
kens from our experiments with simulated hard-
ware failures (see subsection 5.2) and subject          1. The fragmentation strategy can impact the
them to an identical post-training pipeline, which         model performance (measured via various
is a light version of Gemma 4 recipe.                      downstream tasks).
                                                        2. The fragmentation strategy can impact the
  Specifically, we compare three pre-training se-
                                                           system performance, (by changing the
tups: a standard Data-Parallel (DP) baseline in
                                                           bandwidth requirement of different commu-
an ideal environment with no failures, Decoupled
                                                           nication steps).
DiLoCo in an ideal environment, and Decoupled
DiLoCo trained under heavy simulated hardware
                                                          Perhaps surprisingly, we find that downstream
failures (MTBIchip = 1 year, 𝑁chip = 1.2m). We
                                                       model performance is quite robust to fragmenta-
apply the same light version of the Gemma 4
                                                       tion strategy, and therefore we opt for fragmen-
post-training recipe to all three pre-trained check-
                                                       tation strategies that have maximally beneficial
points to observe how they adapt.
                                                       bandwidth usage profiles. To illustrate this, we
  The results, presented in Table 6, demonstrate       describe the various fragmentation strategies we
that Decoupled DiLoCo maintains highly compet-         tried.

                                                                                                      24

## Page 25

Decoupled DiLoCo


                                Simulated     MMLU-Pro       GMMLU           GSM8K    HumanEval
      Pre-training Method       HW Fails?      knowledge     multi-lingual    math        code

      Data-Parallel                 No           21.4           42.3          23.8        22.0
      Decoupled DiLoCo              No           18.6           43.3          35.4        22.6
      Decoupled DiLoCo              Yes          18.3           42.4          28.7        22.0

Table 6 | Post-training results for Gemma 5B models, pretrained on 1T tokens. All models were
pre-trained under their respective setups and subsequently fine-tuned using the same light Gemma
4 post-training recipe. Results indicate that Decoupled DiLoCo pre-training does not degrade post-
training performance, even when subjected to hardware failures.


Layer fragmentation The first strategy is that        tation), the fragments may still be of very differ-
proposed by Douillard et al. (2025). In this, we      ent sizes, meaning that bandwidth usage is still
split a model into fragments according to its layer   uneven. See Figure 8b for an example.
structure. First, we have a single fragment for all
non-transformer layers. Let 𝐿 denote the number
of transformer layers. For 𝑃 − 1 ≤ 𝐿, we form         Balanced tensor fragmentation The last strat-
the remaining 𝑃 − 1 fragments by strided selec-       egy we examine attempts to make the fragments
tion. For example, if 𝐿 = 6 and 𝑃 − 1 = 3, then       as evenly balanced, in terms of total size, as pos-
transformer layers 1 and 4 form a fragment, as        sible. To do so we use a greedy bin-packing algo-
do transformer layers 2 and 5, and 3 and 6.           rithm to pack the 𝑄 tensors in the model into 𝑃
                                                      buckets. Specifically, we sort the tensors by their
   While this strategy yields good training perfor-   total size (measured in bits), and pack them into
mance (Douillard et al., 2025), layer fragmen-        bins according via greedy number partitioning,
tation has system drawbacks. If the number of         where we iterate over the tensors in descending
transformer layers 𝑄 is less than 𝐻 , then there      order of size, and put each successive tensor in
will necessarily be some steps at which we do not     the fragment whose total size is the smallest.
communicate with the syncer. This means that
the communication incurred can be quite bursty.          This has many beneficial system properties.
See Figure 8a for a simple example of this.           First, as long as 𝑄 ≥ 𝐻 , we are always guaran-
                                                      teed to have 𝑃 = 𝐻 , so that we communicate a
                                                      fragment at every step. Moreover, the greedy al-
Tensor fragmentation To remedy this, we can           gorithm is well-known to be no more than 4/3
instead partition model at the level of individual    times worse than the optimal packing strategy,
tensors (as opposed to transformer layers, which      measured in terms of the maximum size of any
typically contain multiple tensors). In this strat-   fragment (Graham, 1969). This means that the
egy, we put all non-transformer tensors in the        peak bandwidth usage of balanced tensor frag-
first fragment. The remaining tensors (say there      mentation is at most 4/3 of the minimum possible
are 𝑆 of them) are bucketed into 𝑃 − 1 fragments      peak bandwidth of any fragmentation strategy.
in a strided manner by their index in some or-        See Figure 8c for an example.
dering of the tensors. For example, if 𝑆 = 9 and
𝑃 − 1 = 3, then (in addition to the fragment with
                                                      Sub-tensor fragmentation In preliminary in-
non-transformer tensors), the first fragment will
                                                      vestigations, we also evaluated a sub-tensor frag-
have tensors 1, 4, 7, the second will have tensors
                                                      mentation strategy, where we would split individ-
2, 5, 8, and the third will have tensors 3, 6, 9.
                                                      ual tensors across fragments. These were essen-
   While this allows us to communicate smaller        tially split across the output of the tensor (e.g. the
fragments more often (avoiding the extremely          columns of the embedding layer), to guarantee
bursty communication patterns of layer fragmen-       that inputs were not effectively partitioned across

                                                                                                        25

## Page 26

Decoupled DiLoCo


                                                      Tensor(2)                                                                            Tensor(8)




                                                                                                                                                        Tensor(12)
                                                      Tensor(3)                                                                            Tensor(9)

                                                                  Tensor(6)
    Embedding                 Tensor(1)                                                                     Tensor(7)
                                                      Tensor(4)                                                                            Tensor(10)


                                                      Tensor(5)                                                                            Tensor(11)



       t=0                                   t=1                                           t=2                                 t=3                                                 t=4


 (a) Layer Fragmentation. Because 𝐻 is larger than the number of layers, when 𝑡 = 2, 4, we do not send any
   fragment to the syncer, resulting in bursty communication with potentially high peak bandwidth usage.

                       Tensor(5)          Tensor(9)                                                    Tensor(3)           Tensor(11)




                                                                     Tensor(2)                                                                                        Tensor(4)

                                                                                           Tensor(6)                                                                                  Tensor(12)
    Embedding                  Tensor(1)                                                                           Tensor(7)
                                                                    Tensor(10)                                                                                        Tensor(8)




       t=0                         t=1                                           t=2                                 t=3                                                     t=4


(b) Tensor Fragmentation. We send a fragment to the syncer at every step, but the fragments have drastically
                     different sizes, so the peak bandwidth usage might still be high.

                                                                                                            Tensor(2)                                                Tensor(3)




                                                                                                                                                                                   Tensor(12)
                                                                                                            Tensor(4)                                                Tensor(5)

                                                                                                                               Tensor(6)
   Embedding                 Tensor(1)                                        Tensor(7)
                                                                                                            Tensor(8)                                                Tensor(9)


                                                                                                           Tensor(10)                                                Tensor(11)



      t=0                          t=1                                          t=2                                t=3                                                    t=4


 (c) Balanced Tensor Fragmentation. This sends a fragment to the syncer at every step, with approximately
                equal sizes, reducing peak bandwidth and avoiding bursty communication.

Figure 8 | Layer, tensor, and balanced tensor fragmentation applied to a model with an embedding
layer and 2 transformer layers, each containing 6 tensors. We set 𝐻 = 5, and visualize which fragment
is sent from the learner to the syncer at every step.


fragments. By construction, this yields fragments                                         This is simply the sum of the size of each tensor
of even more balanced size than the balanced ten-                                         that is grouped under the same fragment. We
sor strategy above. While we found it competitive                                         show the results for the 5B and 9B dense models
with other schemes, we opted not to use it in final                                       in Figure 9.
experiments due to implementation complexity
and to aid in debugging.
                                                                                          C.2. Evaluation Results

C.1. Fragment Size Comparison                                                             We compare the three strategies on a 2B param-
                                                                                          eter model, setting 𝐻 = 𝑃 = 24, and 𝑀 = 8. See
We now compare the size of fragments created by                                           Table 7 for the results. We find that the meth-
applying the above strategies to various models.                                          ods all perform quite comparably on downstream
Here we set 𝑃 = 24 for all three methods, and                                             evaluations. This is potentially surprising - tensor
record the total size (in bytes) of each fragment.                                        and balanced tensor fragmentation do not respect

                                                                                                                                                                                                   26

## Page 27

Decoupled DiLoCo

                     1e8       Fragment Sizes on Gemma 5b (Excluding Embedding)                                           1e8       Fragment Sizes on Gemma 9b (Excluding Embedding)
               2.4                                                                 Strategy                                                                                                  Strategy
                                                                                   Layer                                                                                                     Layer
                                                                                   Tensor                           4.0                                                                      Tensor
               2.2                                                                 Balanced Tensor                                                                                           Balanced Tensor


               2.0                                                                                                  3.5



Size (Bytes)                                                                                         Size (Bytes)
               1.8
                                                                                                                    3.0
               1.6

               1.4                                                                                                  2.5

               1.2
                                                                                                                    2.0
                     0               5               10          15         20                                            0               5               10           15        20
                                                    Fragment Index                                                                                       Fragment Index

                                                    (a) Gemma 5B.                                                                                        (b) Gemma 9B.

  Figure 9 | Comparison of fragment sizes on dense 5B and 9B models. Here we omit the embedding
  layer for visual clarity, as in all three cases it is in its own fragment that is significantly larger.

                     1e9                     Fragment Sizes on Gemma 2.8B                                                 1e9                     Fragment Sizes on Gemma 3.8B
                                                                                   Strategy                                                                                                  Strategy
               1.3                                                                 Layer                            1.6                                                                      Layer
                                                                                   Tensor                                                                                                    Tensor
                                                                                   Balanced Tensor                                                                                           Balanced Tensor
               1.2
                                                                                                                    1.4
               1.1


Size (Bytes)                                                                                         Size (Bytes)
               1.0                                                                                                  1.2

               0.9
                                                                                                                    1.0
               0.8

               0.7                                                                                                  0.8

                           0             5            10             15     20                                                  0             5            10             15     20
                                                    Fragment Index                                                                                       Fragment Index

                                               (a) Gemma 2.8B MoE.                                                                                   (b) Gemma 3.8B MoE.

  Figure 10 | Comparison of fragment sizes on Mixture-of-Experts models with 2.8B and 3.8B activated
  parameters.


 the layer structure of the model, but this does not                                                 via
                                                                                                                                                  (𝑡 )          (𝑡 )                  (𝑡 )
 reduce model quality. Thus, the only factor that                                                                                         𝜃 𝑝 ← 𝛼𝜃 𝑝 + (1 − 𝛼) Θ 𝑝 .                                 (5)
 is important then is their system performance.                                                      While Douillard et al. (2025) showed that 𝛼 = 0.5
 Because balanced tensor fragmentation has the                                                       was useful for 𝑀 = 2 and 𝜏 ≥ 10, we found that
 lowest peak bandwidth and most consistent band-                                                     at larger 𝑀 𝛼 = 0 is optimal. Intuitively, with
 width usage across fragments, we use this strategy                                                                                                (𝑡 )
                                                                                                     more learners 𝑀 , each learner contribution 𝜃𝑚,𝑝
 for all other experiments.                                                                          is less informative, and thus the global update
                                                                                                       (𝑡 )
                                                                                                     Θ 𝑝 yields better performance.
  D. Algorithmic Ablations
                                                                                                     D.2. Merging methods
  Below we briefly detail various design choices we
  made when concretizing Algorithm 1 and Algo-                                                       In Algorithm 2, the syncer is responsible for merg-
  rithm 2.                                                                                           ing the per-fragment learner updates. Here we
                                                                                                     discuss two methods for doing this merging, and
                                                                                                     how they compare.
  D.1. Mixing learner and syncer params

  In Algorithm 1, upon receiving Θ 𝑝( 𝑡 −𝜏 ) from the                                                Direct averaging One option for the Merge
  syncer, a learner simply sets their local fragment                                                 function in Algorithm 2 is to mirror (Douil-
    (𝑡 )
  𝜃 𝑝 to this value. We could instead interpolate                                                    lard et al., 2024) and directly average the per-

                                                                                                                                                                                                        27

## Page 28

Decoupled DiLoCo


                              Text Benchmarks                                        Vision Benchmarks
 Method     Avg   Arc-C Arc-E BoolQ Hella Piqa Siqa Wino Avg COCO Chart Doc Doc-H Info MMMU TextVQA
 Balanced 54.4 36.3 64.0        55.8       51.4 72.5 46.5 54.1 37.6 62.9       13.3 48.1 30.8 24.4          19.3     64.5
 Layer    55.3 36.5 64.6        59.1       52.0 71.5 46.5 56.7 35.5 59.5       12.4 46.7 28.7 24.9          14.9     61.1
 Tensor   55.4 35.8 65.8        61.6       51.8 72.0 46.5 54.5 35.8 57.1       15.0 48.8 30.6 24.1          13.9     61.2

Table 7 | Downstream evaluations of Gemma 2B trained on 26B tokens with Decoupled DiLoCo using
M = 8 learners and various fragmentation strategies.

                                      (𝑡 )
fragment outer gradients Δ𝑚,𝑝              from (2). Ignoring    That is, we average the norm and direction
weighting, we would therefore define                             of the vectors separately, projecting the aver-
                                                               age direction to be a unit vector, and multiply
            (𝑡 )
  Merge {𝜃𝑚,𝑝    } 𝑖 ∈ M𝑡 , Θ 𝑝( 𝑡 − 𝐻 )                         them. Note that if ∥ 𝑣𝑖 ∥ = 𝑅 for all 𝑖, then
                                                                 ∥ RDA( 𝑣1 , . . . , 𝑣𝑀 ) ∥ = 𝑅. We define a weighted
      1 ∑︁ ( 𝑡 )               1 ∑︁  ( 𝑡 − 𝐻 )         (𝑡 )
                                                             
   =             Δ𝑚,𝑝 =                       Θ𝑝    − 𝜃𝑚,𝑝       version of RDA completely analogously. Let
     |M𝑡 |                  |M𝑡 |
             𝑖 ∈ M𝑡               𝑖 ∈ M𝑡                         𝑤1 , . . . , 𝑤𝑀 denote the weights for each vector.
                                                                 Then
                                                                                              Í𝑀          !   Í𝑀               !
The weighted version is defined analogously via                                       𝑀
                                                                                               𝑖=1 𝑤𝑖 𝑣𝑖      𝑖=1 𝑤𝑖 𝜙 ( 𝑣𝑖 )
                                                                 RDA {( 𝑣𝑖 , 𝑤𝑖 )} 𝑖=1 = Í𝑀                 𝜙   Í𝑀
                                                                                               𝑖=1 𝑤𝑖             𝑖=1 𝑤𝑖
                   (𝑡 )                      (𝑡 − 𝐻 )
       Merge {𝜃𝑚,𝑝      , 𝑤𝑚,𝑝 } 𝑖 ∈ M𝑡 , Θ 𝑝
                          
                              (𝑡 − 𝐻 )     (𝑡 )
                                                                   To specify the corresponding Merge function
                            Θ
          Í
                  𝑤
            𝑖 ∈ M𝑡 𝑚,𝑝        𝑝        − 𝜃𝑚,𝑝
        =          Í                                             in 2, we apply RDA to the (weighted) per-learner
                          𝑖 ∈ M𝑡 𝑤𝑚,𝑝                            outer gradients, as when we do direct averaging.
                                                                    Note that at first glance, RDA requires two all-
                                                                 reduces while direct averaging only one. However,
                                                                 the magnitude tensors are less than 0.05% of the
Radial-directional averaging. Empirically, the
                             (𝑡 )                                size of the direction tensors, making the overhead
per-learner outer gradients Δ𝑚,𝑝  are almost pair-
                                                                 negligible.
wise orthogonal. Thus, if they are all of norm
                                             √ 𝑅,
their average has norm of approximately 𝑅/ 𝑀 .
Hence, we generally need to re-tune the outer                     Other options For 𝑀 = 2 one can use
optimizer when we merge via averaging.                            SLERP (Shoemake, 1985), but it is unclear how
   To mitigate this, we can instead attempt to best to generalize this to 𝑀 > 2. While (Buss
merge in a way that the output norm is essentially and Fillmore, 2001) develop a generalization for
invariant to 𝑀 . We propose our own lightweight 𝑀 > 2, it involves least-squares minimization,
merging method, Radial-Directional Averaging and as such incurs more computational overhead
(RDA), which separately averages the norm and than methods like direct averaging. Ramé et al.
direction of the vectors. Formally, RDA operates (2024) propose an iterative version of SLERP to
as follows. Define                                                merge 𝑀 > 2 tensors, but we found that RDA
                                                                  performed comparably if not better, with reduced
                    𝑛          𝑛             𝑥                    complexity. We also evaluated other merging
            𝜙 : ℝ \{0} → ℝ , 𝑥 ↦→                .
                                          ∥ 𝑥 ∥2                  schemes, such as TIES-MERGING (Yadav et al.,
                                                                  2023), Iso-C (Marczak et al., 2025), and sparsity-
   For a set of non-zero vectors 𝑣1 , . . . , 𝑣𝑀 we de- aware merging schemes, but found that direct
fine the function RDA via:                                        averaging and RDA outperformed such methods
                            𝑀
                                        !           𝑀
                                                               !  in our setting. This is potentially due to the fact
                         1 ∑︁                  1 ∑︁               that much of the work on such merging meth-
RDA( 𝑣1 , . . . , 𝑣𝑀 ) =        ∥ 𝑣𝑖 ∥ 2 𝜙             𝜙 ( 𝑣𝑖 ) .
                         𝑀
                           𝑖=1
                                               𝑀
                                                   𝑖=1
                                                                  ods has focused on merging after large numbers

                                                                                                                            28

## Page 29

Decoupled DiLoCo


of steps (Wortsman et al., 2022) on non-IID dis-     D.4. Number of learners impact on asyn-
tributions, while we do partial model merging             chronous resiliency
essentially every step.
                                                     In Table 11, we compare the ML performance
                                                     on text and vision benchmark without simulated
                                                     hardware failures and with ( 𝑁chip = 1.2m to
Results We compare direct averaging (Avg) and        𝑁chip = 2.4m simulated chips and MTBIchip =
RDA on a 2B parameter model. Qualitatively, we       1y, as in subsection 5.2. Note that lower values
find that the outer gradients corresponding to       of number of learners 𝑀 result in lower goodput
the embedding component of the model often           because the blast radius is larger: for 𝑀 = 2, the
did not have the “near-orthogonality” property       radius is half of the total chips. Larger numbers
described above. Therefore, we compared the          of learners significantly improves goodput, here
use of Avg and RDA separately on the embedding       up to 𝑀 = 16 with 93% goodput at 𝑁chip = 1.2m
component and on the rest of the model. We           chips. We show neutral ML performance from
compare this for 𝑀 = 8 learners (Table 8) and        𝑀 = 2 to 𝑀 = 8, and slightly degraded perfor-
𝑀 = 16 learners (Table 9).                           mance at 𝑀 = 16 but that can be mitigated by
                                                     multiple aspects, including training larger models
  For 𝑀 = 8, there is no entirely consistent
                                                     with larger token budget.
method that outperforms the others. However,
we find that on nearly all tasks, applying RDA to
the model and Avg to the embedding performs          D.5. Token budget impact
comparably or better to the other methods. For
                                                     We showcase in Table 12 the results of a 2B dense
𝑀 = 16, we find that applying RDA to the non-
                                                     model trained with data-parallel and Decoupled
embedding component of the model drastically
                                                     DiLoCo methods with increasing token budget, at
improves performance. Moreover, applying Avg to
                                                     26B tokens, 260B tokens (10×), and 1.3T tokens
the embedding generally (though not uniformly)
                                                     (50×). Notice that while Decoupled DiLoCo can
boosts performance slightly over RDA. Therefore,
                                                     be slightly weaker at low token budget, its per-
for all of our primary experiments we apply Avg
                                                     formance surpasses data-parallel as the budget
to the embedding component, and RDA to the
                                                     increases.
remaining parts of the model.

                                                     E. Infrastructure Details
D.3. Outer gradients compression
                                                     E.1. Deterministic Replay via Event Tapes
Similarly to Streaming DiLoCo (Douillard et al.,
2025), we can compress outer gradients from          Non-Determinism and Event Logging. Decou-
bf16 (16 bits) to int4 (4 bits) to minimize band-    pled DiLoCo’s availability in the event of failures
width constraint when doing the all-reduce syn-      is based on allowing bounded levels of nondeter-
chronization. We display in Table 10 the per-        minism in the training algorithm. Because the
formance of a 2B dense model trained with high       syncer aggregates updates as soon as a minimum
level of simulated hardware failures (MTBIchip = 1   quorum 𝐾 is reached (see Algorithm 2), the exact
year, and using 𝑁chip = 1.2m simulated chips).       subset of learners used in any given outer opti-
We found that compressing the outer gradients        mization step depends entirely on unpredictable
before their all-reduce (in the Merge, L11 of Al-    wall-clock timing, network jitter, and hardware
gorithm 2) to int4 yields comparable performance     failures. Additionally, the exact step on which a
to bf16, even in the asynchronous case with heavy    learner applies a global fragment update to its
rate of hardware failures. We also noticed that      local model depends on both random failures and
using 2 bits or 1 bit resulted in unacceptable       the relative speed of the learner and syncer steps
performance regression. More exploration could       at that moment. To isolate algorithmic behav-
be done to exploit more advanced compression         ior from this system noise, the syncer records an
scheme such as MuLoCo (Thérien et al., 2025).        event tape, T , during training. This tape captures

                                                                                                    29

## Page 30

Decoupled DiLoCo


Merge Method                      Text Benchmarks                                       Vision Benchmarks
Model Embed Avg Arc-C Arc-E BoolQ Hella Piqa Siqa Wino Avg COCO Chart Doc Doc-H Info MMMU TextVQA
Avg    Avg      54.1   35.8    63.1   58.0     50.5 71.1 46.3 54.2 34.2   58.8   11.9   46.1   27.2   22.9   13.8   58.7
Avg    RDA      53.3   34.6    59.7   59.8     48.3 71.2 45.2 54.5 32.9   53.7   12.1   40.7   24.8   20.7   19.2   59.0
RDA    Avg      54.4   36.3    64.0   55.8     51.4 72.5 46.5 54.1 37.6   62.9   13.3   48.1   30.8   24.4   19.3   64.5
RDA    RDA      55.1   34.7    63.6   62.8     50.9 72.3 46.2 55.1 35.6   59.4   12.6   46.0   28.4   24.6   16.1   62.2

Table 8 | Downstream evaluations of Gemma 2B trained on 26B tokens with Decoupled DiLoCo using
𝑀 = 8 learners and various merging methods.

Merge Method                      Text Benchmarks                                       Vision Benchmarks
Model Embed Avg Arc-C Arc-E BoolQ Hella Piqa Siqa Wino Avg COCO Chart Doc Doc-H Info MMMU TextVQA
Avg    Avg      52.7   35.1    60.9   56.5     47.7 70.5 45.4 53.0 28.2   54.1   10.3   36.6   21.0   19.6    5.4   50.7
Avg    RDA      49.3   29.7    52.3   56.6     40.6 68.7 45.3 51.8 22.4   31.6    9.7   26.4   15.6   15.2   14.0   44.4
RDA    Avg      54.5   35.0    63.1   59.5     50.2 72.0 45.7 55.6 33.6   58.4   13.4   43.2   26.5   21.3   11.8   60.9
RDA    RDA      52.7   35.6    60.9   53.3     48.6 71.4 46.3 52.8 33.9   56.6   12.2   43.3   26.2   24.2   15.3   59.2

Table 9 | Downstream evaluations of Gemma 2B trained on 26B tokens with Decoupled DiLoCo using
𝑀 = 16 learners and various merging methods.


                                                               the full causal state of the system by logging the
                                                               following metadata on each worker at each local
                                                               step: a vector clock (Mattern, 1989) which en-
                                                               codes the exact communication pattern between
 # bits / value      16 bits    4 bits       2 bits   1 bit    workers as described in Section 4, per-learner
 Relative val loss     —       +0.09%        +32%     +83%
                                                               token counters, and failure/recovery events.
 Text (avg)            55.4      55.3        42.6      37.3
 Arc-C                 36.5      35.7        22.9      20.6
 Arc-Easy              64.2      64.9        35.9      32.5
                                                               Deterministic Replay. Given a recorded tape
 BoolQ                 62.0      62.2        61.8      39.0
 HellaSwag             51.8      51.5        27.2      25.4    T , the syncer and learners can completely bypass
 Piqa                  71.6      71.4        57.8      56.4    the dynamic quorum logic. By reading the tape,
 Siqa                  45.8      46.6        40.7      37.1    the syncer deterministically executes the exact
 Winogrande            55.6      54.8        51.7      50.4    same sequence of synchronization decisions, par-
 Vision (avg)          36.6      34.4        5.3       0.0     ticipant subsets, and token weightings, and each
 COCO-Captions         61.5      60.4        3.5       0.0     learner applies fragment updates from the syncer
 ChartQA               12.7      11.8        2.8       0.1
                                                               and fails or recovers on the same local steps. This
 DocVQA                47.7      45.3        2.2       0.0
 DocVQA-Hard           29.9      27.9        0.9       0.0     mechanism guarantees bitwise-identical training
 InfographicVQA        24.4      24.3        4.6       0.0     trajectories regardless of the actual hardware con-
 MMMU                  18.0       9.9        17.6      0.1     ditions during the replay run.
 TextVQA               62.0      61.3        5.8       0.0

Table 10 | Outer gradients compression impact                  Synthetic Tape Generation. Beyond replaying
on ML performance for a 2B model trained on                    historical runs, we built a discrete-event simulator
26B tokens, while injecting hardware failures at               to generate synthetic tapes for controlled “what-if ”
the MTBIchip = 1 year and 𝑁chip = 1.2m simulated               experiments such as chaos engineering for LLMs
chips.                                                         as described in Section 3.3. The generator models
                                                               the learners and syncer as state machines advanc-
                                                               ing through virtual time, allowing us to inject
                                                               configurable disruptions. These include constant
                                                               speed heterogeneity, transient slowdowns, and

                                                                                                                    30

## Page 31

Decoupled DiLoCo


                                                       With 𝑁chip = 1.2m and       With 𝑁chip = 2.4m and
                            No HW failures
                                                          MTBIchip = 1y               MTBIchip = 1y
  # learners 𝑀         2       4       8      16        2      4      8     16      2      4      8     16
  Goodput           100% 100% 100% 100% 70% 82% 88% 93% 54% 73% 80% 86%
  Text (avg)         55.1    55.9    54.4    54.5      54.4   55.0   55.4   53.9   54.4   54.5   54.6   53.4
  Arc-Challenge      37.1    36.0    36.3    35.0      35.7   36.9   36.5   34.4   35.4   35.5   35.1   35.8
  Arc-Easy           64.1    65.2    64.0    63.1      64.2   63.5   64.2   63.5   61.1   63.0   64.4   62.6
  BoolQ              58.2    61.2    55.8    59.5      59.4   60.2   62.0   59.8   59.2   60.2   60.2   54.1
  HellaSwag          52.7    52.9    51.4    50.2      51.4   51.9   51.8   50.0   51.6   51.5   50.9   49.7
  Piqa               72.4    72.2    72.5    72.0      71.9   71.5   71.6   71.0   71.8   71.7   70.9   71.2
  Siqa               46.3    47.2    46.5    45.7      45.4   46.0   45.8   46.1   45.9   45.5   45.4   44.6
  Winogrande         54.8    56.2    54.1    55.6      53.0   55.1   55.6   52.6   55.8   54.3   55.1   56.0
  Vision (avg)       36.8    36.8    37.6    33.6      35.8   35.6   36.6   35.1   37.2   35.3   37.3   34.3
  COCO-Captions      62.8    58.6    62.9    58.4      59.5   61.8   61.5   56.8   59.0   59.8   63.1   55.0
  ChartQA            12.0    14.0    13.3    13.4      14.1   13.4   12.7   13.6   13.5   12.4   13.5   12.5
  DocVQA             47.9    50.8    48.1    43.2      48.1   47.9   47.7   47.1   47.8   48.3   50.4   46.8
  DocVQA-Hard        28.6    31.1    30.8    26.5      28.5   28.7   29.9   26.8   30.8   25.6   30.7   28.2
  InfographicVQA     26.4    24.9    24.4    21.3      23.8   24.0   24.4   23.2   24.2   23.8   25.1   23.0
  MMMU               17.6    14.8    19.3    11.8      14.0   13.8   18.0   19.0   22.0   16.2   18.8   17.4
  TextVQA            62.6    63.6    64.5    60.9      62.6   60.0   62.0   59.2   63.0   61.0   59.9   57.0

Table 11 | Simulated hardware failures impact for a 2B model trained on 26B tokens across different
numbers of learners 𝑀 , from 2 to 16 for 1.2 and 2.4 million simulated chips.


realistic large-scale hardware failures modeled         resilience strategy in the case of a failure.
either on arbitrarily chosen values as in this pa-
                                                           Checkpointing must not block training
per, or calibrated on production cluster data. Us-
                                                        progress, so each of the workers in the system
ing the deterministic replay execution mode in
                                                        checkpoints its own state asynchronously to its
which each worker faithfully follows the synthetic
                                                        own directory. One naive strategy would be for
tapes, we can rigorously evaluate the system’s
                                                        each worker to checkpoint independently when
goodput and algorithmic resilience under specific,
                                                        its local step meets the criteria 𝑡𝑤 mod 𝑇𝑐 = 0.
perfectly reproducible chaotic conditions.
                                                        Unfortunately, this strategy provides no guar-
                                                        antee of capturing training progress, because
E.2. Consistent distributed checkpointing               if the causal dependencies between worker
                                                        states are not captured in the set of checkpoints,
One of the challenges of moving from a single-          resuming from these checkpoints could put
controller programming model to a model in              the system in an invalid state. Finding a set of
which multiple workers execute independently            uncoordinated checkpoints from all workers that
is creation of consistent checkpoints. Although         form a consistent global state (Mattern, 1989)
the resilience of Decoupled DiLoCo makes a full         can require rolling back all the way to the initial
system restart less likely, resuming from a check-      state of the system (Elnozahy et al., 2002).
point remains an important fallback strategy in
                                                          To prevent losing an unbounded amount of
extreme failure scenarios outside the bounds de-
                                                        progress when a failure occurs, the workers fol-
fined by the algorithm. Additionally, in the case of
                                                        low a version of the Chandy-Lamport distributed
deterministic replay where a specific set of learn-
                                                        snapshotting algorithm (Chandy and Lamport,
ers must participate in each outer optimization,
                                                        1985), as shown in Figure 11. The syncer be-
resuming from a checkpoint remains the main

                                                                                                             31

## Page 32

Decoupled DiLoCo


                                       Data-Parallel        Decoupled DiLoCo 𝑀 = 8
                # tokens           26B     260B      1.3T    26B     260B     1.3T
                Text (avg)         55.1     61.8     64.5    54.4    62.1     64.9
                Arc-Challenge      36.2     46.2     51.1    36.3    48.1     51.5
                Arc-Easy           65.1     73.2     75.5    64.0    73.8     77.0
                BoolQ              58.8     66.1     72.2    55.8    66.1     71.6
                HellaSwag          52.1     63.1     66.8    51.4    62.7     66.8
                Piqa               71.8     76.6     77.3    72.5    76.0     77.8
                Siqa               46.0     48.1     47.6    46.5    48.3     48.7
                Winogrande         55.6     59.0     61.4    54.1    59.6     60.6
                Vision (avg)       38.2     47.8     50.6    37.6    47.4     52.1
                COCO-Captions      63.8     75.2     78.5    62.9    74.2     83.7
                ChartQA            12.2     17.4     19.3    13.3    17.4     18.1
                DocVQA             50.9     65.6     70.3    48.1    63.3     71.3
                DocVQA-Hard        30.9     45.3     46.1    30.8    41.6     48.5
                InfographicVQA     25.8     35.5     40.3    24.4    38.8     40.6
                MMMU               21.1     24.6     26.6    19.3    24.9     29.0
                TextVQA            62.9     71.1     73.4    64.5    71.5     73.2

Table 12 | Token budget for a 2B model trained on 26B to 1.3T tokens for data-parallel and Decoupled
DiLoCo 𝑀 = 8. Our method assimilates better than the baseline increased amount of tokens during
its training.


gins a snapshot when its local step 𝑡𝑠 mod 𝑇𝑐 = 0,   these messages are replayed by the syncer as if
recording its current model parameters and outer     they were resent from the learners, in order to
optimizer state. The syncer proceeds with train-     prevent deadlocks which could otherwise occur.
ing as usual, sending messages that include its      The syncer declares its local snapshot complete
current vector clock to the learner workers. When    and writes the snapshot state to the checkpoint
a learner receives a vector clock from the syncer    directory when it has received a returned marker
for which the syncer step meets the condition        from every learner.
𝑡𝑠 mod 𝑇𝑐 = 0, this message serves as the snapshot
                                                       To avoid the scenario where a checkpoint can-
marker (Chandy and Lamport, 1985). Receiving
                                                     not complete because some learners fail and never
this snapshot marker indicates to learner workers
                                                     send back the snapshot marker, the syncer omits
that they should checkpoint their own model pa-
                                                     failed learners from the checkpoint. Upon re-
rameters and inner optimizer state. Since learner
                                                     sumption, instead of loading state from the check-
workers update their own vector clocks with the
                                                     point, these failed learners are directed by the
latest syncer step, the next message sent from
                                                     syncer to go through the learner recovery process
each learner to the syncer serves to return the
                                                     detailed in Section E.3.
snapshot marker, communicating to the syncer
that the learner has taken its own snapshot. For
each learner, there may have been some messages      E.3. Distributed Learner Recovery
that were not yet received by the syncer at the
time that the syncer started its snapshot, which     When a learner is slow or temporarily interrupted
have vector clocks that happen before the marker     from training, Decoupled DiLoCo allows it to re-
that the learner recorded its own snapshot. As the   sume stepping with slightly stale local state and
syncer receives these messages, it records them      be brought back up to date with the rest of the
in the snapshot. Upon resuming from checkpoint,      system through the normal cycle of fragment syn-
                                                     chronization. However, when a learner is inter-

                                                                                                   32

## Page 33

Decoupled DiLoCo

                                Syncer
                    Learner 0                              Learner 1
                                                                                           buffers any fragment update messages it receives
                                                                                           from the syncer, such that when the transfer fin-
   ⟨L0: 10, L1: 8, S: 8⟩            ⟨L0: 9, L1: 9, S: 9⟩         ⟨L0: 8, L1: 10, S: 8⟩
                                                                                           ishes they can be replayed locally to bring the
                                                                                           new learner up to date and able to immediately
                                                                                           participate in training. The set of messages re-
                                    Start Snapshot
                                                                                           ceived after 𝑡𝑠 is guaranteed to be sufficient to
                                    ⟨L0: 10, L1: 10, S: 10 ⟩     ⟨L0: 9, L1: 11, S: 9⟩
                                                                                           fully synchronize the recovering learner, thanks
                                                                                           to the peer learner using 𝑡𝑠 as a threshold before
                                                                                           initiating the transfer.
       Save Checkpoint
⟨L0: 11, L1: 10, S: 10 ⟩            ⟨L0: 10, L1: 11, S: 11⟩
                                                                 Save Checkpoint
                                                                 ⟨L0: 9, L1: 12, S: 10 ⟩
                                                                                             We apply an upper bound on the number of
                                                                                           syncer steps a recovery is allowed to take, equal
                                                                                           to the synchronization cycle length 𝐻 . This en-
                                                                                           sures that the staleness of any fragment and opti-
 ⟨L0: 12, L1: 11, S: 11⟩
                                    Save Checkpoint
                                    ⟨L0: 11, L1: 12, S: 12⟩      ⟨L0: 10, L1: 13, S: 11⟩
                                                                                           mizer state in the recovered learner has the same
                                                                                           bounds as in any other learner in the system, pre-
                                                                                           venting recovery events from becoming an unpre-
Figure 11 | Using vector clocks to communicate                                             dictable source of instability.
training progress and coordinate checkpointing.
                                                                                              As shown in Figure 12, the asynchronous de-
The arrows shown in blue represent messages
                                                                                           sign of the learner recovery protocol gives De-
that will be saved in the syncer’s checkpoint and
                                                                                           coupled DiLoCo an advantage when scavenging
replayed, which may be a different number of
                                                                                           with limited bandwidth between compute nodes.
messages from each learner when 𝐾 < 𝑀 .
                                                                                           Elastic data-parallel training must block on the
                                                                                           transmission of the current model parameters and
rupted for too long, completely fails and restarts,                                        momentum buffers to the new replica before train-
or is newly introduced during compute scaveng-                                             ing, meaning that every upsize event (when a
ing as in Section 5.3, resuming contribution to the                                        faulty slice has been repaired or replaced), incurs
system requires it to first acquire a recent copy of                                       downtime lower-bounded by the time to transmit
the model parameters and inner optimizer state.                                            3× the model parameters to the new replica. In
This process is called learner recovery.                                                   contrast, Decoupled DiLoCo training is tolerant
                                                                                           of the new replica using state up to 𝐻 steps stale,
   The syncer has no special logic to coordinate                                           and transmission of state to the new replica does
the recovery of learners - it simply always broad-                                         not block the rest of the system until this limit is
casts the most recently synchronized fragment to                                           reached. As long as there is enough bandwidth
all connected learners. When a recovering learner                                          available to transmit an additional 3×𝐻𝑁 model
restarts, it connects to the syncer and waits for                                          parameters per step, Decoupled DiLoCo will not
the first fragment sync to arrive, stamped with                                            incur any downtime on an upsize event.
the syncer’s latest vector clock 𝑡𝑠 . It then connects
to a healthy peer learner and sends 𝑡𝑠 as part of
a recovery request. The peer will respond with a                                           E.4. Bandwidth profile
copy of its local model parameters and inner op-
timizer state, but only once it has itself observed                                        Simulated bandwidth profile Following Douil-
the same vector clock 𝑡𝑠 coming from the syncer.                                           lard et al. (2025), we define “compute utilization”
Until that has happened, it continues training and                                         as the percentage of time doing computation vs
syncing as normal, leaving the recovery request                                            doing communication during the all-reduce of the
in a pending state. The transfer of model state                                            (inner/outer) gradients: 𝑇math/𝑇math +𝑇comm. . We show
from peer learner to recovering learner happens                                            in Table 13 and Figure 13 the required bandwidth
asynchronously but may take significant time, es-                                          in Gbits/s to reach a certain level of compute uti-
pecially if the two learners are geographically                                            lization, across two step times (1s and 5s) and
distant. During this time the recovering learner                                           two cluster sizes (2 datacenters and 8 datacen-

                                                                                                                                             33

## Page 34

Decoupled DiLoCo


                                                       USA, one in the Midwest, two in the South, three
                                                       out West, and two in the Great Plains. We display
                                                       in Figure 14 the step time, normalized by the
                                                       speed of a collocated Decoupled DiLoCo experi-
                                                       ment (e.g. all learners in the same datacenter).
                                                       While Decoupled DiLoCo with non-collocated
                                                       compute (in orange) is around the same speed
                                                       as its counterpart with collocated compute (in
                                                       blue), data-parallel with non-collocated compute
                                                       (in green) is significantly slower (>10-20x), to
                                                       the point of being unusable. Note that in this
Figure 12 | Downtime incurred for elastic data-        experiment, we didn’t make any effort to allo-
parallel vs Decoupled DiLoCo due to data               cate more bandwidth than the base minimum
transmission when upsizing a new replica.              available and is a somewhat contrived compari-
Elastic data-parallel always incurs some over-         son not representative of large-scale effort where
head for transmitting the most recent model copy,      proper allocation of bandwidth would be ensured
while the overhead for Decoupled DiLoCo is null        in advance. It is, however, clear evidence that De-
until the time to transmit a model copy over the       coupled DiLoCo can enable more flexible training,
available bandwidth increases above 6× the step        for example to scavenge compute across regions.
time (with 𝐻 = 24). When transmission of a sin-           We also show in Figure 15 a XProf (OpenXLA
gle model copy takes 𝐻 = 24 steps, Decoupled           Contributors, 2026), representing the real XLA
DiLoCo upsize downtime will catch up to data-          operations done by Decoupled DiLoCo with non-
parallel.                                              collocated compute (top) vs with collocated-
                                                       compute (bottom). When compute is collocated,
                                                       available bandwidth is significantly higher, and
ters). Longer step time 𝑇math mechanically im-         thus the syncer time (in shaded blue, at the bot-
proves the compute utilization of all methods, and     tom row) is smaller than with non-collocated com-
further allows Decoupled DiLoCo to overlap its         pute. However, even in the distributed case, that
communication over the computation. More dat-          synchronization time can reliably fit under an en-
acenters on which to perform the ring all-reduce       tire compute step, and be therefore fully hidden,
will increase the required bandwidth too by a fac-     leading to optimal compute utilization.
tor of 2( |DCs| −1)/|DCs| with DCs| being the number
of datacenters on the ring.
   In these simulations, Decoupled DiLoCo, with        F. Evaluation Benchmarks
either bf16 (16 bits) or int4 (4 bits) communica-
                                                       To provide a comprehensive assessment of our
tion size, requires orders of magnitude less band-
                                                       models, we evaluate performance across a diverse
width than its data-parallel counterpart. This
                                                       suite of text and vision benchmarks. The datasets
massively less need of bandwidth is a critical
                                                       used are detailed below.
property for scavenging new resources (see Sec-
tion 5.3) which can now exploit crumbs of com-
pute in location where bandwidth was not prop-         F.1. Text Benchmarks
erly allocated beforehand.
                                                       Our text evaluation suite targets reasoning, com-
                                                       monsense, and reading comprehension capabili-
Non-collocated Learners We now perform                 ties:
for real a distributed experiment on a custom
Chinchilla-like (Hoffmann et al., 2022) dense ar-        • ARC (Challenge and Easy): Evaluates
chitecture with 12B parameters. We distribute              question-answering capabilities using grade-
this experiment with 𝑀 = 8 learners across the             school science questions (Clark et al., 2018).

                                                                                                      34

## Page 35

Decoupled DiLoCo




(a) 1s compute step time, 2 datacenters             (b) 5s compute step time, 2 datacenters




(c) 1s compute step time, 8 datacenters             (d) 5s compute step time, 8 datacenters

Figure 13 | Compute utilization for the 5B parameter model across varying compute step times and
datacenters over a range of bandwidth values in Gbits/s.


  • BoolQ: Tests reading comprehension with             ing capabilities through question answering
    yes/no questions derived from search                based on charts and graphs (Masry et al.,
    queries (Clark et al., 2019).                       2022).
  • HellaSwag: Assesses commonsense natural           • COCO-Captions: Assesses the model’s abil-
    language inference and the ability of models        ity to generate accurate and descriptive
    to choose the most logical continuation of a        captions for everyday images (Chen et al.,
    text (Zellers et al., 2019).                        2015).
  • PIQA: Focuses on physical commonsense rea-        • DocVQA: Evaluates visual question answer-
    soning, testing a model’s understanding of          ing specifically on images of document pages
    physical interactions (Bisk et al., 2020).          (Mathew et al., 2021).
  • SIQA (SocialIQA): Measures commonsense            • InfographicVQA: A benchmark focused on
    reasoning specifically regarding social in-         visual question answering based on complex
    teractions and human behavior (Sap et al.,          infographics (Mathew et al., 2022).
    2019).                                            • MMMU: A massive multi-discipline multi-
  • WinoGrande: An adversarial benchmark de-            modal evaluation benchmark designed to
    signed to test pronoun resolution and general       test expert-level artificial general intelli-
    commonsense reasoning (Sakaguchi et al.,            gence (Yue et al., 2024).
    2020).                                            • TextVQA: Tests the ability of models to
                                                        read and reason about text explicitly present
                                                        within an image (Singh et al., 2019).
F.2. Vision Benchmarks

To measure multimodal understanding, we utilize
the following vision-based evaluation datasets:     F.3. Full results

                                                    We display in this section all the results shown in
  • ChartQA: Tests visual and logical reason-       the main paper as figures. Find in Table 14 the

                                                                                                    35

## Page 36

Decoupled DiLoCo

 Method                                 50% CU   75% CU   90% CU   95% CU   99% CU    Method                                 50% CU   75% CU   90% CU   95% CU   99% CU
 Data-Parallel                              49       81     104      113      195     Data-Parallel                             9.5       16       21       23       49
 Decoupled DiLoCo M=8                     0.58      1.2      1.7      1.9      2.2    Decoupled DiLoCo M=8                     0.12     0.23     0.34     0.39     0.43
 Decoupled DiLoCo M=8 with int4 comm.     0.15     0.29     0.43     0.49     0.53    Decoupled DiLoCo M=8 with int4 comm.     0.03     0.06     0.08     0.10     0.11


(a) 1s compute step time, 2 datacenters                                              (b) 5s compute step time, 2 datacenters

 Method                                 50% CU   75% CU   90% CU   95% CU   99% CU    Method                                 50% CU   75% CU   90% CU   95% CU   99% CU
 Data-Parallel                              85     140      183      198      391     Data-Parallel                              17       28       37       40       49
 Decoupled DiLoCo M=8                      1.0      2.0      3.0      3.3      3.8    Decoupled DiLoCo M=8                     0.21     0.40     0.59     0.68     0.75
 Decoupled DiLoCo M=8 with int4 comm.     0.26     0.51     0.75     0.84     0.94    Decoupled DiLoCo M=8 with int4 comm.     0.05     0.10     0.15     0.17     0.19


(c) 1s compute step time, 8 datacenters                                              (d) 5s compute step time, 8 datacenters

Table 13 | Bandwidth requirements in Gbits/s to reach a certain level of compute utilization for the
5B parameter model under varying pure compute step times and datacenter scales.




Figure 14 | Normalized step time and step count to completion of a non-collocated data-parallel
vs with Decoupled DiLoCo 𝑀 = 8 both non-collocated and collocated.


table results from Figure 7a across three scales.                                    ing scavenging windows, and Table 15a shows
                                                                                     that these gains translated to real improvements
F.4. Scavenging full results                                                         on downstream vision tasks. Text tasks did not on
                                                                                     average appear to benefit from the increased com-
The full downstream evaluation results from the                                      pute, but this trend is reflected in the DP baseline,
experiments in Section 5.3 are shown in Ta-                                          so is likely a property not of DiLoCo but of this
ble 15b. Additionally, whilst those experiments                                      model scale, dataset and task set more generally.
detail an iso-FLOPs regime where total compute
spent per run was fixed, Table 15a shows results
from an alternative evaluation setting where the
total number of steps is fixed instead, and scav-
enged compute is used to opportunistically im-
prove downstream task performance given a set
time budget. In total, 50% of the steps in each
run under the iso-step regime had compute in-
creased by the scavenging factor. We observed
that validation loss improved predictably at this
scale when increasing the available compute dur-

                                                                                                                                                                    36

## Page 37

Decoupled DiLoCo




Figure 15 | Visualization of the XLA operations done for Decoupled DiLoCo 𝑀 = 8 in both non-
collocated (top) and collocated (bottom) situations.




                                      Gemma 2B         Gemma 5B          Gemma 9B
           Benchmark                 DP     DiLoCo    DP     DiLoCo     DP     DiLoCo
           Text benchmarks (avg)     52.3    51.6     62.5     62.8     67.8    68.0
           Arc-Challenge             36.2    36.3    47.3     47.2     56.1     56.1
           Arc-Easy                  65.1    64.0    73.6     73.8     81.6     80.4
           BoolQ                     58.8    55.8    65.5     68.8     71.3     74.7
           HellaSwag                 52.1    51.4    65.8     64.9     72.1     72.0
           Piqa                      71.8    72.5    76.5     76.4     79.3     78.9
           Siqa                      46.0    46.5    48.9     46.9     49.8     50.4
           Winogrande                55.6    54.1    59.6     61.3     64.2     63.8
           Vision benchmarks (avg)   44.1    43.3     49.3     47.2     56.2    55.3
           COCO-Captions             63.8    62.9    78.9     74.7     87.5     86.8
           ChartQA                   12.2    13.3    19.0     17.3     21.6     23.0
           DocVQA                    50.9    48.1    65.6     64.0     76.1     75.1
           DocVQA-Hard               30.9    30.8    45.5     44.9     53.2     52.3
           InfographicVQA            25.8    24.4    37.2     36.2     45.9     44.8
           MMMU                      21.1    19.3    26.2     24.8     32.9     31.3
           TextVQA                   62.9    64.5    72.8     68.7     76.2     73.7

Table 14 | Performance comparison of data-parallel (DP) vs. Decoupled DiLoCo ( 𝑀 = 8) across model
scales (2B, 5B, 9B).




                                                                                               37

## Page 38

Decoupled DiLoCo




                                         Data Parallel (DP)                               DiLoCo
  Metric                                      Scavenging                              Scavenging
                              +25%       +50%       +100%      +300%     +25%      +50%       +100%    +300%
  Text Benchmarks (Avg)        60.7       60.9        60.8      52.3      61.0      61.3       61.1     60.8
  Arc-Chall.                   43.9       45.6        44.5      31.9      46.3      45.4       43.8     44.0
  Arc-Easy                     70.6       70.7        71.8      57.9      73.2      72.2       72.5     70.9
  BoolQ                        65.6       65.8        65.7      61.9      63.5      66.6       66.9     66.1
  HellaSwag                    61.3       61.9        62.5      46.3      62.0      62.3       62.7     61.9
  Piqa                         75.6       75.4        75.4      69.2      76.1      75.6       75.6     75.1
  Siqa                         48.3       48.0        47.5      45.0      48.1      47.6       47.9     48.0
  Winogrande                   59.4       59.0        58.2      54.1      58.0      59.2       58.5     59.6
  Vision Benchmarks (Avg)      46.3       47.4        48.3      30.6      45.9      46.7       48.8     47.2
  MMMU                         22.7       22.8        25.2      11.7      21.8      25.9       24.2     25.3
  COCO-Cap.                    74.8       75.7        75.0      52.0      71.9      73.3       77.6     76.7
  ChartQA                      16.5       18.2        16.6       9.8      16.2      18.6       17.3     15.6
  DocVQA                       63.3       65.5        67.3      41.1      64.4      63.0       67.4     63.6
  DocVQA-Hard                  41.1       43.8        45.9      22.8      42.5      40.4       44.7     44.8
  InfographicVQA               34.2       34.6        36.9      20.3      34.6      35.5       38.1     34.3
  TextVQA                      71.7       71.4        71.4      56.7      70.1      70.5       72.2     70.3
  Validation loss delta      −0.22%     −0.47%      −0.79%     −1.41%    −0.17%   −0.42%      −0.78%   −1.30%

(a) Iso-step scavenging performance. All runs take the same number of steps, so higher scavenging factors
translate to greater FLOPs and tokens seen.


                                      Data Parallel (DP)                              DiLoCo
  Metric                                 Scavenging                                 Scavenging
                            +25%      +50%        +100%       +300%     +25%      +50%       +100%     +300%
  Text (Avg)                60.5       60.0        60.1        60.4      60.8      60.7        60.9     60.7
  Arc-Chall.                42.7       44.0        43.9        43.0      44.0      44.8        44.1     43.1
  Arc-Easy                  70.2       70.0        72.0        71.5      70.9      72.8        70.5     72.0
  BoolQ                     66.8       63.4        64.6        66.1      66.1      67.2        66.4     67.7
  HellaSwag                 60.9       60.7        61.2        60.2      61.9      61.0        61.2     60.9
  Piqa                      75.1       75.8        75.7        75.2      75.1      75.7        75.1     74.4
  Siqa                      48.6       47.5        46.9        48.1      48.0      48.2        47.5     48.2
  Winogrande                59.1       58.6        56.6        58.6      59.6      59.1        60.1     58.4
  Vision (Avg)              46.6       45.9        47.0        46.4      47.2      45.2        46.4     46.1
  MMMU                      23.8       22.2        25.3        25.4      25.3      25.3        22.8     20.3
  COCO-Cap.                 76.6       73.4        71.8        71.7      76.7      74.4        71.6     74.6
  ChartQA                   14.8       16.0        16.8        17.3      15.6      16.2        16.3     14.1
  DocVQA                    62.9       64.1        66.1        64.2      63.6      60.0        65.2     66.8
  DocVQA-Hard               42.4       42.6        43.8        43.7      44.8      37.9        44.5     42.3
  InfographicVQA            35.9       33.7        35.2        33.4      34.3      32.6        33.6     34.6
  TextVQA                   69.8       69.5        70.1        69.1      70.3      70.1        70.4     70.1
  Validation loss delta   +0.02%      −0.04%      −0.02%      +0.07%    +0.09%    −0.01%     +0.08%    +0.23%

(b) Iso-FLOPs scavenging performance. All runs share identical total tokens and theoretical FLOPs.

Table 15 | Scavenging experiment downstream performance in iso-steps and iso-FLOPs regimes.




                                                                                                               38
