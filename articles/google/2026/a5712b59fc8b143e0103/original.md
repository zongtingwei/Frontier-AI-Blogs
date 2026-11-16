# TORAX: A Fast and Differentiable Tokamak Transport Simulator in JAX

Source: https://arxiv.org/pdf/2406.06718

## Page 1

TORAX: A Fast and Differentiable Tokamak Transport Simulator in JAX

                                                   Jonathan Citrin,∗ Ian Goodfellow, Akhil Raju, Jeremy Chen, Jonas Degrave, Craig Donner, Federico Felici, Philippe
                                                     Hamel, Andrea Huber, Dmitry Nikulin, David Pfau, Brendan Tracey, Martin Riedmiller, and Pushmeet Kohli
                                                                                                 Google DeepMind, London, UK

                                                                    We present TORAXa , a new, open-source, differentiable tokamak core transport simulator im-
                                                                 plemented in Python using the JAX framework. TORAX solves the coupled equations for ion heat
                                                                 transport, electron heat transport, particle transport, and current diffusion, incorporating modu-
                                                                 lar physics-based and ML models. JAX’s just-in-time compilation ensures fast runtimes, while its
                                                                 automatic differentiation capability enables gradient-based optimization workflows and simplifies
                                                                 the use of Jacobian-based PDE solvers. Coupling to ML-surrogates of physics models is greatly
                                                                 facilitated by JAX’s intrinsic support for neural network development and inference. TORAX is
                                                                 verified against the established RAPTOR code, demonstrating agreement in simulated plasma pro-
                                                                 files. TORAX provides a powerful and versatile tool for accelerating research in tokamak scenario
                                                                 modeling, pulse design, and control.


                                                                     I.   INTRODUCTION                              exploring a wide range of parameter spaces, for example
                                                                                                                    for uncertainty quantification (UQ), scenario optimiza-
                                                                                                                    tion, inter-shot experimental preparation, model-based




arXiv:2406.06718v4 [physics.plasm-ph] 9 Jul 2026
                                                      Toroidal magnetic confinement devices such as toka-
                                                   maks and stellarators are currently the leading candi-           controller design, and reactor design.
                                                   dates for fusion energy reactors [1]. Accurate integrated           For optimization and control-oriented applications,
                                                   plasma simulation is crucial for a wide range of appli-          dedicated codes have been developed, such as RAP-
                                                   cations, including interpretation of experiments, physics        TOR [8, 9], METIS [10], FENIX [11], and COTSIM [12].
                                                   validation and understanding, extrapolation to future            To circumvent the conflicting constraints of simulation
                                                   performance, scenario discovery and optimization, and            speed and accuracy, machine learned (ML) surrogates of
                                                   controller design [2]. Integrated tokamak modelling is           complex physics models has emerged as a promising tech-
                                                   inherently multi-scale and multi-physics, with multiple          nique [13–20]. However, all the codes listed thus far are
                                                   orders of magnitude in spatiotemporal scales between rel-        developed in Fortran or MATLAB, which can pose chal-
                                                   evant physics processes [3]. Therefore domain decompo-           lenges for (auto)-differentiation and seamless coupling to
                                                   sition and physics reduction is key.                             ML-surrogate models. RAPTOR stands out as a differ-
                                                      Core transport simulation focuses on the plasma do-           entiable transport code, but it is not auto-differentiable,
                                                   main with closed nested magnetic flux surfaces, where            and thus relies on manually coded Jacobian calculations,
                                                   due to fast transport along field lines, the transport prob-     which is a hindrance for extensibility, especially to ML-
                                                   lem can be reduced to a set of coupled 1D transport              surrogates which are complex nested nonlinear functions.
                                                   PDEs. The bulk of fusion power and plasma current                   Therefore, existing tokamak transport codes face limi-
                                                   is concentrated in the plasma core. Core simulation is           tations in terms of a subset of computational speed, auto-
                                                   thus a central component of prediction of the (fusion)           differentiability, and integration with emerging machine
                                                   performance of a plasma, combining plasma equilibrium,           learning (ML) techniques.
                                                   transport, fuelling, and heating.
                                                                                                                       Addressing these limitations, we present TORAX, a
                                                      Multiple core transport codes have been developed,
                                                                                                                    new, open-source, tokamak core transport simulator im-
                                                   including JETTO [4], ASTRA [5], PTRANSP [6], and
                                                                                                                    plemented in Python using the JAX framework [21]. JAX
                                                   ETS [7]. These codes offer a range of physics fidelity
                                                                                                                    provides automatic differentiation and just-in-time (JIT)
                                                   in their constituent physics models, with higher fidelity
                                                                                                                    compilation, enabling both fast runtimes and gradient-
                                                   models often coming at the expense of simulation speed.
                                                                                                                    based algorithms, including optimization and nonlinear
                                                   Simulations can take hours to days on a standard com-
                                                                                                                    PDE solvers. Coupling to ML-surrogates of physics mod-
                                                   pute node for simulating several energy confinement
                                                                                                                    els is greatly facilitated by JAX’s intrinsic support for
                                                   times when using state-of-the-art reduced turbulence,
                                                                                                                    neural network development and inference, allowing such
                                                   neoclassical, and heating modules.
                                                                                                                    surrogates to be developed in the native language of the
                                                      However, a range of use-cases demands both fast and
                                                                                                                    simulator. Python’s ease of use and wide adoption fa-
                                                   accurate simulations. Crucially, differentiability is essen-
                                                                                                                    cilitates code extensibility, maintainability, and coupling
                                                   tial for gradient-based optimization and sensitivity anal-
                                                                                                                    within various workflows and to additional physics mod-
                                                   ysis, which is typically not available in traditional trans-
                                                                                                                    els. Finally, JAX can seamlessly execute on multiple
                                                   port codes. Speed is also vital for many-query problems
                                                                                                                    backends including CPU and GPU, with support for vec-
                                                                                                                    torization and parallelization.
                                                   ∗ citrin@google.com                                                 In this paper, we outline the TORAX model and
                                                   a https://github.com/google-deepmind/torax
                                                                                                                    methodology, highlighting its key initial features and ca-
                                                     https:/torax.readthedocs.io                                    pabilities. We benchmark TORAX against the estab-

## Page 2

2

lished RAPTOR code, demonstrating accurate and ver-                           • Ion heat transport, governing the evolution of the
ified performance. Following this initial release, further                      ion temperature Ti .
TORAX extensions and generalizations are planned. We                                                         !
conclude by outlining the development roadmap.                               3 ′−5/3       ∂        Φ̇b ∂      h          i
                                                                               V               −           ρ̂ V ′5/3 ni Ti =
                                                                             2             ∂t 2Φb ∂ ρ̂
                                                                                                                             
         II.   TORAX MODEL DESCRIPTION                                                       1 ∂            g1 ∂Ti       conv
                                                                                                      χi ni ′      − g0 qi Ti + Qi            (1)
                                                                                            V ′ ∂ ρ̂       V ∂ ρ̂
   TORAX simulates the time evolution of core plasma
profiles using a coupled set of 1D transport PDEs,                            • Electron heat transport, governing the evolution of
discretized in space and time, and solved numerically.                          the electron temperature Te .
The PDEs arise from flux-surfaced averaged moments                                                            !
of the underlying kinetic equations, and from Faraday’s                      3 ′−5/3       ∂       Φ̇b ∂        h              i
law [22]. Their validity relies on time-scale separation of                    V              −             ρ̂ V ′5/3 ne Te =
                                                                             2            ∂t 2Φb ∂ ρ̂
transport and turbulent dynamics, and on kinetic effects                                                                            
(e.g. turbulent and neoclassical dynamics) being a small                                   1 ∂              g1 ∂Te           conv
perturbation to the background equilibrium distribution                                              χe n e          − g 0 q e    Te   + Qe   (2)
                                                                                          V ′ ∂ ρ̂          V ′ ∂ ρ̂
functions, conditions generally satisfied in the tokamak
or stellarator core.                                                          • Electron particle transport, governing the evolution
                                                                                of the electron density ne .
                  A.          Governing equations                                             !
                                                                                ∂   Φ̇b ∂
                                                                                  −         ρ̂ [ne V ′ ] =
                                                                                ∂t 2Φb ∂ ρ̂
   TORAX solves coupled 1D PDEs in normalized
toroidal flux coordinates, ρ̂, with 0 ≤ ρ̂ ≤ 1. ρ̂, is a
                                                                                                                     
                                                                                              ∂      g1 ∂ne
flux surface label, being constant on a closed surface                                             De ′     − g0 Ve ne + V ′ Sn               (3)
                                                 q of                                        ∂ ρ̂    V ∂ ρ̂
poloidal magnetic flux ψ. It is defined as as ρ̂ = Φ(ψ)Φb ,
where Φ(ψ) is the toroidal magnetic flux enclosed by                          • Current diffusion, governing the evolution of the
the magnetic poloidal flux surface being labelled (see fig-                     poloidal flux ψ.
ure 1), and Φb is the toroidal flux enclosed by the plasma                                                       !
core boundary, i.e. the last-closed-flux-surface.                            16π 2 σ|| µ0 ρ̂Φ2b    ∂ψ ρ̂Φ̇b ∂ψ
                                                                                                      −             =
                                                                                   F2              ∂t   2Φb ∂ ρ̂
                         Nested Magnetic Flux Surfaces                                                          8π 2 V ′ µ0 Φb
                                                                                                           
                                                                                            ∂ g2 g3 ∂ψ
                          3                                                                                   −                ⟨B · jni ⟩     (4)
                                               B                                            ∂ ρ̂    ρ̂ ∂ ρ̂          F2
                          2                      4
                                                                              where Ti,e are ion and electron temperatures, ni,e are
                          1                 1                              ion and electron densities, and ψ is poloidal flux. χi,e
                                                                                                                           conv
                                                                           are ion and electron heat conductivities, qi,e       are ion
                 Z [m]    0
                                                                           and electron heat convections, De is electron particle dif-
                          1                                                fusivity, and Ve is electron particle convection. Qi,e are
                                                                           the total ion and electron heat sources, and Sn is the
                          2                                                total electron particle source. V ′ ≡ dV /dρ̂, i.e. the flux
                          3
                                                                           surface volume derivative. σ|| is the plasma neoclassical
                                                                           conductivity, and ⟨B · jni ⟩ is the flux-surface-averaged
                           4.0   5.0   6.0 7.0       8.0
                                       R [m]                               non-inductive current (comprised of the bootstrap cur-
                                                                           rent and external current drive) projected onto and mul-
FIG. 1. Poloidal cross section of the core region of a toroidal            tiplied by the magnetic field. F ≡ RBφ is the toroidal
tokamak plasma, with closed nested magnetic flux surfaces. R is            field flux function, where R is major radius and Bφ the
the major radius from the center of the torus, Z is the vertical           toroidal magnetic field. Φb is the toroidal flux enclosed
direction. ITER-like magnitudes are shown. The flux surfaces are           by the last closed flux surface, and Φ̇b is its time deriva-
elliptical in the poloidal plane for illustrative purposes, and do not
correspond to a true equilibrium calculation. The toroidal magnetic        tive, non-zero with time-varying toroidal magnetic field
field Bφ is in the direction into the page. ψ1 and ψ4 label two            and/or last closed flux surface shape. µ0 is the perme-
surfaces of constant poloidal flux at arbitrary locations. A discrete      ability of free space. The geometric quantities g0 , g1 , g2
set of toroidal flux coordinates ρ is defined through integrating the      and g3 are defined as follows.
toroidal magnetic field within a discrete set of poloidal flux surfaces.


  The set of 1D PDEs being solved are the following:                                                 g0 = ⟨(∇V )⟩                             (5)

## Page 3

3

                                                                                       Finite Volume Discretization (1D)
                                                                                                 j 1/2        j + 1/2
                           D        E
                                  2
                       g1 = (∇V )                         (6)
                                                                                           j 1            j             j+1

where ∇V is the radial derivative of the plasma volume,
                                                                          0.0        0.2         0.4           0.6            0.8   1.0
and ⟨⟩ denotes flux surface averaging,
                          *
                                  2
                                    +                            FIG. 2. 1D spatial discretization with the finite volume method,
                            (∇V )                                with N = 5 and ρ̂ = 0.2. The cell volume centered at ρ̂ = 0.5
                    g2 =                            (7)          is highlighted. Keeping with 3D FVM formalism, a cell volume
                              R2
                                                                 is defined with V = dρ̂A, with arbitrary face area A. The corre-
                                                                 sponding cell faces are located at ρ̂ = 0.4 and ρ̂ = 0.6. In the 1D
                                                               case spatial inhomogeneity is only along the ρ̂ direction, and the
                                   1                             final equations are normalized by V , cancelling out A.
                        g3 =                              (8)
                                   R2
where R is the major radius along the flux surface being           For a generic conservation law of the form:
averaged.
   The geometry terms V ′ , g0 , g1 , g2 and g3 are calculated                             ∂x
                                                                                              +∇·Γ=S                                      (10)
from flux-surface-averaged outputs of a Grad-Shafranov                                     ∂t
equilibrium code (see section III), either pre-calculated
                                                                 where x is a conserved quantity, Γ is the flux, and S is a
or coupled to TORAX within a larger workflow.
                                                                 source term, the FVM discretization followed by volume
   The boundary conditions are as follows. All equations
                                                                 integration and applying the divergence theorem for cell
have a zero-derivative boundary condition at ρ̂ = 0. The
                                                                 i yields:
Ti , Te , ne equations have fixed boundary conditions at
ρ̂ = 1, which are user-defined. The ψ equation has a Neu-          ∂
mann (derivative) boundary condition at ρ̂ = 1, which                 (Vi xi ) + (Γi+1/2 · Ai+1/2 − Γi−1/2 · Ai−1/2 ) = Vi Si ,
                                                                   ∂t
sets the total plasma current through the relation:                                                                       (11)
                                                                  where: xi is the cell-averaged value of x in cell i. Vi
                      ∂ψ g2 g3 R0 J
               Ip =                                        (9)   is the volume of cell i. Γi+1/2 is the flux at face i + 1/2.
                      ∂ρ ρ 16π 4 µ0 LCF S                        Ai+1/2 is the area of face i + 1/2. Si is the cell-averaged
                                                                 source term in cell i.
  See Ref. [23] for a more comprehensive summary and
                                                                    Restricting to 1D, the face areas are a constant arbi-
derivation of the governing equations and associated ge-
                                                                 trary A, and the volumes Vi = dρ̂i A. The area cancels
ometric quantities. See Appendix A for a breakdown in
                                                                 out when dividing equation 11 by Vi . In 1D, the finite
how the Φ̇b term leads to additional convective and source
                                                                 volume method reduces to a special case of finite differ-
terms. Future work can extend the governing equations
                                                                 ences:
to include momentum transport, and multiple ion species
including impurities. Details of the physics models un-                         ∂          1
derlying the PDE coefficients is provided in section III.                          (xi ) + (Γi+1/2 − Γi−1/2 ) = Si ,                      (12)
                                                                                ∂t        dρ̂
                                                                 In general, the fluxes in TORAX are decomposed as
           B.   Spatial discretization scheme
                                                                                                         ∂x
                                                                                           Γ = −D             +Vx                         (13)
   TORAX employs a finite volume method (FVM) to                                                         ∂ ρ̂
discretize the governing PDEs in space [24]. The TORAX           where D is a diffusion coefficient and V now denotes a
JAX 1D FVM package is significantly influenced by                convection coefficient, leading to:
FiPy [25]. The 1D spatial domain, 0 ≤ ρ̂ ≤ 1, is di-
vided into a uniform grid of N cells, each with a width                                xi+1 − xi
                                                                      Γi+1/2 = −Di+1/2           + Vi+1/2 xi+1/2
of dρ̂ = 1/N . The cell centers are denoted by ρ̂i , where                                dρ̂
0 = 1, 2, ..., N − 1, and the N + 1 cell faces are located at                                                                             (14)
                                                                                       xi − xi−1
ρ̂i±1/2 . Both ρ̂ = 0 and ρ̂ = 1 are on the face grid.                Γi−1/2 = −Di−1/2           + Vi−1/2 xi−1/2
                                                                                          dρ̂
TORAX is currently restricted to a uniformly spaced
grid, with generalization to a non-uniform grid left for         The diffusion and convection coefficients are thus calcu-
future development. See figure 2 for an illustration of          lated on the face grid. The value of x on the face grid
the spatial grid.                                                is approximated by implementing a power-law scheme
   The FVM approach involves integrating each PDE over           for Péclet weighting, which smoothly transitions between
a control volume (in this case, a cell) and applying the         central differencing and upwinding, as follows:
divergence theorem to convert volume integrals to surface
integrals. This leads to a system of algebraic equations                    xi+1/2 = αi+1/2 xi + (1 − αi+1/2 )xi+1
                                                                                                                                          (15)
for the cell-averaged values of the plasma profiles.                        xi−1/2 = αi−1/2 xi + (1 − αi−1/2 )xi−1

## Page 4

4

where the α weighting factor depends on the Péclet num-                                 1.    Theta method
ber, defined as:
                                                                       The theta method is a weighted average between the
                                   V dρ̂
                              Pe =                           (16)   explicit and implicit Euler methods. For a generic ODE
                                    D                               of the form:
where V is convection and D is diffusion. The power-law                                       dx
scheme is as follows:                                                                            = F (x, t)                 (18)
                                                                                              dt
         P e−1
           Pe                if P e > 10,                          where x is the state vector, the theta method approxi-
         (P e−1)+(1−P e/10)5 if 0 < P e < 10,
        
        
                    Pe                                              mates the solution at time t + ∆t as:
    α = (1+P e/10)   5
                       −1
                                                   (17)
        
                P e           if − 10 < P e < 0,                                                                    
                                                                     xt+∆t −xt = ∆t θF (xt+∆t , t+∆t)+(1−θ)F (xt , t) (19)
        
        
         1
          −Pe                 if P e < −10.
                                                                      where θ is a user-selected weighting parameter in the
The Péclet number quantifies the relative strength of              range [0, 1]. Different values of θ correspond to well-
convection and diffusion. If the Péclet number is small            known solution methods: explicit Euler (θ = 0), Crank-
and diffusion dominates, then the weighting scheme con-             Nicolson (θ = 0.5), and implicit Euler (θ = 1), which is
verges to central differencing. If the absolute value of the        unconditionally stable.
Péclet number is large, and convection dominates, then
the scheme converges to upwinding. See figure 3 for an
illustration of the α weighting factor dependence on the                         2.   TORAX equation composition
Péclet number in the power-law scheme.
                                                                      Upon inspection of the TORAX governing equations
   1.0
                        dependence on Péclet Number                 1-4, we generalize equation 19 and write the TORAX
                                                                    state evolution equation:
   0.8
                                                                      T̃(xt+∆t , ut+∆t ) ⊙ xt+∆t − T̃(xt , ut ) ⊙ xt =
                                                                                                                      
   0.6                                                                ∆t θ C̄(xt+∆t , ut+∆t )xt+∆t + c(xt+∆t , ut+∆t )      (20)
                                                                                                                  
                                                                           + (1 − θ) C̄(xt , ut )xt + c(xt , ut )
   0.4
                                                                    Starting from an initial condition x0 , equation 20 solves
   0.2                                                              for xt+∆t at each timestep. xt is the evolving state vec-
                                                                    tor at time t, including all variables being solved by the
   0.0                                                              system, and is of length #N , where # is the number of
         20   15         10     5     0      5     10   15   20     solved variables. For example, consider a simulation with
                              Péclet Number (Pe)
                                                                    a gridsize of 25 solving ion heat transport, electron heat
                                                                    transport, and current diffusion. Then N = 25, # = 3,
FIG. 3. α weighting factor dependence on the Péclet number in      and xt is comprised of Ti , Te , and ψ, each with its own
the power-law scheme, as according to equation 17.                  set of N values, making a total vector length of 75.
                                                                       ut corresponds to all known input parameters at time
   Boundary conditions are taken into account by in-                t. This includes boundary conditions, prescribed profiles
troducing ghost cells xN and x−1 whose values are de-               (e.g. ne in the example above), and input parameters
termined by assuming linear extrapolation through the               such as heating powers or locations.
edge cells and the face boundary conditions (for Dirich-               T̃ is the transient term (following FiPy nomenclature),
let boundary conditions), or by directly satisfying the             where ⊙ signifies element-wise multiplication. For exam-
derivative (Neumann) boundary conditions. These ghost               ple, for the Te equation, T̃ = ne , which makes the system
cells are substituted into equation 15 for the edge values.         nonlinear if ne itself is an evolving variable.
   Equations (14,15,17), when combined, define the ele-                C̄(xt , ut ) and C̄(xt+∆t , ut+∆t ) are the discretization
ments of the discretization matrix and boundary condi-              matrices, of size #N × #N . In general, depending on
tion vectors for the PDE diffusion term.                            the physics models used, C̄ depends on state variables x,
                                                                    for example through state-variable dependencies of trans-
                                                                    port coefficients χ, D, V , plasma conductivity, and ion-
                   C.    Solver implementation                      electron heat exchange, making the system nonlinear due
                                                                    to the xt+∆t dependence. c is a vector, containing source
   TORAX time integration is based on the theta                     terms and boundary condition terms.
method, a widely used approach for time discretization                 TORAX provides three solver options for solving equa-
of PDEs.                                                            tion 20, summarized next.

## Page 5

5

                      3.   Linear solver                          Solver robustness is obtained with a combination of
                                                                δx line search and ∆t backtracking. δx line search re-
   This solver addresses the nonlinearity of equation 20        duces the step size within a given Newton iteration step,
with fixed-point iteration, also known as the predictor-        while ∆t backtracking reduces the overall time step and
corrector method. For K iterations (user-configurable),         restarts the entire Newton-Raphson solver for the present
an approximation for xt+∆t is obtained by solving the           timestep, as follows:
following equation iteratively with k = 1, 2, .., K:
                                                                   • If a Newton step leads to an increasing residual,
  T̃(xk−1                k                                           i.e. R(xk+1           k              k+1
                                                                               t+∆t ) > R(xt+∆t ), or if xt+∆t is unphysi-
       t+∆t , ut+∆t ) ⊙ xt+∆t − T̃(xt , ut ) ⊙ xt =
                                                                     cal, e.g. negative temperature, then δx is reduced
  ∆t θ C̄(xk−1               k           k−1
                                                    
              t+∆t , ut+∆t )xt+∆t + c(xt+∆t , ut+∆t )
                                                         (21)        by a user-configurable factor, and the line-search
        + (1 − θ) C̄(xt , ut )xt + c(xt , ut )
                                                                   checks are repeated. The total accumulative re-
                                                                     duction factor in a Newton step is denoted τ .
and where x0t+∆t = xt .
                                                                   • If during the line-search phase, τ becomes too low,
   By replacing xt+∆t with xk−1t+∆t within the coefficients          as determined by a user-configurable variable, then
T̃, C̄ and c, these coefficients become known at every               the solve is abandoned and ∆t backtracking is in-
iteration step, making equation 21 a linear system of                voked. A new solve attempt is made at a reduced
equations. xkt+∆t can then be solved using standard lin-             ∆t, reduced by a user-configurable factor, which
ear algebra methods implemented in JAX.                              results in a less nonlinear system.
   To further enhance the stability of the linear solver,
particularly in the presence of stiff transport coefficients      For the initial guess x0t+∆t , two options are available.
(e.g., when using the QLKNN turbulent transport model,          The user can start from xt , or use the result of the
see section III), the Pereverzev-Corrigan method [26] is        predictor-corrector linear solver as a warm-start.
implemented as an option. This method adds a large
(user-configurable) artificial diffusion term to the trans-
port equations, balanced by a large inward convection                              5.   Optimizer solver
term such that zero extra transport is added at time t.
These terms stabilize the solution, at the cost of accuracy        An alternative nonlinear solver using the JAX-
over short transient phenomena, demanding care in the           compatible jaxopt library [27] is also available. This
choice of ∆t and the value of the artificial diffusion term.    method recasts the residual of equation 20 as a loss func-
                                                                tion, which is minimized using an iterative optimization
                                                                algorithm. Similar to the Newton-Raphson solver, adap-
                 4.   Newton-Raphson solver                     tive timestepping is implemented, where the timestep is
                                                                reduced if the loss remains above a tolerance at exit.
  This solver solves the nonlinear equation 20, using           While offering flexibility with different optimization al-
a gradient-based iterative Newton-Raphson root-finding          gorithms, this option is relatively untested for TORAX
method for finding the value of xt+∆t that renders the          to date.
residual vector zero:

                                                                              6.   Timestep (∆t) calculation
            R(xt+∆t , xt , ut+∆t , ut , θ, ∆t) = 0       (22)
                                                                  TORAX provides two methods for calculating the
where R is the LHS-RHS of equation 20.
                                                                timestep ∆t, as follows.
   Starting from an initial guess xt+∆t = x0t+∆t , the
Newton-Raphson method linearizes equation 22 about                 • Fixed ∆t: This method uses a user-configurable
iteration xkt+∆t and solves the linear system for a step             constant timestep throughout the simulation. If
δx:                                                                  a nonlinear solver is employed, and adaptive
                                                                     timestepping is enabled, then in practice, some
                J̄(xkt+∆t )δx = −R(xkt+∆t )              (23)
                                                                     steps may have a lower ∆t following backtracking.
where J̄ is the Jacobian of R with respect to xt+∆t .              • Adaptive ∆t: This method adapts ∆t based
Crucially, JAX automatically calculates J̄ using auto-               on the maximum heat conductivity χmax =
differentiation.                                                     max(χi , χe ). ∆t is a multiple of a base timestep
   With δx = xk+1        k       k+1
                 t+∆t − xt+∆t , xt+∆t is solved using stan-          inspired by the explicit stability limit for parabolic
dard linear algebra methods implemented in JAX such                  PDEs:
as LU decomposition. This process iterates until the
residual falls below a user-configurable tolerance ε, i.e:                                      (dρ̂)2
∥R(xk+1                                                                              ∆tbase =                         (24)
      t+∆t )∥2 < ε, where ∥ · ∥2 is the vector two-norm.                                        2χmax

## Page 6

6

     where ∆t = cdt     mult ∆tbase .  cdt
                                        mult is a user-          B.   Plasma composition, initial and prescribed
     configurable prefactor. In practice, cdtmult can be
                                                                                  conditions
     significantly larger than unity for implicit solution
     methods.                                                    Presently, TORAX only accommodates a single main
                                                              ion species, configured with its atomic mass number (Ai )
The adaptive timestep method protects against travers-        and charge state (Zi ). The plasma effective charge,
ing through fast transients in the simulation, by enforcing   Zeff , is assumed to be radially flat and is also user-
∆t ∝ 1/χ.                                                     configurable. A single impurity with charge state Zimp is
                                                              specified to accommodate Zeff > 1. The main ion density
                                                              dilution is then calculated as follows:
    III.   IMPLEMENTED PHYSICS MODELS
                                                                           ni = (Zimp − Zeff )/(Zimp − 1)ne             (27)
  TORAX provides a modular framework for incorpo-
rating various physics models. This section summarizes        Initial conditions for the evolving profiles Ti , Te , ne , and
the initially implemented models for geometry, transport,     ψ are user-configurable. For Ti,e , both the initial core
sources, and neoclassical physics. Extended physics fea-      (r = 0) value and the boundary condition at ρ̂ = 1 are
tures are a focus of the short-term development roadmap.      provided. Initial Ti,e profiles are then a linear interpola-
Specific plans are summarized following each subsection.      tion between these values.
                                                                 For ne , the user specifies a line-averaged density, in
                                                              either absolute units or scaled to the Greenwald density
                                                                         I
                A.     Magnetic geometry                      nGW = πap2 [1020 m−3 ], and the initial peaking factor.
                                                              The initial ne profile, including the edge boundary condi-
   TORAX presently supports two geometry models for           tion, is then a linear function scaled to match the desired
determining the metric coefficients and flux surface aver-    line-averaged density and peaking.
aged geometry variables required for the transport equa-         If any of the Ti,e , ne equations are set to be non-
tions.                                                        evolving (i.e., not evolved by the PDE stepper), then
                                                              time-dependent prescribed profiles are user-configurable.
   • CHEASE: This model utilizes equilibrium data                For the poloidal flux ψ(ρ̂), the user specifies if the ini-
     from the CHEASE fixed boundary Grad-Shafranov            tial condition is based on a prescribed current profile,
     equilibrium code [28]. Users provide a CHEASE            jtor = j0 (1 − ρ̂2 )ν (with j0 scaled to match Ip , and ν is
     output file, and TORAX extracts the relevant geo-        user-configurable), or from the ψ provided in a CHEASE
     metric quantities.                                       geometry file. The prescribed current profile option is
                                                              always used for the circular geometry. The total current
   • Circular: For testing and demonstration pur-             Ip can be user-configured or determined by the CHEASE
     poses, TORAX includes a simplified circular geom-        geometry file. In the latter case, the ψ provided by
     etry model. This model assumes a circular plasma         CHEASE can still be used, but is scaled by the ratio
     cross-section and corrects for elongation to approx-     of the desired Ip and the CHEASE Ip .
     imate the metric coefficients.                              In the development roadmap, more flexible initial con-
Using ψ and the magnetic geometry terms, the toroidal         dition setting is planned, such as from a wider variety of
current density is calculated as follows:                     formulas, from arbitrary arrays, or from arbitrary times
                                                              from existing TORAX output files.
                      R02 ∂
                                            
                                  g2 g3 J ∂ψ
             jtor =                              (25)
                     8π 3 µ0 ∂V      ρ ∂ρ
                                                                                C.   Transport models
where V is the volume enclosed by a flux surface.
  The safety factor q, a measure of magnetic field line          Turbulent transport determines the values of the trans-
pitch, is calculated as follows:                              port coefficients (χi , χe , De , Ve ) in equations (1-3), and
                                                              is a key ingredient in core transport simulations. Theory-
                                           −1
                                                              based turbulent transport models provide the largest
                                  
                                      ∂ψ
                     q = 2πB0 ρ                       (26)    source of nonlinearity in the PDE system. TORAX cur-
                                      ∂ρ
                                                              rently offers three transport models:
With q(ρ = 0) = µ0 jtot2B
                        (ρ=0)R0 .
                          0
                                                                  • Constant: This simple model sets all transport
   To enable simulations of tokamak scenarios with dy-              coefficients to constant, user-configurable values.
namic equilibra, the TORAX roadmap includes incorpo-                While not physically realistic, it can be useful for
rating time-dependent geometry, e.g. by incorporating               testing purposes.
multiple equilibrium files and interpolating the geometry
variables at the times required by the solver. Generaliza-        • CGM: The critical gradient model (CGM) is a sim-
tion to geometry data beyond CHEASE is also planned.                ple theory-based model, capturing the basic feature

## Page 7

7

     of tokamak turbulent transport, critical tempera-            rates, an issue which can arise with stiff transport coeffi-
     ture gradient transport thresholds [29]. The model           cients such as from QLKNN. Furthermore, for all trans-
     is a simple way to introduce transport coefficient           port models, the user can set inner (towards the center)
     nonlinearity, and is mainly used for testing pur-            and/or outer (towards the edge) radial zones where the
     poses.                                                       transport coefficients are prescribed to fixed values, over-
        (                                                         writing the transport model outputs. This is useful, for
          χGB C( LRT i − LTRi,crit )α if LRT i ≥ LTRi,crit        example, to model the L-mode edge where QLKNN10D is
  χi =                                                     (28)   not validated, or residual transport in the inner core area
          χmin                        if LRT i < LTRi,crit
                                                                  due to MHD (e.g. sawteeth) or slab or electromagnetic
     with the GyroBohm scaling factor                             modes which QLKNN10D cannot capture [34].
                                                                     The edge-transport-barrier, or pedestal, is a narrow
                       (Ai mp )1/2 (Ti kB )3/2                    region near the LCFS where turbulence is suppressed at
              χGB =                                       (29)    sufficiently high input power, known as H-mode [35]. See
                         (eB0 )2     Rmaj
                                                                  figure 4 for an illustration. The pedestal effect can be
     and the Guo-Romanelli ion-temperature-gradient               mimicked in TORAX through an adaptive source term
     (ITG) mode critical gradient formula [30]                    which sets a desired value (pedestal height) of Te , Ti and
                                                                  ne , at a user-configurable location (pedestal width).
                         4
         R/LT i,crit =     (1 + Ti /Te )(1 + 2|ŝ|/q)     (30)
                         3
                                                                                          2.5
                                                                                                              Tokamak Pedestal Profile
                                                                                                   L-mode profile
     where χmin is a user-configurable minimum allowed                                             H-mode profile
                    Ti
     χ, LT i ≡ − ∇T      is the ion temperature gradient                                  2.0




                                                                  Plasma Pressure [a.u]
                       i
     length, Ai is the main ion atomic mass number,
     mp the proton mass, e the electron charge, B0 the                                    1.5
     magnetic field on axis, and Rmaj the major radius.                                                                                        Pedestal
                                                                                                                                                 top
     The stiffness factor C and the exponent α are user-                                  1.0
     configurable model parameters.
     Regarding additional transport coefficient outputs,                                  0.5
     the electron heat conductivity, χe , and particle dif-
     fusivity, De , are scaled to χi using user-configurable                              0.0
     model parameters. The particle convection veloc-                                        0.0        0.2         0.4      0.6         0.8              1.0
     ity, Ve , is user-defined.
   • QLKNN: This is a ML-surrogate model trained                  FIG. 4. Pedagogical illustration of a tokamak low confinement
     on a large dataset of the QuaLiKiz quasilinear               mode (L-mode) and high confinement mode (H-mode), with the
     gyrokinetic code [31, 32]. Specifically, TORAX               latter characterised by an edge transport barrier with reduced
     presently employs the QLKNN-hyper-10D model                  transport, leading to locally high pressure gradients dubbed the
                                                                  ”pedestal”.
     (QLKNN10D) [14], which features a 10D input
     hypercube and separate NNs for ion-temperature-
     gradient (ITG), trapped-electron-mode (TEM),                    In the TORAX roadmap, coupling to additional trans-
     and electron-temperature-gradient (ETG) mode                 port models is envisaged, including semi-empirical mod-
     turbulent fluxes. The NNs take as input local                els such as Bohm/gyroBohm and H-mode confinement
     plasma parameters, such as normalized gradients of           scaling law adaptive models, as well as more ML-
     temperature and density, temperature ratios, safety          surrogates of theory-based models, both for core turbu-
     factor, magnetic shear, Zef f , and normalized colli-        lence and pedestal predictions. A more physically consis-
     sionality, and outputs turbulent fluxes for ion and          tent approach for setting up the pedestal will be imple-
     electron heat and particle transport. The QLKNN              mented by incorporating adaptive transport coefficients
     model is significantly faster than direct gyrokinetic        in the pedestal region, as opposed to an adaptive local
     simulations, enabling fast and accurate simulation           source/sink term.
     within its range of validity. The ability to seam-
     lessly couple ML-surrogate models is a key TORAX
                                                                                                        D.     Neoclassical physics
     feature. TORAX depends only on the open source
     weights and biases of the QLKNN model, and in-
     cludes dedicated JAX inference code written with                TORAX employs the Sauter model [36] to calculate
     the Flax library [33].                                       the bootstrap current density, jbs , and the neoclassical
                                                                  conductivity, σ|| , used in the current diffusion equation
   For all transport models, optional spatial smoothing           (Eq. 4). The Sauter model is a widely-used analytical
of the transport coefficients using a Gaussian convolu-           formulation that provides a relatively fast and differen-
tion kernel is implemented, to improve solver convergence         tiable approximation for these neoclassical quantities.

## Page 8

8

  Future work can incorporate more recent neoclassical       where ϵ0 is the permittivity of free space, me is the elec-
physics parameterizations [37], and also set neoclassical    tron mass, e is the elementary charge, and ln Λei is the
transport coefficients themselves. This can be of impor-     Coulomb logarithm for electron-ion collisions given by:
tance for ion heat transport in the inner core. When                                        ne     
extending TORAX to include impurity transport, incor-            ln Λei = 15.2 − 0.5 ln               + ln(Te ).   (33)
porating fast analytical neoclassical models for heavy im-                                1020 m−3
purity transport will be of great importance [38, 39].       Qei is added to the electron heat sources, meaning that
                                                             positive Qei with Ti > Te heats the electrons. Conversely,
                                                             −Qei is added to the ion heat sources.
                        E.   Sources

  The source terms in the governing equations 1-4 are                             2.   Fusion power
comprised of a summation of individual source/sink
terms. Each of these terms can be configured to be either:     TORAX optionally calculates the fusion power density
   • Implicit: Where needed in the theta-method, the         assuming a 50-50 deuterium-tritium (D-T) fuel mixture
     source term is calculated based on the current guess    using the Bosch-Hale parameterization [40] for the D-T
     for the state at t + ∆t.                                fusion reactivity ⟨σv⟩:

   • Explicit: The source term is always calculated                                          1
                                                                                Pf us = Ef us n2i ⟨σv⟩             (34)
     based on the state of the system at the beginning of                                    4
     the timestep, even if the solver θ > 0. This makes
                                                             where Ef us = 17.6 MeV is the energy released per fusion
     the PDE system less nonlinear, avoids the incor-
                                                             reaction, ni is the ion density, and ⟨σv⟩ is given by:
     poration of the source in the residual Jacobian if
     solving with Newton-Raphson, and leads to a sin-                                 s
     gle source calculation per timestep.                                                   ξ
                                                                          ⟨σv⟩ = C1 θ             exp(−3ξ)          (35)
                                                                                        mr c2 Ti3
Explicit treatment is less accurate, but can be justified
and computationally beneficial for sources with complex      with
but slow-evolving physics. Furthermore, explicit source
calculations do not need to be JAX-compatible, since ex-                                      Ti
                                                                           θ=        Ti (C2 +Ti (C4 +Ti C6 ))
                                                                                                                   (36)
plicit sources are an input into the PDE stepper, and do                        1 − 1+T  i (C3 +Ti (C5 +Ti C7 ))
not require JIT compilation (see section IV). Conversely,
implicit treatment can be important for accurately re-       and
solving the impact of fast-evolving source terms.                                                 1/3
                                                                                              2
                                                                                         
   All sources can optionally be set to zero, prescribed                                     BG
                                                                                    ξ=                             (37)
with non-physics-based formulas (currently Gaussian or                                       4θ
exponential) with user-configurable time-dependent pa-
rameters like amplitude, width, and location, or calcu-      where Ti is the ion temperature in keV, mr c2 is the re-
lated with a dedicated physics-based model. Not all          duced mass of the D-T pair. The values of mr c2 , the
sources currently have a model implementation. How-          Gamov constant BG , and the constants C1 through C7
ever, the code modular structure facilitates easy coupling   are provided in the Bosch-Hale paper.
of additional source models in future work. Specifics of        TORAX partitions the fusion power between ions and
source models currently implemented in TORAX follow:         electrons using the parameterized alpha particle slowing
                                                             down model of Mikkelsen [41], which neglects the slowing
                                                             down time itself.
              1.    Ion-electron heat exchange

   The collisional heat exchange power density is calcu-                          3.   Ohmic power
lated as
                           1.5ne (Ti − Te )                    The Ohmic power density, Pohm , arising from resistive
                   Qei =                    ,        (31)    dissipation of the plasma current, is calculated as:
                              Ai mp τe
                                                                                             jtor ∂ψ
where Ai is the atomic mass number of the main ion                              Pohm =                             (38)
species, mp is the proton mass, and τe is the electron                                     2πRmaj ∂t
collision time, given by:
                                                             where jtor is the toroidal current density, and Rmaj is the
                                                             major radius. The loop voltage ∂ψ  ∂t is calculated accord-
                                 1/2
                    12π 3/2 ϵ20 me (kB Te )3/2               ing to (Eq. 4). Pohm is then included as a source term in
             τe =                              ,     (32)    the electron heat transport equation.
                           ne e4 ln Λei

## Page 9

9

         4.   Auxiliary Heating and Current Drive                         A.   Code Structure and Modularity

   While auxiliary heating such as neutral beam injection        The main components of TORAX are organized into
(NBI), ion cyclotron resonance heating (ICRH), etc, and        distinct modules:
their associated non-inductive current drives, can all be            • Geometry: Handles the representation and ma-
prescribed with formulas, presently no dedicated physics               nipulation of tokamak geometry, including loading
models are available within TORAX. Future work en-                     equilibrium data from external files and calculat-
visages incorporating more sophisticated physics-based                 ing geometric quantities required for the transport
models or ML-surrogate models, enhancing the fidelity                  equations.
of the simulation. For explicit sources, these can also
come from external codes (not necessarily JAX compat-                • Transport Models: Implements different transport
ible) coupled to TORAX in larger workflows.                            models for calculating turbulent transport coeffi-
   Presently, a built-in non-physics-based Gaussian for-               cients.
mulation of a generic ion and electron heat source is avail-         • Sources: Defines and manages the various sources
able in TORAX, with user configurable location, Gaus-                  and sinks driving the evolution of plasma profiles.
sian width, and fractional heating of ions and electrons.
                                                                     • Steppers: Provides numerical solvers for advancing
                                                                       the system of equations in time.

                   5.    Particle Sources                            • Time Step Calculators: Determines the appropri-
                                                                       ate time step for each iteration of the solver.
   Similar to auxiliary heating and current drive, parti-            • State: Defines data structures for representing the
cle sources can also be configured using either prescribed             evolving plasma state, and output data structures
formulas. Presently, TORAX provides three built-in                     representing physics and numerics outputs over the
formula-based particle sources for the ne equation:                    simulation time, such as transport coefficients, core
                                                                       profiles, sources, and stepper numerics.
   • Gas Puff: An exponential function with config-               The modules include constructor methods and class
     urable parameters models the ionization of neutral        definitions for Python classes corresponding to simula-
     gas injected from the plasma edge.                        tion physical or numerical components such as Geometry,
                                                               TransportModel, Stepper, SourceProfiles, which are passed
   • Pellet Injection: A Gaussian function approxi-            throughout the code. Specific models or solvers are child
     mates the deposition of particles from pellets in-        classes of these objects. For example, a specific turbulent
     jected into the plasma core. The time-dependent           transport model is a child class of TransportModel with
     configuration parameter feature allows either a con-      a concrete implementation of the call method, ensuring
     tinuous approximation or discrete pellets to be           a unified API and shared methods such as the Gaussian
     modelled.                                                 smoothing kernel. This aids extensions to new models.
                                                                  A Sim class, within the sim module, holds all compo-
   • Neutral Beam Injection (NBI): A Gaussian                  nents of the simulation and provides a method that runs
     function models the ionization of neutral particles       the simulation macro time loop and associated glue code.
     injected by a neutral beam.                               This module is used by the standalone TORAX driver,
                                                               or can be imported by external workflows to incorporate
Future work envisages coupling physics-based models
                                                               TORAX into wider simulation frameworks. See Algo-
and/or ML-surrogates.
                                                               rithm 1 for an overview of the main simulation loop.

                                                               Algorithm       1    TORAX           simulation      procedure
                        6.   Radiation                         (‘sim.run simulation‘)
                                                                1: t ← tinitial                     ▷ Initialize simulation time
   Currently, TORAX does not include dedicated models           2: Initialize geometry, core profiles, core sources
e.g. for cyclotron radiation, Bremsstrahlung, recombina-        3: while t < tf inal do
tion, or line radiation are yet coupled to TORAX. This          4:     Calculate all explicit source profiles
is left for future work.                                        5:     ∆t ← TimeStepCalculator.next dt(...)          ▷ Calculate
                                                                   timestep
                                                                6:     Interpolate all prescribed quantities at t + ∆t
                                                                7:     xt+∆t ← SimulationStepFn(xt , ut , ut+∆t , ∆t, ...)  ▷
          IV.   SOFTWARE DESIGN AND                                Advance state by one timestep
                 IMPLEMENTATION                                 8:     t ← t + ∆t                   ▷ Update simulation time
                                                                9:     torax outputs.append(sim state)      ▷ Append state to
  The TORAX codebase is designed with modularity in                history for output
                                                               10: end while
mind, facilitating extension and maintenance.

## Page 10

10

   In the abstraction above for the SimulationStepFn                C.    JAX JIT compilation and performance
call, u contains the source runtime parameters, ex-
plicit sources (for ut ), geometry, prescribed profiles, and      TORAX uses JAX’s just-in-time (JIT) compilation ca-
boundary conditions, whereas x is the evolving state vari-     pabilities to achieve fast simulation runtimes. JIT compi-
ables. SimulationStepFn also contains the callables for the    lation transforms Python functions into optimized XLA
PDE stepper, the transport model, and associated run-          (Accelerated Linear Algebra) code, enabling efficient ex-
time parameters.                                               ecution on CPUs, GPUs, and TPUs. The first call to a
                                                               JIT-compiled function triggers a tracing and compilation
                                                               process, which adds to the total simulation computation
                   B.    Simulation I/O                        time. Subsequent calls do not recompile, and execute the
                                                               optimized XLA code, bypassing the Python interpreter
            1.   Simulation input configuration                and achieving significant speedups. Compiled functions
                                                               are cached in memory and can be used in subsequent
  Users specify simulation parameters, such as bound-          TORAX simulation calls as long as the process is con-
ary conditions, initial conditions, heating powers, and        tinued, even with new configs, as long as no static pa-
solver settings, by providing a Python nested dictionary.      rameters are modified. For new processes, recompilation
The config dictionary provides constructor arguments for       is necessary. Implementing the JAX persistent on-disk
constructing the various simulation objects, as well as        compilation cache in TORAX is currently under devel-
their runtime parameters, and ultimately the TORAX             opment. JIT compilation can be disabled in TORAX by
Sim class. For testing, interactive experimentation, and       an environment variable, aiding with interactive debug-
custom workflows, it is also possible to circumvent the        ging.
config dictionary and construct the Sim class manually.           Only the computationally intensive components of a
  TORAX supports time-dependent simulation inputs,             TORAX simulation are compiled. This includes the
enabling the modeling of dynamic tokamak scenarios.            source models, geometry calculations, neoclassical mod-
Users can define time series for various parameters on the     els, turbulent transport models, matrix manipulations,
config level, such as for plasma current, heating power,       and the linear algebra solver. For the Newton-Raphson
boundary conditions. TORAX implements either piece-            solver, the PDE residual function and its Jacobian are
wise linear or stepwise interpolation schemes to handle        compiled. Crucially, the control flow logic of the itera-
these time-dependent inputs, as per user configuration         tive solver is not compiled, to avoid compilation ineffi-
per input.                                                     ciencies, particularly with CPU. This design choice has
                                                               advantages and disadvantages:

            2.   Dynamic vs. Static Parameters                    • Advantages:
                                                                         ◦ Significant compilation speedup (up to factor
   TORAX differentiates between dynamic and static pa-                     10) on CPU.
rameters, affecting the JIT compilation behavior (see sec-
                                                                         ◦ All control flow and glue code can be pro-
tion IV C). Dynamic parameters can be modified be-
                                                                           grammed in standard Python, which has less
tween simulation runs without triggering recompilation,
                                                                           constraints. It makes it easier to handle input
while static parameters define the fundamental structure
                                                                           and output structures, plotting, logging, and
of the simulation, and require recompilation if changed.
                                                                           coupling external non-JAX models (e.g. as
These include the list of evolving variables, the grid size,
                                                                           explicit sources, or geometry) to the TORAX
the stepper functions, and transport models.
                                                                           solver.
                                                                  • Disadvantages:
                  3.    Simulation outputs
                                                                         ◦ End-to-end differentiation of a TORAX sim-
   The outputs of the run method of the Sim class are                      ulation, e.g. taking the derivative of the fi-
dataclasses analogous to IMAS Interface Data Struc-                        nal output state with respect to any input
tures (IDSs), such as core profiles, core sources, and                     parameter, is not possible in a single step.
core transport, containing a time history of all associ-                   However, the issue is mitigated by the PDE
ated TORAX variables. In the native TORAX simula-                          residual Jacobian being compiled and differen-
tion driver, following the completion of the macro time                    tiable, making end-to-end differentiation pos-
loop, these variables are flattened, converted to an xar-                  sible via Forward Sensitivity Analysis. See
ray Dataset object [42], and saved to disk as a netCDF                     section IV C 2.
file at a user-defined path. A basic visualization module                ◦ Developers need to be aware of the boundaries
is in place, to browse salient simulation outputs with a                   between elements in the codebase that need to
time-slider, including comparisons between different sim-                  be JAX compatible, and which are not, adding
ulations simultaneously.                                                   developer overhead.

## Page 11

11

                                                         1.     Computational time for example simulation                                                                                                     2.   End-to-end differentiation

   We present a brief summary of simulation compilation                                                                                                                                           While the TORAX code design does not permit end-to-
and runtime performance, with different solver settings.                                                                                                                                       end direct differentiation, having a differentiable residual
All runs are based on the iterhybrid rampup.py configura-                                                                                                                                      enables the application of the Forward Sensitivity Analy-
tion file in the TORAX examples folder. This run evolves                                                                                                                                       sis Equation [23, 43], to obtain the sensitivity of the state
80 seconds of ITER rampup (time-dependent Ip ), with                                                                                                                                           to any input variable. This information can then be used
the QLKNN10D transport model, a gridsize of N = 25,                                                                                                                                            for gradient-based optimization methods [8].
and simulates ion and electron heat transport, particle                                                                                                                                           To illustrate this, let us parameterize part of the input
transport, and current diffusion. A fixed ∆t = 2s is                                                                                                                                           vector u with a parameter p. For example, a parameter-
used. We compare performance when using the Newton-                                                                                                                                            ization of the ECRH power amplitude time trace. Fol-
Raphson nonlinear solver, predictor-corrector with 1 cor-                                                                                                                                      lowing the application of the iterative solver, we obtain
rector step, and predictor-corrector with 10 corrector                                                                                                                                         a state xt+∆t which is a solution of the residual:
steps. Simulations were performed on a single compute
node equipped with a 48-core AMD EPYC 7B13 proces-
sor.                                                                                                                                                                                                          R(xt+∆t , xt , ut+∆t , ut ) = 0          (39)

                                                                                                                                                                                                 We now take the total derivative of the residual with
                TABLE I. TORAX Simulation Performance Comparison
                                                                                                                                                                                               respect to p, at timestep k.
                            Solver                         Compile [s]                                                                                         Runtime [s]
                            Newton-Raphson                 15.6                                                                                                22
                            Predictor-Corrector (1 step) 4.5                                                                                                   6.5                                     dRk     ∂Rk ∂xk+1
                                                                                                                                                                                                   0=      =
                            Predictor-Corrector (10 steps) 4.6                                                                                                 8                                        dp    ∂xk+1 ∂p
                                                                                                                                                                                                                                                       (40)
                                                                                                                                                                                                       ∂Rk ∂xk   ∂Rk ∂uk    ∂Rk ∂uk+1
                                                                                                                                                                                                     +         +         +
   Especially considering that compilation overhead is                                                                                                                                                 ∂xk ∂p    ∂uk ∂p    ∂uk+1 ∂p
mitigated by in-memory and persistent caching, these
runs demonstrate faster-than-realtime simulation capa-                                                                                                                                            We are interested in calculating ∂x∂pk+1
                                                                                                                                                                                                                                           , the sensitivity
bility. This is however not a general conclusion, since                                                                                                                                        of the state at time t + ∆t to arbitrary input parame-
resolving transient phenomena on faster timescales, if                                                                                                                                         ter. The key point, is that all the R derivatives can be
needed, would slow down the simulation.                                                                                                                                                        calculated by JAX in a generalized Jacobian, using auto-
   Figure 5 compares the three simulations. The 10-                                                                                                                                            differentiation. All u derivatives can also calculated with
step predictor-corrector version converges to the proper                                                                                                                                       JAX gradients.
nonlinear solution from Newton-Raphson, demonstrat-                                                                                                                                               Thus, starting from the initial condition ∂x ∂p , which is
                                                                                                                                                                                                                                                 0

ing that predictor-corrector can be a robust, fast solver                                                                                                                                      known, equation 40 is recursively solved until time k + 1.
option for use-cases where purely forward simulation is                                                                                                                                        This method is not yet implemented in TORAX, but is
required, without residual and sensitivity information.                                                                                                                                        on the short-term roadmap.




                                                                                                      Electron Temperature (Te) [keV]
                                                                                                                                        20                   Newton-Raphson




                        Ion Temperature (Ti) [keV]
                                                                                                                                                             Predictor-Corrector (1 step)
                                                     4                                                                                                       Predictor-Corrector (10 steps)
                                                                                                                                        15                                                          V.   VERIFICATION AGAINST RAPTOR
                                                     3
                                                                                                                                        10
                                                     2                                                                                                                                            To validate TORAX, we conducted benchmark simula-
                                                               Newton-Raphson                                                            5
                                                     1         Predictor-Corrector (1 step)                                                                                                    tions against the established RAPTOR code [8, 9], which
                                                               Predictor-Corrector (10 steps)
                                                                                                                                         0                                                     has itself been validated against other transport solvers
                                                         0.0    0.2 0.4 0.6 0.8                 1.0                                          0.0    0.2 0.4 0.6 0.8                      1.0
                                                                  Normalized Radius ( )                                                               Normalized Radius ( )                    [14, 44].
                                                                                                                                                                                                  The first comparison is for an ITER-like L-mode sce-




Electron Density (ne) [1020m 3]
                                                                                                                                                   Newton-Raphson
                                  0.20                                                                                                  15         Predictor-Corrector (1 step)                nario, with constant plasma current of Ip = 11.5 M A,


                                                                                                      Poloidal Flux ( ) [Wb]
                                                                                                                                                   Predictor-Corrector (10 steps)
                                                                                                                                        10
                                                                                                                                                                                               constant external power of Ptot = 50 M W equally
                                  0.15
                                                                                                                                                                                               split between ions and electrons, and using the default
                                  0.10                         Newton-Raphson
                                                                                                                                         5                                                     TORAX CHEASE ITER hybrid scenario equilibrium, as
                                                               Predictor-Corrector (1 step)                                                                                                    well as its ψ profile for the initial condition, scaled to
                                                               Predictor-Corrector (10 steps)                                            0
                                  0.05                                                                                                                                                         match our requested Ip . Ion and electron heat transport,
                                                         0.0    0.2 0.4 0.6 0.8                 1.0                                          0.0    0.2 0.4 0.6 0.8                      1.0
                                                                  Normalized Radius ( )                                                               Normalized Radius ( )                    particle transport, and current diffusion were all mod-
                                                                                                                                                                                               elled, for 10 seconds until stationary state for heat and
FIG. 5. Comparison of simulated Ti , Te , ne , and ψ profiles at                                                                                                                               particle transport, with ∆t = 0.05 s. The constant trans-
t = 10 s for the Newton-Raphson, Predictor-Corrector (1 step),                                                                                                                                 port model was used with χi /χe = 2, with inward con-
and Predictor-Corrector (10 steps) solvers, using the example iter-                                                                                                                            vection included for the particle transport, and a broad
hybrid rampup.py configuration.                                                                                                                                                                particle source. Fusion power, bootstrap current, Ohmic
                                                                                                                                                                                               power, and ion-electron heat exchange were all included

## Page 12

12

                                   Ti (t = 10s): NRMSD = 1.1%                                                   Te (t = 10s): NRMSD = 0.71%                                    ne, ni (t = 10s): NRMSD = 0.03%                                                                      (t = 10s): NRMSD = 0.41%




                                                                       Electron Temperature (Te) [keV]
                                                        RAPTOR                                           10                          RAPTOR                                                         RAPTOR ne                                                            60            RAPTOR
                             8                                                                                                                                             0.8




Ion Temperature (Ti) [keV]
                                                        TORAX                                                                        TORAX                                                          RAPTOR ni                                                                          TORAX




                                                                                                                                                                                                                                                Poloidal Flux ( ) [Wb]
                                                                                                          8                                                                                         TORAX ne                                                             50


                                                                                                                                                     Density [1020m 3]
                             6                                                                                                                                             0.7                      TORAX ni
                                                                                                                                                                                                                                                                         40
                                                                                                          6
                             4                                                                                                                                                                                                                                           30
                                                                                                          4                                                                0.6
                                                                                                                                                                                                                                                                         20
                             2                                                                            2                                                                                                                                                              10
                                                                                                                                                                           0.5
                             0                                                                            0                                                                                                                                                               0
                                 0.00 0.25 0.50 0.75 1.00                                                     0.00 0.25 0.50 0.75 1.00                                           0.00 0.25 0.50 0.75 1.00                                                                     0.00 0.25 0.50 0.75 1.00
                                     Normalized Radius ( )                                                        Normalized Radius ( )                                              Normalized Radius ( )                                                                        Normalized Radius ( )
                                   q (t = 10s): NRMSD = 0.70%                            Fusion and Ohmic power densities at t = 10s                                             Timetrace of average temperature                                                         Timetrace of average electron density




                                                                                                                                                                                                                    Average Electron Density [1020m 3]
                             5          RAPTOR                                          0.05                  RAPTOR Pfus, i                                              5.25                                                                           0.800                                      RAPTOR




                                                                                                                                              Average Temperature [keV]
                                        TORAX                                                                 RAPTOR Pfus, e                                                                                                                             0.775                                      TORAX
                                                                                        0.04                  TORAX Pfus, i                                               5.00


Safety Factor (q)
                             4


                                                                 Power [MW/m3]
                                                                                                              TORAX Pfus, e                                               4.75                                                                           0.750
                                                                                        0.03                  RAPTOR Pohm
                             3                                                                                TORAX Pohm                                                  4.50                                                                           0.725
                                                                                        0.02                                                                                                         RAPTOR Te                                           0.700
                             2                                                                                                                                            4.25                       RAPTOR Ti
                                                                                        0.01                                                                                                         TORAX Te                                            0.675
                                                                                                                                                                          4.00                       TORAX Ti
                             1                                                          0.00                                                                                                                                                             0.650
                                 0.00 0.25 0.50 0.75 1.00                                                     0.00 0.25 0.50 0.75 1.00                                           0.0    2.5 5.0 7.5 10.0                                                                      0.0     2.5 5.0 7.5 10.0
                                     Normalized Radius ( )                                                        Normalized Radius ( )                                                Simulation time [s]                                                                           Simulation time [s]

FIG. 6. Comparison of simulated profiles from TORAX and RAPTOR for an ITER L-mode scenario. The simulation includes ion and
electron heat transport, particle transport, and current diffusion, using the constant transport coefficient model. The top row compares
the ion and electron temperatures, electron density, and poloidal flux at the end of the simulation. The normalized root-mean-square
deviation (NRMSD) between the TORAX and RAPTOR profiles, interpolated onto the same grid, is indicated in the title of each subplot,
demonstrating excellent agreement between the two codes. The bottom row shows the safety factor (q-profile), and outputs from the
Ohmic and fusion power models, at the end of the simulation. Minor differences in fusion power are attributed to the different models
used for fractional power deposition to ions and electrons. The final panels in the bottom row show time traces of line-averaged electron
and ion temperatures, and electron density. The temperature profiles have a maximum transient deviation of ∼ 2.5%.



in the simulation. The Newton-Raphson solver was used                                                                                                                     300 seconds of plasma evolution with 3 phases: a 100
in TORAX. The TORAX configuration file is shown in                                                                                                                        second current rampup from 3 M A to 15 M A, a 100 sec-
table II.                                                                                                                                                                 ond flattop phase, and a 100 second current rampdown
   Figure 6 shows a comparison between the simulated                                                                                                                      back to 3 M A. 20 MW of pure electron heating was ap-
profiles from TORAX and RAPTOR. For quantitative                                                                                                                          plied, ramping up and down during the current ramps.
assessment of the agreement, we calculated the normal-                                                                                                                    During the flattop phase, the power was modulated for
ized root-mean-square deviation (NRMSD) for each pro-                                                                                                                     60 seconds, to trigger further dynamics. Plasma density
file at t = 10 s, interpolated onto the same grid, using                                                                                                                  was prescribed as flat, with a varying magnitude fixed
the formula:                                                                                                                                                              to a Greenwald fraction of 0.5. The simulation is shown
                                                                                                                                                                          in figure 7. RAPTOR and TORAX track the dynamics
                                          qP                                                                                                                              closely, with a NRMSD< 5% for both Te and Ti . The
                                                 N                             2                                                                                          energy confinement timescale is on the order of seconds,
                                                 i=1 (yi,T ORAX − yi,RAP T OR ) /N
NRMSD =                                               PN                           ×100%                                                                                  evident by the fast (on discharge timescale) relaxation
                                                         i=1 (yi,T ORAX )/N                                                                                               of the temperature profiles during the heating modula-
                                                      (41)                                                                                                                tion. A longer timescale temperature increase is evident
   where y represents the profile being compared (e.g., Ti ,                                                                                                              during flattop, which is the current diffusion timescale,
Te , ne ), and N is the number of radial grid points.                                                                                                                     leading to increased peaking of the Ohmic heating pro-
   The comparisons show excellent ∼ 1% agreement at                                                                                                                       file over time, and impacting the temperatures due to the
stationary state. Minor differences in fusion power at sta-                                                                                                               constant transport coefficients.
tionary state are due to the different models used for the
fractional power deposition to ions and electrons. There
is a maximum deviation of ∼ 2.5% between the temper-
ature profiles during the transient phase.                                                                                                                                    VI.       CONCLUSIONS AND FUTURE WORK
   A further comparison was made to verify time-
dependent inputs. A dynamic ITER L-mode scenario                                                                                                                            TORAX is a new open-source differentiable tokamak
was simulated, using constant transport coefficients.                                                                                                                     core transport simulator, offering significant advantages
Heat transport and current diffusion were modelled over                                                                                                                   for fast and accurate tokamak scenario modeling, pulse

## Page 13

13

                                           Timetrace of average Te: NRMSD = 4.01%                                                 Timetrace of average Ti: NRMSD = 3.56%       The roadmap foresees the implementation of the fol-




Average Electron Temperature [keV]
                                     3.0




                                                                                     Average Ion Temperature [keV]
                                                                                                                                                                             lowing physics models:
                                     2.5                                                                              2.0
                                     2.0                                                                                                                                        • MHD models (e.g. sawteeth, neoclassical tearing
                                                                                                                      1.5
                                     1.5
                                                                                                                                                                                  modes)
                                                                                                                      1.0
                                     1.0                                 RAPTOR Te                                                                               RAPTOR Ti      • Radiation sinks (cyclotron, Bremsstrahlung, line
                                     0.5                                 TORAX Te                                     0.5                                        TORAX Ti         radiation)
                                           0    50 100 150 200 250 300                                                            0    50 100 150 200 250 300
                                                   Simulation time [s]                                                                    Simulation time [s]
                                                                                                                                                                                • Widened range of semi-empirical and theory-based
                                                       Timetrace of Ip                                                                       Timetrace of Pext




                                                                                         External Heating Power, Pext [MW]
                                                                                                                             20                                                   ML-surrogates of turbulent transport models.
                                     14




  Plasma Current, Ip [MA]
                                     12                                                                                      15                                                 • Neoclassical transport and multi-ion transport,
                                     10                                                                                                                                           with a focus on heavy impurities
                                                                                                                             10
                                      8
                                      6                                                                                       5                                                 • Momentum transport
                                                             RAPTOR                                                                                 RAPTOR
                                      4                      TORAX                                                                                  TORAX
                                                                                                                              0                                                 Contributions in line with the roadmap are welcome.
                                           0    50 100 150 200 250 300                                                            0    50 100 150 200 250 300
                                                   Simulation time [s]                                                                    Simulation time [s]                In particular, TORAX is envisaged as a natural frame-
                                                                                                                                                                             work for coupling of various ML-surrogates of physics
FIG. 7. Comparison of simulated profiles from TORAX and RAP-
                                                                                                                                                                             models. These could include surrogates for turbu-
TOR for an ITER L-mode scenario with varying current and input                                                                                                               lent transport, neoclassical transport, heat and particle
power. Constant transport coefficients are used, and the simulation                                                                                                          sources, line radiation, pedestal physics, core-edge inte-
includes ion and electron heat transport, and current diffusion, with                                                                                                        gration, and MHD, among others.
a prescribed varying flat density profile set at a Greenwald fraction                                                                                                           Through its flexibility, speed, and ease of coupling
of 0.5. The bottom row illustrates the input plasma current and
external electron heating power, identical for the two codes. Mod-                                                                                                           ML-surrogates, the continued development of TORAX
ulation in the heating power at current flattop induces additional                                                                                                           targets beyond-state-of-the-art applications for tokamak
dynamics. The top row shows timetrace comparisons for ion and                                                                                                                optimization, pulse-planning, and controller-design work-
electron temperature. N RM SD ≈ 4%, with excellent agreement                                                                                                                 flows.
on the timescale dynamics over both energy confinement and cur-
rent diffusion timescales.

                                                                                                                                                                                       VII.   ACKNOWLEDGEMENTS
design, and control. The choice of Python and the JAX
library provides a flexible framework for implementing                                                                                                                         The TORAX authors thank Olivier Sauter and An-
ML-surrogates of physics models, coupling within larger                                                                                                                      toine Merle for aiding with the provision of CHEASE
workflows, and fast simulation execution through com-                                                                                                                        equilibria, and Allen Wang for early contributions to the
pilation. TORAX is verified through comparison to the                                                                                                                        open source TORAX codebase.
RAPTOR code, demonstrating good agreement in sim-
ulated plasma profiles, and any differences generally un-
derstood to arise from their different discretization and
model implementations.
   A key feature in TORAX is a differentiable PDE resid-
ual, enabling gradient-based nonlinear PDE solvers, and
the use of the Forward Sensitivity Analysis Equation (see
Eq. 40) to obtain the sensitivity of the state to arbitrary
input parameters, facilitating gradient-based optimiza-
tion workflows.
   Upcoming technical development plans include:
                                      • Time dependent geometry
                                      • Increased flexibility for setting initial and pre-
                                        scribed conditions
                                      • Implementation of forward sensitivity calculations
                                        w.r.t. control inputs and parameters
                                      • Implementation of a persistent compilation cache
                                      • Stationary-state solver
                                      • Coupling to IMAS

## Page 14

14

 Appendix A: Time dependent geometry impact on                     Non-zero Φ̇b thus results in an effective convection term
          convective and source terms                            equal to - 43 Φ̇    ′
                                                                               Φb ρ̂V n, and an effective additional source
                                                                                 b


                                                                 term equal to 12 V ′′ Φ̇               ′′
                                                                                       Φb ρ̂nT , where V is the second deriva-
                                                                                         b

  For ion and electron heat transport, suppressing the           tive of the plasma volume with respect to ρ̂.
species subscript and multiplying the equation by V ′ , we
                                                                    For particle transport, using similar considerations, we
obtain
                                                                 obtain the following governing equation:

                             !
  3 ′−2/3     ∂      Φ̇b ∂     h          i
                                                                   ∂
    V           −          ρ̂ V ′5/3 nT =                              (ne V ′ ) =
  2           ∂t 2Φb ∂ ρ̂                                          ∂t "
                                                                                                               !     #
                ∂        g1 ∂T                                      ∂             g1 ∂ne             Φ̇b
                      χn ′      − g0 q conv T + V ′ Q   (A1)             De ne ′         −   g0 Ve −     ρ̂V ′       ne + V ′ Sn
                ∂ ρ̂     V ∂ ρ̂                                     ∂ ρ̂         V ∂ ρ̂              2Φb
                                                                                                                             (A4)
  Moving the Φ̇b term to the RHS, we obtain:
                                                                   where the Φ̇b terms leads to an additional effective
                                                                                       Φ̇b
  3 ′−2/3   ∂             3          Φ̇b ∂                     convection term of - 2Φ    ρ̂V ′ , and no additional effective
    V          V ′5/3 nT = V ′−2/3             ρ̂V ′5/3 nT       source terms.
                                                                                          b

  2       ∂t                4          Φb ∂ ρ̂
                                                                 For current diffusion, we obtain:
                ∂       g1 ∂T
             +        χn ′     − g0 q conv
                                           T + V ′ Q (A2)
                ∂ ρ̂    V ∂ ρ̂
                                   ∂(abT )                         16π 2 σ|| µ0 ρ̂Φ2b ∂ψ ρ̂Φ̇b ∂ψ
  Utilizing the identity a ∂(bT )
                            ∂ ρ̂ =   ∂ ρ̂  − bT ∂a
                                                ∂ ρ̂ , and re-                           −            =
                                                                         F2           ∂t     2Φb ∂ ρ̂
arranging terms, we obtain:
                                                                                                             σ|| ρ̂2
                                                                                                                    
                                                                             ∂ g2 g3 ∂ψ           2
                                                                                             + 8π µ0 Φb Φ̇b 2 ψ −
                                                                            ∂ ρ̂     ρ̂ ∂ ρ̂                  F
  3 ′−2/3 ∂  ′5/3                                                  2 ′
                                                                                                              ∂ σ|| ρ̂2
                                                                                                                       
    V             V    nT =                                        8π V µ0 Φb                    2
  2                                                                               ⟨B · jni ⟩ − 8π µ0 Φb Φ̇b ψ                (A5)
           " ∂t                                ! #                     F2                                     ∂ ρ̂   F2
      ∂         g1 ∂T         conv   3 Φ̇b ′
            χn ′       − g0 q      −      ρ̂V n T +
      ∂ ρ̂      V ∂ ρ̂               4 Φb                           where the Φ̇b terms leads to an additional effective con-
                                                                                                 σ ρ̂2
                                        1    Φ̇b                 vection term of - 8π 2 µ0 Φb Φ̇b F|| 2 , and an additional ef-
                                 V ′ Q + V ′′ ρ̂nT      (A3)                                                  
                                                                                                                σ ρ̂2
                                                                                                                      
                                        2    Φb                  fective source term of −8π 2 µ0 Φb Φ̇b ψ ∂∂ρ̂ F|| 2 .



 [1] Jozef Ongena, R Koch, R Wolf, and H Zohm. Magnetic-          [7] Denis Kalupin, I Ivanova-Stanik, I Voitsekhovitch, J Fer-
     confinement fusion. Nature Physics, 12(5):398–410, 2016.         reira, D Coster, LL Alves, Th Aniel, JF Artaud, V Ba-
 [2] Francesca Maria Poli. Integrated tokamak modeling:               siuk, Joao PS Bizarro, et al. Numerical analysis of JET
     When physics informs engineering and research planning.          discharges with the European Transport Simulator. Nu-
     Physics of Plasmas, 25(5):055602, 2018.                          clear Fusion, 53(12):123007, 2013.
 [3] A Fasoli, S Brunner, WA Cooper, JP Graves, P Ricci,          [8] F Felici and O Sauter. Non-linear model-based optimiza-
     O Sauter, and L Villard. Computational challenges in             tion of actuator trajectories for tokamak plasma profile
     magnetic-confinement fusion physics. Nature Physics, 12          control. Plasma Physics and Controlled Fusion, 54(2):
     (5):411–423, 2016.                                               025002, 2012.
 [4] G. Cenacchi and A. Taroni. JETTO: A free boundary            [9] F Felici, J Citrin, AA Teplukhina, J Redondo, C Bour-
     plasma transport code. Technical report, ENEA, Rome              delle, F Imbeaux, O Sauter, JET Contributors, EURO-
     (Italy), 1988.                                                   fusion MST1 Team, et al. Real-time-capable prediction
 [5] Gregorij V Pereverzev, PN Yushmanov, A Yu Dnestro-               of temperature and density profiles in a tokamak using
     vskii, AR Polevoi, KN Tarasjan, and LE Zakharov.                 RAPTOR and a first-principle-based transport model.
     ASTRA-an automatic system for transport analysis in              Nuclear Fusion, 58(9):096006, 2018.
     a tokamak. Technical report, Max-Planck-Institut fuer       [10] Jean-François Artaud, Frédéric Imbeaux, J Garcia,
     Plasmaphysik, Garching (Germany), 1991.                          G Giruzzi, T Aniel, V Basiuk, A Bécoulet, C Bourdelle,
 [6] Joshua Breslau, Marina Gorelenkova, Francesca Poli,              Y Buravand, J Decker, et al. Metis: a fast integrated
     Jai Sachdev, Alexei Pankin, Gopan Perumpilly, Xingqiu            tokamak modelling tool for scenario design. Nuclear Fu-
     Yuan, Laszlo Glant, and USDOE Office of Science.                 sion, 58(10):105001, 2018.
     Transp, 6 2018. URL https://www.osti.gov/biblio/            [11] F. Janky, E. Fable, M. Englberger, and W. Treut-
     1489900.                                                         terer.      Validation of the fenix asdex upgrade

## Page 15

15

     flight simulator.       Fusion Engineering and De-               for diffusion equation with a stiff transport. Computer
     sign, 163:112126, 2021.         ISSN 0920-3796.      doi:        Physics Communications, 179(8):579–585, 2008.
     https://doi.org/10.1016/j.fusengdes.2020.112126.            [27] Mathieu Blondel, Quentin Berthet, Marco Cuturi,
[12] Shira M Morosohk, Andres Pajares, Tariq Rafiq, and Eu-           Roy Frostig, Stephan Hoyer, Felipe Llinares-López,
     genio Schuster. Neural network model of the multi-mode           Fabian Pedregosa, and Jean-Philippe Vert. Efficient
     anomalous transport module for accelerated transport             and modular implicit differentiation. arXiv preprint
     simulations. Nuclear Fusion, 61(10):106040, 2021.                arXiv:2105.15183, 2021.
[13] Orso Meneghini, Sterling P Smith, Philip B Snyder,          [28] Lutjens H., Bondeson A., and Sauter O. The CHEASE
     Gary M Staebler, Jeffrey Candy, E Belli, L Lao, Mark             Code for Toroidal MHD Equilibria. Comput. Phys. Com-
     Kostuk, T Luce, Teobaldo Luda, et al. Self-consistent            mun., 97:219, 1996.
     core-pedestal transport simulations with neural network     [29] X Garbet, P Mantica, C Angioni, E Asp, Y Baranov,
     accelerated models. Nuclear Fusion, 57(8):086034, 2017.          C Bourdelle, R Budny, F Crisanti, G Cordey, L Garzotti,
[14] Karel Lucas van de Plassche, Jonathan Citrin, Clarisse           et al. Physics of transport in tokamaks. Plasma Physics
     Bourdelle, Yann Camenen, Francis J Casson, Victor I              and Controlled Fusion, 46(12B):B557, 2004.
     Dagnelie, Federico Felici, Aaron Ho, Simon Van Mulders,     [30] SC Guo and F Romanelli. The linear threshold of the ion-
     and JET Contributors. Fast modeling of turbulent trans-          temperature-gradient-driven mode. Physics of Fluids B:
     port in fusion plasmas using neural networks. Physics of         Plasma Physics, 5(2):520–533, 1993.
     Plasmas, 27(2):022310, 2020.                                [31] C Bourdelle, J Citrin, B Baiocchi, A Casati, P Cottier,
[15] Aaron Ho, J Citrin, CD Challis, C Bourdelle, FJ Casson,          X Garbet, F Imbeaux, and JET Contributors. Core tur-
     J Garcia, J Hobirk, A Kappatou, DL Keeling, DB King,             bulent transport in tokamak plasmas: bridging theory
     et al. Predictive JET current ramp-up modelling using            and experiment with QuaLiKiz. Plasma Physics and
     QuaLiKiz-neural-network. Nuclear Fusion, 63(6):066014,           Controlled Fusion, 58(1):014036, 2015.
     2023.                                                       [32] J. Citrin, C. Bourdelle, F.J. Casson, C. Angioni, N. Bo-
[16] MD Boyer, S Kaye, and K Erickson. Real-time capable              nanomi, Y. Camenen, X. Garbet, L. Garzotti, T. Görler,
     modeling of neutral beam injection on NSTX-U using               O. Gürcan, F. Koechl, F. Imbeaux, O. Linder, K.L.
     neural networks. Nuclear Fusion, 59(5):056008, 2019.             van de Plassche, P. Strand, and G. Szepesi JET contrib-
[17] J Citrin, P Trochim, T Goerler, D Pfau, KL van de Plass-         utors. Tractable flux-driven temperature, density, and
     che, and F Jenko. Fast transport simulations with higher-        rotation profile evolution with the quasilinear gyroki-
     fidelity surrogate models for ITER. Physics of Plasmas,          netic transport model QuaLiKiz; https://qualikiz.com.
     30(6), 2023.                                                     Plasma Physics and Controlled Fusion, 59(12):124005,
[18] Semin Joung, Y-C Ghim, Jaewook Kim, Sehyun Kwak,                 2017.
     Daeho Kwon, C Sung, D Kim, Hyun-Seok Kim, JG Bak,           [33] Jonathan Heek, Anselm Levskaya, Avital Oliver, Marvin
     and SW Yoon. GS-DeepNet: mastering tokamak plasma                Ritter, Bertrand Rondepierre, Andreas Steiner, and Marc
     equilibria with deep neural networks and the Grad–               van Zee. Flax: A neural network library and ecosystem
     Shafranov equation. Scientific Reports, 13(1):15799,             for JAX, 2023. URL http://github.com/google/flax.
     2023.                                                       [34] Neeraj Kumar, Yann Camenen, Sadruddin Benkadda,
[19] P Rodriguez-Fernandez, NT Howard, and J Candy. Non-              Clarisse Bourdelle, Alberto Loarte, Alexei R Polevoi, Fa-
     linear gyrokinetic predictions of SPARC burning plasma           bien Widmer, et al. Turbulent transport driven by ki-
     profiles enabled by surrogate modeling. Nuclear Fusion,          netic ballooning modes in the inner core of JET hybrid
     62(7):076036, 2022.                                              H-modes. Nuclear Fusion, 61(3):036005, 2021.
[20] S Morosohk, B Leard, T Rafiq, and E Schuster. Machine       [35] F. Wagner, G. Becker, K. Behringer, D. Campbell,
     learning-enhanced model-based scenario optimization for          A. Eberhagen, W. Engelhardt, G. Fussmann, O. Gehre,
     DIII-D. Nuclear Fusion, 64(5):056018, 2024.                      J. Gernhardt, G. v. Gierke, G. Haas, M. Huang,
[21] James Bradbury, Roy Frostig, Peter Hawkins,                      F. Karger, M. Keilhacker, O. Klüber, M. Kornherr,
     Matthew James Johnson, Chris Leary, Dougal Maclau-               K. Lackner, G. Lisitano, G. G. Lister, H. M. Mayer,
     rin, George Necula, Adam Paszke, Jake VanderPlas,                D. Meisel, E. R. Müller, H. Murmann, H. Niedermeyer,
     Skye Wanderman-Milne, and Qiao Zhang. JAX: com-                  W. Poschenrieder, H. Rapp, and H. Röhr. Regime
     posable transformations of Python+NumPy programs,                of improved confinement and high beta in neutral-
     2018. URL http://github.com/google/jax.                          beam-heated divertor discharges of the asdex tokamak.
[22] F.L. Hinton and R.D. Hazeltine. Theory of plasma trans-          Phys. Rev. Lett., 49(19):1408–1412, Nov 1982. doi:
     port in toroidal confinement systems. Rev. Mod. Phys.,           10.1103/PhysRevLett.49.1408.
     48:239, 1976.                                               [36] O. Sauter, C. Angioni, and Y.R. Lin-Liu. Neoclassi-
[23] Federico Felici. Real-time control of tokamak plasmas:           cal conductivity and bootstrap current formulas for gen-
     from control of physics to physics-based control. PhD            eral axisymmetric equilibria and arbitrary collisionality
     thesis, EPFL, 2011.                                              regime. Phys. Plasmas, 6:2834, 1999.
[24] Robert Eymard, Thierry Gallouët, and Raphaèle Herbin.     [37] A Redl, C Angioni, E Belli, O Sauter, ASDEX Upgrade
     Finite volume methods. Handbook of numerical analysis,           Team, EUROfusion MST1 Team, et al. A new set of
     7:713–1018, 2000.                                                analytical formulae for the computation of the bootstrap
[25] Jonathan E. Guyer, Daniel Wheeler, and James A. War-             current and the neoclassical conductivity in tokamaks.
     ren. FiPy: Partial differential equations with Python.           Physics of Plasmas, 28(2), 2021.
     Computing in Science & Engineering, 11(3):6–15, 2009.       [38] Clemente Angioni. Impurity transport in tokamak plas-
     doi:10.1109/MCSE.2009.52. URL http://www.ctcms.                  mas, theory, modelling and comparison with experi-
     nist.gov/fipy.                                                   ments. Plasma Physics and Controlled Fusion, 63(7):
[26] GV Pereverzev and G Corrigan. Stable numeric scheme              073001, 2021.

## Page 16

16

[39] Daniel Fajardo, Clemente Angioni, Francis J Casson,         [42] Stephan Hoyer and Hamman Joseph.             xarray: N-
     Anthony R Field, Patrick Maget, Pierre Manas, JET                D labeled Arrays and Datasets in Python. Journal
     Contributors, ASDEX Upgrade Team, et al. Analytical              of Open Research Software, 5(1), April 2017. doi:
     model for the combined effects of rotation and collision-        10.5334/jors.148.
     ality on neoclassical impurity transport. Plasma Physics    [43] Dan G Cacuci. Sensitivity theory for nonlinear systems. I.
     and Controlled Fusion, 65(3):035021, 2023.                       Nonlinear functional analysis approach. Journal of Math-
[40] H-S Bosch and GM Hale. Improved formulas for fusion              ematical Physics, 22(12):2794–2802, 1981.
     cross-sections and thermal reactivities. Nuclear fusion,    [44] Yong-Su Na, Florian Koechl, Alexei R Polevoi, Cheol-
     32(4):611, 1992.                                                 Sik Byun, DongHyeon Na, Jaemin Seo, Federico Felici,
[41] David R. Mikkelsen and Clifford E. Singer. Optimization          Atsushi Fukuyama, Jeronimo Garcia, Nobuhiko Hayashi,
     of Steady-State Beam-Driven Tokamak Reactors. Nu-                et al. On benchmarking of simulations of particle trans-
     clear Technology - Fusion, 4(2P1):237–252, 1983.                 port in iter. Nuclear Fusion, 59(7):076026, 2019.

## Page 17

17


                  TABLE II. TORAX configuration (Python dict) for the verification benchmark shown in figure 6.
CONFIG = {
    ' runtime params ' : {
         ' plasma composition ' : {
                  ' Ai ' : 2 . 5 ,
                  ' Zeff ' : 2.0 ,
                  ' Zimp ' : 1 0 ,
         },
         ' profile conditions ' : {
                  ' Ip ' : 1 1 . 5 ,
                  ' Ti bound left ' : 8 ,
                  ' Ti bound right ' : 0.2 ,
                  ' Te bound left ' : 8 ,
                  ' Te bound right ' : 0.2 ,
                  ' ne bound right ' : 0.5 ,
                  ' nbar is fGW ' : F a l s e ,
                  ' nbar ' : 0 . 8 ,
                  ' npeak ' : 1 . 0 ,
                  ' s e t p e d e s t a l ' : False ,
         },
         ' numerics ' : {
                  ' t f i n a l ' : 10.0 ,
                  ' e x a c t t f i n a l ' : True ,
                  ' fixed dt ' : 0.05 ,
                  ' i o n h e a t e q ' : True ,
                  ' e l h e a t e q ' : True ,
                  ' c u r r e n t e q ' : True ,
                  ' d e n s e q ' : True ,
         },
    },
    ' geometry ' : {
         ' nr ' : 5 0 ,
         ' geometry type ' : ' chease ' ,
         ' g e o m e t r y f i l e ' : ' I T E R h y b r i d c i t r i n e q u i l c h e a s e d a t a . mat2cols ' ,
         ' I p f r o m p a r a m e t e r s ' : True ,
         ' Rmaj ' : 6 . 2 ,
         ' Rmin ' : 2 . 0 ,
         ' B0 ' : 5 . 3 ,
    },
    ' sources ' : {
         ' j b o o t s t r a p ' : {} ,
         ' nbi particle source ' : {
                  ' S n b i t o t ' : 3 e +21 ,
                  ' nbi deposition location ' : 0.2 ,
                  ' nbi particle width ' : 0.25 ,
         },
         ' generic ion el heat source ' : {
                  ' rsource ' : 0.11 ,
                  'w ' : 0 . 2 ,
                  ' Ptot ' : 50 e6 ,
                  ' el heat fraction ' : 0.5 ,
         },
         ' ohmic heat source ' : {} ,
         ' f u s i o n h e a t s o u r c e ' : {} ,
         ' q e i s o u r c e ' : {} ,
    },
    ' transport ' : {
         ' transport model ' : ' constant ' ,
         ' constant params ' : {
                  ' chii const ' : 2.0 ,
                  ' chie const ' : 1.0 ,
                  ' De const ' : 1 . 0 ,
                  ' V e c o n s t ' : −0.15 ,
         },
    },
    ' stepper ' : {
         ' s t e p p e r t y p e ' : ' newton raphson ' ,
         ' p r e d i c t o r c o r r e c t o r ' : True ,
         ' corrector steps ' : 5 ,
    },
    ' time step calculator ' : {
         ' calculator type ' : ' fixed ' ,
    },
}
