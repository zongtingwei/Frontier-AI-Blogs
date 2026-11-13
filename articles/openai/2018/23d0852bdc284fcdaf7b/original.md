# FFJORD: Free-form continuous dynamics for scalable reversible generative models

Source: https://arxiv.org/pdf/1810.01367

## Page 1

Under review as a conference paper at ICLR 2019




                                         FFJORD: F REE - FORM C ONTINUOUS DYNAMICS FOR
                                         S CALABLE R EVERSIBLE G ENERATIVE M ODELS
                                         Will Grathwohl∗†‡, Ricky T. Q. Chen∗†, Jesse Bettencourt†, Ilya Sutskever‡, David Duvenaud†



                                                                                       A BSTRACT

                                                   A promising class of generative models maps points from a simple distribution to




arXiv:1810.01367v3 [cs.LG] 22 Oct 2018
                                                   a complex distribution through an invertible neural network. Likelihood-based
                                                   training of these models requires restricting their architectures to allow cheap
                                                   computation of Jacobian determinants. Alternatively, the Jacobian trace can be
                                                   used if the transformation is specified by an ordinary differential equation. In this
                                                   paper, we use Hutchinson’s trace estimator to give a scalable unbiased estimate of
                                                   the log-density. The result is a continuous-time invertible generative model with
                                                   unbiased density estimation and one-pass sampling, while allowing unrestricted
                                                   neural network architectures. We demonstrate our approach on high-dimensional
                                                   density estimation, image generation, and variational inference, achieving the
                                                   state-of-the-art among exact likelihood methods with efficient sampling.




                                         1       I NTRODUCTION

                                         Reversible generative models use cheaply invertible neu-
                                         ral networks to transform samples from a fixed base distri-
                                                                                                         p(z(t1))
                                         bution. Examples include NICE (Dinh et al., 2014), Real
                                         NVP (Dinh et al., 2017), and Glow (Kingma & Dhariwal,
                                         2018). These models are easy to sample from, and can be
                                         trained by maximum likelihood using the change of vari-                    1
                                         ables formula. However, this requires placing awkward
                                         restrictions on their architectures, such as partitioning di-
                                         mensions or using rank one weight matrices, in order to
                                         avoid an O(D3 ) cost determinant computation.
                                                                                                         t
                                         Recently, Chen et al. (2018) introduced a continuous-time
                                         analog of normalizing flows, defining the mapping from
                                         latent variables to data using ordinary differential equa-                 0
                                         tions (ODEs). In their model, the likelihood can be com-

                                                                                                         p(z(t0))
                                         puted using relatively cheap trace operations. A more
                                         flexible, but still restricted, family of network architec-
                                         tures can be used to avoid this O(D2 ) time cost.
                                                                                                                                  z
                                         Extending this work, we introduce an unbiased stochas-
                                         tic estimator of the likelihood that has O(D) time cost,           Figure 1: FFJORD transforms a sim-
                                         allowing completely unrestricted architectures. Further-           ple base distribution at t0 into the tar-
                                         more, we have implemented GPU-based adaptive ODE                   get distribution at t1 by integrating over
                                         solvers to train and evaluate these models on modern               learned continuous dynamics.
                                         hardware. We call our approach Free-form Jacobian of
                                         Reversible Dynamics (FFJORD).


                                             ∗
                                               Equal contribution. Order determined by coin toss. {wgrathwohl, rtqichen}@cs.toronto.edu
                                             †
                                               University of Toronto and Vector Institute
                                             ‡
                                               OpenAI


                                                                                              1

## Page 2

Under review as a conference paper at ICLR 2019




2     BACKGROUND : G ENERATIVE M ODELS AND C HANGE OF VARIABLES
In contrast to directly parameterizing a normalized distribution (Oord et al., 2016; Germain et al.,
2015), the change of variables formula allows one to specify a complex normalized distribu-
tion implicitly by warping a normalized base distribution pz (z) through an invertible function
f : RD → RD . Given a random variable z ∼ pz (z) the log density of x = f (z) follows
                                                                   ∂f (z)
                               log px (x) = log pz (z) − log det                                     (1)
                                                                     ∂z
where ∂f (z)/∂z is the Jacobian of f . In general, computation of the log determinant has a time cost of
O(D3 ). Much work have gone into using restricted neural network architectures to make computing
the Jacobian determinant more tractable. These approaches broadly fall into three categories:
 Normalizing flows. By restricting the functional form of f , various determinant identities can
 be exploited (Rezende & Mohamed, 2015; Berg et al., 2018). These models cannot be trained
 directly on data and be able to sample because they do not have a tractable analytic inverse f −1
 but have been shown to be useful in representing the approximate posterior for variational infer-
 ence (Kingma & Welling, 2014).
 Autoregressive transformations. By using an autoregressive model and specifying an ordering
 in the dimensions, the Jacobian of f is enforced to be lower triangular (Kingma et al., 2016; Oliva
 et al., 2018). These models excel at density estimation for tabular datasets (Papamakarios et al.,
 2017), but require D sequential evaluations of f to invert, which is prohibitive when D is large.
 Partitioned transformations. Partitioning the dimensions and using affine transformations makes
 the determinant of the Jacobian cheap to compute, and the inverse f −1 computable with the same
 cost as f (Dinh et al., 2014; 2017). This method allows the use of convolutional architectures,
 excelling at density estimation for image data (Dinh et al., 2017; Kingma & Dhariwal, 2018).
Throughout this work, we refer to reversible generative models those that use the change of variables
to transform a base distribution to the model distribution while maintaining both efficient density
estimation and efficient sampling capabilities using a single pass of the model.

2.1   OTHER G ENERATIVE M ODELS

There exist several approaches to generative modeling approaches which don’t use the change of
variables equation for training. Generative adversarial networks (GANs) (Goodfellow et al., 2014)
use large, unrestricted neural networks to transform samples from a fixed base distribution. Lack-
ing a closed-form likelihood, an auxiliary discriminator model must be trained to estimate various
divergences in order to provide a training signal. Autoregressive models (Germain et al., 2015;
Oord et al., 2016) directly specify the joint distribution p(x) as a sequence of explicit conditional
distributions using the product rule. These models require at least O(D) evaluations to sample
from.Variational autoencoders (VAEs) Kingma & Welling (2014) use an unrestricted architecture to
explicitly specify the conditional likelihood p(x|z), but can only efficiently provide a lower bound
on the marginal likelihood p(x).

2.2   C ONTINUOUS N ORMALIZING F LOWS

Chen et al. (2018) define a generative model for data x ∈ RD similar to those based on (1) which
replaces the warping function with an integral of continuous-time dynamics. The generative pro-
cess works by first sampling from a base distribution z0 ∼ pz0 (z0 ). Then, given an ODE defined
by the parametric function f (z(t), t; θ), we solve the initial value problem z(t0 ) = z0 , ∂z(t)/∂t =
f (z(t), t; θ) to obtain z(t1 ) which constitutes our observable data. These models are called Con-
tinous Normalizing Flows (CNF). The change in log-density under this model follows a second
differential equation, called the instantaneous change of variables formula: (Chen et al., 2018),
                                                                   
                                    ∂ log p(z(t))              ∂f
                                                  = − Tr              .                             (2)
                                         ∂t                   ∂z(t)
We can compute total change in log-density by integrating across time:
                                                          Z t1            
                                                                      ∂f
                          log p(z(t1 )) = log p(z(t0 )) −      Tr            dt.                    (3)
                                                           t0        ∂z(t)

                                                   2

## Page 3

Under review as a conference paper at ICLR 2019




                             Method                    Train on   One-pass      Exact log-    Free-form
                                                         data     Sampling      likelihood    Jacobian
             Variational Autoencoders                       3        3                7          3
             Generative Adversarial Nets                    3        3                7          3
             Likelihood-based Autoregressive                3        7                3          7
             Normalizing Flows                              7        3                3          7
Change of    Reverse-NF, MAF, TAN                           3        7                3          7
Variables
             NICE, Real NVP, Glow, Planar CNF               3        3                3          7
             FFJORD                                         3        3                3          3

                  Table 1: A comparison of the abilities of generative modeling approaches.


Given a datapoint x, we can compute both the point z0 which generates x, as well as log p(x) under
the model by solving the initial value problem:
                            Z t0 " f (z(t), t; θ) #                                    
              z0                                                      z(t1 )               x
                              =                       dt,                                =     (4)
                                                  
                                              ∂f
    log p(x) − log pz0 (z0 )          − Tr   ∂z(t)
                                                             log p(x) − log  p(z(t 1 ))    0
  |           {z             } | t1       {z           }   |                {z               }
                 solutions                  dynamics                         initial values

which integrates the combined dynamics of z(t) and the log-density of the sample backwards in
time from t1 to t0 . We can then compute log p(x) using the solution of (4) and adding log pz0 (z0 ).
The existence and uniqueness of (4) require that f and its first derivatives be Lipschitz continu-
ous (Khalil, 2002), which can be satisfied in practice using neural networks with smooth Lipschitz
activations.

2.2.1         BACKPROPAGATING THROUGH ODE S OLUTIONS WITH THE A DJOINT M ETHOD
CNFs are trained to maximize (3). This objective involves the solution to an initial value problem
with dynamics parameterized by θ. For any scalar loss function which operates on the solution to an
initial value problem
                                            Z t1                  
                             L(z(t1 )) = L         f (z(t), t; θ)dt                             (5)
                                                       t0

then Pontryagin (1962) shows that its derivative takes the form of another initial value problem
                                     Z t0         T
                           dL                 ∂L        ∂f (z(t), t; θ)
                               =−                                       dt.                      (6)
                           dθ          t1    ∂z(t)           ∂θ
The quantity −∂L/∂z(t) is known as the adjoint state of the ODE. Chen et al. (2018) use a black-box
ODE solver to compute z(t1 ), and then another call to a solver to compute (6) with the initial value
∂L/∂z(t1 ). This approach is a continuous-time analog to the backpropgation algorithm (Rumelhart
et al., 1986; Andersson, 2013) and can be combined with gradient-based optimization methods to fit
the parameters θ.

3           S CALABLE DENSITY EVALUATION WITH UNRESTRICTED ARCHITECTURES
Switching from discrete-time dynamics to continuous-time dynamics reduces the primary computa-
tional bottleneck of normalizing flows from O(D3 ) to O(D2 ), at the cost of introducing a numerical
ODE solver. This allows the use of more expressive architectures. For example, each layer of the
original normalizing flows model of Rezende & Mohamed (2015) is a one-layer neural network with
only a single hidden unit. In contrast, the instantaneous transformation used in planar continuous
normalizing flows (Chen et al., 2018) is a one-layer neural network with many hidden units. In this
section, we construct an unbiased estimate of the log-density with O(D) cost, allowing completely
unrestricted neural network architectures to be used.


                                                       3

## Page 4

Under review as a conference paper at ICLR 2019




3.1     U NBIASED L INEAR - TIME L OG -D ENSITY E STIMATION

In general, computing Tr (∂f/∂z(t)) exactly costs O(D2 ), or approximately the same cost as D
evaluations of f , since each entry of the diagonal of the Jacobian requires computing a separate
derivative of f . However, there are two tricks that can help. First, vector-Jacobian products v T ∂f
                                                                                                   ∂z
can be computed for approximately the same cost as evaluating f , using reverse-mode automatic
differentiation. Second, we can get an unbiased estimate of the trace of a matrix by taking a double
product of that matrix with a noise vector:

                                       Tr(A) = Ep() [T A].                                      (7)

The above equation holds for any D-by-D matrix A and distribution p() over D-dimensional vec-
tors such that E[] = 0 and Cov() = I. The Monte Carlo estimator derived from (7) is known as
the Hutchinson’s trace estimator (Hutchinson, 1989; Adams et al., 2018).
To keep the dynamics deterministic within each call to the ODE solver, we can use a fixed noise
vector  for the duration of each solve without introducing bias:
                                                        Z t1        
                                                                 ∂f
                      log p(z(t1 )) = log p(z(t0 )) −          Tr      dt
                                                      t0       ∂z(t)
                                                     Z t1                 
                                                                  T ∂f
                                   = log p(z(t0 )) −      Ep()           dt
                                                      t0            ∂z(t)
                                                           Z t1             
                                                                     ∂f
                                   = log p(z(t0 )) − Ep()       T       dt                      (8)
                                                             t0     ∂z(t)

Typical choices of p() are a standard Gaussian or Rademacher distribution (Hutchinson, 1989).

3.1.1    R EDUCING VARIANCE WITH B OTTLENECK C APACITY

Often, there exist bottlenecks in the architecture of the dynamics network, i.e. hidden layers whose
width H is smaller than the dimensions of the input D. In such cases, we can reduce the variance
of Hutchinson’s estimator by using the cyclic property of trace. Since the variance of the estimator
for Tr(A) grows asymptotic to ||A||2F (Hutchinson, 1989), we suspect that having fewer dimensions
should help reduce variance. If we view view the dynamics as a composition of two functions
f = g ◦ h(z) then we observe
                                                                             
                      ∂f            ∂g ∂h             ∂h ∂g               ∂h ∂g
                Tr          = Tr              = Tr            = Ep() T           .            (9)
                      ∂z            ∂h ∂z             ∂z ∂h               ∂z ∂h
                    | {z }        | {z }           | {z }
                    D×D             D×D                 H×H

When f has multiple hidden layers, we choose H to be the smallest dimension. This bottleneck trick
can reduce the norm of the matrix which may also help reduce the variance of the trace estimator.

3.2     FFJORD: A C ONTINUOUS - TIME R EVERSIBLE G ENERATIVE M ODEL

Our complete method uses the dynamics defined in (2) and the efficient log-likelihood estimator of
(8) to produce the first scalable and reversible generative model with an unconstrained Jacobian,
leading to the name Free-Form Jacobian of Reversible Dyanamics (FFJORD). Pseudo-code of our
method is given in Algorithm 1, and Table 1 summarizes the capabilities of our model compared to
previous work.
Assuming the cost of evaluating f is on the order of O(DH) where D is the dimensionality of the
data and H is the size of the largest hidden dimension in f , then the cost of computing the likelihood
in models which stack transformations that exploit (1) is O((DH +D3 )L) where L is the number of
transformations used. For CNF, this reduces to O((DH + D2 )L̂) for CNFs, where L̂ is the number
of evaluations of f used by the ODE solver. With FFJORD, this reduces further to O((DH + D)L̂).


                                                  4

## Page 5

Under review as a conference paper at ICLR 2019




Algorithm 1 Unbiased stochastic log-density estimation using the FFJORD model
Require: dynamics fθ , start time t0 , stop time t1 , minibatch of samples x.
   ← sample unit variance(x.shape)                                 . Sample  outside of the integral
  function faug ([zt , log pt ], t):                         . Augment f with log-density dynamics.
      ft ← fθ (z(t), t)                                                           . Evaluate dynamics
              T ∂f
      g ←  ∂z z(t)                  . Compute vector-Jacobian product with automatic differentiation
      Tr = matrix multiply(g, )
       e                                                   . Unbiased estimate of Tr( ∂f           T ∂f
                                                                                        ∂z ) with  ∂z 
      return [ft , − e
                    Tr]                               . Concatenate dynamics of state and log-density
  end function                                                       Rt
  [z, ∆logp ] ← odeint(faug , [x,~0], t0 , t1 ) . Solve the ODE, ie. t01 faug ([z(t), log p(z(t))], t) dt
  log p̂(x) ← log pz0 (z) - ∆logp                                         . Add change in log-density
  return log p̂(x)


4     E XPERIMENTS                                         Data             Glow           FFJORD

We demonstrate the power of FFJORD on a va-
riety of density estimation tasks as well as ap-
proximate inference within variational autoen-
coders (Kingma & Welling, 2014). Experi-
ments were conducted using a suite of GPU-
based ODE-solvers and an implementation of
the adjoint method for backpropagation 1 . In
all experiments the Runge-Kutta 4(5) algorithm
with the tableau from Shampine (1986) was
used to solve the ODEs. We ensure tolerance
is set low enough so numerical error is negligi-
ble; see Appendix C.
We used Hutchinson’s trace estimator (7) dur-
ing training and the exact trace when report-
ing test results. This was done in all experi-
ments except for our density estimation models
trained on MNIST and CIFAR10 where com-
puting the exact Jacobian trace was not compu-      Figure 2: Comparison of trained FFJORD and
tationally feasible. There, we observed that the    Glow models on 2-dimensional distributions in-
variance of the log-likelihood over the valida-     cluding multi-modal and discontinuous densities.
tion set induced by the trace estimator is less
than 10−4 .
The dynamics of FFJORD are defined by a neural network f which takes as input the current state
z(t) ∈ RD and the current time t ∈ R. We experimented with several ways to incorporate t as an
input to f , such as hyper-networks, but found that simply concatenating t on to z(t) at the input to
every layer worked well and was used in all of our experiments.

4.1   D ENSITY E STIMATION O N T OY 2D DATA

We first train on 2 dimensional data to visualize the model and the learned dynamics.2 In Figure 2,
we show that by warping a simple isotropic Gaussian, FFJORD can fit both multi-modal and even
discontinuous distributions. The number of evaluations of the ODE solver is roughly 70-100 on all
datasets, so we compare against a Glow model with 100 discrete layers.
The learned distributions of both FFJORD and Glow can be seen in Figure 2. Interestingly, we
find that Glow learns to stretch the single mode base distribution into multiple modes but has trouble
modeling the areas of low probability between disconnected regions. In contrast, FFJORD is capable
   1
     We plan on releasing the full code, including our GPU-based implementation of ODE solvers and the
adjoint method, upon publication.
   2
     Videos of the learned dynamics can be found at https://imgur.com/a/Rtr3Mbq.


                                                   5

## Page 6

Under review as a conference paper at ICLR 2019




Samples

Data

       Figure 3: Samples and data from our image models. MNIST on left, CIFAR10 on right.

               POWER      GAS     HEPMASS MINIBOONE BSDS300                   MNIST         CIFAR10
Real NVP        -0.17    -8.33      18.71            13.55      -153.28        1.06*         3.49*
Glow            -0.17    -8.15      18.92            11.35      -155.07        1.05*         3.35*
FFJORD          -0.46    -8.59      14.92            10.43      -157.40    0.99* (1.05† )    3.40*
MADE             3.08     -3.56     20.98            15.59      -148.85        2.04          5.67
MAF             -0.24    -10.08     17.70            11.75      -155.69        1.89          4.31
TAN             -0.48    -11.19     15.12            11.01      -157.03          -             -
MAF-DDSF        -0.62    -11.96     15.09             8.86      -157.73          -             -

Table 2: Negative log-likehood on test data for density estimation models; lower is better. In nats
for tabular data and bits/dim for MNIST and CIFAR10. *Results use multi-scale convolutional
architectures. † Results use a single flow with a convolutional encoder-decoder architecture.


of modeling disconnected modes and can also learn convincing approximations of discontinuous
density functions (middle row in Figure 2).

4.2    D ENSITY E STIMATION ON R EAL DATA

We perform density estimation on five tabular datasets preprocessed as in Papamakarios et al. (2017)
and two image datasets; MNIST and CIFAR10. On the tabular datasets, FFJORD performs the best
out of reversible models by a wide margin but is outperformed by recent autoregressive models. Of
those, FFJORD outperforms MAF (Papamakarios et al., 2017) on all but one dataset and manages
to outperform TAN Oliva et al. (2018) on the MINIBOONE dataset. These models require O(D)
sequential computations to sample from while the best performing method, MAF-DDSF (Huang
et al., 2018), cannot be sampled from analytically.
On MNIST we find that FFJORD can model the data as well as Glow and Real NVP by integrating
a single flow defined by one neural network. This is in contrast to Glow and Real NVP which must
compose many flows together to achieve similar performance. When we use multiple flows in a
multiscale architecture (like those used by Glow and Real NVP) we obtain better performance on
MNIST and comparable performance to Glow on CIFAR10. Notably, FFJORD is able to achieve
this performance while using less than 2% as many parameters as Glow. We also note that Glow
uses a learned base distribution whereas FFJORD and Real NVP use a fixed Gaussian. A summary
of our results on density estimation can be found in Table 2 and samples can be seen in Figure 3.
Full details on architectures used, our experimental procedure, and additional samples can be found
in Appendix B.1.
In general, our approach is slower than competing methods, but we find the memory-efficiency of
the adjoint method allows us to use much larger batch sizes than those methods. On the tabular
datasets we used a batch sizes up to 10,000 and on the image datasets we used a batch size of 900.

4.3    VARIATIONAL AUTOENCODER

We compare FFJORD to other normalizing flows for use in variational inference. We train a
VAE (Kingma & Welling, 2014) on four datasets using a FFJORD flow and compare to VAEs with
no flow, Planar Flows (Rezende & Mohamed, 2015), Inverse Autoregressive Flow (IAF) (Kingma
et al., 2016), and Sylvester normalizing flows (Berg et al., 2018). To provide a fair comparison, our
encoder/decoder architectures and learning setup exactly mirror those of Berg et al. (2018).


                                                 6

## Page 7

Under review as a conference paper at ICLR 2019




                          MNIST          Omniglot        Frey Faces                Caltech Silhouettes
          No Flow      86.55 ± .06     104.28 ± .39     4.53 ± .02                   110.80 ± .46
          Planar       86.06 ± .31     102.65 ± .42     4.40 ± .06                   109.66 ± .42
          IAF          84.20 ± .17     102.41 ± .04     4.47 ± .05                   111.58 ± .38
          Sylvester    83.32 ± .06      99.00 ± .04     4.45 ± .04                   104.62 ± .29
          FFJORD       82.82 ± .01     98.33 ± .09      4.39 ± .01                   104.03 ± .43

Table 3: Negative ELBO on test data for VAE models; lower is better. In nats for all datasets except
Frey Faces which is presented in bits per dimension. Mean/stdev are estimated over 3 runs.


In VAEs it is common for the encoder network to also output the parameters of the flow as a function
of the input x. With FFJORD, we found this led to differential equations which were too difficult
to integrate numerically. Instead, the encoder network outputs a low-rank update to a global weight
matrix and an input-dependent bias vector. Neural network layers inside of FFJORD take the form
                                                                                     
                                                                 T
          layer(h; x, W, b) = σ       W        + Û (x) V̂ (x)  h + b + b̂(x)                                        (10)
                                       |{z}        | {z } | {z }       |{z} |{z}
                                     Dout ×Din    Dout ×k Din ×k                    Dout ×1    Dout ×1

where h is the input to the layer, σ is an element-wise activation function, Din and Dout are the
input and output dimensionality of this layer, and Û (x), V̂ (x), b̂(x) are data-dependent parameters
returned from the encoder networks. A full description of the model architectures used and our
experimental setup can be found in Appendix B.2.
On every dataset tested, FFJORD outperforms all other competing normalizing flows. A summary
of our variational inference results can be found in Table 3. 1.7
                                                                                                   Gaussian w/o Trick
                                                                         1.6                       Gaussian w/ Trick
5     A NALYSIS AND D ISCUSSION                                          1.5                       Rademacher w/o Trick


                                                              Bits/dim
                                                                                                   Rademacher w/ Trick
                                                                         1.4
We perform a series of ablation experiments to gain a bet-
                                                                         1.3
ter understanding of the proposed model.
                                                                         1.2

5.1   FASTER T RAINING WITH B OTTLENECK T RICK                           1.1
                                                                               0    25   50   75     100    125    150
                                                                                              Epoch
We plot the training losses on MNIST using an encoder-
decoder architecture (see Appendix B.1 for details). Loss    Figure 4: The variance of our model’s
during training is plotted in Figure 4, where we use the     log-density estimator can be reduced us-
trace estimator directly on the D × D Jacobian or we use     ing neural network architectures with a
the bottleneck trick to reduce the dimension to H × H.       bottleneck layer, speeding up training.
Interestingly, we find that while the bottleneck trick (9)
can lead to faster convergence when the trace is estimated
                                                                    32.5
using a Gaussian-distributed , we did not observe faster
convergence when using a Rademacher-distributed .                  30.0
                                                                    27.5
5.2 N UMBER OF F UNCTION E VALUATIONS VS .                   NFE    25.0                                          Dim 16
DATA D IMENSION                                                                                                   Dim 32
                                                                    22.5                                          Dim 48
                                                                                                                  Dim 64
The full computational cost of integrating the instanta-      20.0
neous change of variables (2) is O(DH L) b where D is di-          0    50   100 150 200 250
mensionality of the data, H is the size of the hidden state,                   Epoch
and L is the number of function evaluations (NFE) that Figure 5: Number of function evaluates
     b
the adaptive solver uses to integrate the ODE. In general, used by the adaptive ODE solver (NFE)
each evaluation of the model is O(DH) and in practice, is approximately independent of data-
H is typically chosen to be close to D. Since the gen- dimension.
eral form of the discrete change of variables equation (1)
requires O(D3 )-cost, one may wonder whether the number of evaluations L   b depends on D.


                                                   7

## Page 8

Under review as a conference paper at ICLR 2019




We train VAEs using FFJORD flows with increasing latent dimension D. The NFE throughout
training is shown in Figure 5. In all models, we find that the NFE increases throughout training,
but converges to the same value, independent of D. This phenomenon can be verified with a simple
thought experiment. Take an RD isotropic Gaussian distribution as the data distribution and set the
base distribution of our model to be an isotropic Gaussian. Then the optimal differential equation is
zero for any D, and the number evaluations is zero. We can conclude that the number of evaluations
is not dependent on the dimensionality of the data but the complexity of its distribution, or more
specifically, how difficult it is to transform its density into the base distribution.


5.3   S INGLE - SCALE VS . M ULTI - SCALE FFJORD                        2.00
                                                                                      Single FFJORD
                                                                        1.75          Multiscale FFJORD
Crucial to the scalability of Real NVP and Glow is the

                                                             Bits/dim
multiscale architecture originally proposed in Dinh et al.              1.50
(2017). We compare an single-scale encoder-decoder
style FFJORD with a multiscale FFJORD on the MNIST                      1.25
dataset where both models have a comparable number of
parameters and plot the total NFE–in both forward and                   1.00
backward passes–against the loss achieved in Figure 6.                         250    500        750
We find that while the single-scale model uses approxi-                              NFE
mately one half as many function evaluations as the mul-
tiscale model, it is not able to achieve the same perfor-    Figure 6: For image data, multiscale ar-
mance as the multiscale model.                               chitectures require the ODE solver to
                                                             use a greater number of function evalu-
                                                             ations (NFE), but these models achieve
6     S COPE AND L IMITATIONS                                better performance.


Number of function evaluations can be prohibitive. The number of function evaluations re-
quired to integrate the dynamics is not fixed ahead of time and is a function of the data, model
architecture, and model parameters. We find that this tends to grow as the models trains and can
become prohibitively large, even when memory stays constant due to the adjoint method. Various
forms of regularization such as weight decay and spectral normalization (Miyato et al., 2018) can
be used to reduce the this quantity but their use tends to hurt performance slightly.

Limitations of general-purpose ODE solvers. In theory, we can model any differential equation
(given mild assumptions based on existence and uniqueness of the solution), but in practice our
reliance on general-purpose ODE solvers restricts us to non-stiff differential equations that can be
efficiently solved. ODE solvers for stiff dynamics exist, but they evaluate f many more times to
achieve the same error. We find that using a small amount of weight decay sufficiently constrains
the ODE to be non-stiff.


7     C ONCLUSION

We have presented FFJORD, a reversible generative model for high dimensional data which can
compute exact log-likelihoods and can be sampled from efficiently. Our model uses continuous-time
dynamics to produce a generative model which is parameterized by an unrestricted neural network.
All required quantities for training and sampling can be computed using automatic-differentiation,
Hutchinson’s trace estimator, and black-box ODE solvers. Our model stands in contrast to other
methods with similar properties which rely on restricted, hand-engineered neural network architec-
tures. We have demonstrated that this additional flexibility allows our approach to achieve improved
performance on density estimation and variational inference. We also demonstrate FFJORD’s ability
to model distributions which comparable methods such as Glow and Real NVP cannot model.
We believe there is much room for further work exploring and improving this method. We are
interested specifically in ways to reduce the number of function evaluations used by the ODE-solver
without hurting predictive performance. Advancements like these will be crucial in scaling this
method to even higher-dimensional datasets.


                                                 8

## Page 9

Under review as a conference paper at ICLR 2019




8   ACKNOWLEDGEMENTS
We thank Roger Grosse and Yulia Rubanova for helpful discussions.

R EFERENCES
R. P. Adams, J. Pennington, M. J. Johnson, J. Smith, Y. Ovadia, B. Patton, and J. Saunderson.
  Estimating the Spectral Density of Large Implicit Matrices. ArXiv e-prints, February 2018.
Joel Andersson. A general-purpose software framework for dynamic optimization. PhD thesis, 2013.
Rianne van den Berg, Leonard Hasenclever, Jakub M Tomczak, and Max Welling. Sylvester nor-
  malizing flows for variational inference. arXiv preprint arXiv:1803.05649, 2018.
Ricky T. Q. Chen, Yulia Rubanova, Jesse Bettencourt, and David Duvenaud. Neural ordinary dif-
  ferential equations. Advances in Neural Information Processing Systems, 2018.
Laurent Dinh, David Krueger, and Yoshua Bengio. NICE: Non-linear independent components
  estimation. International Conference on Learning Representations Workshop, 2014.
Laurent Dinh, Jascha Sohl-Dickstein, and Samy Bengio. Density estimation using Real NVP. In-
  ternational Conference on Learning Representations, 2017.
Mathieu Germain, Karol Gregor, Iain Murray, and Hugo Larochelle. Made: Masked autoencoder for
 distribution estimation. In International Conference on Machine Learning, pp. 881–889, 2015.
Ian Goodfellow, Jean Pouget-Abadie, Mehdi Mirza, Bing Xu, David Warde-Farley, Sherjil Ozair,
  Aaron Courville, and Yoshua Bengio. Generative adversarial nets. In Advances in neural infor-
  mation processing systems, pp. 2672–2680, 2014.
Chin-Wei Huang, David Krueger, Alexandre Lacoste, and Aaron Courville. Neural autoregressive
  flows. International Conference on Machine Learning, 2018.
M.F. Hutchinson. A stochastic estimator of the trace of the influence matrix for laplacian smoothing
 splines. 18:1059–1076, 01 1989.
H.K. Khalil. Nonlinear Systems. Pearson Education. Prentice Hall, 2002.
Diederik P Kingma and Jimmy Ba. Adam: A method for stochastic optimization. arXiv preprint
  arXiv:1412.6980, 2014.
Diederik P Kingma and Prafulla Dhariwal. Glow: Generative flow with invertible 1x1 convolutions.
  arXiv preprint arXiv:1807.03039, 2018.
Diederik P Kingma and Max Welling. Auto-encoding variational bayes. International Conference
  on Learning Representations, 2014.
Diederik P Kingma, Tim Salimans, Rafal Jozefowicz, Xi Chen, Ilya Sutskever, and Max Welling.
  Improved variational inference with inverse autoregressive flow. In Advances in Neural Informa-
  tion Processing Systems, pp. 4743–4751, 2016.
Takeru Miyato, Toshiki Kataoka, Masanori Koyama, and Yuichi Yoshida. Spectral normalization for
  generative adversarial networks. International Conference on Learning Representations, 2018.
Junier B Oliva, Avinava Dubey, Barnabás Póczos, Jeff Schneider, and Eric P Xing. Transformation
  autoregressive networks. International Conference on Machine Learning, 2018.
Aaron van den Oord, Nal Kalchbrenner, and Koray Kavukcuoglu. Pixel recurrent neural networks.
  International Conference on Machine Learning, 2016.
George Papamakarios, Iain Murray, and Theo Pavlakou. Masked autoregressive flow for density
  estimation. In Advances in Neural Information Processing Systems, pp. 2338–2347, 2017.
Lev Semenovich Pontryagin. Mathematical theory of optimal processes. Routledge, 1962.


                                                 9

## Page 10

Under review as a conference paper at ICLR 2019




Danilo Jimenez Rezende and Shakir Mohamed. Variational inference with normalizing flows. In-
  ternational Conference on Machine Learning, 2015.
David E Rumelhart, Geoffrey E Hinton, and Ronald J Williams. Learning representations by back-
  propagating errors. nature, 323(6088):533, 1986.
Lawrence F Shampine. Some practical Runge-Kutta formulas. Mathematics of Computation, 46
  (173):135–150, 1986.




                                             10

## Page 11

Under review as a conference paper at ICLR 2019




Samples




Data




          Figure 7: Samples and data from our image models. MNIST on left, CIFAR10 on right.


A PPENDIX A           Q UALITATIVE S AMPLES

Samples from our FFJORD models trained on MNIST and CIFAR10 can be found in Figure 7.


A PPENDIX B           E XPERIMENTAL D ETAILS AND A DDITIONAL R ESULTS

B.1       D ENSITY E STIMATION

On the tabular datasets we performed a grid-search over network architectures. We searched over
models with 1, 2, 5, or 10 flows with 1, 2, 3, or 4 hidden layers per flow. Since each dataset has
a different number of dimensions, we searched over hidden dimensions equal to 5, 10, or 20 times
the data dimension (hidden dimension multiplier in Table 4). We tried both the tanh and softplus
nonlinearities. The best performing models can be found in the Table 4.
On the image datasets we experimented with two different model architectures; a single flow with
an encoder-decoder style architecture and a multiscale architecture composed of multiple flows.
While they were able to fit MNIST and obtain competitive performance, the encoder-decoder ar-
chitectures were unable to fit more complicated image datasets such as CIFAR10 and Street View
House Numbers. The architecture for MNIST which obtained the results in Table 2 was composed
of four convolutional layers with 64 → 64 → 128 → 128 filters and down-sampling with strided
convolutions by two every other layer. There are then four transpose-convolutional layers who’s


                                                 11

## Page 12

Under review as a conference paper at ICLR 2019




filters mirror the first four layers and up-sample by two every other layer. The softplus activation
function is used in every layer.
The multiscale architectures were inspired by those presented in Dinh et al. (2017). We compose
multiple flows together interspersed with “squeeze” operations which down-sample the spatial reso-
lution of the images and increase the number of channels. These operations are stacked into a “scale
block” which contains N flows, a squeeze, then N flows. For MNIST we use 3 scale blocks and
for CIFAR10 we use 4 scale blocks and let N = 2 for both datasets. Each flow is defined by 3
convolutional layers with 64 filters and a kernel size of 3. The softplus nonlinearity is used in all
layers.
Both models were trained with the Adam optimizer (Kingma & Ba, 2014). We trained for 500
epochs with a learning rate of .001 which was decayed to .0001 after 250 epochs. Training took
place on six GPUs and completed after approximately five days.




B.2   VARIATIONAL AUTOENCODER


Our experimental procedure exactly mirrors that of Berg et al. (2018). We use the same 7-layer
encoder and decoder, learning rate (.001), optimizer (Adam Kingma & Ba (2014)), batch size (100),
and early stopping procedure (stop after 100 epochs of no validaiton improvment). The only differ-
ence was in the nomralizing flow used in the approximate posterior.
We performed a grid-search over neural network architectures for the dynamics of FFJORD. We
searched over networks with 1 and 2 hidden layers and hidden dimension 512, 1024, and 2048. We
used flows with 1, 2, or 5 steps and wight matrix updates of rank 1, 20, and 64. We use the softplus
activation function for all datasets except for Caltech Silhouettes where we used tanh. The best
performing models can be found in the Table 5. Models were trained on a single GPU and training
took between four hours and three days depending on the dataset.



   Dataset            nonlinearity     # layers     hidden dim multiplier    # flow steps    batchsize
   POWER                  tanh            3                  10                    5          10000
   GAS                    tanh            3                  20                    5           1000
   HEPMASS              softplus          2                  10                   10          10000
   MINIBOONE            softplus          2                  20                    1           1000
   BSDS300              softplus          3                  20                    2          10000

Table 4: Best performing model architectures for density estimation on tabular data with FFJORD.




         Dataset        nonlinearity     # layers     hidden dimension      # flow steps    rank
         MNIST            softplus            2             1024                 2          64
         Omniglot         softplus            2              512                 5          20
         Frey Faces       softplus            2              512                 2          20
         Caltech            tanh              1             2048                 1          20

              Table 5: Best performing model architectures for VAEs with FFJORD.


                                                     12

## Page 13

Under review as a conference paper at ICLR 2019




B.3   S TANDARD D EVIATIONS FOR TABULAR D ENSITY E STIMATION

                           POWER              GAS           HEPMASS             MINIBOONE            BSDS300
   Real NVP              -0.17 ± 0.01     -8.33 ± 0.14     18.71 ± 0.02          13.55 ± 0.49     -153.28 ± 1.78
   Glow                  -0.17 ± 0.01     -8.15 ± 0.40     18.92 ± 0.08          11.35 ± 0.07     -155.07 ± 0.03
   FFJORD                -0.46 ± 0.01     -8.59 ± 0.12     14.92 ± 0.08          10.43 ± 0.04     -157.40 ± 0.19
   MADE      3.08 ± 0.03 -3.56 ± 0.04                      20.98 ± 0.02          15.59 ± 0.50     -148.85 ± 0.28
   MAF      -0.24 ± 0.01 -10.08 ± 0.02                     17.70 ± 0.02          11.75 ± 0.44     -155.69 ± 0.28
   TAN      -0.48 ± 0.01 -11.19 ± 0.02                     15.12 ± 0.02          11.01 ± 0.48     -157.03 ± 0.07
   MAF-DDSF -0.62 ± 0.01 -11.96 ± 0.33                     15.09 ± 0.40           8.86 ± 0.15     -157.73 ± 0.04

Table 6: Negative log-likehood on test data for density estimation models. Means/stdev over 3 runs.


A PPENDIX C               N UMERICAL E RROR FROM THE ODE S OLVER
ODE solvers are numerical integration methods so there is error inherent in their outputs. Adaptive
solvers (like those used in all of our experiments) attempt to predict the errors that they accrue and
modify their step-size to reduce their error below a user set tolerance. It is important to be aware of
this error when we use these solvers for density estimation as the solver outputs the density that we
report and compare with other methods. When tolerance is too low, we run into machine precision
errors. Similarly when tolerance is too high, errors are large, our training objective becomes biased
and we can run into divergent training dynamics.
Since a valid probability density function integrates to one, we take a model trained on Figure 1 and
numerically find the area under the curve using Riemann sum and a very fine grid. We do this for a
range of tolerance values and show the resulting error in Figure 8. We set both atol and rtol to
the same tolerance.

          10 1                                                      0.025
                                                                    0.020
  p(x)|   10 3
                                                            p(x)|   0.015
          10 5                                                      0.010
  |1      10 7
                                                            |1      0.005
                                                                    0.000
                 10 8 10 7 10 6 10 5 10 4 10 3 10 2 10 1                    10 8 10 7 10 6 10 5 10 4 10 3 10 2 10 1
                          Solver Tolerance                                           Solver Tolerance
Figure 8: Numerical integration shows that the density under the model does integrate to one given
sufficiently low tolerance. Both log and non-log plots are shown.


The numerical error follows the same order as the tolerance, as expected. During training, we find
that the error becomes non-negligible when using tolerance values higher than 10−5 . For most of
our experiments, we set tolerance to 10−5 as that gives reasonable performance while requiring few
number of evaluations. For the tabular experiments, we use atol=10−8 and rtol=10−6 .




                                                           13
