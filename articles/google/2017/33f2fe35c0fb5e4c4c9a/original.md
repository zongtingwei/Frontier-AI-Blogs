# Understanding Synthetic Gradients and Decoupled Neural Interfaces

Source: https://arxiv.org/pdf/1703.00522

## Page 1

Understanding Synthetic Gradients and Decoupled Neural Interfaces


                                             Wojciech Marian Czarnecki 1 Grzegorz Świrszcz 1 Max Jaderberg 1 Simon Osindero 1 Oriol Vinyals 1
                                                                                   Koray Kavukcuoglu 1


                                                                    Abstract                                         L                        L
                                             When training neural networks, the use of Syn-




arXiv:1703.00522v1 [cs.LG] 1 Mar 2017
                                             thetic Gradients (SG) allows layers or modules
                                             to be trained without update locking – without                                                              LSG
                                             waiting for a true error gradient to be backprop-
                                             agated – resulting in Decoupled Neural Inter-                                                                          Legend:

                                             faces (DNIs). This unlocked ability of being                                                                SG         Differentiable
                                                                                                                     h                         h
                                             able to update parts of a neural network asyn-                                                                         Non-differentiable

                                             chronously and with only local information was                                                                          Forward connection
                                             demonstrated to work empirically in Jaderberg                                                                           Error gradient
                                             et al. (2016). However, there has been very lit-
                                             tle demonstration of what changes DNIs and SGs                          x          y              x         y           Synthetic error gradient

                                             impose from a functional, representational, and                             (a)                       (b)
                                             learning dynamics point of view. In this paper,
                                             we study DNIs through the use of synthetic gra-                     Figure 1. Visualisation of SG-based learning (b) vs. regular back-
                                             dients on feed-forward networks to better
                                                                                     Legend:under-               propagation (a).
                                             stand their behaviour and elucidate their          effect
                                                                                     Forward connection,
                                             on optimisation. We show that the differentiable
                                                                                       incorpora-
                                             tion of SGs does not affect the    representational
                                                                                     Forward   connection,
                                                                                                                 dient of the loss with respect to the weights of a module,
                                                                                     non-differentiable
                                             strength of the learning system for a neural net-                   one performs backpropagation (Williams & Hinton, 1986)
                                                                                     Error gradient,
                                             work, and prove the convergence of the        learning
                                                                                     non-differentiable          – sequentially applying the chain rule to compute the ex-
                                             system for linear and deep linear models. On                        act gradient of the loss with respect to a module. However,
                                                                                      Synthetic error
                                             practical problems we investigate the mechanism
                                                                                      gradient, differentiable   this scheme has many potential drawbacks, as well as lack-
                                             by which synthetic gradient estimators approx-                      ing biological plausibility (Marblestone et al., 2016; Ben-
                                                                                      Synthetic error
                                             imate the true loss, and, surprisingly,gradient,
                                                                                         hownon-that             gio et al., 2015). In particular, backpropagation results in
                                             leads to drastically different layer-wisedifferentiable
                                                                                         represen-               locking – the weights of a network module can only be up-
                                             tations. Finally, we also expose the relationship                   dated after a full forwards propagation of the data through
                                             of using synthetic gradients to other error ap-                     the network, followed by loss evaluation, then finally af-
                                             proximation techniques and find a unifying lan-                     ter waiting for the backpropagation of error gradients. This
                                             guage for discussion and comparison.                                locking constrains us to updating neural network modules
                                                                                                                 in a sequential, synchronous manner.
                                        1. Introduction
                                                                                                                 One way of overcoming this issue is to apply Synthetic
                                        Neural networks can be represented as a graph of compu-                  Gradients (SGs) to build Decoupled Neural Interfaces
                                        tational modules, and training these networks amounts to                 (DNIs) (Jaderberg et al., 2016). In this approach, models of
                                        optimising the weights associated with the modules of this               error gradients are used to approximate the true error gra-
                                        graph to minimise a loss. At present, training is usually per-           dient. These models of error gradients are local to the net-
                                        formed with first-order gradient descent style algorithms,               work modules they are predicting the error gradient for, so
                                        where the weights are adjusted along the direction of the                that an update to the module can be computed by using the
                                        negative gradient of the loss. In order to compute the gra-              predicted, synthetic gradients, thus bypassing the need for
                                          1                                                                      subsequent forward execution, loss evaluation, and back-
                                            DeepMind, London, United Kingdom. Correspondence to:
                                        WM Czarnecki <lejlot@google.com>.                                        propagation. The gradient models themselves are trained
                                                                                                                 at the same time as the modules they are feeding synthetic
                                                                                                                 gradients to are trained. The result is effectively a complex

## Page 2

Understanding Synthetic Gradients and DNIs

dynamical system composed of multiple sub-networks co-             work Li = L(hN  i , yi ) where yi is the given label or super-
operating to minimise the loss.                                    vision for xi (which comes from some unknown P (y|x)).
                                                                   Each layer fn has parameters θn that can be trained jointly
There is a very appealing potential of using DNIs e.g. the
                                                                   to minimise Li with the gradient-based update rule
potential to distribute and parallelise training of networks
                                                                                                                n
across multiple GPUs and machines, the ability to asyn-                                          ∂L(hN
                                                                                                     i , yi ) ∂hi
chronously train multi-network systems, and the ability to                       θn ← θn − α          n
                                                                                                    ∂hi       ∂θn
extend the temporal modelling capabilities of recurrent net-
works. However, it is not clear that introducing DNIs and          where α is the learning rate and ∂Li /∂hni is computed with
SGs into a learning system will not negatively impact the          backpropagation.
learning dynamics and solutions found. While the empir-
                                                                   The reliance on ∂Li /∂hN    i means that an update to layer i
ical evidence in Jaderberg et al. (2016) suggests that SGs
                                                                   can only occur after every subsequent layer fj , j ∈ {i +
do not have a negative impact and that this potential is at-
                                                                   1, . . . , N } has been computed, the loss Li has been com-
tainable, this paper will dig deeper and analyse the result of
                                                                   puted, and the error gradient ∂L/∂hN    i backpropgated to get
using SGs to accurately answer the question of the impact
                                                                   ∂Li /∂hN    i . An update rule such as this is update locked as
of synthetic gradients on learning systems.
                                                                   it depends on computing Li , and also backwards locked as
In particular, we address the following questions, using           it depends on backpropagation to form ∂Li /∂hni .
feed-forward networks as our probe network architecture:
                                                                   Jaderberg et al. (2016) introduces a learnt prediction of
Does introducing SGs change the critical points of the
                                                                   the error gradient, the synthetic gradient SG(hni , yi ) =
neural network learning system? In Section 3 we show                       n            n
                                                                   ∂L\i /∂hi ≃ ∂Li /∂hi resulting in the update
that the critical points of the original optimisation prob-
lem are maintained when using SGs. Can we charac-                                                        ∂hni
terise the convergence and learning dynamics for sys-                        θk ← θk − α SG(hni , yi )          ∀k ≤ n
                                                                                                         ∂θk
tems that use synthetic gradients in place of true gradi-
ents? Section 4 gives first convergence proofs when using          This approximation to the true loss gradient allows us to
synthetic gradients and empirical expositions of the impact        have both update and backwards unlocking – the update
of SGs on learning. What is the difference in the rep-             to layer n can be applied without any other network com-
resentations and functional decomposition of networks              putation as soon as hni has been computed, since the SG
learnt with synthetic gradients compared to backprop-              module is not a function of the rest of the network (unlike
agation? Through experiments on deep neural networks               ∂Li /∂hi ). Furthermore, note that since the true ∂Li /∂hni
in Section 5, we find that while functionally the networks         can be described completely as a function of just hni and
perform identically trained with backpropagation or syn-           yi , from a mathematical perspective this approximation is
thetic gradients, the layer-wise functional decomposition is       sufficiently parameterised.
markedly different due to SGs.                                     The synthetic gradient module SG(hni , yi ) has parameters
In addition, in Section 6 we look at formalising the con-          θSG which must themselves be trained to accurately pre-
nection between SGs and other forms of approximate error           dict the true gradient by minimising the L2 loss LSGi =
propagation such as Feedback Alignment (Lillicrap et al.,          kSG(hni , yi ) − ∂Li /∂hni k2 .
2016), Direct Feedback Alignment (Nøkland, 2016; Baldi             The resulting learning system consists of three decoupled
et al., 2016), and Kickback (Balduzzi et al., 2014), and           parts: first, the part of the network above the SG module
show that all these error approximation schemes can be             which minimises L wrt. to its parameters {θn+1 , ..., θN },
captured in a unified framework, but crucially only using          then the SG module that minimises the LSG wrt. to θSG .
synthetic gradients can one achieve unlocked training.             Finally the part of the network below the SG module which
2. DNI using Synthetic Gradients                                   uses SG(h, y) as the learning signal to train {θ1 , ...θn },
                                                                   thus it is minimising the loss modeled internally by SG.
The key idea of synthetic gradients and DNI is to approxi-
                                                                   Assumptions and notation
mate the true gradient of the loss with a learnt model which
                                                                   Throughout the remainder of this paper, we consider the
predicts gradients without performing full backpropaga-
                                                                   use of a single synthetic gradient module at a single layer
tion.
                                                                   k and for a generic data sample j and so refer to h = hj =
Consider a feed-forward network consisting of N layers             hkj ; unless specified we drop the superscript k and subscript
fn , n ∈ {1, . . . , N }, each taking an input hn−1
                                                i     and pro-     j. This model is shown in Figure 1 (b). We also focus on
ducing an output hni = fn (hn−1 i   ), where h0
                                              i = x i is the in-   SG modules which take the point’s true label/value as con-
put data point xi . A loss is defined on the output of the net-    ditioning SG(h, y) as opposed to SG(h). Note that without
                                                                   label conditioning, a SG module is trying to approximate

## Page 3

Understanding Synthetic Gradients and DNIs

not ∂L/∂h but rather EP (y|x) ∂L/∂h since L is a function              both the theoretical and empirical sections of this paper we
of both input and label. In theory, the lack of label is a suf-        show that SG models can, and do, learn solutions to highly
ficient parametrisation but learning becomes harder, since             non-linear problems (such as memorising noise).
the SG module has to additionally learn P (y|x).
                                                                       The crucial mechanism that allows such rich behaviour is
We also focus most of our attention on models that em-                 to remember that the implicit quadratic approximation to
ploy linear SG modules, SG(h, y) = hA + yB + C. Such                   the loss implied by the SG module is local (per data point)
modules have been shown to work well in practice, and fur-             and non-stationary – it is continually trained itself. It is
thermore are more tractable to analyse.                                not a single quadratic fit to the true loss over the entire op-
                                                                       timisation landscape, but a local quadratic approximation
As a shorthand, we denote θ<h to denote the subset of the
                                                                       specific to each instantaneous moment in optimisation. In
parameters contained in modules up to h (and symmetri-
                                                                       addition, because the quadratic approximation is a function
cally θ>h ), i.e. if h is the kth layer then θ<h = {θ1 . . . , θk }.
                                                                       only of h and not θ, the loss approximation is still highly
Synthetic gradients in operation                                       non-linear w.r.t. θ.
Consider an N -layer feed-forward network with a single
                                                                       If, instead of a linear SG module, one uses a more com-
SG module at layer k. This network can be decomposed
                                                                       plex function approximator of gradients such as an MLP,
into two sub-networks: the first takes an input x and pro-
                                                                       the loss is effectively approximated by the integral of the
duces an output h = Fh (x) = fk (fk−1 (. . . (f1 (x)))),
                                                                       MLP. More formally, the loss implied by the SG module in
while the second network takes h as an input, produces an
                                                                       hypotheses space H is of class {l : ∃g ∈ H : ∂l/∂h = g}1 .
output p = Fp (h) = fN (. . . (fk+1 (h))) and incurs a loss
                                                                       In particular, this shows an attractive mathematical benefit
L = L(p, y) based on a label y.
                                                                       over predicting loss directly: by modelling gradients rather
With regular backpropagation, the learning signal for the              than losses, we get to implicitly model higher order loss
first network Fh is ∂L/∂h, which is a signal that speci-               functions.
fies how the input to Fp should be changed in order to re-
duce the loss. When we attach a linear SG between these                3. Critical points
two networks, the first sub-network Fh no longer receives
                                                                       We now consider the effect SG has on critical points of the
the exact learning signal from Fp , but an approximation
                                                                       optimisation problem. Concretely, it seems natural to ask
SG(h, y), which implies that Fh will be minimising an ap-
                                                                       whether a model augmented with SG is capable of learning
proximation of the loss, because it is using approximate
                                                                       the same functions as the original model. We ask this ques-
error gradients. Since the SG module is a linear model of
                                                                       tion under the assumption of a locally converging training
∂L/∂h, the approximation of the true loss that Fh is being
                                                                       method, such that we always end up in a critical point. In
optimised for will be a quadratic function of h and y. Note
                                                                       the case of a SG-based model this implies a set of parame-
that this is not what a second order method does when a
                                                                       ters θ such that ∂L/∂θ>h = 0, SG(h, y)∂h/∂θ<h = 0 and
function is locally approximated with a quadratic and used
                                                                       ∂LSG /∂θSG = 0. In other words we are trying to establish
for optimisation – here we are approximating the current
                                                                       whether SG introduces regularisation to the model class,
loss, which is a function of parameters θ with a quadratic
                                                                       which changes the critical points, or whether it merely in-
which is a function of h. Three appealing properties of an
                                                                       troduces a modification to learning dynamics, but retains
approximation based on h is that h already encapsulates a
                                                                       the same set of critical points.
lot of non-linearities due to the processing of Fh , h is usu-
ally vastly lower dimensional than θ<h which makes learn-              In general, the answer is positive: SG does induce a reg-
ing more tractable, and the error only depends on quantities           ularisation effect. However, in the presence of additional
(h) which are local to this part of the network rather than θ          assumptions, we can show families of models and losses
which requires knowledge of the entire network.                        for which the original critical points are not affected.
With the SG module in place, the learning system decom-                Proposition 1. Every critical point of the original optimi-
poses into two tasks: the second sub-network Fp tasked                 sation problem where SG can produce ∂L/∂hi has a cor-
with minimising L given inputs h, while the first sub-                 responding critical point of the SG-based model.
network Fh is tasked with pre-processing x in such a way               Proof. Directly from the assumption we have that there ex-
that the best fitted quadratic approximator of L (wrt. h) is           ists a set of SG parameters such that the loss is minimal,
minimised. In addition, the SG module is tasked with best              thus ∂LSG /∂θSG = 0 and also SG(h, y) = ∂L/∂h and
approximating L.                                                       SG(h, y)∂h/∂θ<h = 0.
The approximations and changing of learning objectives                 The assumptions of this proposition are true for exam-
(described above) that are imposed by using synthetic gra-             ple when L = 0 (one attains global minimum), when
dients may appear to be extremely limiting. However, in                   1
                                                                              We mean equality for all points where ∂l/∂h is defined.

## Page 4

Understanding Synthetic Gradients and DNIs

∂L/∂hi = 0 or a network is a deep linear model trained                  whether it (numerically) converges to the same solution.
with MSE and SG is linear.
                                                                        For MSE and both shallow and deep linear architectures the
In particular, this shows that for a large enough SG module             SG-based model converges to the global optimum (exact
all the critical points of the original problem have a corre-           numerical results provided in Supplementary Material Ta-
sponding critical point in the SG-based model. Limiting                 ble 2). However, this is not the case for logistic regression.
the space of SG hypotheses leads to inevitable reduction                This effect is a direct consequence of a linear SG module
of number of original critical points, thus acting as a regu-           being unable to model ∂L/∂p3 (where p = xW + b is the
lariser. At first this might look like a somewhat negative re-          output of logistic regression), which often approaches the
sult, since in practice we rarely use a SG module capable of            step function (when data is linearly separable), and cannot
exactly producing true gradients. However, there are three              be well approximated with a linear function SG(h, y) =
important observations to make: (1) Our previous observa-               hA + yB + C. Once one moves towards problems without
tion reflects having an exact representation of the gradient            this characteristic (e.g. random labeling) the problem van-
at the critical point, not in the whole parameter space. (2)            ishes, since now ∂L/∂p can be approximated much better.
One does preserve all the critical points where the loss is             While this may not seem particularly significant, it illus-
zero, and given current neural network training paradigms               trates an important characteristic of SG in the context of the
these critical points are important. For such cases even if             log loss – it will struggle to overfit to training data, since it
SG is linear the critical points are preserved. (3) In prac-            requires modeling step function type shapes, which is not
tice one rarely optimises to absolute convergence regard-               possible with a linear model. In particular this means that
less of the approach taken; rather we obtain numerical con-             for best performance one should adapt the SG module ar-
vergence meaning that k∂L/∂θk is small enough. Thus,                    chitecture to the loss function used —for MSE linear SG
all one needs from SG-based model is to have small enough               is a reasonable choice, however for log loss one should use
k(∂L/∂h+e)∂h/∂θ<h k ≤ k∂L/∂θ<h k+kekk∂h/∂θ<h k,                         architectures including a sigmoid σ applied pointwise to a
implying that the approximation error at a critical point just          linear SG, such as SG(h, y) = dσ(hA) + yB + C.
has to be small wrt to k∂h/∂θ<h k and need not be 0.
                                                                        As described in Section 2, using a linear SG module makes
To recap: so far we have shown that SG can preserve crit-               the implicit assumption that loss is a quadratic function
ical points of the optimisation problem. However, SG can                of the activations. Furthermore, in such setting we can
also introduce new critical points, leading to premature                actually reconstruct the loss being used up to some addi-
convergence and spurious additional solutions. As with                  tive constant since ∂L/∂h = hA + yB + C implies that
our previous observation, this does not effect SG modules               L(h) = 21 hAhT + (yB + C)hT + const. If we now con-
which are able to represent gradients exactly. But if the SG            struct a 2-dimensional dataset, where data points are ar-
hypothesis space does not include a good approximator2 of               ranged in a 2D grid, we can visualise the loss implicitly
the true gradient, then we can get new critical points which            predicted by the SG module and compare it with the true
end up being an equilibrium state between SG modules and                loss for each point.
the original network. We provide an example of such an
                                                                        Figure 2 shows the results of such an experiment when
equilibrium in the Supplementary Materials Section A.
                                                                        learning a highly non-linear model (5-hidden layer relu net-
4. Learning dynamics                                                    work). As one can see, the quality of the loss approxi-
                                                                        mation has two main components to its dynamics. First,
Having demonstrated that important critical points are pre-             it is better in layers closer to the true loss (i.e. the top-
served and also that new ones might get created, we need a              most layers), which matches observations from Jaderberg
better characterisation of the basins of attraction, and to un-         et al. (2016) and the intuition that the lower layers solve a
derstand when, in both theory and practice, one can expect              more complex problem (since they bootstrap their targets).
convergence to a good solution.                                         Second, the loss is better approximated at the very begin-
Artificial Data                                                         ning of the training and the quality of the approximation
We conduct an empirical analysis of the learning dynam-                 degrades slowly towards the end. This is a consequence
ics on easily analysable artificial data. We create 2 and               of the fact that close to the end of training, the highly non-
100 dimensional versions of four basic datasets (details in             linear model has quite complex derivatives which cannot be
the Supplementary Materials Section C) and train four sim-              well represented in a space of linear functions. It is worth
ple models (a linear model and a deep linear one with 10                noting, that in these experiments, the quality of the loss ap-
hidden layers, trained to minimise MSE and log loss) with               proximation dropped significantly when the true loss was
regular backprop and with a SG-based alternative to see                 around 0.001, thus it created good approximations for the
                                                                        majority of the learning process. There is also an empirical
   2
     In this case, our gradient approximation needs to be reason-          3
able at every point through optimisation, not just the critical ones.          ∂L/∂p = exp(xW + b)/(1 + exp(xW + b)) − y

## Page 5

Understanding Synthetic Gradients and DNIs

                    Single SG                 Every layer SG                  Single SG                        Every layer SG




Train iteration


                  a) MSE, noisy linear data                                 b) log loss, noisy linear data




Train iteration


                  c) MSE, randomly labeled data                             d) log loss, randomly labeled data

Figure 2. Visualisation of the true MSE loss and the loss approximation reconstructed from SG modules, when learning points are
arranged in a 2D grid, with linearly separable 90% of points and 10% with randomly assigned labels (top row) and with completely
random labels (bottom row). The model is a 6 layers deep relu network. Each image consists of visualisations for a model with a single
SG (left part) and with SG between every two layers (on the right). Note, that each image has an independently scaled color range, since
we are only interested in the shape of the surface, not particular values (which cannot be reconstructed from the SG). Linear SG tracks
the loss well for MSE loss, while it struggles to fit to log loss towards the end of the training of nearly separable data. Furthermore, the
quality of loss estimation degrades towards the bottom of the network when multiple SGs bootstrap from each other.


confirmation of the previous claim, that with log loss and               original problem.
data that can be separated, linear SGs will have problems                Proof. Proof follows from showing that, under the as-
modeling this relation close to the end of training (Figure 2            sumptions, effectively we are training with noisy gradients,
(b) left), while there is no such problem for MSE loss (Fig-             where the noise is small enough for convergence guaran-
ure 2 (a) left).                                                         tees given by Zoutendijk (1970); Gratton et al. (2011) to
Convergence                                                              apply. Details are provided in the Supplementary Materials
It is trivial to note that if a SG module used is globally               Section B.
convergent to the true gradient, and we only use its output              As a consequence of Proposition 2 we can show that with
after it converges, then the whole model behaves like the                specifically chosen learning rates (not merely ones that are
one trained with regular backprop. However, in practice                  small enough) we obtain convergence for deep linear mod-
we never do this, and instead train the two models in paral-             els.
lel without waiting for convergence of the SG module. We
                                                                         Corollary 1. For a deep linear model minimising MSE,
now discuss some of the consequences of this, and begin
                                                                         trained with a linear SG module attached between two of
by showing that as long as a synthetic gradient produced is
                                                                         its hidden layers, there exist learning rates in each iteration
close enough to the true one we still get convergence to the
                                                                         such that it converges to the critical point of the original
true critical points. Namely, only if the error introduced by
                                                                         problem.
SG, backpropagated to all the parameters, is consistently
smaller than the norm of true gradient multiplied by some                Proof. Proof follows directly from Propositions 1 and 2.
positive constant smaller than one, the whole system con-                Full proof is given in Supplementary Materials Section B.
verges. Thus, we essentially need the SG error to vanish
around critical points.                                                  For a shallow model we can guarantee convergence to the
Proposition 2. Let us assume that a SG module is trained                 global solution provided we have a small enough learning
in each iteration in such a way that it -tracks true gradient,          rate, which is the main theoretical result of this paper.
i.e. that kSG(h, y) − ∂L/∂hk ≤ . If k∂h/∂θ<h k is upper                 Theorem 1. Let us consider linear regression trained with
bounded by some K and there exists a constant δ ∈ (0, 1)                 a linear SG module attached between its output and the
such that in every iteration K ≤ k∂L/∂θ<h k 1−δ     1+δ , then          loss. If one chooses the learning rate of the SG module
the whole training process converges to the solution of the              using line search, then in every iteration there exists small

## Page 6

Understanding Synthetic Gradients and DNIs




Figure 3. (left) Representation Dissimilarity Matrices for a label ordered sample from MNIST dataset pushed through 20-hidden layers
deep relu networks trained with backpropagation (top row), a single SG attached between layers 11 and 12 (middle row) and SG between
every pair of layers (bottom row). Notice the appearance of dark blue squares on a diagonal in each learning method, which shows when
a clear inner-class representation has been learned. For visual confidence off block diagonal elements are semi transparent. (right) L2
distance between diagonal elements at a given layer and the same elements at layer 20. Dotted lines show where SGs are inserted.


enough, positive learning rate of the main network such              Obtaining similar errors on MNIST does not necessarily
that it converges to the global solution.                            mean that trained models are the same or even similar.
Proof. The general idea (full proof in the Supplementary             Since the use of synthetic gradients can alter learning dy-
Materials Section B) is to show that with assumed learn-             namics and introduce new critical points, they might con-
ing rates the sum of norms of network error and SG error             verge to different types of models. Assessing the repre-
decreases in every iteration.                                        sentational similarity between different models is difficult,
                                                                     however. One approach is to compute and visualise Rep-
Despite covering a quite limited class of models, these are          resentational Dissimilarity Matrices (Kriegeskorte et al.,
the very first convergence results for SG-based learning.            2008) for our data. We sample a subset of 400 points from
Unfortunately, they do not seem to easily generalise to the          MNIST, order them by label, and then record activations on
non-linear cases, which we leave for future research.                each hidden layer when the network is presented with these
                                                                     points. We plot the pairwise correlation matrix for each
5. Trained models                                                    layer, as shown in Figure 3. This representation is permu-
We now shift our attention to more realistic data. We train          tation invariant, and thus the emergence of a block-diagonal
deep relu networks of varied depth (up to 50 hidden layers)          correlation matrix means that at a given layer, points from
with batch-normalisation and with two different activation           the same class already have very correlated representations.
functions on MNIST and compare models trained with full              Under such visualisations one can notice qualitative differ-
backpropagation to variants that employ a SG module in               ences between the representations developed under stan-
the middle of the hidden stack.                                      dard backpropagation training versus those delivered by
                                                                     a SG-based model. In particular, in the MNIST model
                                                                     with 20 hidden layers trained with standard backpropaga-
                                                                     tion we see that the representation covariance after 9 layers
                                                                     is nearly the same as the final layer’s representation. How-
                                                                     ever, by contrast, if we consider the same architecture but
                                                                     with a SG module in the middle we see that the layers be-
                                                                     fore the SG module develop a qualitatively different style
                                                                     of representation. Note: this does not mean that layers be-
Figure 4. Learning curves for MNIST experiments with back-           fore SG do not learn anything useful. To confirm this, we
propagation and with a single SG in a stack of from 3 to 50 hidden   also introduced linear classifier probes (Alain & Bengio,
layers using one of two activation functions: relu and sigmoid.      2016) and observed that, as with the pure backpropaga-
                                                                     tion trained model, such probes can achieve 100% train-
Figure 4 shows, that SG-based architectures converge well            ing accuracy after the first two hidden-layers of the SG-
even if there are many hidden layers both below and above            based model, as shown in Supplementary Material’s Fig-
the module. Interestingly, SG-based models actually seem             ure 8. With 20 SG modules (one between every pair of
to converge faster (compare for example 20- or 50 layer              layers), the representation is scattered even more broadly:
deep relu network). We believe this may be due to some               we see rather different learning dynamics, with each layer
amount of loss function smoothing since, as described in             contributing a small amount to the final solution, and there
Section 2, a linear SG module effectively models the loss            is no longer a point in the progression of layers where the
function to be quadratic – thus the lower network has a sim-         representation is more or less static in terms of correlation
pler optimisation task and makes faster learning progress.           structure (see Figure 3).

## Page 7

Understanding Synthetic Gradients and DNIs

Another way to investigate whether the trained models are            We note that the results of this section support our previous
qualitatively similar is to examine the norms of the weight          notion that we are effectively dealing with a multi-agent
matrices connecting consecutive hidden layers, and to as-            system, which looks for coordination/equilibrium between
sess whether the general shape of such norms are similar.            components, rather than a single model which simply has
While this does not definitively say anything about how              some small noise injected into the gradients (and this is
much of the original classification is being solved in each          especially true for more complex models).
hidden layer, it is a reasonable surrogate for how much
computation is being performed in each layer4 . According            6. SG and conspiring networks
                                                                     We now shift our attention and consider a unified view
                                                                     of several different learning principles that work by re-
                                                                     placing true gradients with surrogates. We focus on three
                                                                     such approaches: Feedback Alignment (FA) (Lillicrap
                                                                     et al., 2016), Direct Feedback Alignment (DFA) (Nøkland,
                                                                     2016), and Kickback (KB) (Balduzzi et al., 2014). FA ef-
                                                                     fectively uses a fixed random matrix during backpropaga-
                                                                     tion, rather than the transpose of the weight matrix used
                                                                     in the forward pass. DFA does the same, except each
                                                                     layer directly uses the learning signal from the output layer
                                                                     rather than the subsequent local one. KB also pushes the
                                                                     output learning signal directly but through a predefined
                                                                     matrix instead of a random one. By making appropriate
                                                                     choices for targets, losses, and model structure we can
Figure 5. Visualisation of normalised squared norms of linear        cast all of these methods in the SG framework, and view
transformations in each hidden layer of every model considered.      them as comprising two networks with a SG module in be-
Dotted orange line denotes level at which a single SG is attached.
                                                                     tween them, wherein the first module builds a representa-
SG* has a SG at every layer.
                                                                     tion which makes the task of the SG predictions easier.
                                                                     We begin by noting that in the SG models described thus far
to our experiments (see Figure 5 for visualisation of one of
                                                                     we do not backpropagate the SG error back into the part of
the runs), models trained with backpropagation on MNIST
                                                                     the main network preceding the SG module (i.e. we assume
tend to have norms slowly increasing towards the output of
                                                                     ∂LSG /∂h = 0). However, if we relax this restriction, we
the network (with some fluctuations and differences com-
                                                                     can use this signal (perhaps with some scaling factor α)
ing from activation functions, random initialisations, etc.).
                                                                     and obtain what we will refer to as a SG + prop model.
If we now put a SG in between every two hidden layers,
                                                                     Intuitively, this additional learning signal adds capacity to
we get norms that start high, and then decrease towards
                                                                     our SG model and forces both the main network and the SG
the output of the network (with much more variance now).
                                                                     module to “conspire” towards a common goal of making
Finally, if we have a single SG module we can observe
                                                                     better gradient predictions. From a practical perspective,
that the behaviour after the SG module resembles, at least
                                                                     according to our experiments, this additional signal heavily
to some degree, the distributions of norms obtained with
                                                                     stabilises learning system5 . However, this comes at the cost
backpropagation, while before the SG it is more chaotic,
                                                                     of no longer being unlocked.
with some similarities to the distribution of weights with
SGs in-between every two layers.                                     Our main observation in this section is that FA, DFA, and
                                                                     KB can be expressed in the language of “conspiring” net-
These observations match the results of the previous exper-
                                                                     works (see Table 1), of two-network systems that use a SG
iment and the qualitative differences observed. When syn-
                                                                     module. The only difference between these approaches is
thetic gradients are used to deliver full unlocking we obtain
                                                                     how one parametrises SG and what target we attempt to
a very basic model at the lowest layers and then see itera-
                                                                     fit it to. This comes directly from the construction of these
tive corrections in deeper layers. For a one-point unlocked
                                                                        5
model with a single SG module, we have two slightly sepa-                  In fact, ignoring the gradients predicted by SG and only us-
rated models where one behaves similarly to backprop, and            ing the derivative of the SG loss, i.e. ∂LSG /∂h, still provides
the other supports it. Finally, a fully locked model (i.e. tra-      enough learning signal to converge to a solution for the original
                                                                     task in the simple classification problems we considered. We posit
ditional backprop) solves the task relatively early on, and          a simple rationale for this: if one can predict gradients well using
later just increases its confidence.                                 a simple transformation of network activations (e.g. a linear map-
   4                                                                 ping), this suggests that the loss itself can be predicted well too,
     We train with a small L2 penalty added to weights to make       and thus (implicitly) so can the correct outputs.
norm correspond roughly to amount of computation.

## Page 8

Synthetic error
                 gradient, non-
                                                                                                                 Forward connection                      fi
                 differentiable
                                                                                                                 Error gradient

                                                                                        x        y
                                                                                                                                                         …
                                                                                                                                                         …
                                                               x           y                                     Synthetic error gradient


                                                                 (a)
                                                Understanding Synthetic                (b)
                                                                        Gradients and DNIs

 Network                   L                    L                    L                  L                    L                              L

                           p                    p                    p                  p                    p                              p
                                   LSG                   LSG                   LSG               LSG                          LSG                  LSG
                                                                                                        g=hW


                                   SG                    SG                    h                 hA                           hA                   h1
                            h                    h                   h                     h                 h                              h


 Method                   SG               SG + prop               Bprop              DFA                 FA                            Kickback

  \
 ∂L/∂h                 SG(h, y)          SG(h, y) + α ∂L
                                                       ∂h
                                                         SG
                                                                   ∂L/∂h             (∂L/∂p)AT         (∂L/∂g)AT                      (∂L/∂p)1T
 SG(h, y)              SG(h, y)          SG(h, y)                  h                 hA                hA                             h1
 SG trains             yes               yes                       no                no                no                             no
 SG target             ∂L/∂h             ∂L/∂h                     −∂L/∂h            −∂L/∂p            −∂L/∂g                         −∂L/∂p
 LSG (t, s)            kt − sk2          kt − sk2                  −ht, si           −ht, si           −ht, si                        −ht, si
 Update locked         no                yes*                      yes               yes               yes                            yes
 Backw. locked         no                yes*                      yes               no                yes                            no
 Direct error          no                no                        no                yes               no                             yes

Table 1. Unified view of “conspiring” gradients methods, including backpropagation, synthetic gradients are other error propagating
methods. For each of them, one still trains with regular backpropagation (chain rule) however ∂L/∂h is substituted with a particular
 \
∂L/∂h. Black lines are forward signals, blue ones are synthetic gradients, and green ones are true gradients. Dotted lines represent
non-differentiable operations. The grey modules are not trainable. A is a fixed, random matrix and 1 is a matrix of ones of an appropriate
dimension. * In SG+Prop the network is locked if there is a single SG module, however if we have multiple ones, then propagating error
signal only locks a module with the next one, not with the entire network. Direct error means that a model tries to solve classification
problem directly at layer h.


systems, and the fact that if we treat our targets as constants            to analogous solutions to the true model under some ad-
(as we do in SG methods), then the backpropagated error                    ditional assumptions. We proved exact convergence for a
from each SG module (∂LSG /∂h) matches the prescribed                      simple class of models, and for more complex situations
                                           \ One direct
update rule of each of these methods (∂L/∂h).                              we demonstrated that the implicit loss model captures the
result from this perspective is the fact that Kickback is es-              characteristics of the true loss surface. It remains an open
sentially DFA with A = 1. For completeness, we note that                   question how to characterise the learning dynamics in more
regular backpropagation can also be expressed in this uni-                 general cases. Thirdly, we showed that despite these con-
fied view – to do so, we construct a SG module such that the               vergence properties the trained networks can be qualita-
gradients it produces attempt to align the layer activations               tively different from the ones trained with backpropaga-
with the negation of the true learning signal (−∂L/∂h). In                 tion. While not necessarily a drawback, this is an important
addition to unifying several different approaches, our map-                consequence one should be aware of when using synthetic
ping also illustrates the potential utility and diversity in the           gradients in practice. Finally, we provided a unified frame-
generic idea of predicting gradients.                                      work that can be used to describe alternative learning meth-
                                                                           ods such as Synthetic Gradients, FA, DFA, and Kickback,
7. Conclusions                                                             as well as standard Backprop. The approach taken shows
                                                                           that the language of predicting gradients is suprisingly uni-
This paper has presented new theory and analysis for the                   versal and provides additional intuitions and insights into
behaviour of synthetic gradients in feed forward models.                   the models.
Firstly, we showed that introducing SG does not necessarily
change the critical points of the original problem, however
at the same time it can introduce new critical points into the             Acknowledgments
learning process. This is an important result showing that                 The authors would like to thank James Martens and Ross
SG does not act like a typical regulariser despite simplify-               Goroshin for their valuable remarks and discussions.
ing the error signals. Secondly, we showed that (despite
modifying learning dynamics) SG-based models converge

## Page 9

Understanding Synthetic Gradients and DNIs

References                                                    Williams, DRGHR and Hinton, GE. Learning represen-
                                                               tations by back-propagating errors. Nature, 323(6088):
Abadi, Martı́n, Agarwal, Ashish, Barham, Paul, Brevdo,
                                                               533–538, 1986.
  Eugene, Chen, Zhifeng, Citro, Craig, Corrado, Greg S,
  Davis, Andy, Dean, Jeffrey, Devin, Matthieu, et al. Ten-    Zoutendijk, G. Nonlinear programming, computational
  sorflow: Large-scale machine learning on heterogeneous        methods. Integer and nonlinear programming, 143(1):
  distributed systems. arXiv preprint arXiv:1603.04467,         37–86, 1970.
  2016.
Alain, Guillaume and Bengio, Yoshua. Understanding in-
  termediate layers using linear classifier probes. arXiv     Supplementary Materials
  preprint arXiv:1610.01644, 2016.
                                                              A. Additional examples
Baldi, Pierre, Sadowski, Peter, and Lu, Zhiqin. Learning in
  the machine: Random backpropagation and the learning        Critical points
  channel. arXiv preprint arXiv:1612.02734, 2016.             We can show an example of SG introducing new critical
Balduzzi, David, Vanchinathan, Hastagiri, and Buhmann,        points. Consider a small one-dimensional training dataset
  Joachim. Kickback cuts backprop’s red-tape: Biolog-         {−2, −1, 1, 2} ⊂ R, and let us consider a simple system
  ically plausible credit assignment in neural networks.      where the model f : R → R is parametrised with two
  arXiv preprint arXiv:1411.6191, 2014.                       scalars, a and b and
                                                                                P4 produces ax + b. We train it to min-
                                                              imise L(a, b) = i=1 |axi + b|. This has a unique mini-
Bengio, Yoshua, Lee, Dong-Hyun, Bornschein, Jorg,             mum which is obtained for a = b = 0, and standard gra-
  Mesnard, Thomas, and Lin, Zhouhan. Towards bi-              dient based methods will converge to this solution. Let us
  ologically plausible deep learning. arXiv preprint          now attach a SG module betweenf and L. This module
  arXiv:1502.04156, 2015.                                     produces a (trainable) scalar value c ∈ R (thus it produces
Gratton, Serge, Toint, Philippe L, and Tröltzsch, Anke.      a single number, independent from the input). Regardless
  How much gradient noise does a gradient-based line-         of the value of a, we have a critical point of the SG module
  search method tolerate. Technical report, Citeseer, 2011.   when b = 0 and c = 0. However, solutions with a = 1
                                                              and c = 0 are clearly not critical points of the original sys-
Jaderberg, Max, Czarnecki, Wojciech Marian, Osindero,         tem. Figure 6 shows the loss surface and the fitting of SG
  Simon, Vinyals, Oriol, Graves, Alex, and Kavukcuoglu,       module when it introduces new critical point.
  Koray. Decoupled neural interfaces using synthetic gra-
  dients. arXiv preprint arXiv:1608.05343, 2016.
Kingma, Diederik and Ba, Jimmy.              Adam: A
  method for stochastic optimization.      arXiv preprint
  arXiv:1412.6980, 2014.
Kriegeskorte, Nikolaus, Mur, Marieke, and Bandettini, Pe-
  ter A. Representational similarity analysis-connecting
  the branches of systems neuroscience. Frontiers in sys-
  tems neuroscience, 2:4, 2008.
Lillicrap, Timothy P, Cownden, Daniel, Tweed, Douglas B,
  and Akerman, Colin J. Random synaptic feedback              Figure 6. Left: The loss surface with a white marker represents
  weights support error backpropagation for deep learning.    critical point of the original optimisation and white line a set of
  Nature Communications, 7, 2016.                             critical points of SG based one. Right: A situation when SG finds
                                                              a solution d = 0 which introduces new critical point, which is not
Marblestone, Adam H, Wayne, Greg, and Kording, Kon-
                                                              a critical point of the original problem.
 rad P. Toward an integration of deep learning and neuro-
 science. Frontiers in Computational Neuroscience, 10,
 2016.
                                                              B. Proofs
Nøkland, Arild. Direct feedback alignment provides learn-
  ing in deep neural networks. In Lee, D. D., Sugiyama,       Theorem 1 Let us consider linear regression trained with
  M., Luxburg, U. V., Guyon, I., and Garnett, R. (eds.),      a linear SG module attached between its output and the
  Advances in Neural Information Processing Systems 29,       loss. If one chooses the learning rate of the SG module
  pp. 1037–1045. Curran Associates, Inc., 2016.               using line search, then in every iteration there exists small

## Page 10

Understanding Synthetic Gradients and DNIs

                                                                                       S
enough, positive learning rate of the main network such                         ∂E    X
that it converges to the global solution.                                          =−     (αk psk − βk y s + γk )y s
                                                                                ∂β    s=1
                                                                                        S
Proof. Let X = {xs }Ss=1 ∈ Rd×S be the data, let                                  ∂E   X
{ys }Ss=1 ∈ R1×S be the labels. Throughout the proof k                               =     (αk psk − βk y s + γk ).
                                                                                  ∂γ   s=1
will be the iteration of training.
We denote by 1 ∈ R1×S a row vector in which every el-                As prescribed in Jaderberg et al. (2016), we start our iter-
ement is 1. We also follow the standard convention of in-            ative procedure from the synthetic gradient being equal to
cluding the bias in the weight matrix by augmenting the              zero and we update the parameters by adding the (negative)
data X with one extra coordinate always equal to 1. Thus,            gradient multiplied by a learning rate ν. This means that we
we denote X̄ = (XT |1T )T , X̄ ∈ R(d+1)×S and x̄s -the               apply the iterative procedure:
columns of X̄. Using that convention, the weight matrix is                         α0 = −1, β0 = −1, γ0 = 0
Wk ∈ R1×(d+1) . We have                                                                        S
                                                                                               X
                        psk := Wk x̄s ,                                     Wk+1 =Wk − µ             ((αk + 1)psk −
                                                                                               s=1

          1
            S
            X               2  1
                                    n
                                    X               2
                                                                                      (βk + 1)ys + γk ) (x̄s )T
     L=         (y s − psk ) =       (y s − Wk x̄s ) .                                        S
          2 s=1                2 i=1                                                          X
                                                                              αk+1 =αk − ν      (αk psk − βk y s + γk )psk
Our aim is to find                                                                            s=1
                         arg min L.                                                        S
                              W,b                                                          X
                                                                              βk+1 =βk + ν   (αk psk − βk y s + γk )y s
We use                                                                                        s=1
                        S                                                                    S
           ∂L   ∂L ∂p   X ∂L ∂ps                                                             X
              =       =          =                                            γk+1 =γk − ν         (αk psk − βk y s + γk ).
           ∂W   ∂p ∂W s=1 ∂ps ∂W                                                             s=1
                                                                     Using matrix notation
          S              S
          X ∂L          X
                s
                  x̄s
                      =     (y s − Wk x̄s ) (x̄s )T                   Wk+1 = Wk − µ((αk + 1)pk − (βk + 1)y + γk 1)X̄T
          s=1
              ∂p        s=1
                                                                      αk+1 = αk − ν αk kpk k22 − βk hy, pk i + γk h1, pk i
                                                                                                                          

                                                                       βk+1 = βk + ν αk hpk , yi − βk kyk22 + γk h1, yi
                                                                                                                       
              ∂L
                 = p1 − y 1 , . . . , pS − y S
                                               
              ∂p                                                       γk+1 = γk − ν (αk h1, pk i − βk h1, yi + Sγk )
We will use the following parametrization of the synthetic           Note, that the subspace given by α = β = γ = 0 is invari-
gradient ∇L
         g k = (αk +1)pk −(βk +1)y+γk 1. The reason                  ant under this mapping. As noted before, this corresponds
for using this form instead of simply ak pk + bk y + ck 1 is         to the synthetic gradient being equal to the real gradient.
that we are going to show that under DNI this synthetic gra-         Proving the convergence of SG means showing, that a tra-
dient will converge to the “real gradient” ∂L
                                           ∂p , which means          jectory starting from α0 = −1, β0 = −1, γ0 = 0 con-
showing that lim (αk , βk , γk ) = (0, 0, 0). Thanks to this         verges to W = W0 , α = β = γ = 0, where W0 are
              k→∞
choice of parameters αk , βk , γk we have the simple expres-         the “true” weigts of the linear regression. We are actu-
sion for the error                                                   ally going to prove more, we will show that W = W0 ,
                                                                     α = β = γ = 0 is in fact a global attractor, i.e. that any
                                          2
                      g k − ∂L =
                 Ek = ∇L
                                                                     trajectory converges to that point. Denoting ω = (α, β, γ)t
                            ∂p 2                                     we get

           k(αk + 1)pk − (βk + 1)y + γk 1−                            Wk+1 = Wk − µ((αk + 1)pk − (βk + 1)y + γk 1)X̄T
                                                                                                    T  T
                                                                       ωk+1 = ωk − ν pTk | − yT |1T     pk | − yT |1T ωk
                                             2                                                                      
               p1k − y 1 , . . . , pSk − y S 2 =
                                                                                                                         T
                                                                     Wk+1 = Wk − µ(pk − y)X̄T − µωkT pTk | − yT |1T X̄T
                                                             2                                            
      αk p1k − βk y 1 + γk , . . . , αk pSk − βk y S + γk     2
                                                                                                   T  T
                                                                      ωk+1 = ωk − ν pTk | − yT |1T     pk | − yT |1T ωk .
                                                                                                                    
Parameters αk , βk , γk will be updated using the gradient
descent minimizing the error E. We have                              Denoting by Ak = pTk | − yT |1T we get
                                                                                                    

                  S
            ∂E   X                                                         Wk+1 = Wk − µ(pk − y)X̄T − µω T ATk X̄T
               =     (αk psk − βk y s + γk )psk
            ∂α   s=1                                                        ωk+1 = ωk − νATk Ak ωk .

## Page 11

Understanding Synthetic Gradients and DNIs

Multiplying both sides of the first equation by X̄ we obtain               v k = v. Therefore kfk − µBfk k22 ≤ kfk k22 − 2µbkfk k22 +
                                                                           µ2 kBk2 kfk k22 . Using that and kBξk k2 ≤ kBkkξk k2 we
 Wk+1 X̄ = Wk X̄ − µ(pk − y)X̄T X̄ − µω T ATk X̄T X̄                       get
     ωk+1 = ωk − νATk Ak ωk .                                                               p
                                                                           kfk+1 k2 ≤         1 − 2µb + µ2 kBk2 kfk k2 + µkBkkξk k2
Denote B = X̄T X̄. We get                                                  kξk+1 k22   =   kξk k22 − 2νkATk ξk k22 + ν 2 kAk ATk ξk k22 .

      pk+1           =       pk − µpk B + µyB − µωkT ATk B                 Let us assume that Ak ATk ξk 6= 0. In that case the right-
      ωk+1           =       ωk − νATk Ak ωk .                             hand side of the second equation is a quadratic function is
                                                                                                                            kAT       2
                                                                                                                               k ξk k 2
                                                                           ν, whose minimum value is attained for ν = kAk A      T ξ k2 .
                                                                                                                                 k k 2
Denoting ek = (y − pk )T we get                                            For so-chosen ν we have
                                                                                          p
             ek+1            = ek − µBek + µBAk ωk                         kfk+1 k2 ≤        1 − 2µb + µ2 kBk2 kfk k2 + µkBkkξk k2
             ωk+1            = ωk − νATk Ak ωk .                                                  kATk ξk k22 kATk ξk k22
                                                                                                                         
                                                                                  2
                                                                           kξk+1 k2 =       1−                              kξk k22 .
                                                                                                kAk ATk ξk k22 kξk k22
We will use the symbol ξ = Ak ωk . Then
                                                                           Consider a space {f } ⊕ {ξ} (concatenation of vectors) with
                     ek+1     = ek − µBek + µBξk                           a norm k{f } ⊕ {ξ}k⊕ = kf k2 + kξk2 .
                                                                     (1)
                     ξk+1     = ξk − νAk ATk ξk .
                                                                                             k{fk+1 } ⊕ {ξk+1 }k⊕ ≤
Every vector v can be uniquely expressed as a sum v =
v ⊥ + v k with X̄v ⊥ = 0 and v k = X̄T θ for some θ (v k
                                                                                 p
                                                                                   1 − 2µb + µ2 kBk2 kfk k2 + µkBkkξk k2 +
is a projection of v onto the linear subspace spanned by                             s
the columns of X̄). Applying this decomposition to ek =                                    kATk ξk k22 kATk ξk k22
       k                                                                              1−                           kξk k2 ≤
e⊥k + ek we get
                                                                                          kAk ATk ξk k22 kξk k22
                                                                                 √
         e⊥              =     e⊥          ⊥          ⊥                    Using 1 − h ≤ 1 − 21 h we get
          k+1                   k − µ(Bek ) + µ(Bξk )
             k                  k
                               ek − µ(Bek )k + µ(Bξk )k
                                                                                                     p
         ek+1            =                                                  k{fk+1 } ⊕ {ξk+1 }k⊕ ≤ 1 − 2µb + µ2 kBk2 kfk k2 +
         ξk+1            =     ξk − νAk ATk ξk .                                  
                                                                                          kATk ξk k22 kATk ξk k22
                                                                                                                      
                                                                                    1−                             + µ kξk k2
Note now, that as B = X̄T X̄, for any vector v there is                                 2kAk ATk ξk k22 kξk k22
(Bv)⊥ = 0, and (Bv)k = Bv (because the operator v 7→                                                                               b
                                                                                      p
                                                                           Note, that 1 − 2µb + µ2 kBk2 < 1 for 0 < µ ≤ kBk          2.
v k is a projection). Moreover, Bv = Bv k . Therefore                      Thus, for
             e⊥           = e⊥                                                                          kATk ξk k22 kATk ξk k22
                                                                                                                               
              k+1            k                                                             b
                                                                              µ < min          , 1 −                              ,
             ek+1
                 k                  k       k
                          = ek − µ(Bek ) + µ(Bξk )k                                      kBk2         2kAk ATk ξk k22 kξk k22
             ξk+1         = ξk − νAk ATk ξk .                              for every pair {fk+1 } ⊕ {ξk+1 } 6= {0} ⊕ {0} (and if they
                                                                           are zeros then we already converged) there is
The value e⊥ k does not change. Thus, we will be omitting
the first equation. Note, that e⊥
                                k is “the residue”, the small-                     k{fk+1 } ⊕ {ξk+1 }k⊕ < k{fk } ⊕ {ξk }k⊕ .
est error that can be obtained by a linear regression.
For the sake of visual appeal we will denote f = ek
                                                      k                    Therefore, by Theorem 2, the error pair {fk+1 } ⊕ {ξk+1 }
                                                                           has to converge to 0, which ends the proof in the case
                     fk+1      = fk − µBfk + µBξk                          Ak ATk ξk 6= 0. It remains to investigate what happens if
                                                                           Ak ATk ξk = 0.
                     ξk+1      = ξk − νAk ATk ξk .
                                                                           We start by observing that either ξk = 0 or ATk ξk 6= 0 and
Taking norms and using ku + vk ≤ kuk + kvk we obtain                       Ak ATk ξk 6= 0. This follows directly from the definition
                                                                           ξk = Ak ωk . Indeed, if ξk 6= 0 there is 0 < kAk ωk k22 =
 kfk+1 k2        ≤       kfk − µBfk k2 + µkBξk k2
                                                                           ωkT ATk ξk and analogously 0 < kATk ξk k = ξkT Ak ATk ξk .
 kξk+1 k22       =       kξk k22 − 2νkATk ξk k22 + ν 2 kAk ATk ξk k22 .
                                                                           In case ξk = 0 there  p is k{fk+1 } ⊕ {ξk+1 }k⊕ =
Observe that kfk − µBfk k22 = kfk k22 − 2µfk Bfk +                         kp fk+1 k2      <       1 − 2µb + µ2 kBk2 kfk k2 =
µ2 kBfk k22 . As B is a constant matrix, there exists a con-                  1 − 2µb + µ2 kBk2 k{fk } ⊕ {ξk }k⊕ and the theo-
stant b > 0 such that v T Bv ≥ bkvk22 for any v satisfying                  rem follows.

## Page 12

Understanding Synthetic Gradients and DNIs

Theorem 2. Let B be a finite-dimensional Banach space.            and e is the error SG will make in the next iteration. The
Let f : B → B be a continuous map such that for every             constant 1/3 appears here as it is equal to (1 − δ)/(1 + δ)
x ∈ B there is kf (x)k < kxk. Then for every x there is           for δ = 0.5 which is a constant from Proposition 2, which
 lim f n (x) = 0.                                                 we will need later on. Norm of e consists of the error fitting
n→∞
                                                                  term LSG which we know, and the term depending on the
                                                                  previous µ value, since this is how much the solution for the
Proof. Let ω(x) = {y : ∃i1 <i2 <... lim f in (x) = y}.
                                        n→∞                       SG problem evolved over last iteration. In such a setting,
Because kf (x)k < kxk, the sequence x, f (x), f 2 (x), . . .      the main model changes iff
is contained in a ball of a radius kxk, which due to a fi-
nite dimensionality of B is a compact set. Thus, ω(x)                        kekk∂h/∂θ<h k < 1/3k∂L/∂θ<h k.                 (2)
is nonempty. Moreover, from the definition, ω(x) is a
closed set, and therefore it is a compact set. Let y0 =           First of all, this takes place as long as ν is small enough
inf y∈ω(x) kyk – which we know exists, due to the com-            since the linear SG is enough to represent ∂L/∂h with ar-
pactness of ω(x) and the continuity of k · k (Weierstraß          bitrary precision (Proposition 1) and it is trained to do so
theorem). But for every y ∈ ω(x) there is f (y) ∈ ω(x),           in a way that always converges (as it is a linear regression
thus there must be y0 = 0. By definition, for every ε, there      fitted to a linear function). So in the worst case scenario
exists n0 such that kf n0 (x)k < ε. Therefore, for n > n0         for a few first iterations we choose very small µ (it always
kf n (x)k < ε. Therefore, f n (x) must converge to 0.             exists since in the worst case scenario µ = 0 agrees with
                                                                  the inequality). Furthermore, once this happens we follow
Proposition 2. Let us assume that a SG module is trained          true gradient on θ>h and a noisy gradient on θ<h . Since
in each iteration in such a way that it -tracks true gradient,   the noise is equal to e∂h/∂θ<h we get that
i.e. that kSG(h, y) − ∂L/∂hk ≤ . If k∂h/∂θ<h k is upper
bounded by some K and there exists a constant δ ∈ (0, 1)             ke∂h/∂θ<h k ≤ kekk∂h/∂θ<h k < 1/3k∂L/∂θ<h k,
such that in every iteration K ≤ k∂L/∂θ<h k 1−δ     1+δ , then
the whole training process converges to the solution of the       which is equivalent to error for θ<h being upper bounded
original problem.                                                 by (1 − δ)/(1 + δ)k∂L/∂hk for δ = 0.5 which matches
                                                                  assumptions of Proposition 2, thus leading to the conver-
Proof. Directly from construction we get that k∂L/∂θ<h −          gence of the model considered. If at any moment we lose
ˆ ∂θ ˆ <h k = k(∂L/∂h−SG(h, y))∂h/∂θ<h k ≤ K thus                track of the gradient again – the same mechanism kicks in -
∂L/
                                                                  µ goes down for as long as the inequality (2) does not hold
in each iteration there exists such a vector e, that kek ≤ K
     ˆ ∂θ ˆ <h = ∂L/∂θ<h + e. Consequently, we get                again (and it has to at some point, given ν is positive and
and ∂L/
                                                                  small enough).
a model trained with noisy gradients, where the noise of
the gradient is bounded in norm by K so, directly from
assumptions, it is also upper bounded by k∂L/∂θ<h k 1−δ   1+δ
and we we get that the direction followed is sufficient for       C. Technical details
convergence as this means that cosine between true gradi-         All experiments were performed using TensorFlow (Abadi
ent and synthetic gradient is uniformly bounded away (by          et al., 2016). In all the experiments SG loss is the MSE
δ) from zero (Zoutendijk, 1970; Gratton et al., 2011). At         between synthetic and true gradients. Since all SGs con-
the same time, due to Proposition 1, we know that the as-         sidered were linear, weights were initialized to zeros so
sumptions do not form an empty set as the SG module can           initially SG produces zero gradients, and it does not affect
stay in an  neighborhood of the gradient, and both norm          convergence (since linear regression is convex).
of the synthetic gradient and k∂h/∂θ<h k can go to zero
around the true critical point.                                   Datasets

Corollary 1. For a deep linear model and an MSE ob-               Each of the artificial datasets is a classification problem,
jective, trained with a linear SG module attached between         consisting of X sampled from k-dimensional Gaussian dis-
two of its hidden layers, there exist learning rates in each      tribution with zero mean and unit standard deviation. For
iteration such that it converges to the critical point of the     k = 2 we sample 100 points and for k = 100 we sample
original problem.                                                 1000. Labels y are generated in a way depending on the
                                                                  dataset name:
Proof. Denote the learning rate of the main model by µ
and learning rate of the SG module by ν > 0 and put µ =             • lineark - we randomly sample an origin-crossing hy-
 max(0, kek − 1/(3k∂h/∂θ<h k)k∂L/∂θ<h k), where  is                 perplane (by sampling its parameters from standard
a small learning rate (for example found using line search)           Gaussians) and label points accordingly,

## Page 13

Understanding Synthetic Gradients and DNIs




Figure 7. (top) Representation Dissimilarity Matrices for a label ordered sample from MNIST dataset pushed through 20-hidden layer
deep relu networks trained with backpropagation (top row), a single SG attached between layers 11 and 12 (2nd row), SG between
every pair of layers (3rd row), and the DFA model (4th row). Notice the moment of appearance of dark blue squares on a diagonal in
each learning method, which shows when a clear inner-class representation has been learned. For visual confidence off block diagonal
elements are semi transparent. (bottom) L2 distance between diagonal elements at a given layer and the same elements at layer 20.
Dotted lines show where SGs are inserted. With a single SG module we can see that there is the representation is qualitatively different
for the first part of the network (up to layer 11) and the rest. For fully unlocked model the representation constantly evolves through
all the layers, as opposed to backprop which has a nearly constant representation correlation from layer 9 forward. Also due to DFA
mathematical formulation it tries to solve the task as early as possible thus leading to nearly non-evolving representation correlation after
the very first layer.


  • noisyk - we label points according to lineark and then               MNIST experiments
    randomly swap labels of 10% of samples,
                                                                         Networks used are simple feed forward networks with h
                                                                         layers of 512 hidden relu units followed by batch normali-
  • randomk - points are labeled completely randomly.
                                                                         sation layers. The final layer is a regular 10-class softmax
                                                                         layer. Inputs were scaled to [0, 1] interval, besides that there
We used one-hot encoding of binary labels to retain com-                 was no preprocessing applied.
patibility with softmax-based models, which is consistent
with the rest of experiments. However we also tested                     Representational Dissimilarity Matrices
the same things with a single output neuron and regular
sigmoid-based network and obtained analogous results.                    In order to build RSMs for a layer h we sample 400 points
                                                                         (sorted according to their label) from the MNIST dataset,
Optimisation                                                             {xi }400
                                                                               i=1 and record activations on each of these points,
                                                                         hi = h(xi ). Then we compute a matrix RSM such that
Optimisation is performed using the Adam opti-                           RSMij = 1 − corr(hi , hj ). Consequently a perfect RSM
miser (Kingma & Ba, 2014) with a learning rate of                        is a block diagonal matrix, thus elements of the same class
3e − 5. This applies to both main model and to SG module.                have a representation with high correlation and the repre-
                                                                         sentations of points from two distinct classes are not cor-
Artificial datasets                                                      related. Figure 7 is the extended version of the analogous
                                                                         Figure 3 from the main paper where we show RDMs for
Table 2 shows results for training linear regression (shallow
                                                                         backpropagation, a single SG, SG in-between every two
MSE), 10 hidden layer deep linear regression (deep MSE),
                                                                         layers, and also the DFA model, when training 20 hidden
logistic regression (shallow log loss) and 10 hidden layer
                                                                         layer deep relu network.
deep linear classifier (deep log loss). Since all these prob-
lems (after proper initialisation) converge to the global op-
tima, we report the difference between final loss obtained
for SG enriched models and the true global optimum.

## Page 14

Understanding Synthetic Gradients and DNIs

        dataset         model       MSE          log loss            tach a linear regressor module after each hidden layer and
                                                                     regress it (with MSE) to the input of the network. This
        linear2         shallow     0.00000     0.03842              is obviously label agnostic approach, but measures how
        linear100       shallow     0.00002     0.08554              non-linear the transformations are up to the given hidden
        noisy2          shallow     0.00000     0.00036              layer. Figure 8 (right) again confirms that with a single SG
        noisy100        shallow     0.00002     0.00442              we have two parts of the network (thus results are similar
        random2         shallow     0.00000     0.00000              to RDM experiments) which do have slightly different be-
        random100       shallow     0.00004     0.00003              haviour, and again show clearly that DFA performs lots of
        noisy2          deep        0.00000     0.00000              non-linear transformations very early on compared to all
        noisy100        deep        0.00001     0.00293              other methods.
        random2         deep        0.00000     0.00000
        random100       deep        0.00001     0.00004
                                                                     Loss estimation
Table 2. Differences in final losses obtained for various mod-       In the main paper we show how SG modules using both ac-
els/datasets when trained with SG as compared to model trained       tivations and labels are able to implicitly describe the loss
with backpropagation. Bolded entries denote experiments which        surface reasonably well for most of the training, with dif-
converged to a different solution. lineark is k dimensional, lin-
                                                                     ferent datasets and losses. For completeness, we also in-
early separable dataset, noisy is linearly separable up to 10% la-
                                                                     clude the same experiment for SG modules which do not
bel noise, and random has completely random labeling. Shallow
models means linear ones, while deep means 10 hidden layer deep      use label information (Figure 9 (a) - (d)) as well as a mod-
linear models. Reported differences are averaged across 10 differ-   ule which does not use activations at all6 (Figure 9 (e) -
ent datasets from the same distributions.                            (h))). There are two important observations here: Firstly,
                                                                     none of these two approaches provide a loss estimation fi-
                                                                     delity comparable with the full SG (conditioned on both
Linear classifier/regression probes                                  activations and labels). This gives another empirical con-
One way of checking the degree to which the actual clas-             firmation for correct conditioning of the module. Secondly,
sification problem is solved at every layer of a feedforward         models which used only labels did not converge to a good
network is to attach linear classifiers to every hidden layer        solutions after 100k iterations, while without the label SG
and train them on the main task without backpropagating              was able to do so (however it took much longer and was far
through the rest of the network. This way we can make a              noisier).
plot of train accuracy obtained from the representation at
each layer. As seen in Figure 8 (left) there is not much of
the difference between such analysis for backpropagation
and a single SG module, confirming our claim in the paper
that despite different representations in both sections of SG
based module - they are both good enough to solve the main
problem. We can also that DFA tries to solve the classifica-
tion problem bottom-up as opposed to up-bottom – notice
that for DFA we can have 100% accuracy after the very first
hidden layer, which is not true even for backpropagation.




Figure 8. Left: Training accuracy at each linear classifier probe.
Right: MSE for each linear regressor probe.


We also introduced a new kind of linear probe, which tries
to capture how much computation (non-linear transforma-
                                                                        6
tions) are being used in each layer. To achieve this, we at-                This is more similar to a per-label stale gradient model.

## Page 15

Understanding Synthetic Gradients and DNIs




                    Single SG                  Every layer SG                    Single SG                    Every layer SG




Train iteration


                  a) MSE, noisy linear data, no label conditioning             b) log loss, noisy linear data, no label conditioning




Train iteration


                  c) MSE, randomly labeled data, no label conditioning         d) log loss, randomly labeled data, no label conditioning




Train iteration


                  e) MSE, noisy linear data, only label conditioning           f) log loss, noisy linear data, only label conditioning




Train iteration


                  g) MSE, randomly labeled data, only label conditioning       h) log loss, randomly labeled data, only label conditioning

Figure 9. Visualisation of the true loss and the loss extracted from the SG module. In each block left plot shows an experiment with
a single SG attached and the right one with a SG after each hidden layer. Note, that in this experiment the final loss is actually big,
thus even though the loss reassembles some part of the noise surface, the bright artifact lines are actually keeping it away from the true
solution.
