# Analytic non-axisymmetric 3D MHD equilibria without stellarator symmetry

Source: https://arxiv.org/pdf/2610.07304

## Page 1

Analytic non-axisymmetric 3D MHD equilibria
                                                                      without stellarator symmetry
                                                               Opal Issan1,2 , Jonathan Citrin1 , Matt Landreman3 , and Brendan Tracey1
                                                                                            1
                                                                                             Google DeepMind, London, UK




arXiv:2610.07304v3 [physics.plasm-ph] 11 Dec 2026
                                                    2
                                                        Department of Mechanical and Aerospace Engineering, University of California San Diego, La Jolla, CA, USA
                                                                                   3
                                                                                     University of Maryland, College Park, MD, USA



                                                                                                December 14, 2026


                                                                                                      Abstract
                                                                 Analytical solutions to the three-dimensional ideal magnetohydrodynamic equilibrium
                                                             equations (∇ × ⃗ B) × B⃗ = ∇p and ∇ · B
                                                                                                   ⃗ = 0 provide benchmarks for stellarator equilibrium
                                                             codes. Two families of non-axisymmetric solutions were recently discovered by Landreman
                                                             [1] as counterexamples to Grad’s conjecture, but both satisfy stellarator symmetry. Here,
                                                             we generalize both families by introducing a symmetry-breaking parameter into each of the
                                                             solutions, resulting in new non-axisymmetric solutions that break stellarator symmetry and
                                                             reduce to the stellarator-symmetric solutions when the newly introduced parameter is set
                                                             to zero.


                                                    1        Introduction
                                                    In static ideal magnetohydrodynamics (MHD), an isotropic plasma pressure p(⃗x) and magnetic
                                                    field ⃗
                                                          B(⃗x) := (Bx (⃗x), By (⃗x), Bz (⃗x)) satisfy1

                                                                                   ⃗ ×B
                                                                              (∇ × B) ⃗ = ∇p,               ⃗ = 0,
                                                                                                          ∇·B               ⃗ · ∇ψ = 0,
                                                                                                                            B                                   (1)

                                                    where p(ψ) is constant on smooth nested toroidal flux surfaces labeled by ψ(⃗x) ∈ [0, δ] with
                                                    boundary flux-function value δ > 0. We denote Cartesian and cylindrical spatial coordinates
                                                                                                                                ⃗ ×B
                                                    by ⃗x := (x, y, z) := (R cos ϕ, R sin ϕ, z). Using the vector identity (∇ × B)    ⃗ = (B⃗ · ∇)B⃗−
                                                    1    ⃗ 2
                                                    2 ∇|B| , when the magnetic tension is the gradient of a scalar potential Q(⃗ x), the force balance
                                                    equations (1) can be written as

                                                                                                                        ⃗ 2
                                                                                                                       (︄           )︄
                                                                                  ⃗ · ∇)B
                                                                                        ⃗ = −∇Q,                       |B|
                                                                                 (B                        ∇p = −∇ Q +                   .                      (2)
                                                                                                                        2

                                                        In axisymmetric geometry (∂ϕ = 0), Eq. (1) reduces to the two-dimensional Grad–Shafranov
                                                    equation, which has well-known analytical solutions, most notably the Solov’ev family and its
                                                    extensions [2–5]. Grad conjectured that smooth toroidal equilibria with non-constant pressure
                                                    do not exist apart from specific configurations, such as axisymmetry or mirror-reflection sym-
                                                    metry with zero rotational transform (ι = 0) [6, 7]. Counterexamples to Grad’s conjecture were
                                                    found only very recently. In particular, Gómez-Serrano et al. [8] proved the existence of non-
                                                    axisymmetric equilibria with infinite rotational transform (ι = ∞). Additionally, Landreman [1]
                                                    constructed the first explicit closed-form equilibria with finite rotational transform, consisting
                                                         1
                                                        It is interesting to note that the MHD equilibrium equations (1) are isomorphic to the steady incompressible
                                                    Euler equations.


                                                                                                           1

## Page 2

of (1) a constant-rotational-transform (ι = 2) family obtained by stretching an axisymmet-
ric Solov’ev equilibrium [3] along the horizontal axes, and (2) a sheared-rotational-transform
(ι′ (ψ) ̸= 0) family constructed in elliptic coordinates. Following the initial preprint of this
work, exact non-axisymmetric toroidal fields with nested flux surfaces were also constructed for
vacuum [9, 10], force-free [11], and anisotropic-pressure [12] equilibria, as well as finite-pressure
equilibria with an arbitrary number of field periods [13] and knotted magnetic axes [13, 14].
     Both solutions in Landreman [1] are stellarator symmetric [15]. In Cartesian coordinates,
stellarator symmetry is an invariance under a π-rotation about the x-axis, i.e.,
                      ⃗ x) = −S B(⃗
                      B(S⃗      ⃗ x),                ψ(S⃗x) = ψ(⃗x),        S := diag(1, −1, −1).                (3)

Although the equilibria of Gómez-Serrano et al. [8] can break stellarator symmetry, they do not
have an explicit closed-form expression, which limits their use for benchmarking MHD codes. As
noted in Section 4 of Landreman [1], constructing explicit analytical solutions that break stel-
larator symmetry therefore remained an open problem. From a practical standpoint, in three-
dimensional equilibrium solvers such as VMEC [16], SPEC [17] or DESC [18, 19], stellarator
symmetry halves the number of independent Fourier coefficients in the solution representation,
so testing solver performance in non-stellarator-symmetric regimes requires benchmarks that
break this symmetry.
    In this paper, we construct two multi-parameter families of three-dimensional MHD equilib-
ria that break stellarator symmetry and generalize the two solutions of Landreman [1]. Section 2
presents a constant-rotational-transform (ι = 2) family obtained by adding an odd-in-z term to
the axisymmetric Solov’ev equilibrium [3] before stretching it along the horizontal axes. Sec-
tion 3 presents a sheared-rotational-transform (ι′ (ψ) ̸= 0) family in elliptic coordinates obtained
by allowing the integration constant in the horizontal magnetic field to be complex, where the
imaginary part acts as a symmetry-breaking phase shift. Lastly, Section 4 discusses conclusions
and future directions, while Appendix A extends both families to anisotropic plasma pressure
and Appendix B benchmarks the three-dimensional equilibrium solver DESC [18] against these
exact solutions.


2    Stretched asymmetric Solov’ev equilibrium with ι = 2
We start by choosing two parameters: a horizontal elongation parameter ϵ ∈ (0, 1) and a vertical
asymmetry parameter τ0 ∈ (−1, 1). Let the coordinate stretch factors and auxiliary functions
be
        √                       √                    x2 y 2               √︂
 a :=       1 + ϵ,       b :=       1 − ϵ,    s :=      + 2,       F :=         1 − (1 − s)2 − 4z 2 − 4τ0 sz > 0. (4)
                                                     a2  b
The magnetic field is

              (2z + τ0 s)x − aF y/b                      (2z + τ0 s)y + bF x/a
    Bx =                            ,             By =                         ,         Bz = 1 − s − 2τ0 z.     (5)
                         s                                          s
               √︂
With Ω :=           1 − τ02 , the scalar function Q in Eq. (2) is

                                                  Ω2 2
                                             Q=     (x + y 2 + 4z 2 ) + 2τ0 z,                                   (6)
                                                  2
and the flux function ψ and plasma pressure p satisfying Eq. (1) are
                                     (︄                                )︄
                           Ω2             1 ⃗ 2       τ2   Ω2 ϵ2                               2ψ
                        ψ=             Q + |B|  − 1 + 02 +                  ,       p = pa −      ,              (7)
                           2              2          2Ω     2                                  Ω2


                                                             2

## Page 3

where pa is the pressure on the magnetic axis (i.e., ψ = 0).
     Setting τ0 = 0 in Eqs. (4)–(7) recovers the stellarator-symmetric equilibrium of Landreman
[1], whereas τ0 ̸= 0 breaks stellarator symmetry. Landreman [1] constructed the equilibrium
by horizontally stretching an even-in-z Solov’ev equilibrium [3], which preserves stellarator
symmetry. We break stellarator symmetry by adding an odd-in-z term to the same Solov’ev
equilibrium before applying the horizontal stretch in Eq. (4).

2.1   Field-line coordinates
Let ζ ∈ R parameterize a magnetic field line ⃗x(ζ) = (x(ζ), y(ζ), z(ζ)) via

                                                d⃗x  ⃗ ⃗x(ζ) .
                                                       (︁   )︁
                                            Ω       =B                                              (8)
                                                dζ

Differentiating Eq. (8) with respect to ζ gives Ω2 d2 ⃗x/dζ 2 = (B ⃗ · ∇)B
                                                                         ⃗ = −∇Q. Because −∇Q
from Eq. (6) is linear in ⃗x, every field line of Eq. (5) is a harmonic oscillator trajectory:

              d2 x             d2 y                 d2 z                                    τ0
                   = −x,            = −y,                = −4(z − zc ),          zc := −       .    (9)
              dζ 2             dζ 2                 dζ 2                                   2Ω2

Thus x(ζ) and y(ζ) oscillate with frequency 1, while z(ζ) oscillates about the vertical offset zc
with frequency 2. Solving Eqs. (8)–(9) introduces two field-line label coordinates (u, v). The
field-line to Cartesian coordinate map (u, v, ζ) ↦→ (x, y, z) is

                            a               u cos(ζ) + v sin(ζ)
                               (︃                                      )︃
                        x=       L cos(ζ) +                        ,
                            Ω                        L
                             b              v cos(ζ) − u sin(ζ)
                               (︃                               )︃
                        y=       L sin(ζ) +                        ,
                            Ω                        L
                                                                                                   (10)
                                  v cos(2ζ + γ) − u sin(2ζ + γ)
                        z = zc +                                 ,
                                               Ω2 √︄
                                                              √︁
                                                         1+        1 − 4(u2 + v 2 )
                        γ := arcsin(τ0 ),         L :=                              .
                                                                      2

The only difference between Eq. (10) and [1, Eq. 2.11] is that (x, y) are scaled by 1/Ω, while z
is shifted by zc , scaled by 1/Ω2 , and phase-shifted by γ. Moreover, similar to Landreman [1],
the coordinate Jacobian determinant is a global constant:

                                            ∂(x, y, z)    ab
                                    det                = − 3 < 0.                                  (11)
                                            ∂(u, v, ζ)    Ω

2.2   Flux surfaces and magnetic axis
Using the field-line to Cartesian coordinate map in Eq. (10), we now express the flux function
ψ in field-line coordinates to identify the magnetic axis geometry. In field-line coordinates, the
flux function (7) simplifies to

                                                                        Ω2 ϵ
                              ψ = (u − ua )2 + v 2 ,        ua := −          .
                                                                         2
                                                       √
Surfaces of constant ψ are circular cylinders of radius ψ centered on the magnetic axis (ua , 0, ζ),
which map to smooth nested tori in Cartesian space for any boundary flux δ satisfying 0 < δ <
(1 − Ω2 ϵ)2 /4. Increasing |τ0 | reduces Ω2 , which shifts ua toward the origin and increases the
upper bound of δ from (1 − ϵ)2 /4 at τ0 = 0 toward 1/4 as |τ0 | → 1.



                                                     3

## Page 4

(a) 3D magnetic axis             (b) Horizontal projection          (c) Vertical projection




Figure 1: (a) Three-dimensional magnetic axis curves for ϵ = 0.5 and corresponding (b) hor-
izontal and (c) vertical projections. Setting a nonzero τ0 results in a magnetic axis with an
elliptic horizontal projection and a vertical phase shift as a function of the field-line coordinate
ζ.


   Evaluating Eq. (10) at (ua , 0, ζ) gives the following magnetic axis curve
                                                             ϵ
                                  (︃                                        )︃
                      ⃗xaxis (ζ) = Ax cos(ζ), Ay sin(ζ), zc + sin(2ζ + γ) ,                         (12)
                                                             2
with horizontal semi-axes
                             √︁                              √︁
                                 (1 + ϵ)(1 − Ω2 ϵ)             (1 − ϵ)(1 + Ω2 ϵ)
                    Ax :=                          ,  Ay :=                      .
                                       Ω                              Ω
Figure 1 shows the magnetic axis geometry for various values of τ0 . Figure 1a illustrates that the
three-dimensional magnetic axis retains a saddle shape that is radially expanded and toroidally
twisted by√τ0 . The horizontal projection of the magnetic axis shown in Figure 1b is a circle
of radius 1 − ϵ2 when τ0 = 0 and an ellipse with Ax > Ay when τ0 ̸= 0. The horizontal
projection is invariant to the sign of τ0 because the horizontal components of Eq. (12) only
depend on τ02 via Ω. Furthermore, Figure 1c shows that τ0 has a simple impact on the vertical
profile zaxis (ζ) − zc = 2ϵ sin(2ζ + γ), introducing a γ phase shift.
     Surrounding the magnetic axis, the boundary flux surface ψ = δ = 1/64 and a closed field
line are shown in Figure 2. Following the analysis in Landreman [1], the 2π-periodicity of (x, y)
and 2ζ poloidal winding in Eq. (10) yield a uniform rotational transform ι(ψ) = 2. Increasing
|τ0 | reduces Ω, which expands the torus radially by 1/Ω and thickens its poloidal cross-section
vertically by 1/Ω2 (see Eq. (10)). Additionally, the phase shift γ twists the vertical crests and
troughs in opposite toroidal directions for τ0 = 0.5 and τ0 = −0.5.

2.3   Rotational transform, volume, and volume-averaged β
To avoid singular parallel currents on a rational flux surface with non-zero pressure gradient,
                                                                                                    ⃗
                                                                                             ∮︁
an equilibrium must satisfy the Hamada condition [20], which requires the line integral dℓ/|B|
(where ℓ is arc length along a field line) to be identical for all closed field lines on that surface.
Here, because ι(ψ) = 2 is rational, every field line closes after one toroidal transit ∆ζ = 2π (and
two poloidal transits). From Eq.                                 ⃗
                                     (8), dℓ = |d⃗x/dζ| dζ = (|B|/Ω)  dζ, so dℓ/|B|⃗ = dζ/Ω and the
                                 ∫︁ 2π
closed-loop integral dℓ/| ⃗
                     ∮︁
                           B| = 0 dζ/Ω = 2π/Ω is identical on all closed field lines, satisfying
the Hamada condition.
    Integrating the constant Jacobian (11) gives the enclosed volume
                                                     √
                                                 2π 2 1 − ϵ2 ψ
                                        V (ψ) =                .                                  (13)
                                                      Ω3

                                                  4

## Page 5

(a) τ0 = −0.5                       (b) τ0 = 0                            (c) τ0 = 0.5




Figure 2: Three-dimensional boundary flux surface ψ = δ = 1/64, magnetic axis, and a closed
field line for ϵ = 0.5 with (a) τ0 = −0.5, (b) τ0 = 0, and (c) τ0 = 0.5.

         (a) Enclosed volume V (δ)                                     (b) Volume-averaged βV




Figure 3: Enclosed volume V (δ) and volume-averaged plasma beta βV (with boundary pressure
pb = 0) vs. τ0 for the ι = 2 equilibrium family with δ = 1/64. Both quantities are even in τ0
and increase monotonically with |τ0 |, whereas increasing ϵ reduces V (δ) and increases βV .


With volume average ⟨f ⟩V := V 1(δ) 0≤ψ≤δ f dV and boundary pressure pb := p(δ) = pa − 2δ/Ω2 ,
                                     ∫︁

the volume-averaged plasma beta is

                                                  2 pb + δ/Ω2
                                                      (︁          )︁
                                     2⟨p⟩V
                              βV :=          =                     .
                                    ⟨| ⃗
                                      B|2 ⟩V   1 − Ω2 ϵ2 /2 + δ/Ω2

Because V (δ) and βV depend on τ0 only through Ω, both are     √ even in τ0 , as illustrated in
Figure 3. From Eq. (13), the enclosed volume scales as V (δ) ∝ 1 − ϵ2 /Ω3 , so it decreases with
ϵ but increases with |τ0 | (as Ω decreases) as shown in Figure 3a. In contrast, for pb = 0, βV
increases monotonically with both ϵ and |τ0 | as shown in Figure 3b.

2.4   Broken stellarator symmetry
For τ0 ∈ (−1, 1) \ {0}, the equilibrium in Eqs. (4)–(7) breaks stellarator symmetry (3), as the
linear-in-z terms reverse sign under S⃗x = (x, −y, −z):

                         Bz (S⃗x) = 1 − s + 2τ0 z ̸= 1 − s − 2τ0 z = Bz (⃗x).

In cylindrical coordinates, stellarator symmetry maps (R, ϕ, z) ↦→ (R, −ϕ, −z), while the two-
field-period (Nfp = 2) discrete rotational symmetry about the z-axis maps (R, ϕ, z) ↦→ (R, ϕ +
π, z), so a stellarator-symmetric flux function must obey

                          ψ(R, ϕ, z) = ψ(R, −ϕ, −z) = ψ(R, π − ϕ, −z).                            (14)

                                                  5

## Page 6

Setting ϕ = 0 and ϕ = π/2 yields ψ(R, 0, −z) = ψ(R, 0, z) and ψ(R, π/2, −z) = ψ(R, π/2, z),
requiring both cross-sections to be symmetric across z = 0, whereas setting ϕ = π/4 yields
ψ(R, 3π/4, −z) = ψ(R, π/4, z), requiring the ϕ = π/4 and ϕ = 3π/4 cross-sections to be vertical
reflections of one another across z = 0.
    Figure 4 illustrates these poloidal cross-sections for ϵ = 0.5 and δ = 1/64. Figure 4a shows
τ0 = 0 reproducing [1, Fig. 1], where the ϕ = 0 and ϕ = π/2 cross-sections are centered on and
symmetric across z = 0, while the ϕ = π/4 and ϕ = 3π/4 slices are vertical reflections across
z = 0. In contrast, Figures 4b–4c show that when τ0 ̸= 0, the ϕ = 0 and ϕ = π/2 cross-sections
separate radially and vertically while tilting diagonally, and the ϕ = π/4 and ϕ = 3π/4 slices
lose their mirror symmetry.

            (a) τ0 = 0                     (b) τ0 = −0.5                     (c) τ0 = 0.5




Figure 4: Poloidal cross-sections for the ι = 2 equilibrium family. Subfigure (a) with τ0 = 0 is
stellarator symmetric, with symmetric cross-sections at ϕ = 0, π/2 and mirror-symmetric pairs
at ϕ = π/4, 3π/4, whereas nonzero τ0 breaks both symmetries.


2.5   Ideal-MHD interchange stability
In an ideal-MHD equilibrium whose plasma pressure decreases outward from the magnetic axis,
swapping an inner high-pressure flux tube with an outer low-pressure flux tube releases thermal
energy and drives interchange instabilities unless stabilized by magnetic shear (ι′ (ψ) ̸= 0) or a
magnetic well (d2 V /dΦ2t < 0, where Φt (ψ) is the enclosed toroidal magnetic flux) [21–23].
    For the equilibrium in Eqs. (4)–(7), the pressure decreases strictly away from the axis
(dp/dψ = −2/Ω2 < 0), while both stabilizing mechanisms are absent. First, the rotational
transform ι(ψ) = 2 is constant across all flux surfaces, so there is no magnetic shear (ι′ (ψ) = 0).
Second, because every field line closes after a single toroidal transit, the specific volume (the
volume per unit toroidal flux of a flux tube) is given by the closed-loop integral

                                       dV            dℓ   2π
                                               ∮︂
                                           =            =    .                                 (15)
                                       dΦt           ⃗
                                                    |B|   Ω
                                                                              √
Combining Eq. (15) with Eq. (13) gives the enclosed toroidal flux Φt (ψ) = π 1 − ϵ2 ψ/Ω2 and
shows that the specific volume dV /dΦt is constant across flux surfaces (d2 V /dΦ2t = 0), rather
than decreasing outward as required for a magnetic well. Because both magnetic shear and a
magnetic well are absent, flux tubes can be interchanged without bending magnetic field lines,
rendering the equilibrium ideal-MHD unstable.




                                                    6

## Page 7

3     Complex-phase equilibrium with sheared ι(ψ)
The second family of equilibria extends the solution by Landreman [1] with sheared rotational
transform profile (ι′ (ψ) ̸= 0) and is parameterized by four scalars: the focal distance parameter
ϵ > 0, the radial axis parameter S > 0, the vertical scale parameter λ > 0, and the stellara-
tor symmetry-breaking parameter τ1 ∈ R. In Cartesian coordinates, we define the complex
horizontal coordinates and auxiliary functions as
                               √︃
                                       ϵ                   i sin(Ξ)                    π
      ω := x + iy,    K := ω̄ 1 +          ,     W :=               ,      Ξ := ωK +     − S + iτ1 ,          (16)
                                      ω̄ 2                    2K                       2
where ω̄ := x − iy is the complex conjugate of ω and the square root in K is chosen to have
positive real part. The magnetic field is
                                                    1    (︂            )︂
                       Bx + iBy = e−iλz W,            Re e−iλz cos(Ξ) .
                                                       Bz =                               (17)
                                                   λ
The scalar function Q, flux function ψ, and plasma pressure p satisfying Eqs. (1)–(2) are
                    |W |2 sin2 (λz)              sin2 (λz) + λ2 Bz2             ψ
              Q=−          +      2
                                      ,     ψ =                     ,  p = pa − 2 .         (18)
                       2       2λ                        2                      λ
    Setting τ1 = 0 in Eq. (16) recovers the stellarator-symmetric equilibrium of Landreman
[1], whereas τ1 ̸= 0 breaks stellarator symmetry. Landreman [1] assumed a magnetic field
that varies sinusoidally in the vertical direction, reducing the three-dimensional force balance
in (x, y, z) to an analytically solvable two-dimensional differential equation in (x, y) for W
(defined in Eq. (16)). Solving this two-dimensional differential equation leaves a constant of
integration. Whereas Landreman [1] took this constant to be real, we allow it to be complex,
and its imaginary part breaks stellarator symmetry.

3.1     Elliptic coordinates, flux surfaces, and magnetic axis
To obtain an explicit parameterization of the flux surfaces and magnetic axis, we follow Lan-
dreman [1] and introduce elliptic coordinates (σ, ζ) ∈ (0, ∞) × [0, 2π) in the horizontal plane:
                                                 √︄                       √︄
                                                      h−ϵ                      h+ϵ            √︁
 x = ac cos(ζ),      y = bc sin(ζ),      ac :=            ,       bc :=            ,   h :=        4σ 2 + ϵ2 . (19)
                                                       2                        2
Because ψ is a sum of two squares, see Eq. (18), each flux surface becomes a circle ψ =
(X 2 + Y 2 )/2 in
 X := λBz = − sin(σ − S) cosh(ν̃) cos(λz) − cos(σ − S) sinh(ν̃) sin(λz),               Y := − sin(λz), (20)
with ν̃ := ϵ sin(2ζ)/2 + τ1 . Together with Eq. (19), this defines a smooth, invertible coordinate
map (X, Y, ζ) ↦→ (x, y, z) with the following Jacobian determinant
                            ∂(x, y, z)              |K|2
                      det              = − √︂(︁                         < 0.
                            ∂(X, Y, ζ)    λh cosh2 (ν̃) − 2ψ (1 − Y 2 )
                                                            )︁

The surfaces of constant ψ map to smooth nested tori in Cartesian space for any boundary flux
δ satisfying
                                              1
                                      0 < δ < sin2 min(S, π/2) .
                                                    (︁             )︁
                                              2
     Setting ψ = 0 (X = Y = 0) in Eq. (20) forces σ = S and z = 0 for every τ1 ∈ R.
Unlike Section 2, where the newly introduced parameter τ0 deforms the magnetic axis, here the
magnetic axis is independent of τ1 , tracing the same planar ellipse as Landreman [1]:
                                                 √︄ √                       √︄ √
              (︁                      )︁               4S 2 + ϵ2 − ϵ             4S 2 + ϵ2 + ϵ
  ⃗xaxis (ζ) = ac cos(ζ), bc sin(ζ), 0 ,    ac =                     , bc =                    . (21)
                                                            2                         2

                                                       7

## Page 8

As seen from Eq. (21), the magnetic axis is independent of both τ1 and λ, and is only controlled
by ϵ and S. Increasing ϵ deforms the magnetic axis from a circle (ϵ = 0) into an elongated
ellipse along the y-axis while preserving the enclosed area πac bc = πS, whereas varying S traces
                                                   √
a nested family of ellipses sharing the foci (0, ± ϵ).
     Figure 5 shows the three-dimensional boundary flux surface ψ = δ = 0.14 and a field line
traced over three toroidal transits (∆ζ = 6π) for ϵ = 1.2, S = 1.4, λ = 1.6, for various values of
τ1 . Across all three panels, the elliptical magnetic axis remains fixed, as it is independent of τ1 .
The difference between the traced field lines suggests that the rotational transform depends on
τ1 , which we derive in more detail in Section 3.2.

          (a) τ1 = −0.40                       (b) τ1 = 0                            (c) τ1 = 0.40




Figure 5: Three-dimensional boundary flux surfaces ψ = δ = 0.14, planar elliptical magnetic
axis ψ = 0, and a field line on ψ = δ traced over three toroidal transits for the sheared-ι
equilibrium family.


3.2   Rotational transform
                         √
Parameterizing (X, Y ) = 2ψ(− cos(χ), sin(χ)) in Eq. (20) by the poloidal angle χ ∈ [0, 2π) as
in Section 3.3 of Landreman [1], the rotational transform on a flux surface is given by

                                                χ(ζ + 2πN ) − χ(ζ)
                                 ι(ψ) := lim                       ,
                                         N →∞          2πN
where χ(ζ) is obtained by integrating the field-line ordinary differential equation
                                                            √︄
                           dχ   ⃗ · ∇χ (︁
                                B                     )︁         1 − 2ψ sin2 (χ)
                              =        = h + ϵ cos(2ζ)                           .                   (22)
                           dζ   ⃗ · ∇ζ
                                B                                cosh2 (ν̃) − 2ψ

Note that ι(ψ) depends only on S, ϵ, and τ1 (as an even function of τ1 ), and is independent of λ.
Equation (22) does not admit a closed-form analytical solution, so we integrate it numerically for
each ψ and τ1 to obtain the profiles in Figure 6 (with ϵ = 1.2, S = 1.4, and δ = 0.14). Comparing
Figures 6a and 6b shows that ι(ψ) is an even function of τ1 that decreases monotonically with
|τ1 | while reversing the sign of the magnetic shear ι′ (ψ) from positive near τ1 = 0 to negative
at larger |τ1 |.                                                         √︂
     Moreover, differentiating Y in Eq. (20) along B ⃗ gives B⃗ · ∇χ = 1 − 2ψ sin2 (χ), so along
any field line dℓ/| ⃗
                    B| = dχ/(B ⃗ · ∇χ). On any rational flux surface ι(ψ) = m/n, where closed
field lines complete m poloidal turns (∆χ = 2πm) in n toroidal turns, periodicity of sin2 (χ)
yields                    ∫︂ χ0 +2πm                      ∫︂ 2π
                     dℓ                     dχ                          dχ
                 ∮︂
                        =                              =m                          ,     (23)
                      ⃗
                                     √︂                         √︂
                    |B|     χ0         1 − 2ψ sin2 (χ)      0      1 − 2ψ sin2 (χ)


                                                   8

## Page 9

which is a complete elliptic integral of the first kind that depends only on ψ and m (and is
independent of the initial field-line angle χ0 , as well as τ1 , ϵ, S, and λ), confirming that the
Hamada condition [20] is satisfied on all rational surfaces.

                    (a) τ1 ≤ 0                                                    (b) τ1 ≥ 0




Figure 6: Sheared rotational transform profile ι(ψ) as a function of normalized flux ψ/δ for
various values of τ1 . Because ι(ψ) is an even function of τ1 , the profiles for (a) τ1 ≤ 0 and (b)
τ1 ≥ 0 are identical.


3.3   Enclosed volume and volume-averaged β
Following Section 3.4 of Landreman [1], we define
                                                                     (︄√︄                       )︄
                                                                               2δ − sin2 (ξ)
                        ∫︂ 2π ∫︂ ξb
             I[f ] :=                 f (ξ, ζ)dξdζ,    U := arcsin                                ,
                         0     −ξb                                          cosh2 (ν̃) − sin2 (ξ)
                                                    √
                ξ := σ − S,            ξb := arcsin( 2δ).

The enclosed volume and volume-averaged β are given by
                                  I[U ]                 2⟨p⟩V     2λ2 pb + 2(δ − M)
                        V (δ) =         ,       βV =            =                   ,
                                   λ                     ⃗ 2 ⟩V
                                                       ⟨|B|            λ2 A + C

where pb = p(δ) is the boundary pressure and the dimensionless integrals M := ⟨ψ⟩V , C :=
⟨X 2 ⟩V , and A := ⟨Bx2 + By2 ⟩V take the identical form to Section 3.4 of Landreman [1] with ν
replaced by ν̃.
    As shown in Figure 7, both V (δ) and βV are even functions of τ1 , since reversing the sign of
τ1 together with ζ ↦→ π − ζ simply flips the sign of ν̃ and leaves the integrands unchanged. In
contrast to the ι = 2 family shown in Figure 3, increasing |τ1 | reduces both the enclosed volume
and βV , because a larger |τ1 | increases cosh2 (ν̃), which compresses the flux-surface cross-sections
and strengthens the magnetic field.

3.4   Broken stellarator symmetry
For τ1 ̸= 0, the equilibrium in Eqs. (16)–(18) breaks the stellarator symmetry defined in Eq. (3).
Under S⃗x = (x, −y, −z), the elliptic coordinates in Eq. (19) transform as (σ, ζ, z) ↦→ (σ, −ζ, −z).
Evaluating Bz (S⃗x) from Eq. (20) gives

  λBz (S⃗x) = − sin(σ − S) cosh(ν̃ − 2τ1 ) cos(λz) − cos(σ − S) sinh(ν̃ − 2τ1 ) sin(λz) ̸= λBz (⃗x),

because of the arguments of the hyperbolic functions.

                                                         9

## Page 10

(a) Enclosed volume V (δ)                              (b) Volume-averaged βV




Figure 7: Enclosed volume V (δ) and volume-averaged plasma beta βV (with boundary pressure
pb = 0) vs. τ1 for the sheared-ι equilibrium family with δ = 0.14, S = 1.4, and λ = 1.6. Both
quantities are even in τ1 and decrease monotonically with both |τ1 | and ϵ.


    Because ν̃(ζ) is invariant under a half-turn ζ ↦→ ζ + π, the equilibrium retains Nfp = 2
discrete rotational symmetry for all τ1 , so the stellarator-symmetric case τ1 = 0 obeys the
cross-section symmetry in Eq. (14). This is shown in Figure 8a with ϵ = 1.2, S = 1.4, λ = 1.6,
and δ = 0.14. As shown in Figures 8b and 8c, a nonzero τ1 leaves the magnetic axis fixed
at z = 0 while tilting the ϕ = 0 and ϕ = π/2 cross-sections and breaking the vertical mirror
symmetry between ϕ = π/4 and ϕ = 3π/4.

            (a) τ1 = 0                      (b) τ1 = −0.40                    (c) τ1 = 0.40




Figure 8: Same as Figure 4 for the sheared-ι equilibrium family across τ1 . Subfigure (a) with τ1 =
0 is stellarator symmetric, with symmetric cross-sections at ϕ = 0, π/2 and mirror-symmetric
pairs at ϕ = π/4, 3π/4, whereas nonzero τ1 in (b) and (c) breaks both symmetries.


3.5   Ideal-MHD interchange stability
As in Section 2, the plasma pressure in Eq. (18) decreases strictly away from the magnetic axis
(dp/dψ = −1/λ2 < 0). Because the rotational transform profile ι(ψ) is sheared (ι′ (ψ) ̸= 0),
e.g. see Figure 6, stability against localized interchange modes around rational flux surfaces is
governed by the Mercier criterion [22, 24, 25]

                         DMercier := Dshear + Dcurrent + Dwell + Dgeodesic ≥ 0.               (24)




                                                  10

## Page 11

On a constant-ψ flux surface Σψ with surface area element dΣ, enclosed toroidal flux Φt (ψ),
and current density J⃗ := ∇ × B,
                              ⃗ the four contributions are

                     1         dι 2
                         (︃         )︃
           Dshear :=                ≥ 0,                                                            (25)
                     4        dΦt
                                              J⃗ − 2πI ′ (Φt )B
                                                              ⃗ ·B  ⃗
                                                (︁                    )︁
                               dι
                                         ∫︂
         Dcurrent := − sgn(G)                                         dΣ,                           (26)
                              dΦt         Σψ        |∇Φt |3
                                                                      |⃗
                              (︄                              )︄ ∫︂
                     dp            d2 V   dp         dΣ                B|2 dΣ
                                             ∫︂
            Dwell :=                    −                                                 ,         (27)
                     dΦt           dΦ2t   dΦt        Σψ | ⃗
                                                         B|2 |∇Φt |        Σψ   |∇Φt |3
                                         )︄2 (︄∫︂
                              J⃗ · B
                                   ⃗                 |⃗                  (J⃗ · ⃗
                       (︄∫︂                                   )︄(︄∫︂                  )︄
                                                      B|2                      B)2
        Dgeodesic :=                 3
                                       dΣ −               3
                                                            dΣ                      dΣ ≤ 0,         (28)
                          Σψ |∇Φt |              Σψ |∇Φt |          Σψ | ⃗
                                                                        B|2 |∇Φt |3
where G(Φt ) and I(Φt ) are the Boozer covariant current profiles; see [25] for more details.
    On a rational surface ι(ψ) = m/n, where closed field lines complete m poloidal turns in n
toroidal turns, substituting Eq. (23) gives the specific volume
                              dV    1
                                         ∮︂
                                               dℓ          2π ∫︂
                                                                     dχ
                                  =               = ι(ψ)                        .                   (29)
                                               ⃗
                                                              √︂
                              dΦt   n         |B|        0      1 − 2ψ sin2 (χ)
Because Dshear ≥ 0 is stabilizing, Dgeodesic ≤ 0 is destabilizing by the Cauchy–Schwarz in-
equality, and Dcurrent is comparatively small, stability depends heavily on Dwell . For Dwell in
Eq. (27) to be stabilizing, the equilibrium must have a magnetic well (d2 V /dΦ2t < 0), meaning
that dV /dΦt decreases outward with ψ. However, the integral over χ in Eq. (29) increases
with ψ, so the product composing dV /dΦt only decreases outward when ι(ψ) decreases steeply
enough with ψ to outweigh the growth of the integral.
    Figure 9 shows contour plots of minψ DMercier (ψ) over ψ/δ ∈ [0.05, 1] (with δ = 0.04)
across the parameters, separating the Mercier-unstable region (blue) from the Mercier-stable
region (red). Increasing |τ1 | or decreasing S or ϵ steepens the outward decrease of ι(ψ) to
form a magnetic well, while increasing λ lowers the pressure gradient and strengthens Dshear ,
expanding the Mercier-stable region.

              (a)                                          (b)                                (c)




Figure 9: Contour plots of minψ DMercier (ψ) over ψ/δ ∈ [0.05, 1] (with δ = 0.04) showing the
Mercier-unstable (blue) and Mercier-stable (red) regimes across (a) (τ1 , S) with ϵ = 0.6 and
λ = 10, (b) (τ1 , ϵ) with S = 0.85 and λ = 10, and (c) (τ1 , λ) with S = 0.85 and ϵ = 0.6.



4    Conclusions and future directions
We have presented two multi-parameter families of exact, smooth, non-axisymmetric three-
dimensional ideal magnetohydrodynamic equilibria with nested toroidal flux surfaces and non-
constant pressure that break stellarator symmetry and satisfy the Hamada condition. Both fam-
ilies generalize the stellarator-symmetric solutions recently discovered by Landreman [1] through

                                                            11

## Page 12

a single continuous symmetry-breaking parameter that recovers the corresponding stellarator-
symmetric equilibrium when set to zero.
    In Section 2, including an odd-in-z term in the Solov’ev equilibrium [3] prior to horizon-
tal coordinate stretching deforms both the magnetic axis and the surrounding flux surfaces.
In Section 3, introducing a complex phase shift leaves the planar elliptical magnetic axis un-
changed while tilting and compressing the surrounding flux surfaces. As shown in Sections 2.5
and 3.5, while the constant-rotational-transform family of Section 2 is unconditionally unsta-
ble to ideal-MHD interchange modes, the sheared-rotational-transform family of Section 3 ad-
mits both Mercier-unstable and Mercier-stable equilibria depending on the parameter regimes.
These analytical solutions, together with their extension to anisotropic plasma pressure in Ap-
pendix A, provide additional closed-form reference benchmarks for verifying three-dimensional
MHD equilibrium solvers across their full non-stellarator-symmetric Fourier solution spaces, as
demonstrated with DESC [18, 19] in Appendix B.
    Beyond serving as extended verification benchmarks for three-dimensional equilibrium codes,
these solutions demonstrate that smooth closed-form non-axisymmetric toroidal equilibria with
finite rotational transform are not isolated artifacts of discrete stellarator symmetry. Future
work could seek broader classes of exact equilibria.


5    Use of AI tools
This work was carried out using Gemini 4 running as a small team of agents in Google Antigrav-
ity, an agentic development environment. Given Landreman [1] and a list of the open questions
it raised, the agents proposed the generalized solutions that remove the stellarator-symmetry as-
sumption. Promising candidates appeared within hours. Gemini 4 Argon was also used to draft
parts of the manuscript and write symbolic and numerical verification code. The authors chose
the problem, steered the agents, and ran several rounds of adversarial review. Every derivation
was independently re-derived and checked symbolically by the authors. The authors refined the
interpretation and rewrote the manuscript, and take full responsibility for its content.




                                               12

## Page 13

A     Extension to anisotropic plasma pressure
In auxiliary-heated fusion plasmas, neutral beam injection and ion or electron cyclotron reso-
nance heating can generate pressure anisotropy, where the plasma pressures parallel (p∥ ) and
                                          ⃗ differ. For a gyrotropic plasma [6, 26], the pressure
perpendicular (p⊥ ) to the magnetic field B
tensor P ∈ R 3×3 is
                                                           p∥ − p⊥
                            P := p⊥ I + AB  ⃗ ⊤,
                                           ⃗B         A :=         ,                         (30)
                                                             |⃗
                                                              B|2
where I ∈ R3×3 is the identity tensor and A is the dimensionless pressure anisotropy function.
Replacing the isotropic pressure gradient ∇p in Eq. (1) with the pressure tensor divergence
∇ · P , the static anisotropic MHD equilibrium equations become
    ⃗ B
 (∇×B)× ⃗ = ∇·P = ∇p⊥ +(B·∇)(A
                        ⃗      ⃗
                               B),                     ⃗ = 0,
                                                     ∇·B              ⃗
                                                                      B·∇ψ = 0,           ⃗
                                                                                          B·(∇·P ) = 0. (31)

    Following transformation methods that map isotropic MHD equilibria to anisotropic equi-
                    ⃗ 0 and p0 denote any isotropic MHD equilibrium satisfying Eqs. (1)–(2) (such
libria [27–29], let B
as the two families in Sections 2 and 3). We rescale B      ⃗ 0 across flux surfaces by an arbitrary
smooth positive profile g(ψ) > 0 and take the anisotropy function A(ψ) in Eq. (30) to be a flux
function:
                ⃗ := g B
                B       ⃗ 0,    ∇·B⃗ = g∇ · B ⃗ 0 + ∂g B
                                                       ⃗ 0 · ∇ψ = 0,       ⃗ · ∇ψ = 0.
                                                                           B                    (32)
                                                    ∂ψ
Substituting Eq. (32) into Eq. (31) yields
                         ⃗ 2                              ⃗ 0 |2 ∂ (1 − A)g 2
                   (︄            )︄       (︄                           (︁         )︁ )︄
                       A|B|                              |B
                                                     2 ∂p0
                ∇ p⊥ +                =    (1 − A)g    −                                  ∇ψ.
                         2                          ∂ψ     2          ∂ψ

Choosing the profiles g(ψ) and A(ψ) < 1 to satisfy the coupling relation

                              (1 − A)g 2 = c0 ,        with        c0 ∈ R>0 ,

gives the following closed-form pressures
                      ⃗ 2
                    A|B|                        (︁            )︁                    p∥ + p ⊥ ⃓
                                                                                                ⃓
        p⊥,∥ = p̄ ∓       ,      p̄ := pb + c0 p0 − p0 (δ) ,          pb := p̄(δ) =          ⃓    .
                      2                                                                2     ⃓
                                                                                              ψ=δ

These solutions provide a broad family of exact benchmarks for three-dimensional anisotropic
equilibrium solvers such as DESC [18] (see Appendix B). Bhattacharjee et al. [12] present a
related application of this transformation to general isotropic equilibria and develop explicit
examples from exact three-dimensional vacuum magnetic fields [9], whereas here we apply it to
the non-stellarator-symmetric finite-pressure equilibria of Sections 2 and 3.


B     Numerical verification with DESC
 We use the analytical equilibria of Sections 2 and 3 and the anisotropic-pressure extension of
 Appendix A to benchmark the three-dimensional pseudospectral MHD equilibrium solver DESC
 (version 0.17.3) [18,
                   √︁ 19, 30, 31]. DESC parameterizes flux surfaces by the normalized toroidal
 flux radius ρ := Φt (ψ)/Φt (δ) ∈ [0, 1], where Φt (ψ) is the toroidal magnetic flux enclosed by
 the surface ψ. Supplied only with the boundary surface ψ = δ, total enclosed toroidal flux
 Φt (δ), rotational transform ι(ρ), and pressure profiles (p(ρ) in the isotropic cases, or the radial
 profile A(ρ) and three-dimensional Fourier–Zernike profile p⊥ (ρ, θ, ϕ) in the anisotropic case),
 DESC solves the fixed-boundary inverse equilibrium problem for the flux-surface coordinates
⃗xDESC (ρ, θ, ϕ) in a non-stellarator-symmetric global Fourier–Zernike basis truncated at radial
 degree L and poloidal and toroidal Fourier mode numbers M and N . Evaluating the analytical

                                                     13

## Page 14

fields at the DESC flux-surface points ⃗xDESC , we quantify convergence via the relative errors in
the magnetic field, flux surfaces, and magnetic axis:

           ⃗ DESC − B(⃗
          ∥B        ⃗ xDESC )∥2             ∥ψ(⃗xDESC ) − ψ(ρ)∥2               ∥⃗xaxis,DESC − ⃗xaxis ∥2
  εB⃗ =                         ,    εψ =                        ,   εaxis =                            ,
                ⃗ xDESC )∥2
              ∥B(⃗                                ∥ψ(ρ)∥2                              ∥⃗xaxis ∥2

where ∥ · ∥2 denotes the discrete Euclidean 2-norm over a uniform grid of (Nρ , Nθ , Nϕ ) =
(9, 32, 16) points in (ρ, θ, ϕ) ∈ [0.15, 0.95] × [0, 2π) × [0, π) (with ⃗xaxis evaluated at ρ = 0). Each
configuration is solved with DESC’s lsq-exact least-squares optimizer at its default stopping
tolerances, where each solution warm-starts the next.
    Figure 10 shows these error metrics as a function of spectral resolution for three represen-
tative configurations: (a) the isotropic ι = 2 equilibrium of Section 2 with ϵ = 0.5, τ0 = 0.5,
δ = 1/64, and pb = 0; (b) the isotropic sheared-ι equilibrium of Section 3 with ϵ = 0.60,
S = 1.10, λ = 0.90, τ1 = 0.35, δ = 0.04, and pb = 0; and (c) the anisotropic Section 2 equi-
librium of Appendix A with ϵ = 0.5, τ0 = 0.5, δ = 1/64, A(ψ) = 0.20 − 0.05 ψ/δ, c0 = 1,
g(ψ) = [1 − A(ψ)]−1/2 , and pb = 0.20. Across all three benchmarks, the errors decay expo-
nentially with spectral resolution, mutually verifying the analytical solutions and the numerical
solver. A related anisotropic DESC verification for vacuum-seeded equilibria is given in Bhat-
tacharjee et al. [12]; the anisotropic case here breaks stellarator symmetry.

    (a) Section 2 (isotropic)          (b) Section 3 (isotropic)        (c) Appendix A (anisotropic)




Figure 10: Spectral convergence of DESC toward the exact analytical equilibria versus spectral
resolution L = M = N for (a) the isotropic ι = 2 equilibrium of Section 2, (b) the isotropic
sheared-ι equilibrium of Section 3, and (c) the anisotropic Section 2 equilibrium of Appendix A.



References
 [1] M. Landreman. Analytic toroidal 3D MHD equilibria and steady Euler flows with invariant
     surfaces. arXiv preprint arXiv:2609.26742, 2026.

 [2] V. D. Shafranov. Plasma equilibrium in a magnetic field. In M. A. Leontovich, editor,
     Reviews of Plasma Physics, volume 2, pages 103–151. Consultants Bureau, New York,
     1966.

 [3] L. S. Solov’ev. The theory of hydromagnetic stability of toroidal plasma configurations.
     Soviet Physics JETP, 26(2):400–407, 1968.

 [4] S. B. Zheng, A. J. Wootton, and E. R. Solano. Analytical tokamak equilibrium for shaped
     plasmas. Physics of Plasmas, 3(3):1176–1178, 1996.

 [5] A. J. Cerfon and J. P. Freidberg. “One size fits all” analytic solutions to the Grad–Shafranov
     equation. Physics of Plasmas, 17(3):032502, 2010.

                                                  14

## Page 15

[6] H. Grad. Toroidal containment of a plasma. The Physics of Fluids, 10(1):137–154, 1967.
 [7] D. Lortz. Über die Existenz toroidaler magnetohydrostatischer Gleichgewichte ohne Rota-
     tionstransformation. Zeitschrift für angewandte Mathematik und Physik (ZAMP), 21(2):
     198–211, 1970.
 [8] J. Gómez-Serrano, L. Liehr, and M. A. Taylor. Counterexamples to Grad’s conjecture.
     arXiv preprint arXiv:2609.24739, 2026.
 [9] W. Sengupta, A. Bhattacharjee, T. J. Klotz, A. O. Brown, J. W. Burby, V. N. Duarte,
     S. Patil, and S. Buller. Exact nonsymmetric vacuum magnetic fields with nested toroidal
     surfaces. arXiv preprint arXiv:2610.28466, 2026.
[10] O. E. López. Exact nonsymmetric vacuum magnetic field with nested toroidal flux surfaces
     and nonzero rotational transform. arXiv preprint arXiv:2610.29921, 2026.
[11] W. Sengupta, A. Bhattacharjee, T. J. Klotz, and A. O. Brown. Exact force-free
     three-dimensional toroidal equilibria and the sawtooth q(0) problem. arXiv preprint
     arXiv:2611.31603, 2026.
[12] A. Bhattacharjee, W. Sengupta, V. N. Duarte, and L. Fu. Exact analytic anisotropic three-
     dimensional equilibria with nested magnetic surfaces, confined drift orbits and without
     spatial symmetry. arXiv preprint arXiv:2611.10786, 2026.
[13] O. Issan, L. José, M. Landreman, J. Citrin, and B. Tracey. Non-axisymmetric MHD
     equilibria with an arbitrary number of field periods. arXiv preprint arXiv:2611.07672,
     2026.
[14] A. Enciso, J. Peñafiel-Tomás, and D. Peralta-Salas. Counterexamples to Grad’s conjecture
     of any knot type. arXiv preprint arXiv:2611.21574, 2026.
[15] R. L. Dewar and S. R. Hudson. Stellarator symmetry. Physica D: Nonlinear Phenomena,
     112(1–2):275–280, 1998.
[16] S. P. Hirshman and J. C. Whitson. Steepest-descent moment method for three-dimensional
     magnetohydrodynamic equilibria. The Physics of Fluids, 26(12):3553–3568, 1983.
[17] S. R. Hudson, R. L. Dewar, G. Dennis, M. J. Hole, M. McGann, G. von Nessi, and S. Laz-
     erson. Computation of multi-region relaxed magnetohydrodynamic equilibria. Physics of
     Plasmas, 19(11):112502, 2012.
[18] D. W. Dudt and E. Kolemen. DESC: a stellarator equilibrium solver. Physics of Plasmas,
     27(10), 2020.
[19] D. Panici, R. Conlin, D. W. Dudt, K. Unalmis, and E. Kolemen. The DESC stellarator
     code suite. Part 1. Quick and accurate equilibria computations. Journal of Plasma Physics,
     89(3):955890303, 2023.
[20] S. Hamada. Hydromagnetic equilibria and their proper coordinates in a torus with inho-
     mogeneous magnetic field. Nuclear Fusion, 2(1-2):23–37, 1962.
[21] I. B. Bernstein, E. A. Frieman, M. D. Kruskal, and R. M. Kulsrud. An energy principle for
     hydromagnetic stability problems. Proceedings of the Royal Society of London. Series A,
     Mathematical and Physical Sciences, 244(1236):17–40, 1958. doi: 10.1098/rspa.1958.0023.
[22] C. Mercier. Equilibrium and stability of a toroidal magnetohydrodynamic system in the
     neighbourhood of a magnetic axis. Nuclear Fusion, 4(3):213–226, 1964. doi: 10.1088/
     0029-5515/4/3/008.

                                              15

## Page 16

[23] J. P. Freidberg. Ideal MHD. Cambridge University Press, Cambridge, 2014. doi: 10.1017/
     CBO9780511795046.

[24] F. Bauer, O. Betancourt, and P. Garabedian. Magnetohydrodynamic Equilibrium and
     Stability of Stellarators. Springer-Verlag, New York, 1984.

[25] M. Landreman and R. Jorge. Magnetic well and Mercier stability of stellarators near
     the magnetic axis. Journal of Plasma Physics, 86(5):905860510, 2020. doi: 10.1017/
     S002237782000121X.

[26] G. F. Chew, M. L. Goldberger, and F. E. Low. The Boltzmann equation and the one-fluid
     hydromagnetic equations in the absence of particle collisions. Proceedings of the Royal
     Society of London. Series A, 236:112–118, 1956.

[27] C. Mercier and M. Cotsaftis. Equilibre et stabilité d’un plasma en symétrie de révolution
     avec pression anisotrope. Nuclear Fusion, 1:121–124, 1961.

[28] R. A. Clemente. Anisotropic axisymmetric equilibria via an analytic method. Nuclear
     Fusion, 33(6):963–965, 1993.

[29] A. F. Cheviakov and O. I. Bogoyavlenskij. Exact anisotropic MHD equilibria. Journal of
     Physics A: Mathematical and General, 37(30):7593–7607, 2004.

[30] R. Conlin, D. W. Dudt, D. Panici, and E. Kolemen. The DESC stellarator code suite. Part
     2. Perturbation and continuation methods. Journal of Plasma Physics, 89(3):955890305,
     2023.

[31] D. W. Dudt, R. Conlin, D. Panici, and E. Kolemen. The DESC stellarator code suite. Part
     3. Quasi-symmetry optimization. Journal of Plasma Physics, 89(2):955890201, 2023.




                                             16
