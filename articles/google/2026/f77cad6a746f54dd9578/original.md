# Fast, Data-driven Congestion Management using Phase-shifting Transformers

Source: https://arxiv.org/pdf/2612.08029

## Page 1

1




                                              Fast, Data-driven Congestion Management using
                                                        Phase-shifting Transformers
                                              Christoffel Doorman∗ , Luis Piloto∗ , Kyri Baker∗ , Eric Perim, Sofia Liguori, Miha Zgubič, Steven Bohez,
                                                 Azzeddine Chenine, Michael Klamkin, Yuan Chen, Sophie Elster, Sims Witherspoon, Stijn Depla,
                                                          Andreas Fidjeland, Anna Koivuniemi, Peter Battaglia, and Marc Peter Deisenroth



                                            Abstract—Congestion is a growing challenge in modern trans-       billion [7] in 2024. Additionally, European redispatch volumes
                                         mission power grids. Phase-shifting transformers (PSTs) offer        and costs are expected to rise dramatically to around 800 TWh
                                         a cost-effective means to redirect power flows and mitigate          and e100 billion per year [8]. European markets are especially




arXiv:2612.08029v1 [cs.LG] 15 Oct 2026
                                         overloads, but determining their optimal, discrete settings re-
                                         quires solving a mixed-integer nonlinear program. Most existing      challenging: market clearing (determining which generators
                                         approaches rely on either linearized approximations for time-        supply power and in what volumes) is largely decoupled
                                         sensitive operations or more accurate but slower metaheuristic       from the physical operation of the grid, typically using a
                                         methods for longer-term planning. In this paper, we propose          simplified, flow-based approach. A longer-term solution is to
                                         CANOS-PST, a graph neural network for fast, AC-accurate              expand transmission capacity, but installing new lines can
                                         congestion management via PST tap optimization. The model
                                         incorporates a differentiable power flow solver that enforces AC     cost millions of dollars per mile [9] and often takes over a
                                         power balance by construction. On realistic synthetic grids, we      decade [10].
                                         demonstrate that CANOS-PST produces near-optimal solutions              Instead of resorting to modifying market clearing decisions
                                         in milliseconds on a range of different grid sizes and operating     or waiting years for costly grid expansion, grid operators and
                                         scenarios. This makes our model well-suited for both time-           regulators are increasingly turning to lower-cost and more
                                         sensitive operational decisions and large-scale planning studies
                                         requiring evaluation of many scenarios.                              sustainable operational measures, including topology control,
                                                                                                              the use of power flow control devices, transformer tap changes,
                                           Index Terms—Phase-shifting transformers, congestion manage-        and dynamic adjustments of thermal line ratings. In 2026,
                                         ment, optimal power flow, graph neural networks
                                                                                                              for instance, the U.S. Federal Energy Regulatory Commission
                                                                                                              approved Southwest Power Pool’s tariff revision allowing the
                                                                    I. I NTRODUCTION                          use of topology reconfigurations to reduce congestion and
                                                                                                              lower costs [11].
                                            Power grids are one of the largest and most complex
                                                                                                                 In this work, we consider Phase-Shifting Transformers
                                         human-made systems in existence. Controlling the flow and
                                                                                                              (PSTs), which can help redistribute power flows across the
                                         delivery of electricity across large interconnected networks
                                                                                                              network [12]. Unlike conventional transformers, which reg-
                                         is fundamentally challenging, and current shifts across de-
                                                                                                              ulate voltage magnitude, PSTs inject a quadrature voltage
                                         mand, supply, and transmission are compounding the problem.
                                                                                                              component to shift the phase angle across the branch. Because
                                         First, demand is surging due to widespread electrification
                                                                                                              transmission lines are predominantly inductive, active power
                                         and urbanization. Second, the rapid shift toward intermittent
                                                                                                              transfer is governed primarily by branch phase angle differ-
                                         renewable sources like wind and solar makes power supply
                                                                                                              ences rather than voltage magnitudes. Optimizing the joint
                                         increasingly volatile. Finally, existing grid infrastructure was
                                                                                                              tap positions of all PSTs to reroute power from congested
                                         not designed for this transition, in which renewable energy is
                                                                                                              corridors to lines with remaining headroom, while enforcing
                                         often generated far from the loads it must serve.
                                                                                                              AC power flow constraints, is a challenging combinatorial
                                            Heavily influenced by these factors, alongside aging in-
                                                                                                              problem. We focus on scenarios where congestion arises after
                                         frastructure and more frequent extreme weather events [1],
                                                                                                              market clearing, where active power generation setpoints are
                                         [2], grid congestion has become increasingly prominent [3].
                                                                                                              already fixed and operators must rely on transmission-side
                                         Congestion occurs when power flow through network assets
                                                                                                              controls. The effectiveness of PSTs strongly depends on their
                                         (like lines and transformers) reaches the limits required for
                                                                                                              location, and the optimization of PST placement is a related,
                                         safe grid operation. To relieve congestion, grid operators
                                                                                                              open planning problem [13].
                                         often rely on costly out-of-merit order dispatch [4]. This
                                         can result in curtailment of renewable energy sources [5],
                                         making it challenging for many jurisdictions to reach clean          A. Current Practice
                                         energy goals [3], while also reducing operational margins and
                                                                                                                 Some grid operators operate PSTs in automatic power flow
                                         inflating electricity prices [6]. In 2022, U.S. grid operators had
                                                                                                              control mode, where PST tap changes happen when flows on
                                         an estimated $20.8 billion in congestion costs [1], while in
                                                                                                              specific lines reach predefined limits. This automated control
                                         Europe congestion management costs were estimated at e8.9
                                                                                                              is not necessarily optimal: while it may relieve a flow viola-
                                           ∗ Equal contributions.                                             tion locally, it can shift congestion elsewhere. Furthermore,
                                           All authors are with Google DeepMind.                              automated control can trigger excessive tap changes [14],

## Page 2

2




            (a) Congested Grid State                                   (b) Model Architecture                                    (c) Optimized Grid State
     AC line                 149%                                             CANOS-PST
     Transformer                                                      Processor
     PST                                                              GNN Layer 1
                                                                                                    Control variables      PST
     Bus                                                                                                                  Vset
                                                                                                                           g
                                                                                                                                               +12°

                                                      Encoder (MLP)                 Decoder (MLP)
                                +1°                                   GNN Layer 2                                         Vd*
                                    142%                                                            Warm-
                                                                                                             Power Flow
                                                                                                    start                  *
                                                                                                                           i s

                                                                                                               Solver
                     0° 143%                   101%                                                   Vd                  Ps*         -17°
                                           115%                       GNN Layer L                                         Qg*
                                                                                                       i s



                                                                                    Implicit Gradients
 0    50   100         150
 Thermal Line Loading [%]
Fig. 1: CANOS-PST congestion management on an example 37-bus network. Branch colors and widths indicate thermal
loading, arrows show active power flow direction (parallel lines have been merged into single lines for clarity of exposition),
and PST slider bars indicate phase-shift tap angles. (a) Severely congested initial grid state: overloaded lines are spread
across the network and not always adjacent to PST branches. (b) CANOS-PST model architecture: an encode-process-decode
GNN maps grid features through L message passing layers to predict control variables (ϕPST , Vgset ) and warm-start voltage
estimates (Vd , θi\s ). A differentiable power flow layer resolves physical AC feasibility, outputting the converged grid states
(Vd∗ , θi\s
        ∗
            , Ps∗ , Q∗g ) and enabling end-to-end training via implicit gradients. (c) Optimized grid state: by coordinating PST tap
angles (adjusting to −17◦ and +12◦ ), power is rerouted away from congested corridors, reducing line overloads across the
network (note the reversed flow directions on several branches).


causing mechanical wear-and-tear and reducing PST lifespan.                         by using busbar splitting, but with linearized power flow equa-
Operators also rely on manual or rule-based adjustments based                       tions [28]. Deep-learning-based MINLP solvers have shown
on power flow or contingency analysis [15].                                         great promise in solving some MINLP problems on fast
   Beyond heuristics, existing optimization-based approaches                        timescales [29], but learning discrete transmission control
to discrete PST tap selection face a fundamental trade-off be-                      settings under full AC power flow constraints remains an open
tween physical accuracy and computational efficiency. Mixed-                        challenge.
Integer Nonlinear Program (MINLP) formulations capture full                            In this work, we propose CANOS-PST for congestion
AC physics and discrete tap positions, but are computationally                      management via PST optimization (Fig. 1). Building upon
expensive [16]. This limits their applicability in operations                       Constraint-Augmented Neural OPF Solver (CANOS), a GNN
and in longer-term planning studies, where a large number                           for solving AC OPF [27], we train a GNN to solve a mixed-
of operational scenarios must be evaluated. Conversely, faster                      integer congestion management problem, learning to optimize
linearized approximations sacrifice physical accuracy, yielding                     discrete PST settings with millisecond solve times while
solutions that may violate AC power flow constraints [17].                          accounting for a full AC power flow model of the system.
   Following market clearing, operators seek PST tap settings                       Our main contributions are:
that mitigate line overloads across both contingencies and                             1) We develop a fast neural network model for AC power-
a wide range of uncertain operating conditions, including                                  flow-constrained congestion management that optimizes
varying load and renewable generation forecasts. Evaluating                                discrete PST tap settings under fixed, post-market gen-
these scenarios requires solving many large-scale MINLPs                                   erator dispatch.
within short operational timescales, which is impractical with                         2) Our model achieves millisecond solve times and scales
conventional solvers.                                                                      significantly better than conventional MINLP optimiz-
                                                                                           ers, while closely matching their congestion relief. This
B. Related Work                                                                            speed supports grid operators in real-time operational
   Previous PST optimization frameworks address these                                      settings and enables planners to evaluate thousands of
tractability challenges either by only optimizing PSTs over                                scenarios in minutes.
small networks [13], [18], using rule-based control [19], rely-                        3) During training, AC power flow relationships are en-
ing on approximations of the AC power flow equations [20]–                                 forced by combining a GNN with a differentiable power
[22], or by including the full AC power flow equations but                                 flow solver.
resorting to metaheuristic optimization techniques [23], [24].
   Machine Learning (ML) models for purely continuous                                             II. O PTIMIZATION F ORMULATION
problems in power systems have been applied to standard                                Following market clearing, grid operators must address any
AC Optimal Power Flow (OPF) with great success in the                               resulting transmission congestion without modifying the bulk
past [25]–[27]. Congestion management problems have pre-                            of the scheduled dispatch. To model this setting, we formulate
viously been addressed with Graph Neural Networks (GNNs)                            a congestion management problem that minimizes thermal

## Page 3

3



overloads by optimizing the discrete tap settings of PSTs               output is fixed to its market-cleared setpoint Pgset . All gen-
subject to AC power flow physics and system operating limits.           erators have flexible reactive power output bounded by (8).
                                                                        While all network buses must satisfy the voltage limits in (9),
A. Objective Function                                                   generator bus voltage setpoints Vgset are further restricted to a
                                                                        narrower range around their scheduled values via (10). Finally,
  The objective of the congestion management problem is to
                                                                        (11) sets the reference voltage angle at slack buses. Note that
minimize the total line overloads across the network:
                             X                                          in (10) and (11), we index voltage and angle quantities by
                       min        αij ,                (1)              generator rather than by bus for conciseness; each quantity
                          α≥0
                                (i,j)∈L                                 refers to the bus at which the generator is connected.
                                                                           The PST angles ϕij are constrained to be within a discrete
where αij ≥ 0 is a slack variable quantifying the thermal
                                                                        set of values, i.e.,
                    qconnecting buses i and j. Specifically, αij
overload on the line
captures max 0, Pij2 + Q2ij − Sij  max
                                          , with Pij , Qij , and                           ϕij ∈ Φij ,   ∀(i, j) ∈ L,                (12)
  max
Sij denoting active power flow, reactive power flow, and                where Φij is the set of allowable phase shift angles for the
the line’s thermal rating.                                              transformer on line (i, j), and Φij = {0} if line (i, j) does
                                                                        not contain a PST. Lastly, thermal line limits for line (i, j) are
B. Constraints                                                          enforced via soft constraints
  The constraint set of the problem introduces non-convexities                   Pij2 + Q2ij ≤ (Sij
                                                                                                 max
                                                                                                     + αij )2 ,    ∀(i, j) ∈ L.      (13)
that make the optimization problem significantly harder to
                                                                        Here, the slack variable αij ≥ 0 permits temporary thermal
solve. The active and reactive power flows can be written as
                                                                        overloads, which are penalized in the objective (1).
Pij = t2ij Vi2 (gij + gsh,i ) − tij Vi Vj (gij cos (θi − θj − ϕij )
                                                                                               III. GNN M ODEL
      +bij sin (θi − θj − ϕij )) ,        ∀ (i, j) ∈ L,           (2)
                                                                           GNNs are well suited to modeling power grids [27], [30],
Qij = −t2ij Vi2 (bij + bsh,i ) − tij Vi Vj (gij sin (θi − θj − ϕij )
                                                                        which have a natural graph representation where buses map
      −bij cos (θi − θj − ϕij )) ,        ∀ (i, j) ∈ L,           (3)   to nodes, and lines and transformers map to edges. We
where Vi is the voltage magnitude at bus i, θi is the voltage           adopt the heterogeneous encode-process-decode architecture
angle at bus i, ϕij is the voltage phase shift introduced by a          of CANOS [27], but depart from that work in several important
PST between buses i and j, and tij is a transformer tap ratio           ways. First, whereas CANOS is optimized through supervised
modifying voltage magnitude. We set ϕij = 0 and tij = 1 if              regression, here we train entirely unsupervised using physics-
no transformer exists between buses i and j. Parameters gij             based constraint penalties. This choice is motivated by the
and bij are the series conductance and susceptance of the line          MINLP nature of the problem, which makes generating opti-
connecting buses i and j, and gsh,i and bsh,i are the shunt             mal solutions expensive. Unsupervised learning also sidesteps
conductance and susceptance at bus i, respectively.                     issues that arise when datasets contain multiple valid solutions
  The AC power balance equations are thus                               for the same input [31], [32]. Second, we include a differ-
          X           X          X                                      entiable Newton–Raphson solver in the forward pass, which
               Pg −       Pd =       Pij , ∀i ∈ N ,        (4)          completes the GNN predictions into a full AC power flow
          g∈Gi          d∈Di       j∈Ωi                                 solution that satisfies power balance [33].
                                                                           Hyperparameters are tuned using Vizier [34] on a held-
          X             X             X
                 Qg −          Qd =          Qij ,   ∀i ∈ N ,     (5)
          g∈Gi          d∈Di          j∈Ωi
                                                                        out validation set. The full model and training parameters are
                                                                        described in Appendix A.
where Ωi is the set of all buses connected to bus i, Gi is the
set of all generators connected to bus i, Di is the set of all          A. Architecture
loads connected to bus i, Pg (Qg ) denotes active (reactive)
                                                                          Fig. 1 illustrates the end-to-end model architecture. The
generation, Pd (Qd ) denotes active (reactive) demand (which
                                                                        encoder maps raw node and edge features to a shared latent
here is non-controllable), and N is the set of all buses. The
                                                                        space. The processor performs multiple rounds of message
remaining constraints are given as
                                                                        passing over the heterogeneous graph, allowing information
        Pgmin ≤ Pg ≤ Pgmax ,                   ∀g ∈ Gs ,          (6)   to propagate across the network’s topology. The decoder
        Pg = Pgset ,                           ∀g ∈ G \ Gs ,      (7)   maps the final latent representations to PST tap angles,
                                                                        generator voltage setpoints, and initial estimates of voltage
        Qmin
          g   ≤ Qg ≤ Qmax
                       g   ,                   ∀g ∈ G,            (8)   magnitudes and angles that warm-start the power flow layer
          min          max
        Vi    ≤ Vi ≤ Vi ,                      ∀i ∈ N ,           (9)   (Section III-B). The decoder also predicts slack generator
        Vg ≤ Vgset ≤ Vgmax ,
          min
                                               ∀g ∈ G,          (10)    power injections. Although these values are replaced with the
                                                                        power flow solution during the forward pass, they are used
        θs = 0◦ ,                              ∀s ∈ Gs ,        (11)
                                                                        in an auxiliary regression loss to provide additional signal
where Gs is the set of slack generators, which have flexible            (Section III-C2). PST tap angles are predicted as continuous
power output but fixed reference voltage angle, and G \ Gs              values during training and rounded to the nearest discrete tap
represents the set of non-slack generators whose active power           position during evaluation.

## Page 4

4



B. Differentiable Power Flow                                                   training instability arising from the interaction of a time-
   Following the predict-and-reconstruct paradigm [33], [35],                  dependent learning rate with the adaptive Lagrangian dual
the implicit layer takes the predicted PST tap angles, generator               weighting of the voltage bound constraint (see Section III-C1).
voltage setpoints, and warm-start voltage estimates to complete                The training loss is
                                                                                                                   X
a full AC power flow solution. The layer runs an iterative                     L(G; ϑ) = Lobj (G; ϑ)+Lpf (G; ϑ)+        λc (t) Lcons,c (G; ϑ) ,
Newton–Raphson routine until convergence, satisfying (4)                                                              c∈C
and (5) by construction (up to configurable tolerance) rather                                                                                (15)
than through soft penalties alone. This layer also enforces                    where G is the input graph, ϑ denotes the model parameters,
reactive power bounds at generator buses (8) through PV-to-                    Lobj is the mean per-line thermal overload from (1), Lpf is a
PQ bus type switching. If the optimization routine does not                    power flow regression loss (Section III-C2), and Lcons,c is the
converge within the allotted steps, the power flow layer instead               aggregated constraint violation loss for constraint c ∈ C (power
returns the raw model outputs, disabling the regression loss                   imbalances and voltage bounds), dynamically weighted by
and relying on the imbalance constraint penalty to provide                     λc (t) at training step t. For inequality constraints of the form
gradients.                                                                     h (x) ≤ 0 and equality constraints g (x) = 0, the violation
   To enable performant training and inference, we implement                   degree is vg = |g (x)| and vh = max (0, h (x)), respectively.
a custom solver in JAX, designed specifically for use within                      1) Voltage bound violations: While the power flow layer
this layer. In particular, the solver pre-computes the symbolic                enforces power balance by construction, voltage magnitude
factorization once on CPU, as part of model initialization. This               bounds (9) must be satisfied through soft penalties. We found
allows the entire power flow step, including the linear solves,                these constraints to compete strongly with the congestion
to run directly on GPU, significantly speeding up the overall                  objective, creating a Pareto front between thermal loading
inference time by avoiding redundant work and eliminating                      reduction and voltage feasibility. Worst-case violations at indi-
host-device synchronization overhead.                                          vidual buses proved particularly difficult to reduce despite low
   At convergence, the power flow equations define an implicit                 grid-wide averages. To address this, we apply three techniques
function z∗ (a), mapping the model’s controllable outputs                      to enforce voltage bounds: a steep per-element penalty at
a (PST tap angles and generator voltage setpoints) to the                      the constraint boundary, a generalized mean aggregation that
converged power flow state z∗ .1 By the implicit function                      emphasizes larger violations, and adaptive Lagrangian dual
theorem, the Jacobian of this mapping is                                       weighting.
                                 −1                                                a) Shifted power penalty: We apply a shifted power
                     ∂z∗          ∂f      ∂f                                   penalty
                           =−                ,              (14)                                                       p
                      ∂a          ∂z      ∂a                                                         ψ(vh ) = (1 + vh ) − 1                  (16)

where f (a, z) = 0 is the system of power flow mismatch                        to each bus, where vh = max (0, Vi − Vimax ) (and analo-
equations. In practice, we implement a custom vector-Jacobian                  gously for the lower bound). This penalty is zero inside the
product (VJP) rule that solves the adjoint linear system                       feasible region and grows as the p-th power of the violation
u⊤ ∂z
    ∂f
       = −w⊤ (where w is the output cotangent vector) using                    outside it. Its gradient at the constraint boundary equals p,
the power flow Jacobian that is already available from the                     providing a strong corrective signal even for small violations.
final Newton–Raphson iteration. This avoids forming the full                        b) Power mean aggregation: The per-element penalties
Jacobian and allows gradients to flow efficiently from the loss                ψi across all N buses are aggregated into the voltage constraint
through the power flow solution back to the GNN outputs,                       loss using a power mean,
including the PST tap angles.                                                                                    N
                                                                                                                       !1/q
                                                                                                              1 X q
   This layer serves a dual purpose. During training, it provides                                Lcons,V =          ψ        ,             (17)
the model with gradients through the converged solution,                                                     N i=1 i
accounting for the nonlinear coupling between tap angles,                      which interpolates between the arithmetic mean (q = 1)
voltages, and power flows. During inference, it ensures that                   and the maximum (q → ∞). For q > 1, this amplifies
the model’s outputs satisfy AC power balance, eliminating the                  above-average violations while avoiding the sparse, single-bus
need for a separate post-hoc power flow correction step (such                  gradients of a hard maximum.
as using pandapower in prior work [27]).                                            c) Adaptive weighting: The voltage bound weight λV
                                                                               is adapted during training using the Lagrangian dual frame-
C. Loss Function                                                               work [25], updated via gradient ascent

  We train the model in an unsupervised setting using a                                          λV ← λV + ηdual · v̄c (ϑ) ,                (18)
constraint-penalty loss. Model parameters are optimized us-                    where ηdual is the dual learning rate. The violation signal
ing Schedule-Free AdamW [36], [37], which applies iterate                      v̄c = clip(v̄V /ϵV − 1, 0, 1) incorporates a tolerance ϵV ≈
averaging instead of decaying the learning rate. This reduces                  10−3 pu such that λV only increases when the mean voltage
                                                                               violation v̄V > ϵV , preventing the multiplier from growing
   1 Concretely, a = (ϕ          set
                          PST , Vg , P, Qd , θs , Y), of which only ϕPST and   for negligible violations. The multiplier is initialized to λinit
Vgset are controlled by the model (Y denotes the network admittance matrix).
The unknowns are z = (θi\s , Vi\g ), with slack active power and generator     and held fixed during an initial warm-up period, allowing the
reactive powers derived from z∗ after convergence.                             model to learn reasonable solutions before dual updates begin.

## Page 5

5



 TABLE I: Network and problem properties of the dataset.          [39] leads to low variability in total system load due to
                                37-bus   617-bus   1576-bus
                                                                  concentration of measure [42], [43]. We depart from this by
                                                                  instead sampling a global scaling factor for the total demand
       AC lines                  43       723       2,230
       Transformers              14       130        144          and then distribute it across individual buses using a symmetric
         of which PSTs            2        6          29          Dirichlet distribution [42], [44]. This produces heteroscedastic
       Generators |G|             8        94        615          per-bus loads while maintaining direct control over total sys-
         of which slack |Gs |     1        3          10
       Loads |D|                 26       405       1,450         tem loading. Second, because nominal GOC3 thermal ratings
       Decision variables        84      1,334      3,796         are high enough that even large demand increases rarely induce
       PST configurations       ≈ 103    ≈ 109     ≈ 1044         congestion, we apply a fixed, data-driven scaling factor across
                                                                  all examples. For a given network, let Sk denote the apparent
                                                                  power flow on branch k under the unperturbed reference
   2) Power flow regression loss: To accelerate the conver-       dispatch and Skmax its thermal rating. We define the critical
gence of the power flow layer, we include an auxiliary            utilization as uc = maxk |Sk |/Skmax , i.e., the loading fraction
regression loss that penalizes the difference between the GNN     of the most heavily utilized branch. We then set all line ratings
decoder predictions and the converged power flow solution.        to uc · m times their original values, where m < 1 is a
The weight of this term decays linearly from 1 to 0 over an       margin parameter that controls the congestion severity. This
initial training phase. Early on, this encourages the model to    scaling brings many branches closer to or beyond their thermal
learn near-feasible solutions that yield fast convergence. Once   limits, adding stress across the entire network. The maximum
predictions are accurate enough for the solver to converge        overload is bounded through the inner AC OPF solve step (see
reliably, the term becomes redundant and the model is trained     Appendix C2). Line ratings remain fixed across all examples.
solely on the objective and constraint losses.                       The pipeline also perturbs generator costs, renewable gener-
                                                                  ation bounds, generator commitment status, load cost curves,
                 IV. DATASET G ENERATION                          and PST initial conditions. PST locations are selected via
   Existing power systems benchmarks focus on standard            a sensitivity-based search to ensure they are placed where
OPF with controllable generation [38], [39], and do not pro-      they can meaningfully influence congested branches (see Ap-
vide post-market congested scenarios. We therefore construct      pendix C1d), measured as the ability of a traditional optimizer
datasets from the Grid Optimization Competition Challenge 3       to reduce congestion with a given PST placement.
(GOC3) test grids [40], which were designed to mimic realistic       Fig. 1a shows a representative example of the 37-bus grid
transmission networks. Starting from these reference grids, we    after applying the perturbation pipeline. Congestion can appear
generate a large and diverse set of congested operating scenar-   on lines in different parts of the network, often far from
ios via a multi-axis stochastic perturbation pipeline, followed   any PST branch. Redirecting flow away from one congested
by an AC OPF solve step that fixes the generator dispatch and     line may cause another to become overloaded, push a voltage
load served. This mirrors operational settings in markets such    against its limits, or drive a generator’s reactive power to a
as those in Europe [41], where generator dispatch is fixed at     bound. This nonlinear coupling between PST settings, volt-
market clearing and congestion must subsequently be managed       ages, and power flows makes optimal PST control challenging,
through other control actions. This section provides a high-      particularly as the network size grows.
level overview of the dataset construction. Full implementation      For each network, we generate 27,000 training, 1,500 vali-
details and parameter values are given in Appendix C.             dation, and 1,500 test examples in double precision.

                                                                                           V. BASELINES
A. Network Topologies
                                                                     In addition to reporting the unoptimized Initial Congestion
   We consider three GOC3 networks of increasing size: the
                                                                  state (where PST settings remain unchanged after market
37-, 617-, and 1576-bus systems (see Table I). With 33 discrete
                                                                  clearing), we compare our model against two baselines: Relax-
tap positions per PST, the configuration space grows exponen-
                                                                  then-Round, where PST angles are relaxed to be continuous,
tially: from 332 ≈ 103 for the 37-bus system to 336 ≈ 109
                                                                  optimized using a conventional solver, and rounded to the
for the 617-bus system and 3329 ≈ 1044 for the 1576-bus
                                                                  nearest feasible discrete value; and Fixed-PSTs, where voltage
system. The 37-bus system, with only two PSTs, serves as a
                                                                  magnitudes, reactive power, and slack generator output are
validation case and a reference point for studying how model
                                                                  optimized but PST tap angles are held fixed, isolating the
performance scales to larger networks. The 617-bus system is
                                                                  contribution of PST control.
substantially larger, and with six PSTs, brute-force search is
already intractable across its combinatorial space. The 1576-
                                                                  A. Relax-then-Round Baseline
bus system is the largest test case, with 29 PSTs and 615
generators, resulting in more than 3,000 decision variables.         This baseline solves an optimization very near to the full
                                                                  formulation of the congestion management problem. Because
                                                                  solving the exact non-convex MINLP is computationally in-
B. Scenario Generation
                                                                  tractable at scale, we relax the integrality constraint in (12) to
   The pipeline addresses two well-known challenges in gen-       restrict PST angles to a continuous range
erating synthetic power systems data. First, the standard
approach of perturbing each load independently [25], [38],                      ϕmin         max
                                                                                 ij ≤ ϕij ≤ ϕij ,       ∀ (i, j) ∈ L.          (19)

## Page 6

6




                         37-bus                                     617-bus                                   1576-bus
        1.0

        0.8

        0.6

 ECDF
        0.4                 Initial congestion
                            Fixed-PSTs
        0.2                 Relax-then-Round
                            CANOS-PST
        0.0
              0     1             2           3    0      2         4        6      8            0      10      20      30      40
                        OLttl [pu]                              OLttl [pu]                                    OLttl [pu]

Fig. 2: Empirical cumulative distribution functions (ECDFs) of total overload OLttl across evaluation scenarios for the three
test networks. For all grids, CANOS-PST shifts the full overload distribution leftwards (lowering congestion) and closely tracks
Relax-then-Round. The large gap to Fixed-PSTs confirms that active PST control drives congestion relief. For CANOS-PST,
curves and shaded bands show the mean and min–max envelope across 10 seeds. For the 1576-bus grid, the x-axis is truncated
at 45 pu, omitting rare tail outliers.


After solving the relaxed problem, the continuous tap angles            imbalances are zero up to solver tolerance by construction,
ϕ̃ij are rounded to the nearest feasible discrete value ϕ∗ij =          since the baselines solve an AC power flow or AC OPF, and
arg minf ∈Φij |ϕ̃ij − f |, and the AC optimization is re-solved         the model incorporates a differentiable power flow solver (see
with the tap angles fixed to ϕ∗ij .                                     Section III-B). Generator reactive power limits are enforced
                                                                        through PV-to-PQ bus type switching in the power flow layer.
                                                                        For voltage magnitudes, we define the per-bus violation as
B. Fixed-PSTs Baseline                                                   vio
                                                                        vi,k = max(0, Vi,k −Vimax )+max(0, Vimin −Vi,k ) and report
   This baseline actively minimizes congestion by solving the                       vio
                                                                        the mean (vmean  ) and maximum (vmax vio
                                                                                                                 ) violations across all
same optimization as Relax-then-Round but with all PST tap              buses, averaged over all evaluation samples.
angles held fixed at their initial values. Voltage magnitudes and
angles (except for the slack buses), reactive power injections,                                 VII. R ESULTS
and slack generator output are optimized. This isolates the
                                                                           We evaluate CANOS-PST against the two baselines defined
contribution of PST tap angle optimization: any improvement
                                                                        in Section V, using IPOPT [45] within JuMP [46] for all
over this baseline can be attributed to the PST settings them-
                                                                        numerical solves, and with CANOS-PST results averaged over
selves.
                                                                        10 seeds. While CANOS-PST converged on 100% of test
                                                                        examples across all grids, all metrics are reported on the
                  VI. E VALUATION M ETRICS                              intersection where the numerical baselines also converged (see
   To assess performance, we define metrics that measure                Appendix B).
thermal overloads across all transmission lines (transformer
ratings in the GOC3 networks are sufficiently high that they            A. Congestion Management
never overload) as well as AC constraint feasibility.                      Fig. 2 compares the empirical cumulative distribution func-
Total Overload [pu]: The objective value in (1) averaged                tion (ECDF) of OLttl for all methods across the three test net-
across all samples k ∈ K in the evaluation set                          works, and summary statistics are given in Table II. The ECDF
                          1 X X                                         plots show the fraction of evaluation scenarios where the total
                OLttl =                 αij,k ,          (20)
                         |K|                                            overload OLttl is at or below a given threshold. Across all
                                k∈K (i,j)∈L
                                                                        three grids, the gap between the Fixed-PSTs baseline (which
where the subscript k indexes the evaluation sample.                    fixes the PST angles and optimizes the rest of the problem)
Congestion Profile: The objective targets total overload and            and the PST-optimizing methods confirms that PST control is
does not prescribe how residual congestion is distributed               the primary driver of congestion relief, rather than the voltage
across the network. To provide additional insight, we report            and slack adjustments alone.
two additional congestion metrics averaged over all samples                On the 37-bus system, CANOS-PST matches Relax-then-
k ∈ K. We define line loading relative to its thermal rating            Round in total overload and achieves the lowest LLmax , while
                          max
as LLij,k = (1 + αij,k /Sij   ) · 100%, which exceeds 100%              slightly increasing the number of overloaded lines. On the 617-
whenever a branch is overloaded (αij,k > 0). We then report             bus system, CANOS-PST reduces OLttl by 22% relative to the
the number of overloaded lines NOL and the maximum loading              initial state, close to the 27% achieved by Relax-then-Round,
max(i,j)∈L LLij,k across all branches.                                  with comparable reductions in LLmax and NOL . On the 1576-
Constraint Feasibility [pu]: We also assess feasibility with            bus system, CANOS-PST reduces OLttl by 31%, LLmax by
respect to AC operating limits. Active and reactive power               5.1%, and NOL by 21% relative to the initial state.

## Page 7

7



                                                                                              C. Constraint Feasibility
                           6              Relax-then-Round
                                                                                 5.32 s
                                          CANOS-PST                                              Power balance and generator reactive power limits are
                                                                                              enforced by construction for all methods (Section VI). Fixed-


   Solve time [s]
                           4                                                                  PSTs and Relax-then-Round also enforce voltage bounds
                                                                                              through IPOPT. CANOS-PST has negligible violations, peak-
                                                                                   76x
                                                                                              ing on the 37-bus system at vmax vio
                                                                                                                                   = 5.65 × 10−3 pu and
                           2                            1.25 s                                  vio
                                                                                              vmean  = 1.95 × 10−4 pu, and dropping even lower on the
                                    0.08 s                   39x                              larger grids.
                           0        7x
                                    0.01 s              0.03 s                       0.08 s
                                     37                 617                          1576                             VIII. C ONCLUSION
                                                        Network size
                                                                                                 In this paper, we addressed power grid congestion man-
Fig. 3: Per-instance solve time for Relax-then-Round and                                      agement with phase-shifting transformers (PST) using graph
CANOS-PST as a function of network size (markers show                                         neural networks. Our model, CANOS-PST, achieves conges-
median; error bars show interquartile range, 25th–75th per-                                   tion relief nearly identical to a competitive numerical baseline
centiles). While a 43× increase in network size leads to a                                    while operating at speed and scale. On the largest 1576-bus
66× increase in solve time for Relax-then-Round, CANOS-                                       network, it reduces thermal overloads by 31%, which is within
PST scales by a factor of only 6, achieving a 76× speedup at                                  7.6 percentage points of Relax-then-Round, while solving
1576 buses.                                                                                   single instances 76× faster. Furthermore, unlike numerical
                                                                                              solvers, CANOS-PST can batch scenarios in parallel on a
                                                                                              single GPU, achieving a 2,456× speedup over IPOPT at batch
                           100
                                                                                 1576-bus     size 256. Combining AC accuracy with millisecond inference,




   Time per example [ms]
                                                                                 617-bus      CANOS-PST is applicable across all time horizons: from real-
                                                                                 37-bus
                                                                                              time operations, to large week-ahead planning exercises, to
                               10
                                                                                              longer-term bulk studies evaluating hundreds of thousands of
                                                                                              scenarios.
                                1                                                                While these results demonstrate the effectiveness of
                                                                                              CANOS-PST, there are also limitations. First, whereas this
                                                                                              work only considers static base-case snapshots, some real-
                           0.1                                                                world congestion management applications involve contin-
                                      1       2     4        8   16    32   64   128 256      gency analysis or multi-period optimization. Second, as our
                                                              Batch size           168        results show, PSTs alone cannot always relieve all congestion.
                                                                                              In practice, residual overloads must be addressed by combin-
Fig. 4: CANOS-PST per-instance inference time as a function                                   ing PST optimization with complementary actions such as bus
of batch size (log-log scale). Batching amortizes fixed hard-                                 coupler switching, topology reconfiguration, and redispatch.
ware costs, reducing per-instance time as more scenarios are                                  We leave these extensions, as well as using CANOS-PST for
processed in parallel. Batch size 168 corresponds to the hourly                               optimal PST placement, for future work.
resolution of a one-week planning horizon.
                                                                                                                  IX. ACKNOWLEDGMENTS
B. Inference Time                                                                                The authors would like to thank Tamás Visy, Xiying Liu,
                                                                                              Ronja Sauerteig Tollmann, Malte Rohden, Conor O’Malley,
   Fig. 3 compares per-instance solve times. Baseline solve                                   Ruben Skorupinski, Jacob Tran, Tim Breitenbach, Marc
times grow rapidly with network size, whereas CANOS-PST                                       Hohmann, Felix Tangerding, Valentine Rehn, Stavros Kara-
remains in the millisecond range for all grids. On the 1576-bus                               giannopoulos, and Matthias Bucher for their advisement on
system, CANOS-PST is 76× faster than Relax-then-Round.                                        this project and their input regarding the real-world applica-
   Fig. 4 shows that per-instance time decreases with batch                                   bility of our models.
size, as batching amortizes fixed hardware costs. This is
particularly relevant for operational planning: a week-ahead
                                                                                                                           R EFERENCES
horizon at hourly resolution requires 168 scenarios. At batch
size 168, CANOS-PST processes the full 1576-bus planning                                       [1] R. Doying, M. Goggin, and A. Sherman, “Transmission
                                                                                                   Congestion Costs Rise Again in U.S. RTOs,” 2023.
horizon in less than half a second, compared to roughly 16                                         [Online]. Available: https://gridstrategiesllc.com/wp-content/uploads/
minutes for Relax-then-Round. This advantage compounds                                             2023/07/GS Transmission-Congestion-Costs-in-the-U.S.-RTOs1.pdf
in settings that require many scenario realizations, such as                                   [2] MISO and Energy and Environmental Economics (E3), “Probabilistic
                                                                                                   planning methods: A review of methods available to transmission
probabilistic security assessment or multi-period optimization                                     planners,” Midcontinent Independent System Operator (MISO), Tech.
with temporal coupling. For example, for 500 realizations of                                       Rep., 2025.
load forecasts in a week-ahead optimization, a conventional                                    [3] International Energy Administration, “Grid congestion is posing
                                                                                                   challenges for energy security and transitions,” 2025. [Online].
solver would take nearly a week to provide solutions, whereas                                      Available: https://www.iea.org/commentaries/grid-congestion-is-posing-
CANOS-PST would take under 4 minutes.                                                              challenges-for-energy-security-and-transitions

## Page 8

8



TABLE II: Congestion management and constraint feasibility results (mean ±1 SEM). Both the compute-intensive Relax-
then-Round numerical baseline and CANOS-PST reduce congestion in all grids. CANOS-PST performs competitively with
Relax-then-Round, with negligible voltage violations.

                        Grid   Method               OLttl [pu]    LLmax [%]        NOL         vio [×10−3 pu]
                                                                                              vmax                 vio
                                                                                                                  vmean [×10−5 pu]
                               Initial congestion     1.01±0.01     135.0±0.3    3.58±0.04            0                    0
                               Fixed-PSTs             0.96±0.01     136.6±0.4    3.54±0.04            0                    0
                        37
                               Relax-then-Round       0.67±0.01     129.2±0.4    3.04±0.04            0                    0
                               CANOS-PST              0.68±0.01     128.4±0.4    3.64±0.04        5.65±0.23             19.5±0.9
                               Initial congestion     4.18±0.04     142.3±0.2    9.64±0.08            0                     0
                               Fixed-PSTs             3.65±0.04     138.6±0.3    9.38±0.08            0                     0
                        617
                               Relax-then-Round       3.04±0.03     134.3±0.3    8.19±0.08            0                     0
                               CANOS-PST              3.27±0.03     135.1±0.3    8.60±0.08        0.70±0.04              0.3±0.0
                               Initial congestion    15.35±0.14     146.0±0.1    24.19±0.12           0                     0
                               Fixed-PSTs            14.66±0.14     148.2±0.1    23.58±0.12           0                     0
                        1576
                               Relax-then-Round       9.38±0.13     138.5±0.3    18.13±0.15           0                     0
                               CANOS-PST             10.55±0.13     140.9±0.3    19.05±0.13       1.89±0.09              0.2±0.0



 [4] Modo Energy, “Redispatch explained: How does Germany balance its            [20] C. Liu, H. Zhu, M. Zhou, R. Deng, Y. Tang, and W. Du, “Phase shifting
     grid?” 2025. [Online]. Available: https://modoenergy.com/research/de-            transformer-based mitigation strategy for load redistribution attacks in
     germany-bess-batteries-grid-balancing-redispatch-explainer-july-2025             power system optimal power flow,” IEEE Transactions on Smart Grid,
 [5] I. Aravena and A. Papavasiliou, “Renewable energy integration in zonal           vol. 15, no. 5, pp. 5127–5138, 2024.
     markets,” in 2017 IEEE Manchester PowerTech, 2017.                          [21] A. Bagheri, “Energy storage system coordinated with phase-shifting
 [6] P. Holmberg and E. Lazarczyk, “Comparison of congestion manage-                  transformer and dynamic rating equipment for optimal operation of
     ment techniques: Nodal, zonal and discriminatory pricing,” The Energy            wind-rich smart power networks,” Journal of Energy Storage, vol. 80,
     Journal, vol. 36, no. 2, pp. 145–166, 2015.                                      p. 110400, 2024.
 [7] Aurora      Energy      Research,     “The     state      of    European    [22] A. Kaushal, H. Ergun, E. Heylen, and D. Van Hertem, “A SCOPF model
     power grids: A meta-analysis,” 2025. [Online]. Available:                        for congestion management considering power flow controlling devices,”
     https://cms-production.auroraer.com/wp-content/uploads/2025/12/The-              Electric Power Systems Research, vol. 212, p. 108580, 2022.
     State-of-European-Power-Grids%E2%80%94A-Meta-Analysis-.pdf                  [23] R. Korab, M. Połomski, and R. Owczarek, “Application of particle
 [8] G. Thomassen, A. Fuhrmanek, R. Cadenovic, D. Pozo Camara, and                    swarm optimization for optimal setting of phase shifting transformers
     S. Vitiello, “Future-proofing the european power market: Redispatch              to minimize unscheduled active power flows,” Applied Soft Computing,
     and congestion management,” Joint Research Centre (JRC), European                vol. 105, p. 107243, 2021.
     Commission, JRC Science for Policy Report EUR 31924 EN, 2024.               [24] K. Fu, Z. Du, F. Li, Z. Li, and C. Xia, “Optimal allocation of phase
 [9] D. DeSantis, B. D. James, C. Houchins, G. Saur, and M. Lyubovsky,                shifting transformer with uncertain wind power based on dynamic
     “Cost of long-distance energy transmission by different carriers,”               programming,” Frontiers in Energy Research, vol. 10 - 2022, 2023.
     iScience, vol. 24, no. 12, 2021.                                            [25] F. Fioretto, P. Van Hentenryck, T. W. K. Mak, C. Tran, F. Baldo, and
[10] California Public Advocates Office, “Transmission project                        M. Lombardi, “Lagrangian duality for constrained deep learning,” in
     development timelines in California,” 2023. [Online]. Available:                 Machine Learning and Knowledge Discovery in Databases. Applied
     https://www.publicadvocates.cpuc.ca.gov/-/media/cal-advocates-                   Data Science and Demo Track. Springer International Publishing, 2021,
     website/files/press-room/reports-and-analyses/230612-caladvocates-               pp. 118–135.
     transmission-development-timeline.pdf                                       [26] A. S. Zamzam and K. Baker, “Learning Optimal Solutions for Extremely
[11] Federal Energy Regulatory Commission, “Order accepting tariff re-                Fast AC Optimal Power Flow,” in IEEE International Conference on
     visions to implement economic topology optimization,” 196 FERC                   Communications, Control, and Computing Technologies for Smart Grids,
     P 61,142, Docket No. ER26-2592-000, 2026.                                        2020.
[12] J. Verboomen, “Optimisation of transmission systems by use of phase         [27] L. Piloto, S. Liguori, S. Madjiheurem, M. Zgubic, S. Lovett,
     shifting transformers,” Ph.D. dissertation, TU Delft, 2008.                      H. Tomlinson, S. Elster, C. Apps, and S. Witherspoon, “CANOS: A
[13] A. Santos and F. Steinke, “Robust placement and control of phase-                fast and scalable neural AC-OPF solver robust to N − 1 perturbations,”
     shifting transformers considering redispatch measures,” Energies,                2024. [Online]. Available: https://arxiv.org/abs/2403.17660
     vol. 16, no. 11, 2023.                                                      [28] A. Rajaei, P. Palensky, and J. L. Cremer, “Transferable Graph Learning
[14] Vermont Electric Power Company (VELCO), “Sand bar                                for Transmission Congestion Management via Busbar Splitting,” 2026.
     phase shifting transformer asset condition,” 2024. [Online].                     [Online]. Available: https://arxiv.org/abs/2510.20591
     Available: https://www.iso-ne.com/static-assets/documents/100008/a04        [29] B. Tang, E. B. Khalil, and J. Drgoňa, “Learning to optimize for
     2024 02 28 pac sand bar pst asset condition presentation.pdf                     mixed-integer non-linear programming with feasibility guarantees,”
[15] B. Cook, M. J. Thompson, K. Garg, and M. Malichkar, “Phase-shifting              2025. [Online]. Available: https://arxiv.org/abs/2410.11061
     transformer control and protection settings verification,” in 71st Annual   [30] W. Liao, B. Bak-Jensen, J. R. Pillai, Y. Wang, and Y. Wang, “A Review
     Conference for Protective Relay Engineers, 2018.                                 of Graph Neural Networks and Their Applications in Power Systems,”
[16] M. Pourakbari-Kasmaei and J. R. Sanches Mantovani, “Logically                    Journal of Modern Power Systems and Clean Energy, vol. 10, no. 2, pp.
     constrained optimal power flow: Solver-based mixed-integer nonlinear             345–360, 2022.
     programming model,” International Journal of Electrical Power &             [31] D. Owerko, F. Gama, and A. Ribeiro, “Unsupervised Optimal Power
     Energy Systems, vol. 97, pp. 240–249, 2018. [Online]. Available:                 Flow Using Graph Neural Networks,” in IEEE International Conference
     https://www.sciencedirect.com/science/article/pii/S014206151731027X              on Acoustics, Speech and Signal Processing, 2024, pp. 6885–6889.
[17] K. Baker, “Solutions of DC OPF are never AC feasible,” in Proceedings       [32] W. Huang, M. Chen, and S. H. Low, “Unsupervised Learning for Solving
     of the Twelfth ACM International Conference on Future Energy Systems.            AC Optimal Power Flows: Design, Analysis, and Experiment,” IEEE
     Association for Computing Machinery, 2021, p. 264–268.                           Transactions on Power Systems, vol. 39, no. 6, pp. 7102–7114, 2024.
[18] E. Acha, H. Ambriz-Perez, and C. Fuerte-Esquivel, “Advanced trans-          [33] P. Donti, D. Rolnick, and J. Z. Kolter, “DC3: A learning method for
     former control modeling in an optimal power flow using Newton’s                  optimization with hard constraints,” in International Conference on
     method,” IEEE Transactions on Power Systems, vol. 15, no. 1, pp. 290–            Learning Representations, 2021.
     298, 2000.                                                                  [34] D. Golovin, B. Solnik, S. Moitra, G. Kochanski, J. Karro, and D. Sculley,
[19] J. Momoh and J. Zhu, “A new approach to optimal power flow with                  “Google Vizier: A Service for Black-Box Optimization,” in Proceedings
     phase shifter,” in 1998 IEEE International Conference on Systems, Man,           of the 23rd ACM SIGKDD International Conference on Knowledge
     and Cybernetics, vol. 5, 1998.                                                   Discovery and Data Mining. ACM, 2017, pp. 1487–1495.

## Page 9

9



[35] X. Pan, M. Chen, T. Zhao, and S. H. Low, “DeepOPF: A feasibility-                  TABLE III: Hyperparameters for each grid size.
     optimized deep neural network approach for AC optimal power flow
     problems,” IEEE Systems Journal, vol. 17, no. 1, pp. 673–683, 2023.                Category      Hyperparameter        37       617    1576
[36] A. Defazio, X. A. Yang, H. Mehta, K. Mishchenko, A. Khaled, and                                 MP steps                9       11       12
     A. Cutkosky, “The Road Less Scheduled,” in Advances in Neural                                   Enc. MLP layers         2        2        3
     Information Processing Systems, 2024.                                              Architecture
                                                                                                     Dec. hidden size       256      64      256
[37] I. Loshchilov and F. Hutter, “Decoupled Weight Decay Regularization,”                           Dec. MLP layers         1        2        3
     in International Conference on Learning Representations, 2019.
[38] S. Lovett, M. Zgubic, S. Liguori, S. Madjiheurem, H. Tomlinson,                                  Peak lr (10−4 )      1.88      2.31   4.37
     S. Elster, C. Apps, S. Witherspoon, and L. Piloto, “OPFData: Large-scale                         Warmup steps         2,000    11,575 16,539
     datasets for AC optimal power flow with topological perturbations,”                Optimizer     Weight decay         0.081    0.017 0.0067
     2024. [Online]. Available: https://arxiv.org/abs/2406.07234                                      SF β1                0.93      0.91   0.92
[39] T. Joswig-Jones, K. Baker, and A. S. Zamzam, “OPF-Learn: An Open-                                Batch size             20       12      5
     Source Framework for Creating Representative AC Optimal Power Flow
                                                                                                      PF regr. decay steps 10,219   6,000   19,324
     Datasets,” in 2022 IEEE Power & Energy Society Innovative Smart Grid               Training
                                                                                                      λobj                  7.81    14.7     18.8
     Technologies Conference, 2022.
[40] U.S. Advanced Research Projects Agency—Energy, “Grid                                             Shifted power p       31.7   14.7   24.9
     Optimization Competition Challenge 3 Formulation,” 2024. [On-                                    Power mean q           11.3  8.60   13.4
     line]. Available: https://data.openei.org/files/5997/Challenge3 Problem            Voltage       λinit                 0.02   0.30   1.70
     Formulation 20240122.pdf                                                           constraints   ηdual                 0.026 0.080 0.029
[41] European Parliament, “Understanding electricity markets in the EU,”                              Dual start step      25,675 17,878 36,272
     2016. [Online]. Available: https://www.europarl.europa.eu/RegData/                               Dual update interval   660   718    399
     etudes/BRIE/2016/593519/EPRS BRI(2016)593519 EN.pdf
[42] M. Baù, L. Perbellini, and S. Grillo, “A Principled Framework to
     Evaluate Quality of AC-OPF Datasets for Machine Learning: Bench-
     marking a Novel, Scalable Generation Method,” arXiv:2508.19083,              that solves only the first-stage relaxed optimization problem,
     2025. [Online]. Available: https://arxiv.org/abs/2508.19083
[43] M. Klamkin, M. Tanneau, and P. V. Hentenryck, “PGLearn—An Open-
                                                                                  rounds the tap angles, and runs AC power flow (match-
     Source Learning Toolkit for Optimal Power Flow,” 2025. [Online].             ing the post-rounding evaluation protocol of CANOS-PST)
     Available: https://arxiv.org/abs/2505.22825                                  converged on 100% of the examples. While its congestion
[44] A. Deihim, D. Apostolopoulou, and E. Alonso, “Initial estimate of AC         reduction remained comparable (2.80% lower OLttl relative
     optimal power flow with graph neural networks,” Electric Power Systems
     Research, vol. 234, p. 110782, 2024.                                         to Relax-then-Round), skipping the second optimization in-
[45] A. Wächter and L. T. Biegler, “On the implementation of an interior-        troduced small post-rounding voltage magnitude violations
     point filter line-search algorithm for large-scale nonlinear programming,”   (≈ 10−4 pu). Similarly, CANOS-PST achieves a 29% OLttl
     Mathematical Programming, vol. 106, pp. 25–57, 2006.
[46] M. Lubin, O. Dowson, J. D. Garcia, J. Huchette, B. Legat, and J. P.          reduction on the full 1576-bus dataset (vs. 31% on the inter-
     Vielma, “JuMP 1.0: Recent improvements to a modeling language for            sected subset). This confirms that the lower convergence rate
     mathematical optimization,” Mathematical Programming Computation,            of two-stage Relax-then-Round stems from re-enforcing hard
     vol. 15, pp. 581–589, 2023.
                                                                                  voltage bounds after discrete rounding rather than power flow
                                                                                  insolvability, and shows that our core conclusions regarding
                                A PPENDIX                                         congestion relief and inference speedup hold under either
A. GNN Model and Training Details                                                 baseline variant.
   All experiments are run on a single NVIDIA H100 GPU.
Hyperparameters are tuned per grid size using Vizier [34] on                      C. Dataset Generation Details
a held-out validation set, and are summarized in Table III. We
                                                                                     Our dataset generation pipeline transforms a reference
train for 200,000 steps, and the best checkpoint is selected
                                                                                  GOC3 grid into a congested operating scenario in two stages:
based on validation performance.
                                                                                  (1) stochastically perturbing the grid state and scaling line
   The GNN uses a hidden size of 128 with post-layer nor-
                                                                                  ratings by a critical factor, and (2) solving an AC OPF to
malization. The processor uses single-hidden-layer MLPs for
                                                                                  determine generator dispatch and load served.
each message function. We use Schedule-Free AdamW [36],
                                                                                     1) Perturbation Stage: We apply four main perturbations.
[37], with a learning rate that warms up linearly from 0 to
                                                                                        a) Load Perturbation: Standard approaches to generating
a peak value and then remains constant. Gradient norms are
                                                                                  AC OPF datasets perturb each bus load independently by
clipped at 2.0. Power imbalance constraints use an L1 penalty
                                                                                  sampling a scaling factor from a uniform distribution around
with mean aggregation and a constant weight of λimb = 1.0.
                                                                                  the nominal value [25], [38], [39]. As noted by [42], this leads
Voltage bound constraints use a shifted power penalty with
                                                                                  to concentration of measure: by the central limit theorem,
power mean aggregation, weighted by the Lagrangian dual
                                                                                  the total system load across independently perturbed samples
framework (see Section III-C).
                                                                                  concentrates tightly around its mean, especially for large
                                                                                  networks. This limits dataset variability and constrains the
B. Baseline Convergence                                                           diversity of generator dispatch solutions.
  While CANOS-PST converged on 100% of test examples                                 We adopt a three-step procedure that addresses this by con-
across all grids, the IPOPT-based numerical baselines (Fixed-                     trolling both the total system load and the per-bus distribution:
PSTs and two-stage Relax-then-Round) converged on ≥ 99.9%                            • Perturbing load bounds and solving for demand.
of examples on the 37- and 617-bus systems, and on 79.4%                                Instead of directly scaling loads (Pd , Qd ), we scale the
and 59.7% of examples, respectively, on the 1576-bus sys-                               bounds provided by the GOC3 reference grids. For an
tem. On the 1576-bus system, an alternative baseline variant                            arbitrary scaling factor w, the real power load bounds are

## Page 10

10



     scaled as Pdmin = w · Pdmin,ref and Pdmax = w · Pdmax,ref .    TABLE IV: Dataset generation parameters for each grid size.
     The actual loads served are determined in the AC OPF                 Parameter                  37-bus   617-bus   1576-bus
     solve step alongside generator dispatch.
                                                                          Scenario                    114       130       111
   • Global scaling. We first sample a global scaling factor              PST fraction                0.15      0.05      0.20
     γ ∼ U(1 − δL , 1 + δU ) with δL = 0.0 and δU = 0.5,                  Critical utilization uc    0.079     0.104     0.010
     which controls the overall scaling of the load bounds.               Minimum overloaded lines     1         5         20
     This ensures that the dataset spans a wide range of total
     demand conditions.
   • Heteroscedastic      redistribution. We draw per-bus           factor that would bring the most loaded branch to exactly
     weights w ∼ Dir(1) from a symmetric Dirichlet dis-             100% utilization. We then scale all line ratings by the factor
     tribution with concentration parameter α = 1 [44], then        uc · m, using a fixed margin parameter m = 0.8. This scaling
     scale the power bounds of each bus i by γ · N · wi , where     brings many branches closer to or beyond their thermal limits.
     N is the number of loads. Since Dir(1) is the uniform          The maximum thermal overload in each sample is bounded
     distribution over the simplex, the total load is distributed   by the inner AC OPF solve step (Appendix C2). The pre-
     across buses uniformly at random over all possible allo-       computed values of uc for each grid are given in Table IV.
     cations, producing high per-bus variability while exactly            d) PST Configuration: A fraction of the transformers are
     achieving the target total demand in expectation.              designated as PSTs (Table IV). Their locations are chosen by
   To further increase variability by mixing load patterns across   generating 100 samples of random transformer assignments
periods, we first independently sample a donor time step per        and measuring which sample achieves the greatest congestion
load bus from the multi-period GOC3 reference scenario and          reduction with a numerical solver. We then fix PST locations
adopt its upper and lower bounds prior to scaling.                  across all examples.
     b) Generator and Cost Perturbations: To increase solu-            In real-world grids, PSTs are typically in a default position
tion diversity, we apply several additional perturbations:          during normal operation and are adjusted only when specific
   • Generator commitment perturbation. Each generator
                                                                    operational scenarios require active congestion management.
     (excluding must-run, outage, and slack generators) has         To reflect this, for each example we initialize 80% of PSTs
     a 20% probability of switching to a randomly selected          with tap angles set to zero. The remaining 20% receive random
     commitment state (fully on, fully off, turning on, or          initial tap angles sampled uniformly from a discrete set of
     turning off).                                                  33 positions (16 positive, 16 negative, and zero) within the
   • Generator cost perturbation. The cost curves of thermal
                                                                    bounds. All PST tap angle bounds are set to ±0.3 rad.
     generators are scaled by a factor drawn uniformly from            2) AC OPF Solve Step: After introducing these perturba-
     U(0.85, 1.15) per generator and per sample. Renewable          tions and initializing PST tap angles, we solve an AC OPF to
     generators, identified as zero-cost generators with time-      determine the generator dispatch and load served to yield a
     varying capacity bounds, are excluded from this perturba-      challenging congestion problem. This step uses:
     tion. This changes the relative merit order of generators         • Hard power balance: Power balance is enforced as hard

     across samples, leading to more varied dispatch solutions.           equality constraints.
   • Renewable generation bounds. For renewable genera-                • Thermal limits: Thermal limit violation (i.e. congestion)

     tors, bounds Pgmin and Pgmax are expanded by sampling                is penalized in the objective with a configurable cost
     new values between their current per-time step value and             coefficient. We enforce an upper limit on the maximum
     the extremal value observed across all time steps.                   amount of congestion per branch. This limit is randomly
   • Load cost jitter. The marginal cost of each piecewise-               sampled per branch, per sample between [140%, 150%]
     linear load cost curve block is independently perturbed              of the original thermal rating.
     by multiplicative noise drawn from U (1 − r, 1 + r) with          • Voltage magnitudes: For generator buses, we constrain

     r = 0.3. Slopes are clamped to maintain convexity                    voltage magnitudes to ±5% of their setpoints (a tighter
     (non-increasing marginal benefit ordering). When bound               range than other buses) in the original GOC3 data.
     perturbations change Pdmax , the curve is also rescaled           The resulting solution is then fixed as the operating point
     so that block boundaries track the new capacity. This          for the PST optimization problem.
     introduces additional variability when determining load           Finally, we reject samples if they fail to yield a minimum
     served.                                                        number of overloaded branches (roughly 1% of the total
     c) Line Rating Scaling and Congestion Generation:              number of branches in the grid) and resample perturbations
Because the GOC3 reference thermal limits are too high for          until this criterion is met. For each grid, we produce 30,000
load perturbations alone to induce violations, we compute each      valid samples in total at double precision, which we split into
grid’s critical utilization uc , which is the maximum branch        27,000 training, 1,500 validation, and 1,500 test examples.
loading fraction under the unperturbed reference dispatch:          Across the generated datasets, the pipeline produces overloads
                                                                    on 22, 215, and 429 unique lines in the 37-, 617-, and 1576-bus
                                   |Sk |
                       uc = max          ,                  (21)    networks, respectively. Table IV summarizes the grid-specific
                               k   Skmax                            generation parameters.
where Sk is the apparent power flow on branch k and Skmax is
its thermal rating. Equivalently, 1/uc is the uniform scaling
