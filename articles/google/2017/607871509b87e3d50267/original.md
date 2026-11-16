# Sharp Minima Can Generalize For Deep Nets

Source: https://arxiv.org/pdf/1703.04933

## Page 1

Sharp Minima Can Generalize For Deep Nets


                                                                  Laurent Dinh 1 Razvan Pascanu 2 Samy Bengio 3 Yoshua Bengio 1 4


                                                                  Abstract                                 approximate certain functions (e.g. Montufar et al., 2014;
                                              Despite their overwhelming capacity to overfit,              Raghu et al., 2016). Other works (e.g Dauphin et al., 2014;
                                              deep learning architectures tend to generalize rel-          Choromanska et al., 2015) have looked at the structure of




arXiv:1703.04933v2 [cs.LG] 15 May 2017
                                              atively well to unseen data, allowing them to be             the error surface to analyze how trainable these models are.
                                              deployed in practice. However, explaining why                Finally, another point of discussion is how well these mod-
                                              this is the case is still an open area of research.          els can generalize (Nesterov & Vial, 2008; Keskar et al.,
                                              One standing hypothesis that is gaining popularity,          2017; Zhang et al., 2017). These correspond, respectively,
                                              e.g. Hochreiter & Schmidhuber (1997); Keskar                 to low approximation, optimization and estimation error as
                                              et al. (2017), is that the flatness of minima of the         described by Bottou (2010).
                                              loss function found by stochastic gradient based             Our work focuses on the analysis of the estimation error. In
                                              methods results in good generalization. This pa-             particular, different approaches had been used to look at the
                                              per argues that most notions of flatness are prob-           question of why stochastic gradient descent results in solu-
                                              lematic for deep models and can not be directly              tions that generalize well (Bottou & LeCun, 2005; Bottou &
                                              applied to explain generalization. Specifically,             Bousquet, 2008). For example, Duchi et al. (2011); Nesterov
                                              when focusing on deep networks with rectifier                & Vial (2008); Hardt et al. (2016); Bottou et al. (2016); Go-
                                              units, we can exploit the particular geometry of pa-         nen & Shalev-Shwartz (2017) rely on the concept of stochas-
                                              rameter space induced by the inherent symmetries             tic approximation or uniform stability (Bousquet & Elisseeff,
                                              that these architectures exhibit to build equivalent         2002). Another conjecture that was recently (Keskar et al.,
                                              models corresponding to arbitrarily sharper min-             2017) explored, but that could be traced back to Hochreiter
                                              ima. Furthermore, if we allow to reparametrize               & Schmidhuber (1997), relies on the geometry of the loss
                                              a function, the geometry of its parameters can               function around a given solution. It argues that flat minima,
                                              change drastically without affecting its general-            for some definition of flatness, lead to better generalization.
                                              ization properties.                                          Our work focuses on this particular conjecture, arguing that
                                                                                                           there are critical issues when applying the concept of flat
                                                                                                           minima to deep neural networks, which require rethinking
                                         1    Introduction                                                 what flatness actually means.
                                         Deep learning techniques have been very successful in             While the concept of flat minima is not well defined, having
                                         several domains, like object recognition in images (e.g           slightly different meanings in different works, the intuition
                                         Krizhevsky et al., 2012; Simonyan & Zisserman, 2015;              is relatively simple. If one imagines the error as a one-
                                         Szegedy et al., 2015; He et al., 2016), machine transla-          dimensional curve, a minimum is flat if there is a wide
                                         tion (e.g. Cho et al., 2014; Sutskever et al., 2014; Bahdanau     region around it with roughly the same error, otherwise
                                         et al., 2015; Wu et al., 2016; Gehring et al., 2016) and speech   the minimum is sharp. When moving to higher dimen-
                                         recognition (e.g. Graves et al., 2013; Hannun et al., 2014;       sional spaces, defining flatness becomes more complicated.
                                         Chorowski et al., 2015; Chan et al., 2016; Collobert et al.,      In Hochreiter & Schmidhuber (1997) it is defined as the
                                         2016). Several arguments have been brought forward to jus-        size of the connected region around the minimum where the
                                         tify these empirical results. From a representational point of    training loss is relatively similar. Chaudhari et al. (2017)
                                         view, it has been argued that deep networks can efficiently       relies, in contrast, on the curvature of the second order struc-
                                            1                                                              ture around the minimum, while Keskar et al. (2017) looks
                                              Université of Montréal, Montréal, Canada 2 DeepMind, Lon-
                                         don, United Kingdom 3 Google Brain, Mountain View, United         at the maximum loss in a bounded neighbourhood of the
                                         States 4 CIFAR Senior Fellow. Correspondence to: Laurent Dinh     minimum. All these works rely on the fact that flatness
                                         <laurent.dinh@umontreal.ca>.                                      results in robustness to low precision arithmetic or noise in
                                                                                                           the parameter space, which, using an minimum description
                                         Proceedings of the 34 th International Conference on Machine      length-based argument, suggests a low expected overfitting.
                                         Learning, Sydney, Australia, 2017. JMLR: W&CP. Copyright
                                         2017 by the author(s).

## Page 2

Sharp Minima Can Generalize For Deep Nets

However, several common architectures and parametriza-           the literature.
tions in deep learning are already at odds with this conjec-
                                                                 Hochreiter & Schmidhuber (1997) defines a flat minimum
ture, requiring at least some degree of refinement in the
                                                                 as "a large connected region in weight space where the
statements made. In particular, we show how the geome-
                                                                 error remains approximately constant". We interpret this
try of the associated parameter space can alter the ranking
                                                                 formulation as follows:
between prediction functions when considering several mea-
sures of flatness/sharpness. We believe the reason for this      Definition 1. Given  > 0, a minimum θ, and a loss L,
contradiction stems from the Bayesian arguments about KL-        we define C(L, θ, ) as the largest (using inclusion as the
divergence made to justify the generalization ability of flat    partial order over the subsets of Θ) connected set containing
minima (Hinton & Van Camp, 1993). Indeed, Kullback-              θ such that ∀θ0 ∈ C(L, θ, ), L(θ0 ) < L(θ) + . The -
Liebler divergence is invariant to change of parameters          flatness will be defined as the volume of C(L, θ, ). We will
whereas the notion of "flatness" is not. The demonstrations      call this measure the volume -flatness.
of Hochreiter & Schmidhuber (1997) are approximately
based on a Gibbs formalism and rely on strong assumptions        In Figure 1, C(L, θ, ) will be the purple line at the top of
and approximations that can compromise the applicability         the red area if the height is  and its volume will simply be
of the argument, including the assumption of a discrete          the length of the purple line.
function space.                                                  Flatness can also be defined using the local curvature of the
                                                                 loss function around the minimum if it is a critical point 1 .
                                                                 Chaudhari et al. (2017); Keskar et al. (2017) suggest that
2       Definitions of flatness/sharpness                        this information is encoded in the eigenvalues of the Hessian.
                                                                 However, in order to compare how flat one minimum versus
                                                                 another, the eigenvalues need to be reduced to a single
                                                                 number. Here we consider the spectral norm and trace of
                                                                 the Hessian, two typical measurements of the eigenvalues
    L
                                                                 of a matrix.
                                                                 Additionally Keskar et al. (2017) defines the notion of -
                                θ                                sharpness. In order to make proofs more readable, we will
                                                                 slightly modify their definition. However, because of norm
Figure 1: An illustration of the notion of flatness. The         equivalence in finite dimensional space, our results will
loss L as a function of θ is plotted in black. If the height     transfer to the original definition in full space as well. Our
of the red area is , the width will represent the volume        modified definition is the following:
-flatness. If the width is 2, the height will then represent   Definition 2. Let B2 (, θ) be an Euclidean ball centered
the -sharpness. Best seen with colors.                          on a minimum θ with radius . Then, for a non-negative
                                                                 valued loss function L, the -sharpness will be defined as
For conciseness, we will restrict ourselves to supervised        proportional to
scalar output problems, but several conclusions in this pa-                    maxθ0 ∈B2 (,θ) L(θ0 ) − L(θ)
                                                                                                             
per can apply to other problems as well. We will consider                                                      .
                                                                                          1 + L(θ)
a function f that takes as input an element x from an in-
put space X and outputs a scalar y. We will denote by fθ
the prediction function. This prediction function will be        In Figure 1, if the width of the red area is 2 then
                                                                                                                     the height
parametrized by a parameter vector θ in a parameter space        of the red area is maxθ0 ∈B2 (,θ) L(θ0 ) − L(θ) .
Θ. Often, this prediction function will be over-parametrized     -sharpness can be related to the spectral norm of the Hes-
and two parameters (θ, θ0 ) ∈ Θ2 that yield the same pre-        sian. Indeed, a second-order Taylor expansion of L around
diction function everywhere, ∀x ∈ X , fθ (x) = fθ0 (x), are      a critical point minimum is written
called observationally equivalent. The model is trained to
minimize a continuous loss function L which takes as argu-                               1 0
                                                                        L(θ0 ) = L(θ) +    (θ − θ) (∇2 L)(θ)(θ0 − θ)T
ment the prediction function fθ . We will often think of the                             2
loss L as a function of θ and adopt the notation L(θ).                             + o(kθ0 − θk22 ).
The notion of flatness/sharpness of a minimum is relative,       In this second order approximation, the -sharpness at θ
therefore we will discuss metrics that can be used to com-
                                                                    1
pare the relative flatness between two minima. In this sec-           In this paper, we will often assume that is the case when
tion we will formalize three used definitions of flatness in     dealing with Hessian-based measures in order to have them well-
                                                                 defined.

## Page 3

Sharp Minima Can Generalize For Deep Nets

would be

                       (∇2 L)(θ)       2
                                  2        .
                        2 1 + L(θ)


3     Properties of Deep Rectified
      Networks
Before moving forward to our results, in this section we first           θ2
introduce the notation used in the rest of paper. Most of our
results, for clarity, will be on the deep rectified feedforward
networks with a linear output layer that we describe below,
though they can easily be extended to other architectures
(e.g. convolutional, etc.).
Definition 3. Given K weight matrices (θk )k≤K with nk =                                           θ1
                        PK
dim vec(θk ) and n = k=1 nk , the output y of a deep
rectified feedforward networks with a linear output layer is:         Figure 2: An illustration of the effects of non-negative ho-
                                                                      mogeneity. The graph depicts level curves of the behavior
                                                                      of the loss L embedded into the two dimensional param-
                                                   
   y = φrect φrect · · · φrect (x · θ1 ) · · · · θK−1 · θK ,
                                                                      eter space with the axis given by θ1 and θ2 . Specifically,
                                                                      each line of a given color corresponds to the parameter as-
where
                                                                      signments (θ1 , θ2 ) that result observationally in the same
                                                                      prediction function fθ . Best seen with colors.
    • x is the input to the model, a high-dimensional vector

    • φrect is the rectified elementwise activation func-             If one defines a measure for the change in the behavior of
      tion (Jarrett et al., 2009; Nair & Hinton, 2010;                the model, which can be done under some assumptions,
      Glorot et al., 2011), which is the positive part                then, it can be used to define, at any point in the parameter
      (zi )i 7→ (max(zi , 0))i .                                      space, a metric that says what is the equivalent change in
                                                                      the parameters for a unit of change in the behavior of the
    • vec reshapes a matrix into a vector.
                                                                      model. As it turns out, for neural networks, this metric is
                                                                      not constant over Θ. Intuitively, the metric is related to
Note that in our definition we excluded the bias terms, usu-          the curvature, and since neural networks can be highly non-
ally found in any neural architecture. This is done mainly            linear, the curvature will not be constant. See Amari (1998);
for convenience, to simplify the rendition of our arguments.          Pascanu & Bengio (2014) for more details. Coming back
However, the arguments can be extended to the case that               to the concept of flatness or sharpness of a minimum, this
includes biases (see Appendix B). Another choice is that of           metric should define the flatness.
the linear output layer. Having an output activation func-
tion does not affect our argument either: since the loss is a         However, the geometry of the parameter space is more com-
function of the output activation, it can be rephrased as a           plicated. Regardless of the measure chosen to compare two
function of linear pre-activation.                                    instantiations of a neural network, because of the structure
                                                                      of the model, it also exhibits a large number of symmet-
Deep rectifier models have certain properties that allows             ric configurations that result in exactly the same behavior.
us in section 4 to arbitrary manipulate the flatness of a             Because the rectifier activation has the non-negative homo-
minimum.                                                              geneity property, as we will see shortly, one can construct a
An important topic for optimization of neural networks is             continuum of points that lead to the same behavior, hence
understanding the non-Euclidean geometry of the param-                the metric is singular. Which means that one can exploit
eter space as imposed by the neural architecture (see, for            these directions in which the model stays unchanged to
example Amari, 1998). In principle, when we take a step               shape the neighbourhood around a minimum in such a way
in parameter space what we expect to control is the change            that, by most definitions of flatness, this property can be
in the behavior of the model (i.e. the mapping of the input           controlled. See Figure 2 for a visual depiction, where the
x to the output y). In principle we are not interested in             flatness (given here as the distance between the different
the parameters per se, but rather only in the mapping they            level curves) can be changed by moving along the curve.
represent.

## Page 4

Sharp Minima Can Generalize For Deep Nets

Let us redefine, for convenience, the non-negative homo-          4     Deep Rectified networks and flat
geneity property (Neyshabur et al., 2015; Lafond et al., 2016)
below. Note that beside this property, the reason for study-
                                                                        minima
ing the rectified linear activation is for its widespread adop-   In this section we exploit the resulting strong non-
tion (Krizhevsky et al., 2012; Simonyan & Zisserman, 2015;        identifiability to showcase a few shortcomings of some
Szegedy et al., 2015; He et al., 2016).                           definitions of flatness. Although α-scale transformation
Definition 4. A given a function φ is non-negative homoge-        does not affect the function represented, it allows us to sig-
neous if                                                          nificantly decrease several measures of flatness. For another
                                                                  definition of flatness, α-scale transformation show that all
            ∀(z, α) ∈ R × R+ , φ(αz) = αφ(z)                      minima are equally flat.

.                                                                 4.1    Volume -flatness
Theorem 1. The rectified function φrect (x) = max(x, 0)           Theorem 2. For a one-hidden layer rectified neural network
is non-negative homogeneous.                                      of the form
                                                                                     y = φrect (x · θ1 ) · θ2 ,
Proof. Follows trivially from the constraint that α > 0,          and a minimum θ = (θ1 , θ2 ), such that θ1 6= 0 and θ2 6= 0,
given that x > 0 ⇒ αx > 0, iff α > 0.                             ∀ > 0 C(L, θ, ) has an infinite volume.

                                                                  We will not consider the solution θ where any of the weight
                                                                  matrices θ1 , θ2 is zero, θ1 = 0 or θ2 = 0, as it results
For a deep rectified neural network it means that:                in a constant function which we will assume to give poor
                                                                  training performance. For α > 0, the α-scale transformation
                       
       φrect x · (αθ1 ) · θ2 = φrect (x · θ1 ) · (αθ2 ),          Tα : (θ1 , θ2 ) 7→ (αθ1 , α−1 θ2 ) has Jacobian determinant
                                                                  αn1 −n2 , where
                                                                                                                  
                                                                                  once again n1 = dim vec(θ1 ) and n2 =
meaning that for this one (hidden) layer neural network,          dim vec(θ2 ) . Note that the Jacobian determinant of this
the parameters (αθ1 , θ2 ) is observationally equivalent to       linear transformation is the change in the volume induced
(θ1 , αθ2 ). This observational equivalence similarly holds       by Tα and Tα ◦ Tβ = Tαβ . We show below that there is
for convolutional layers.                                         a connected region containing θ with infinite volume and
                                                                  where the error remains approximately constant.
Giventhis non-negative homogeneity, if (θ1 , θ2 ) 6= (0, 0)
then (αθ1 , α−1 θ2 ), α > 0 is an infinite set of obser-          Proof. We will first introduce a small region with approxi-
vationally equivalent parameters, inducing a strong non-          mately constant error around θ with non-zero volume. Given
identifiability in this learning scenario. Other models like       > 0 and if we consider the loss function continuous with
deep linear networks (Saxe et al., 2013), leaky rectifiers (He    respect to the parameter, C(L, θ, ) is an open set containing
et al., 2015) or maxout networks (Goodfellow et al., 2013)        θ. Since we also have θ1 6= 0 and θ2 6= 0, let r > 0 such
also have this non-negative homogeneity property.                 that the L∞ ball B∞ (r, θ) is in C(L, θ, ) and has empty
In what follows we will rely on such transformations, in          intersection with {θ0 , θ10 = 0}. Let v = (2r)n1 +n2 > 0 the
particular we will rely on the following definition:              volume of B∞ (r, θ).
Definition 5. For a single hidden layer rectifier feedforward     Since the Jacobian determinant of Tα is the multiplicative
                                                                                                                           
network we define the family of transformations                   change of induced by Tα , the volume of Tα B∞ (r, θ) is
                                                                  vαn1 −n2 . If n1 6=
                                                                                     n2 , we can arbitrarily grow the volume
               Tα : (θ1 , θ2 ) 7→ (αθ1 , α−1 θ2 )                 of Tα B∞ (r, θ) , with error within an -interval of L(θ),
                                                                  by having α tends to +∞ if n1 > n2 or to 0 otherwise.
which we refer to as a α-scale transformation.
                                                                                                        
                                                                  If n1 = n2 , ∀α0 > 0, Tα0 B∞ (r, θ) has volume v. Let
                                                                                               
Note that a α-scale transformation will not affect the gener-     C 0 = α0 >0 Tα0 B∞ (r, θ) . C 0 is a connected region
                                                                          S
alization, as the behavior of the function is identical. Also     where the error remains approximately constant, i.e. within
while the transformation is only defined for a single layer       an -interval of L(θ).
rectified feedforward network, it can trivially be extended
                                                                            kθ1 k∞ +r
to any architecture having a single rectified network as a        Let α = 2 kθ 1 k∞ −r
                                                                                       . Since
submodule, e.g. a deep rectified feedforward network. For
simplicity and readability we will rely on this definition.                  B∞ (r, θ) = B∞ (r, θ1 ) × B∞ (r, θ2 ),

## Page 5

Sharp Minima Can Generalize For Deep Nets

                                                                             curvature (e.g. Desjardins et al., 2015; Salimans & Kingma,
                                                                             2016). In this section we look at two widely used measures
                                                                             of the Hessian, the spectral radius and trace, showing that
                                                                             either of these values can be manipulated without actually
      C0                                                                     changing the behavior of the function. If the flatness of a
                                                                             minimum is defined by any of these quantities, then it could
                                                                             also be easily manipulated.
            B∞ (r 0, θ)
                                                                             Theorem 3. The gradient and Hessian of the loss L with
                                                                             respect to θ can be modified by Tα .
                          Tα (B∞ (r 0, θ))

                                             Tα2 (B∞ (r 0, θ))               Proof.

                                                                                            L(θ1 , θ2 ) = L(αθ1 , α−1 θ2 ),

                                                                             we have then by differentiation
                                                                                                                                                    
                                                                                                                 −1              αIn1        0
Figure 3: An illustration of how we build different dis-                        (∇L)(θ1 , θ2 ) = (∇L)(αθ1 , α         θ2 )
                                                                                                                                  0        α−1 In2
joint volumes using Tα . In this two-dimensional exam-
                                                                                                                                 α−1 In1
                                                                                                                                                    
ple, Tα B∞ (r0 , θ) and B∞ (r0 , θ) have the
                                            same volume.                                     −1                                              0
                                                                             ⇔ (∇L)(αθ1 , α        θ2 ) = (∇L)(θ1 , θ2 )
      0               0        2       0
B∞ (r , θ), Tα B∞ (r , θ) , Tα B∞ (r , θ) , . . . will there-                                                                      0         αIn2
fore be a sequence of disjoint constant volumes. C 0 will
therefore have an infinite volume. Best seen with colors.                    and

                                                                             (∇2 L)(αθ1 , α−1 θ2 )
                                                                                 −1                                  −1                           
where × is the Cartesian set product, we have                                     α In1        0                       α In1                 0
                                                                              =                      (∇2 L)(θ1 , θ2 )                                    .
                                                                                     0      αIn2                         0                  αIn2
  Tα B∞ (r, θ) = B∞ (αr, αθ1 ) × B∞ (α−1 r, α−1 θ2 ).
                

                           
Therefore, Tα B∞ (r, θ) ∩ B∞ (r, θ) = ∅ (see Figure 3).
                                                                           Sharpest direction Through these transformations we
Similarly, B∞ (r, θ), Tα B∞ (r, θ) , Tα2 B∞ (r, θ) , . . .
                                                                             can easily find, for any critical point which is a minimum
are disjoint and have volume v.              We have also
                                                                             with non-zero Hessian, an observationally equivalent param-
Tαk B∞ (r0 , θ) = Tαk B∞ (r0 , θ) ∈ C 0 . The vol-
                                        
                                                                             eter whose Hessian has an arbitrarily large spectral norm.
ume of C 0 is then lower bounded by 0 < v + v + v + · · ·
and is therefore infinite. C(L, θ, ) has then infinite volume               Theorem 4. For a one-hidden layer rectified neural network
too, making the volume -flatness of θ infinite.                             of the form

                                                                                               y = φrect (x · θ1 ) · θ2 ,
This theorem can generalize to rectified neural networks in
general with a similar proof. Given that every minimum                       and critical point θ = (θ1 , θ2 ) being a minimum
has an infinitely large region (volume-wise) in which the                    for L, such that (∇2 L)(θ) 6= 0, ∀M > 0, ∃α
error remains approximately constant, that means that every                                                               >
                                                                             0, (∇2 L) Tα (θ) 2 ≥ M where (∇2 L) Tα (θ) 2 is
minimum would be infinitely flat according to the volume                                                       
                                                                             the spectral norm of (∇2 L) Tα (θ) .
-flatness. Since all minima are equally flat, it is not possible
to use volume -flatness to gauge the generalization property
                                                                             Proof. The trace of a symmetric matrix is the sum of its
of a minimum.
                                                                             eigenvalues and a real symmetric matrix can be diagonalized
                                                                             in R, therefore if the Hessian is non-zero, there is one non-
4.2    Hessian-based measures                                                zero positive diagonal element. Without loss of generality,
The non-Euclidean geometry of the parameter space, cou-                      we will assume that this non-zero element of value γ > 0
pled with the manifolds of observationally equal behavior of                 corresponds to an element
                                                                                                         in θ1 . Therefore the Frobenius
the model, allows one to move from one region of the param-                  norm (∇2 L) Tα (θ) F of
eter space to another, changing the curvature of the model
without actually changing the function. This approach has                    (∇2 L)(αθ1 , α−1 θ2 )
                                                                                 −1                                 −1                            
been used with success to improve optimization, by moving                         α In1        0       2              α In1                  0
                                                                              =                      (∇ L)(θ1 , θ2 )                                     .
from a region of high curvature to a region of well behaved                          0      αIn2                        0                   αIn2

## Page 6

Sharp Minima Can Generalize For Deep Nets
                                                                                                        
is lower bounded by α−2 γ.                                           0, ∃α > 0 such that r − mink≤K (nk ) eigenvalues are
Since all norms are equivalent in finite dimension, there            greater than M .
exists a constant r > 0 such that r|||A|||F ≤ p
                                              |||A|||2 for all
                                                 rγ                                                          √
symmetric matrices A. So by picking
                                        α  <    M , we are          Proof. For simplicity, we will note M the principal
guaranteed that (∇2 L) Tα (θ) 2 ≥ M .                                square root of a symmetric √ positive-semidefinite matrix
                                                                     M . The eigenvalues of M are the square root of the
Any minimum with non-zero Hessian will be observation-               eigenvalues of M and are its p singular values. By defini-
ally equivalent to a minimum whose Hessian has an arbi-              tion, the singular values of (∇2 L)(θ)Dα are the square
trarily large spectral norm. Therefore for any minimum               root of the eigenvalues of Dα (∇2 L)(θ)Dα . Without loss
in the loss function, if there exists another minimum that           of generality, we consider mink≤K (nk ) = nK and choose
generalizes better then there exists another minimum that            ∀k < K, αk = β −1 and αK = β K−1 . Since Dα and
                                                                     p
generalizes better and is also sharper according the spectral           (∇2 L)(θ) are positive symmetric semi-definite matrices,
norm of the Hessian. The spectral norm of critical points’           we can apply the multiplicative Horn inequalities (Klyachko,
                                                                                                             p
Hessian becomes as a result less relevant as a measure of            2000) on singular values of the product (∇2 L)(θ)Dα :
potential generalization error. Moreover, since the spectral
norm lower bounds the trace for a positive semi-definite                ∀i ≤ n,j ≤ (n − nK ),
symmetric matrix, the same conclusion can be drawn for                          λi+j−n (∇2 L)(θ)Dα2 ≥ λi (∇2 L)(θ) β 2 .
                                                                                                                 
the trace.
                                                                                              r
                                                                                                       M
                                                                     By choosing β        >         , since we have
Many directions However, some notion of sharpness                                                 λr (∇2 L)(θ)
might take into account the entire eigenspectrum of the                                                
                                                                     ∀i ≤ r, λi (∇2 L)(θ) ≥ λr (∇2 L)(θ) > 0 we can
Hessian as opposed to its largest eigenvalue, for instance,          conclude that
Chaudhari et al. (2017) describe the notion of wide valleys,
allowing the presence of very few large eigenvalues. We                      ∀i ≤ (r − nK ),
can generalize the transformations between observationally
                                                                           λi (∇2 L)(θ)Dα2 ≥ λi+nk (∇2 L)(θ) β 2
                                                                                                              
equivalent parameters to deeper neural networks with K − 1
                                                                                             ≥ λr (∇2 L)(θ) β 2 > M.
                                                                                                           
hidden layers: for αk > 0, Tα : (θk )k≤K 7→ (αk θk )k∈K
     QK
with k=1 αk = 1. If we define
              −1                                  
                α1 In1        0     ···      0
                    0      α2−1 In2 · · ·    0                       It means that there exists
                                                                                             an observationally equivalent pa-
                                                  
      Dα = 
                                                  
                    ..        ..     . .      .
                                              .    
                    .         .         .    .                     rameter with at least r − mink≤K (nk ) arbitrarily large
                                           −1
                    0         0     · · · αK InK                     eigenvalues. Since Sagun et al. (2016) seems to suggests that
                                                                     rank deficiency in the Hessian is due to over-parametrization
then the first and second derivatives at Tα (θ) will be                                                                         
                                                                     of the model, one could conjecture that r − mink≤K (nk )
                           
              (∇L) Tα (θ) =(∇L)(θ)Dα                                 can be high for thin and deep neural networks, resulting in
             (∇2 L) Tα (θ) =Dα (∇2 L)(θ)Dα .
                                                                    a majority of large eigenvalues. Therefore, it would still
                                                                     be possible to obtain an equivalent parameter with large
We will show to which extent you can increase several               Hessian eigenvalues, i.e. sharp in multiple directions.
eigenvalues of (∇2 L) Tα (θ) by varying α.
Definition 6. For each n × n matrix A, we define the vector          4.3 -sharpness
λ(A) of sorted singular values of A with their multiplicity
λ1 (A) ≥ λ2 (A) ≥ · · · ≥ λn (A).                                    We have redefined for  > 0 the -sharpness of Keskar et al.
                                                                     (2017) as follow
If A is symmetric positive semi-definite, λ(A) is also the
                                                                                    maxθ0 ∈B2 (,θ) L(θ0 ) − L(θ)
                                                                                                                 
vector of its sorted eigenvalues.
                                                                                               1 + L(θ)
Theorem 5. For a (K − 1)-hidden layer rectified neural
network of the form                                                  where B2 (, θ) is the Euclidean ball of radius  centered
   y = φrect (φrect (· · · φrect (x · θ1 ) · · · ) · θK−1 ) · θK ,   on θ. This modification will demonstrate more clearly the
                                                                     issues of that metric as a measure of probable generaliza-
and critical point θ = (θk )k≤K being a minimum for L,              tion. If we use K = 2 and (θ1 , θ2 ) corresponding to a
such that (∇2 L)(θ) has rank r = rank (∇2 L)(θ) , ∀M >               non-constant function, i.e. θ1 6= 0 and θ2 6= 0, then we can

## Page 7

Sharp Minima Can Generalize For Deep Nets

                                                                   parametrization of the model.

    θ2     θ                                                       5.1    Model reparametrization
                                              θ0                   One thing that needs to be considered when relating flatness
     0                                                             of minima to their probable generalization is that the choice
                               θ1
                                                                   of parametrization and its associated geometry are arbitrary.
                                                                   Since we are interested in finding a prediction function in a
Figure 4: An illustration of how we exploit non-                   given family of functions, no reparametrization of this fam-
identifiability and its particular geometry to obtain sharper      ily should influence generalization of any of these functions.
minima: although θ is far from the θ2 = 0 line, the observa-       Given a bijection g onto θ, we can define new transformed
tionally equivalent parameter θ0 is closer. The green and red      parameter η = g −1 (θ). Since θ and η represent in different
circle centered on each of these points have the same radius.      space the same prediction function, they should generalize
Best seen with colors.                                             as well.
                                                                   Let’s call Lη = L ◦ g the loss function with respect to the
define α = kθ1k2 . We will now consider the observation-          new parameter η. We generalize the derivation of Subsec-
ally equivalent parameter Tα (θ1 , θ2 ) = ( kθθ11k2 , α−1 θ2 ).   tion 4.2:
                                                    −1
Given that kθ 1 k2 ≤ kθk2 , we have that (0, α θ2 ) ∈
                                                                                                
                                                                                Lη (η) = L g(η)
B2 , Tα (θ) , making the maximum loss in this neighbor-                                            
                                                                         ⇒ (∇Lη )(η) = (∇L) g(η) (∇g)(η)
hood at least as high as the best constant-valued function,
                                                                       ⇒ (∇2 Lη )(η) = (∇g)(η)T (∇2 L) g(η) (∇g)(η)
                                                                                                               
incurring relatively high sharpness. Figure 4 provides a
visualization of the proof.                                                               + (∇L) g(η) (∇2 g)(η).
                                                                                                        

For rectified neural network every minimum is observation-
                                                                   At a differentiable critical point, we have by definition
ally equivalent to a minimum that generalizes as well but                      
                                                                   (∇L) g(η) = 0, therefore the transformed Hessian at a
with high -sharpness. This also applies when using the
                                                                   critical point becomes
full-space -sharpness used by Keskar et al. (2017). We
can prove this similarly using the equivalence of norms                  (∇2 Lη )(η) = (∇g)(η)T (∇2 L) g(η) (∇g)(η).
                                                                                                             
in finite dimensional vector spaces and the fact that for
c > 0,  > 0,  ≤ (c + 1) (see Keskar et al. (2017)). We          This means that by reparametrizing the problem we can
have not been able to show a similar problem with random           modify to a large extent the geometry of the loss function so
subspace -sharpness used by Keskar et al. (2017), i.e.            as to have sharp minima of L in θ correspond to flat minima
a restriction of the maximization to a random subspace,            of Lη in η = g −1 (θ) and conversely. Figure 5 illustrates that
which could relate to the notion of wide valleys described         point in one dimension. Several practical (Dinh et al., 2014;
by Chaudhari et al. (2017).                                        Rezende & Mohamed, 2015; Kingma et al., 2016; Dinh
                                                                   et al., 2016) and theoretical works (Hyvärinen & Pajunen,
                                                                   1999) show how powerful bijections can be. We can also
By exploiting the non-Euclidean geometry and non-
                                                                   note that the formula for the transformed Hessian at a critical
identifiability of rectified neural networks, we were able to
                                                                   point also applies if g is not invertible, g would just need
demonstrate some of the limits of using typical definitions of
                                                                   to be surjective over Θ in order to cover exactly the same
minimum’s flatness as core explanation for generalization.
                                                                   family of prediction functions

5        Allowing reparametrizations                                          {fθ , θ ∈ Θ} = {fg(η) , η ∈ g −1 (Θ)}.

In the previous section 4 we explored the case of a fixed          We show in Appendix A, bijections that allow us to perturb
parametrization, that of deep rectifier models. In this section    the relative flatness between a finite number of minima.
we demonstrate a simple observation. If we are allowed to          Instances of commonly used reparametrization are batch
change the parametrization of some function f , we can             normalization (Ioffe & Szegedy, 2015), or the virtual batch
obtain arbitrarily different geometries without affecting how      normalization variant (Salimans et al., 2016), and weight
the function evaluates on unseen data. The same holds for          normalization (Badrinarayanan et al., 2015; Salimans &
reparametrization of the input space. The implication is that      Kingma, 2016; Arpit et al., 2016). Im et al. (2016) have
the correlation between the geometry of the parameter space        plotted how the loss function landscape was affected by
(and hence the error surface) and the behavior of a given          batch normalization. However, we will focus on weight nor-
function is meaningless if not preconditioned on the specific      malization reparametrization as the analysis will be simpler,

## Page 8

Sharp Minima Can Generalize For Deep Nets

                                                                     • every minimum has infinite volume -sharpness;
                                                                     • every minimum is observationally equivalent to an
                                                                       infinitely sharp minimum and to an infinitely flat min-
                                                                       imum when considering nonzero eigenvalues of the
                                                                       Hessian;
                                                                     • every minimum is observationally equivalent to a mini-
                                                                       mum with arbitrarily low full-space and random sub-
                                                                       space -sharpness and a minimum with high full-space
        (a) Loss function with default parametrization                 -sharpness.
                                                                 This further weakens the link between the flatness of a
                                                                 minimum and the generalization property of the associated
                                                                 prediction function when a specific parameter space has not
                                                                 been specified and explained beforehand.

                                                                 5.2     Input representation
                                                                 As we conclude that the notion of flatness for a minimum in
                                                                 the loss function by itself is not sufficient to determine its
           (b) Loss function with reparametrization
                                                                 generalization ability in the general case, we can choose to
                                                                 focus instead on properties of the prediction function instead.
                                                                 Motivated by some work in adversarial examples (Szegedy
                                                                 et al., 2014; Goodfellow et al., 2015) for deep neural net-
                                                                 works, one could decide on its generalization property by
                                                                 analyzing the gradient of the prediction function on exam-
                                                                 ples. Intuitively, if the gradient is small on typical points
                                                                 from the distribution or has a small Lipschitz constant, then
                                                                 a small change in the input should not incur a large change
       (c) Loss function with another reparametrization          in the prediction.
                                                                 But this infinitesimal reasoning is once again very dependent
Figure 5: A one-dimensional example on how much the              of the local geometry of the input space. For an invertible
geometry of the loss function depends on the parameter           preprocessing ξ −1 , e.g. feature standardization, whitening
space chosen. The x-axis is the parameter value and the          or gaussianization (Chen & Gopinath, 2001), we will call
y-axis is the loss. The points correspond to a regular grid in   fξ = f ◦ ξ the prediction function on the preprocessed input
the default parametrization. In the default parametrization,     u = ξ −1 (x). We can reproduce the derivation in Section 5
all minima have roughly the same curvature but with a            to obtain
careful choice of reparametrization, it is possible to turn
                                                                              ∂fξ             ∂f         ∂ξ
a minimum significantly flatter or sharper than the others.                         ξ(u) =          ξ(u)       (u).
                                                                              ∂uT             ∂xT          ∂uT
Reparametrizations in this figure are of the form η = (|θ −
θ̂|2 + b)a (θ − θ̂) where b ≥ 0, a > − 21 and θ̂ is shown with   As we can alter significantly the relative magnitude of the
the red vertical line.                                           gradient at each point, analyzing the amplitude of the gradi-
                                                                 ent of the prediction function might prove problematic if the
                                                                 choice of the input space have not been explained before-
but the intuition with batch normalization will be similar.      hand. This remark applies in applications involving images,
Weight normalization reparametrizes a nonzero weight w           sound or other signals with invariances (Larsen et al., 2015).
           v                                                     For example, Theis et al. (2016) show for images how a
as w = s kvk 2
               with the new parameter being the scale s and
the unnormalized weight v 6= 0.                                  small drift of one to four pixels can incur a large difference
                                                                 in terms of L2 norm.
Since we can observe that w is invariant to scaling of v,
reasoning similar to Section 3 can be applied with the sim-
pler transformations Tα0 : v 7→ αv for α 6= 0. Moreover,         6     Discussion
since this transformation is a simpler isotropic scaling, the
                                                                 It has been observed empirically that minima found by stan-
conclusion that we can draw can be actually more powerful
                                                                 dard deep learning algorithms that generalize well tend
with respect to v:
                                                                 to be flatter than found minima that did not generalize

## Page 9

Sharp Minima Can Generalize For Deep Nets

well (Chaudhari et al., 2017; Keskar et al., 2017). How-                 Roweis, S. (eds.), Advances in Neural Information Process-
ever, when following several definitions of flatness, we have            ing Systems, volume 20, pp. 161–168. NIPS Foundation
shown that the conclusion that flat minima should generalize             (http://books.nips.cc), 2008. URL http://leon.bottou.
                                                                         org/papers/bottou-bousquet-2008.
better than sharp ones cannot be applied as is without fur-
ther context. Previously used definitions fail to account for          Bottou, Léon and LeCun, Yann. On-line learning for very large
the complex geometry of some commonly used deep archi-                   datasets. Applied Stochastic Models in Business and Industry,
                                                                         21(2):137–151, 2005. URL http://leon.bottou.org/
tectures. In particular, the non-identifiability of the model
                                                                         papers/bottou-lecun-2004a.
induced by symmetries, allows one to alter the flatness of a
minimum without affecting the function it represents. Addi-            Bottou, Léon, Curtis, Frank E, and Nocedal, Jorge. Optimiza-
tionally the whole geometry of the error surface with respect            tion methods for large-scale machine learning. arXiv preprint
                                                                         arXiv:1606.04838, 2016.
to the parameters can be changed arbitrarily under different
parametrizations. In the spirit of (Swirszcz et al., 2016), our        Bousquet, Olivier and Elisseeff, André. Stability and generaliza-
work indicates that more care is needed to define flatness               tion. Journal of Machine Learning Research, 2(Mar):499–526,
to avoid degeneracies of the geometry of the model under                 2002.
study. Also such a concept can not be divorced from the                Chan, William, Jaitly, Navdeep, Le, Quoc V., and Vinyals, Oriol.
particular parametrization of the model or input space.                  Listen, attend and spell: A neural network for large vocab-
                                                                         ulary conversational speech recognition. In 2016 IEEE In-
                                                                         ternational Conference on Acoustics, Speech and Signal Pro-
Acknowledgements                                                         cessing, ICASSP 2016, Shanghai, China, March 20-25, 2016,
                                                                         pp. 4960–4964. IEEE, 2016. ISBN 978-1-4799-9988-0. doi:
The authors would like to thank Grzegorz Świrszcz for an                10.1109/ICASSP.2016.7472621. URL http://dx.doi.
                                                                         org/10.1109/ICASSP.2016.7472621.
insightful discussion of the paper, Harm De Vries, Yann
Dauphin, Jascha Sohl-Dickstein and César Laurent for use-              Chaudhari, Pratik, Choromanska, Anna, Soatto, Stefano, Le-
ful discussions about optimization, Danilo Rezende for ex-               Cun, Yann, Baldassi, Carlo, Borgs, Christian, Chayes, Jen-
plaining universal approximation using normalizing flows                 nifer, Sagun, Levent, and Zecchina, Riccardo. Entropy-sgd:
                                                                         Biasing gradient descent into wide valleys. In ICLR’2017,
and Kyle Kastner, Adriana Romero, Junyoung Chung, Nico-                  arXiv:1611.01838, 2017.
las Ballas, Aaron Courville, George Dahl, Yaroslav Ganin,
Prajit Ramachandran, Çağlar Gülçehre, Ahmed Touati and                Chen, Scott Saobing and Gopinath, Ramesh A. Gaussianization. In
                                                                         Leen, T. K., Dietterich, T. G., and Tresp, V. (eds.), Advances in
the ICML reviewers for useful feedback.                                  Neural Information Processing Systems 13, pp. 423–429. MIT
                                                                         Press, 2001. URL http://papers.nips.cc/paper/
                                                                         1856-gaussianization.pdf.
References
                                                                       Cho, Kyunghyun, van Merrienboer, Bart, Gülçehre, Çaglar, Bah-
Amari, Shun-Ichi. Natural gradient works efficiently in learning.        danau, Dzmitry, Bougares, Fethi, Schwenk, Holger, and Ben-
 Neural Comput., 10(2), 1998.                                            gio, Yoshua. Learning phrase representations using RNN
                                                                         encoder-decoder for statistical machine translation. In Mos-
Arpit, Devansh, Zhou, Yingbo, Kota, Bhargava U, and Govin-               chitti, Alessandro, Pang, Bo, and Daelemans, Walter (eds.),
  daraju, Venu. Normalization propagation: A parametric tech-            Proceedings of the 2014 Conference on Empirical Methods in
  nique for removing internal covariate shift in deep networks.          Natural Language Processing, EMNLP 2014, October 25-29,
  arXiv preprint arXiv:1603.01431, 2016.                                 2014, Doha, Qatar, A meeting of SIGDAT, a Special Interest
                                                                         Group of the ACL, pp. 1724–1734. ACL, 2014. ISBN 978-1-
Bach, Francis R. and Blei, David M. (eds.). Proceedings of the
                                                                         937284-96-1. URL http://aclweb.org/anthology/
  32nd International Conference on Machine Learning, ICML
                                                                         D/D14/D14-1179.pdf.
  2015, Lille, France, 6-11 July 2015, volume 37 of JMLR Work-
  shop and Conference Proceedings, 2015. JMLR.org. URL                 Choromanska, Anna, Henaff, Mikael, Mathieu, Michaël, Arous,
  http://jmlr.org/proceedings/papers/v37/.                               Gérard Ben, and LeCun, Yann. The loss surfaces of multilayer
                                                                         networks. In AISTATS, 2015.
Badrinarayanan, Vijay, Mishra, Bamdev, and Cipolla, Roberto.
  Understanding symmetries in deep networks. arXiv preprint            Chorowski, Jan K, Bahdanau, Dzmitry, Serdyuk, Dmitriy, Cho,
  arXiv:1511.01029, 2015.                                                Kyunghyun, and Bengio, Yoshua. Attention-based models for
                                                                         speech recognition. In Advances in Neural Information Process-
Bahdanau, Dzmitry, Cho, Kyunghyun, and Bengio, Yoshua. Neural            ing Systems, pp. 577–585, 2015.
  machine translation by jointly learning to align and translate. In
  ICLR’2015, arXiv:1409.0473, 2015.                                    Collobert, Ronan, Puhrsch, Christian, and Synnaeve, Gabriel.
                                                                         Wav2letter: an end-to-end convnet-based speech recognition
Bottou, Léon. Large-scale machine learning with stochastic gradi-        system. arXiv preprint arXiv:1609.03193, 2016.
  ent descent. In Proceedings of COMPSTAT’2010, pp. 177–186.
  Springer, 2010.                                                      Dauphin, Yann N., Pascanu, Razvan, Gülçehre, Çaglar, Cho,
                                                                         KyungHyun, Ganguli, Surya, and Bengio, Yoshua. Identifying
Bottou, Léon and Bousquet, Olivier. The tradeoffs of large               and attacking the saddle point problem in high-dimensional
  scale learning. In Platt, J.C., Koller, D., Singer, Y., and            non-convex optimization. NIPS, 2014.

## Page 10

Sharp Minima Can Generalize For Deep Nets

Desjardins, Guillaume, Simonyan, Karen, Pascanu, Razvan, and           Hinton, Geoffrey E and Van Camp, Drew. Keeping the neural
  Kavukcuoglu, Koray. Natural neural networks. NIPS, 2015.               networks simple by minimizing the description length of the
                                                                         weights. In Proceedings of the sixth annual conference on
Dinh, Laurent, Krueger, David, and Bengio, Yoshua. Nice: Non-            Computational learning theory, pp. 5–13. ACM, 1993.
  linear independent components estimation. arXiv preprint
  arXiv:1410.8516, 2014.                                               Hochreiter, Sepp and Schmidhuber, Jürgen. Flat minima. Neural
                                                                         Computation, 9(1):1–42, 1997.
Dinh, Laurent, Sohl-Dickstein, Jascha, and Bengio, Samy. Density
  estimation using real nvp. In ICLR’2017, arXiv:1605.08803,           Hyvärinen, Aapo and Pajunen, Petteri. Nonlinear independent
  2016.                                                                  component analysis: Existence and uniqueness results. Neural
                                                                         Networks, 12(3):429–439, 1999.
Duchi, John, Hazan, Elad, and Singer, Yoram. Adaptive subgra-
  dient methods for online learning and stochastic optimization.       Im, Daniel Jiwoong, Tao, Michael, and Branson, Kristin. An
  Journal of Machine Learning Research, 12(Jul):2121–2159,               empirical analysis of deep network loss surfaces. arXiv preprint
  2011.                                                                  arXiv:1612.04010, 2016.

Gehring, Jonas, Auli, Michael, Grangier, David, and Dauphin,           Ioffe, Sergey and Szegedy, Christian.      Batch normaliza-
  Yann N. A convolutional encoder model for neural machine                tion: Accelerating deep network training by reducing in-
  translation. arXiv preprint arXiv:1611.02344, 2016.                     ternal covariate shift. In Bach & Blei (2015), pp. 448–
                                                                          456. URL http://jmlr.org/proceedings/papers/
Glorot, Xavier, Bordes, Antoine, and Bengio, Yoshua. Deep sparse          v37/ioffe15.html.
  rectifier neural networks. In Aistats, volume 15, pp. 275, 2011.
                                                                       Jarrett, Kevin, Kavukcuoglu, Koray, LeCun, Yann, et al. What
Gonen, Alon and Shalev-Shwartz, Shai. Fast rates for empirical            is the best multi-stage architecture for object recognition? In
  risk minimization of strict saddle problems. arXiv preprint             Computer Vision, 2009 IEEE 12th International Conference on,
  arXiv:1701.04271, 2017.                                                 pp. 2146–2153. IEEE, 2009.

Goodfellow, Ian J, Warde-Farley, David, Mirza, Mehdi, Courville,       Keskar, Nitish Shirish, Mudigere, Dheevatsa, Nocedal, Jorge,
  Aaron C, and Bengio, Yoshua. Maxout networks. ICML (3), 28:            Smelyanskiy, Mikhail, and Tang, Ping Tak Peter. On large-
  1319–1327, 2013.                                                       batch training for deep learning: Generalization gap and sharp
                                                                         minima. In ICLR’2017, arXiv:1609.04836, 2017.
Goodfellow, Ian J, Shlens, Jonathon, and Szegedy, Christian. Ex-
                                                                       Kingma, Diederik P, Salimans, Tim, Jozefowicz, Rafal, Chen, Xi,
  plaining and harnessing adversarial examples. In ICLR’2015
                                                                         Sutskever, Ilya, and Welling, Max. Improved variational infer-
  arXiv:1412.6572, 2015.
                                                                         ence with inverse autoregressive flow. In Lee, D. D., Sugiyama,
Graves, Alex, Mohamed, Abdel-rahman, and Hinton, Geoffrey.               M., Luxburg, U. V., Guyon, I., and Garnett, R. (eds.), Advances
  Speech recognition with deep recurrent neural networks. In             in Neural Information Processing Systems 29, pp. 4743–4751.
  Acoustics, speech and signal processing (icassp), 2013 ieee            Curran Associates, Inc., 2016.
  international conference on, pp. 6645–6649. IEEE, 2013.
                                                                       Klyachko, Alexander A. Random walks on symmetric spaces
                                                                         and inequalities for matrix spectra. Linear Algebra and its
Hannun, Awni Y., Case, Carl, Casper, Jared, Catanzaro, Bryan,
                                                                         Applications, 319(1-3):37–59, 2000.
  Diamos, Greg, Elsen, Erich, Prenger, Ryan, Satheesh, San-
  jeev, Sengupta, Shubho, Coates, Adam, and Ng, Andrew Y.              Krizhevsky, Alex, Sutskever, Ilya, and Hinton, Geoffrey E. Ima-
  Deep speech: Scaling up end-to-end speech recognition. CoRR,           genet classification with deep convolutional neural networks. In
  abs/1412.5567, 2014. URL http://arxiv.org/abs/                         Advances in neural information processing systems, pp. 1097–
  1412.5567.                                                             1105, 2012.
Hardt, Moritz, Recht, Ben, and Singer, Yoram. Train faster, gener-     Lafond, Jean, Vasilache, Nicolas, and Bottou, Léon. About diago-
  alize better: Stability of stochastic gradient descent. In Balcan,     nal rescaling applied to neural nets. ICML Workshop on Opti-
  Maria-Florina and Weinberger, Kilian Q. (eds.), Proceedings            mization Methods for the Next Generation of Machine Learning,
  of the 33nd International Conference on Machine Learning,              2016.
  ICML 2016, New York City, NY, USA, June 19-24, 2016, vol-
  ume 48 of JMLR Workshop and Conference Proceedings, pp.              Larsen, Anders Boesen Lindbo, Sønderby, Søren Kaae, and
  1225–1234. JMLR.org, 2016. URL http://jmlr.org/                        Winther, Ole. Autoencoding beyond pixels using a learned
  proceedings/papers/v48/hardt16.html.                                   similarity metric. CoRR, abs/1512.09300, 2015. URL http:
                                                                         //arxiv.org/abs/1512.09300.
He, Kaiming, Zhang, Xiangyu, Ren, Shaoqing, and Sun, Jian.
  Delving deep into rectifiers: Surpassing human-level perfor-         Montufar, Guido F, Pascanu, Razvan, Cho, Kyunghyun, and Ben-
  mance on imagenet classification. In Proceedings of the IEEE          gio, Yoshua. On the number of linear regions of deep neural
  international conference on computer vision, pp. 1026–1034,           networks. In Advances in neural information processing sys-
  2015.                                                                 tems, pp. 2924–2932, 2014.

He, Kaiming, Zhang, Xiangyu, Ren, Shaoqing, and Sun, Jian.             Nair, Vinod and Hinton, Geoffrey E. Rectified linear units improve
  Deep residual learning for image recognition. In Proceedings           restricted boltzmann machines. In Proceedings of the 27th
  of the IEEE Conference on Computer Vision and Pattern Recog-           international conference on machine learning (ICML-10), pp.
  nition, pp. 770–778, 2016.                                             807–814, 2010.

## Page 11

Sharp Minima Can Generalize For Deep Nets

Nesterov, Yurii and Vial, Jean-Philippe. Confidence level solutions   Wu, Yonghui, Schuster, Mike, Chen, Zhifeng, Le, Quoc V, Norouzi,
  for stochastic programming. Automatica, 44(6):1559–1568,             Mohammad, Macherey, Wolfgang, Krikun, Maxim, Cao, Yuan,
  2008.                                                                Gao, Qin, Macherey, Klaus, et al. Google’s neural machine
                                                                       translation system: Bridging the gap between human and ma-
Neyshabur, Behnam, Salakhutdinov, Ruslan R, and Srebro, Nati.          chine translation. arXiv preprint arXiv:1609.08144, 2016.
  Path-sgd: Path-normalized optimization in deep neural net-
  works. In Advances in Neural Information Processing Systems,        Zhang, Chiyuan, Bengio, Samy, Hardt, Moritz, Recht, Benjamin,
  pp. 2422–2430, 2015.                                                  and Vinyals, Oriol. Understanding deep learning requires re-
                                                                        thinking generalization. In ICLR’2017, arXiv:1611.03530,
Pascanu, Razvan and Bengio, Yoshua. Revisiting natural gradient         2017.
  for deep networks. ICLR, 2014.

Raghu, Maithra, Poole, Ben, Kleinberg, Jon, Ganguli, Surya, and
  Sohl-Dickstein, Jascha. On the expressive power of deep neural      A      Radial transformations
  networks. arXiv preprint arXiv:1606.05336, 2016.
                                                                      We show an elementary transformation to locally perturb the
Rezende, Danilo Jimenez and Mohamed, Shakir. Variational in-          geometry of a finite-dimensional vector space and therefore
  ference with normalizing flows. In Bach & Blei (2015), pp.          affect the relative flatness between a finite number minima,
  1530–1538. URL http://jmlr.org/proceedings/
  papers/v37/rezende15.html.                                          at least in terms of spectral norm of the Hessian. We define
                                                                      the function:
Sagun, Levent, Bottou, Léon, and LeCun, Yann. Singularity of
  the hessian in deep learning. arXiv preprint arXiv:1611.07476,       ∀δ > 0, ∀ρ ∈]0, δ[,∀(r, r̂) ∈ R+ ×]0, δ[,
  2016.                                                                                                                    r
                                                                          ψ(r, r̂, δ, ρ) = 1 r ∈/ [0, δ] r + 1 r ∈ [0, r̂] ρ
                                                                                                        
Salimans, Tim and Kingma, Diederik P. Weight normalization: A                                                                 r̂
                                                                                                                   r−δ         
  simple reparameterization to accelerate training of deep neu-                            + 1 r ∈]r̂, δ] (ρ − δ)            +δ
  ral networks. In Advances in Neural Information Processing                                                         r̂ − δ
  Systems, pp. 901–901, 2016.                                                                                           ρ
                                                                         ψ (r, r̂, δ, ρ) = 1 r ∈
                                                                           0
                                                                                                / [0, δ] + 1 r ∈ [0, r̂]
                                                                                                        
                                                                                                                          r̂
Salimans, Tim, Goodfellow, Ian, Zaremba, Wojciech, Cheung,                                                 ρ−δ
  Vicki, Radford, Alec, and Chen, Xi. Improved techniques for                              + 1 r ∈]r̂, δ]
  training gans. In Advances in Neural Information Processing                                               r̂ − δ
  Systems, pp. 2226–2234, 2016.

Saxe, Andrew M., McClelland, James L., and Ganguli, Surya.            For a parameter θ̂ ∈ Θ and δ > 0, ρ ∈]0, δ[, r̂ ∈]0, δ[,
  Exact solutions to the nonlinear dynamics of learning in deep       inspired by the radial flows (Rezende & Mohamed, 2015)
  linear neural networks. CoRR, abs/1312.6120, 2013. URL              in we can define the radial transformations
  http://arxiv.org/abs/1312.6120.
                                                                                                                   
Simonyan, Karen and Zisserman, Andrew. Very deep convolutional                               ψ kθ − θ̂k2 , r̂, δ, ρ
                                                                         ∀θ ∈ Θ, g −1 (θ) =
                                                                                                                            
  networks for large-scale image recognition. In ICLR’2015,                                                           θ − θ̂ + θ̂
  arXiv:1409.1556, 2015.                                                                           kθ − θ̂k2

Sutskever, Ilya, Vinyals, Oriol, and Le, Quoc V. Sequence to          with Jacobian
  sequence learning with neural networks. In Advances in neural
  information processing systems, pp. 3104–3112, 2014.                    ∀θ ∈ Θ, (∇g −1 )(θ) = ψ 0 (r, r̂, δ, ρ) In
                                                                                                  δ(r̂ − ρ)
Swirszcz, Grzegorz, Czarnecki, Wojciech Marian, and Pascanu,                       − 1 r ∈]r̂, δ] 3             (θ − θ̂)T (θ − θ̂)
  Razvan. Local minima in training of deep networks. CoRR,                                         r (r̂ − δ)
  abs/1611.06310, 2016.                                                                           δ(r̂ − ρ)
                                                                                   + 1 r ∈]r̂, δ]              In ,
Szegedy, Christian, Zaremba, Wojciech, Sutskever, Ilya, Bruna,                                     r(r̂ − δ)
  Joan, Erhan, Dumitru, Goodfellow, Ian, and Fergus, Rob.
  Intriguing properties of neural networks. In ICLR’2014,             with r = kθ − θ̂k2 .
  arXiv:1312.6199, 2014.
                                                                      First, we can observe in Figure 6 that these transformations
Szegedy, Christian, Liu, Wei, Jia, Yangqing, Sermanet, Pierre,        are purely local: they only have an effect inside the ball
  Reed, Scott, Anguelov, Dragomir, Erhan, Dumitru, Vanhoucke,         B2 (θ̂, δ). Through these transformations, you can arbitrarily
  Vincent, and Rabinovich, Andrew. Going deeper with convo-           perturb the ranking between several minima in terms of
  lutions. In Proceedings of the IEEE Conference on Computer
  Vision and Pattern Recognition, pp. 1–9, 2015.                      flatness as described in Subsection 5.1.

Theis, Lucas, Oord, Aäron van den, and Bethge, Matthias. A
  note on the evaluation of generative models. In ICLR’2016
  arXiv:1511.01844, 2016.

## Page 12

Sharp Minima Can Generalize For Deep Nets

                                                                    in
                                                                                                                                 
                                                                    y = φrect φrect · · · φrect (x · θ1 + b1 ) · · · · θK−1 + bK−1
             ψ
                                                                           · θ K + bK
                                                                                                                             
                                                                         = φrect φrect · · · φrect (x · α1 θ1 + α1 b1 ) · · ·

              δ                                                            · αK−1 θK−1 +
                                                                                             K−1
                                                                                             Y             
                                                                                                    αk bK−1 · αK θK + bK
              ρ                                                                               k=1
                                                                          QK
                                                                    for k=1 αk = 1. This can decrease the amount of eigen-
                                                                    values of the Hessian that can be arbitrarily influenced.
              0     r̂                δ          r
                         (a) ψ(r, r̂, δ, ρ)                         C        Rectified neural network and
                                                                             Lipschitz continuity
                                                                    Relative to recent works (Hardt et al., 2016; Gonen &
                                                                    Shalev-Shwartz, 2017) assuming Lipschitz continuity of the
                                                                    loss function to derive uniform stability bound, we make
                                                                    the following observation:
                                 θ̂                                 Theorem 6. For a one-hidden layer rectified neural network
                                                                    of the form

                                                                                           y = φrect (x · θ1 ) · θ2 ,

                                                                    if L is not constant, then it is not Lipschitz continuous.

                                                                    Proof. Since a Lipschitz function is necessarily absolutely
                           (b) g −1 (θ)                             continuous, we will consider the cases where L is absolutely
                                                                    continuous. First, if L has zero gradient almost everywhere,
Figure 6: An example of a radial transformation on a 2-             then L is constant.
dimensional space. We can see that only the area in blue            Now, if there is a point θ with non-zero gradient, then by
and red, i.e. inside B2 (θ̂, δ), are affected. Best seen with       writing
colors.
                                                                                    (∇L)(θ1 , θ2 ) = [(∇θ1 L)(θ1 , θ2 )
                                                                                                        (∇θ2 L)(θ1 , θ2 )],
B     Considering the bias parameter
                                                                    we have
When we consider the bias parameter for a one (hidden)
layer neural network, the non-negative homogeneity prop-                      (∇L)(αθ1 , α−1 θ2 ) = [α−1 (∇θ1 L)(θ1 , θ2 )
erty translates into                                                                                        α(∇θ2 L)(θ1 , θ2 )].

                                                                    Without loss of generality, we consider (∇θ1 L)(θ1 , θ2 ) 6= 0.
                                                                    Then the limit of the norm

         y = φrect (x · θ1 + b1 ) · θ2 + b2                               k(∇L)(αθ1 , α−1 θ2 )k22 = α−2 k(∇θ1 L)(θ1 , θ2 )k22

           = φrect (x · αθ1 + αb1 ) · α−1 θ2 + b2 ,                                                      + α2 k(∇θ2 L)(θ1 , θ2 )k22

                                                                    of the gradient goes to +∞ as α goes to 0. Therefore, L is
                                                                    not Lipschitz continuous.

                                                                    This result can be generalized to several other models con-
which results in conclusions similar to section 4.                  taining a one-hidden layer rectified neural network, includ-
For a deeper rectified neural network, this property results        ing deeper rectified networks.

## Page 13

Sharp Minima Can Generalize For Deep Nets

D     Euclidean distance and input
      representation
A natural consequence of Subsection 5.2 is that metrics re-
lying on Euclidean metric like mean square error or Earth-
mover distance will rank very differently models depending
on the input representation chosen. Therefore, the choice
of input representation is critical when ranking different
models based on these metrics. Indeed, bijective transfor-
mations as simple as feature standardization or whitening
can change the metric significantly.
On the contrary, ranking resulting from metrics like f-
divergence and log-likelihood are not perturbed by bijective
transformations because of the change of variables formula.
