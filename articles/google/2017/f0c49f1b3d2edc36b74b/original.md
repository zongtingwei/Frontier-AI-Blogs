# Learning to Learn without Gradient Descent by Gradient Descent

Source: https://arxiv.org/pdf/1611.03824

## Page 1

Learning to Learn without Gradient Descent
                                                                                             by Gradient Descent


                                              Yutian Chen 1 Matthew W. Hoffman 1 Sergio Gómez Colmenarejo 1 Misha Denil 1 Timothy P. Lillicrap 1
                                                                            Matt Botvinick 1 Nando de Freitas 1


                                                                   Abstract                               dient descent, evolutionary strategies, simulated annealing,




arXiv:1611.03824v6 [stat.ML] 12 Jun 2017
                                                We learn recurrent neural network optimizers              and reinforcement learning.
                                                trained on simple synthetic functions by gradi-           For instance, one can learn to learn by gradient descent by
                                                ent descent. We show that these learned optimiz-          gradient descent, or learn local Hebbian updates by gra-
                                                ers exhibit a remarkable degree of transfer in that       dient descent (Andrychowicz et al., 2016; Bengio et al.,
                                                they can be used to efficiently optimize a broad          1992). In the former, one uses supervised learning at the
                                                range of derivative-free black-box functions, in-         meta-level to learn an algorithm for supervised learning,
                                                cluding Gaussian process bandits, simple control          while in the latter, one uses supervised learning at the meta-
                                                objectives, global optimization benchmarks and            level to learn an algorithm for unsupervised learning.
                                                hyper-parameter tuning tasks. Up to the train-
                                                ing horizon, the learned optimizers learn to trade-       Learning to learn can be used to learn both models and
                                                off exploration and exploitation, and compare             algorithms. In Andrychowicz et al. (2016) the output of
                                                favourably with heavily engineered Bayesian op-           meta-learning is a trained recurrent neural network (RNN),
                                                timization packages for hyper-parameter tuning.           which is subsequently used as an optimization algorithm to
                                                                                                          fit other models to data. In contrast, in Zoph and Le (2017)
                                                                                                          the output of meta-learning can also be an RNN model, but
                                           1. Introduction                                                this new RNN is subsequently used as a model that is fit to
                                                                                                          data using a classical optimizer. In both cases the output
                                           Findings in developmental psychology have revealed that        of meta-learning is an RNN, but this RNN is interpreted
                                           infants are endowed with a small number of separable           and applied as a model or as an algorithm. In this sense,
                                           systems of core knowledge for reasoning about objects,         learning to learn with neural networks blurs the classical
                                           actions, number, space, and possibly social interactions       distinction between models and algorithms.
                                           (Spelke and Kinzler, 2007). These systems enable infants
                                           to learn many skills and acquire knowledge rapidly. The        In this work, the goal of meta-learning is to produce an
                                           most coherent explanation of this phenomenon is that the       algorithm for global black-box optimization. Specifically,
                                           learning (or optimization) process of evolution has led to     we address the problem of finding a global minimizer of an
                                           the emergence of components that enable fast and varied        unknown (black-box) loss function f . That is, we wish to
                                           forms of learning. In psychology, learning to learn has a      compute x? = arg minx∈X f (x) , where X is some search
                                           long history (Ward, 1937; Harlow, 1949; Kehoe, 1988).          space of interest. The black-box function f is not available
                                                                                                          to the learner in simple closed form at test time, but can be
                                           Inspired by this, many researchers have attempted to build     evaluated at a query point x in the domain. This evaluation
                                           agents capable of learning to learn (Schmidhuber, 1987;        produces either deterministic or stochastic outputs y ∈ R
                                           Naik and Mammone, 1992; Thrun and Pratt, 1998; Hochre-         such that f (x) = E[y | f (x)]. In other words, we can only
                                           iter et al., 2001; Santoro et al., 2016; Duan et al., 2016;    observe the function f through unbiased noisy point-wise
                                           Wang et al., 2016; Ravi and Larochelle, 2017; Li and Ma-       observations y.
                                           lik, 2017). The scope of research under the umbrella of
                                           learning to learn is very broad. The learner can implement     Bayesian optimization is one of the most popular black-box
                                           and be trained by many different algorithms, including gra-    optimization methods (Brochu et al., 2009; Snoek et al.,
                                                                                                          2012; Shahriari et al., 2016). It is a sequential model-
                                              1
                                                DeepMind, London, United Kingdom. Correspondence to:      based decision making approach with two components.
                                           Yutian Chen <yutianc@google.com>.                              The first component is a probabilistic model, consisting of
                                                                                                          a prior distribution that captures our beliefs about the be-
                                           Proceedings of the 34 th International Conference on Machine
                                           Learning, Sydney, Australia, PMLR 70, 2017. Copyright 2017     havior of the unknown objective function and an observa-
                                           by the author(s).                                              tion model that describes the data generation mechanism.

## Page 2

Learning to Learn without Gradient Descent by Gradient Descent

The model can be a Beta-Bernoulli bandit, a random for-           2. Learning Black-box Optimization
est, a Bayesian neural network, or a Gaussian process (GP)
(Shahriari et al., 2016). Bayesian optimization is however        A black-box optimization algorithm can be summarized by
often associated with GPs, to the point of sometimes being        the following loop:
referred to as GP bandits (Srinivas et al., 2010).                  1. Given the current state of knowledge ht propose a
The second component is an acquisition function, which                 query point xt
is optimized at each step so as to trade-off exploration            2. Observe the response yt
and exploitation. Here again we encounter a huge variety            3. Update any internal statistics to produce ht+1
of strategies, including Thompson sampling, information
gain, probability of improvement, expected improvement,           This easily maps onto the classical frameworks presented in
upper confidence bounds (Shahriari et al., 2016). The re-         the previous section where the update step computes statis-
quirement for optimizing the acquisition function at each         tics and the query step uses these statistics for exploration.
step can be a significant cost, as shown in the empirical sec-    In this work we take this framework as a starting point and
tion of this paper. It also raises some theoretical concerns      define a combined update and query rule using a recurrent
(Wang et al., 2014).                                              neural network parameterized by θ such that

In this paper, we present a learning to learn approach for                    ht , xt = RNNθ (ht−1 , xt−1 , yt−1 ),          (1)
global optimization of black-box functions and contrast it                        yt ∼ p(y | xt ) .                          (2)
with Bayesian optimization. In the meta-learning phase,
we use a large number of differentiable functions gener-          Intuitively this rule can be seen to update its hidden state
ated with a GP to train RNN optimizers by gradient de-            using data from the previous time step and then propose
scent. We consider two types of RNN: long-short-term              a new query point. In what follows we will apply this
memory networks (LSTMs) by Hochreiter and Schmidhu-               RNN, with shared parameters, to many steps of a black-
ber (1997) and differentiable neural computers (DNCs) by          box optimization process. An example of this computation
Graves et al. (2016).                                             is shown in Figure 1. Additionally, note that in order to
                                                                  generate the first query x1 we arbitrarily set the initial “ob-
During meta-learning, we choose the horizon (number of            servations” to dummy values x0 = 0 and y0 = 0; this is a
steps) of the optimization process. We are therefore con-         point we will return to in Section 2.3.
sidering the finite horizon setting that is popular in AB tests
(Kohavi et al., 2009; Scott, 2010) and is often studied un-
                                                                  2.1. Loss Function
der the umbrella of best arm identification in the bandits
literature (Bubeck et al., 2009; Gabillon et al., 2012).          Given this rule we now need a way to learn the parameters
                                                                  θ with stochastic gradient descent for any given distribu-
The RNN optimizer learns to use its memory to store in-
                                                                  tion of differentiable functions p(f ). Perhaps the simplest
formation about previous queries and function evaluations,
                                                                  loss function one could use is the loss of the final itera-
and learns to access its memory to make decisions about
                                                                  tion: Lfinal (θ) = Ef,y1:T −1 [f (xT )] for some time-horizon
which parts of the domain to explore or exploit next. That
                                                                  T . This loss was considered by Andrychowicz et al. (2016)
is, by unrolling the RNN, we generate new candidates for
                                                                  in the context of learning first-order optimizers, but ulti-
the search process. The experiments will show that this
                                                                  mately rejected in favor of the summed loss
process is much faster than applying standard Bayesian op-
timization, and in particular it does not involve either ma-
                                                                                                      " T          #
                                                                                                        X
trix inversion or optimization of acquisition functions.                        Lsum (θ) = Ef,y1:T −1       f (xt ) .        (3)
                                                                                                       t=1
In the experiments we also investigate distillation of acqui-
sition functions to guide the process of training the RNN         A key reason to prefer Lsum is that the amount of infor-
optimizers, and the use of parallel optimization schemes          mation conveyed by Lfinal is temporally very sparse. By
for expensive training of deep networks.                          instead utilizing a sum of losses to train the optimizer we
                                                                  are able to provide information from every step along this
The experiments show that the learned optimizers can              trajectory. Although at test time the optimizer typically
transfer to optimize a large and diverse set of black-            only has access to the observation yt , at training time the
box functions arising in global optimization, control, and        true loss can be used. Note that optimizing the summed
hyper-parameter tuning. Moreover, withing the training            loss is equivalent to finding a strategy which minimizes the
horizon, the RNN optimizers are competitive with state-           expected cumulative regret. Finally, while in many opti-
of-the-art heavily engineered packages such as Spearmint,         mization tasks the loss associated with the best observation
SMAC and TPE (Snoek et al., 2014; Hutter et al., 2011a;           mint f (xt ) is often desired, the cumulative regret can be
Bergstra et al., 2011)                                            seen as a proxy for this quantity.

## Page 3

Learning to Learn without Gradient Descent by Gradient Descent



                                                                                                        Loss

                                   f                              f                         f
                                           yt-1                          yt                          yt+1

                                           xt-1                          xt

                                RNN                         RNN                           RNN
                     ht-2                  ht-1                          ht                         ht+1


                             xt-2 yt-2


Figure 1. Computational graph of the learned black-box optimizer unrolled over multiple steps. The learning process will consist of
differentiating the given loss with respect to the RNN parameters


By using the above objective function we will be encour-              of the loss with respect to the RNN parameters θ and per-
aged to trade off exploration and exploitation and hence              form stochastic gradient descent (SGD). In order to eval-
globally optimize the function f . This is due to the fact that       uate these derivatives we assume that derivatives of f can
in expectation, any method that is better able to explore and         be computed with respect to its inputs. This assumption is
find small values of f (x) will be rewarded for these discov-         made only in order to backpropagate errors from the loss to
eries. However the actual process of optimizing the above             the parameters, but crucially is not needed at test time. If
loss can be difficult due to the fact that nothing explicitly         the derivatives of f are also not available at training time
encourages the optimizer itself to explore.                           then it would be necessary to approximate these derivatives
                                                                      via an algorithm such as REINFORCE (Williams, 1992).
We can encourage exploration in the space of optimizers by
encoding an exploratory force directly into the meta learn-
ing loss function. Many examples exist in the bandit and              2.2. Training Function Distribution
Bayesian optimization communities, for example                        To this point we have made no assumptions about the dis-
                             " T                  #                   tribution of training functions p(f ). In this work we are
                              X
       LEI (θ) = −Ef,y1:T −1      EI(xt | y1:t−1 )      (4)           interested in learning general-purpose black-box optimiz-
                                 t=1                                  ers, and we desire our distribution to be quite broad.
where EI(·) is the expected posterior improvement of                  As a result we propose the use of GPs as a suitable train-
querying xt given observations up to time t. This can                 ing distribution. Under the GP prior, the joint distribu-
encourage exploration by giving an explicit bonus to the              tion of function values at any finite set of query points fol-
optimizer rather than just implicitly doing so by means of            lows a multivariate Gaussian distribution (Rasmussen and
function evaluations. Alternatively, it is possible to use the        Williams, 2006), and we generate a realization of the train-
observed improvement (OI)                                             ing function incrementally at the query points using the
                     " T                                 #          chain rule with a total time complexity of O(T 3 ) for ev-
                      X                                               ery function sample.
LOI (θ) = Ef,y1:T −1      min f (xt ) − min(f (xi )), 0
                                            i<t
                       t=1                                            The use of functions sampled from a GP prior also pro-
                                                           (5)        vides functions whose gradients can be easily evaluated at
                                                                      training time as noted above. Further, the posterior ex-
We also studied a loss based on GP-UCB (Srinivas et al.,              pected improvement used within LEI can be easily com-
2010) but in preliminary experiments this did not perform             puted (Močkus, 1982) and differentiated as well. Search
as well as the EI loss and is thus not included in the later          strategies based on GP losses, such as LEI , can be thought
experiments.                                                          of as a distilled strategies. The major downside of search
The illustration of Figure 1 shows the optimizer unrolled             strategies which are based on GP inference is their cubic
over many steps, ultimately culminating in the loss func-             complexity.
tion. To train the optimizer we will simply take derivatives

## Page 4

Learning to Learn without Gradient Descent by Gradient Descent

                                                                           algorithm.
                                         xt ~
                                         ~  yt
                                                                           A well-trained optimizer must learn to condition on ot−1 in
                                                                           order to either generate initial queries or generate queries
                                                                           based on past observations. Another key point to consider
                                                                           is that the batch nature of the optimizer can result in the
             f       …      f        …        f       …   f                ordering of queries being permuted: i.e. although xt is pro-
                 1              i                 j           N
                                                                           posed before xt+1 it is entirely plausible that xt+1 is eval-
                                                                           uated first. In order to account for this at training time and
                                                                           not allow the optimizer to rely on a specific ordering, we
                                xt                                         simulate a runtime ∆t ∼ Uniform(1 − σ, 1 + σ) associated
                                                                           with the t-th query. Observations are then made based on
                                                                           the order in which they complete.
                         RNN                                               It is worth noting that the sequential setting is a special case
              ht-1                       ht
                                                                           of this parallel policy where N = 1 and every observation
                                                                           is made with ot−1 = 1. Note also that we have kept the
                     ~
                     xt-1 ~
                          yt-1 ot-1                                        number of workers fixed for simplicity of explanation only.
                                                                           The architecture allows for the number of workers to vary.
                                                                           It is instructive to contrast this strategy with what is done
Figure 2. Graph depicting a single iteration of the parallel algo-
                                                                           in parallel Bayesian optimization (Desautels et al., 2014;
rithm with N workers. Here we explicitly illustrate the fact that
the query xt is being assigned to the i-th worker for evaluation,
                                                                           Snoek et al., 2012). There care must be taken to ensure
and that the the next observation pair (x̃t , ỹt ) is the output of the   that a diverse set of queries are utilized—in the absence of
j-th worker, which has completed its function evaluation.                  additional data the standard sequential strategy would pro-
                                                                           pose N queries at the same point. Exactly computing the
                                                                           optimal N -step query is typically intractable, and as a re-
While training with a GP prior grants us the convenience                   sult hand-engineered heuristics are employed. Often this
to assess the efficacy of our training algorithm by compar-                involves synthetically reducing the uncertainty associated
ing head-to-head with GP-based methods, it is worth not-                   with outstanding queries in order to simulate later observa-
ing that our model can be trained with any distribution that               tions. In contrast, our RNN optimizer can store in its hid-
permits efficient sampling and function differentiation. The               den state any relevant information about outstanding obser-
flexibility could become useful when considering problems                  vations. Decisions about what to store are learned during
with specific prior knowledge and/or side information.                     training and as a result should be more directly related to
                                                                           later losses.
2.3. Parallel Function Evaluation
The use of parallel function evaluation is a common tech-                  3. Experiments
nique in Bayesian optimization, often used for costly, but                 We present several experiments that show the breadth
easy to simulate functions. For example, as illustrated in                 of generalization that is achieved by our learned algo-
the experiments, when searching for hyper-parameters of                    rithms. We train our algorithms to optimize very simple
deep networks, it is convenient to train several deep net-                 functions—samples from a GP with a fixed length scale—
works in parallel.                                                         and show that the learned algorithms are able to generalize
Suppose we have N workers, and that the process of                         from these simple objective functions to a wide variety of
proposing candidates for function evaluation is much faster                other test functions that were not seen during training.
than evaluating the functions. We augment our RNN opti-                    We experimented with two different RNN architectures:
mizer’s input with a binary variable ot as follows:                        LSTMs and DNCs. However, we found the DNCs to per-
                                                                           form slightly (but not significantly) better. For clarity, we
          ht , xt = RNNθ (ht−1 , ot−1 , x̃t−1 , ỹt−1 ).            (6)
                                                                           only show plots for DNCs in most of the figures.
For the first t ≤ N steps, we set ot−1 = 0, arbitrarily                    We train each RNN optimizer with trajectories of T steps,
set the inputs to dummy values x̃t−1 = 0 and ỹt−1 = 0,                    and update the RNN parameters using BPTT with Adam.
and generate N parallel queries x1:N . As soon as a worker                 We use a curriculum to increase the length of trajectories
finishes evaluating a query, the query and its evaluation are              gradually from T = 10 to 100. We repeat this process for
fed back to the network by setting ot−1 = 1, resulting in                  each of the loss functions discussed in Section 2. Hyper-
a new query xt . Figure 2 displays a single iteration of this

## Page 5

Learning to Learn without Gradient Descent by Gradient Descent

                                     GP samples, dim=1                                                 −1.0
                                                                                                                                   GP samples, dim=3
                      −0.6                                                                                                                                                                                    Spearmint




 Min function value                                                               Min function value
                                                                                                       −1.5                                                                                                   Spearmint Fixed Hyper-parameters
                      −0.8                                                                                                                                                                                    TPE
                                                                                                       −2.0                                                                                                   SMAC
                      −1.0
                                                                                                                                                                                                              DNC sum
                                                                                                       −2.5                                                                                                   DNC OI
                      −1.2
                                                                                                                                                                                                              DNC EI
                      −1.4                                                                             −3.0

                             0      20         40     60        80         100                                           0     20          40         60         80     100


                      −1.5
                                     GP samples, dim=6                                                               0
                                                                                                                                   GP samples, dim=9                                                 0
                                                                                                                                                                                                             Compare DNC vs LSTM, dim=6
                                                                                                                                                                                                                                            DNC sum




 Min function value                                                                            Min function value                                                              Min function value
                                                                                                                                                                                                                                            LSTM sum
                      −2.0                                                                                          −1                                                                              −1
                                                                                                                                                                                                                                            DNC OI
                                                                                                                                                                                                                                            LSTM OI
                      −2.5                                                                                          −2                                                                              −2                                      DNC EI
                                                                                                                                                                                                                                            LSTM EI
                      −3.0                                                                                          −3                                                                              −3

                      −3.5                                                                                          −4                                                                              −4

                      −4.0                                                                                          −5                                                                              −5
                             0      20         40     60        80         100                                           0     20          40         60         80     100                              0        20      40         60     80     100




Figure 3. Average minimum observed function value, with 95% confidence intervals, as a function of search steps on functions sampled
from the training GP distribution. Left four figures: Comparing DNC with different reward functions against Spearmint with fixed and
estimated GP hyper-parameters, TPE and SMAC. Right bottom: Comparing different DNCs and LSTMs. As the dimension of the search
space increases, the DNC’s performance improves relative to the baselines.

                                   DNC sum                                                     DNC OI                                                             DNC EI                                               Spearmint Fixed Hypers
                                                           50                                                                         50                                                                 50                                            50
   1.0                                                          1.0                                                                             1.0                                                             1.0
                                                           40                                                                         40                                                                 40                                            40
   0.8                                                          0.8                                                                             0.8                                                             0.8
   0.6                                                     30   0.6                                                                   30        0.6                                                      30     0.6                                    30

   0.4                                                     20   0.4                                                                   20        0.4                                                      20     0.4                                    20
   0.2                                                          0.2                                                                             0.2                                                             0.2
                                                           10                                                                         10                                                                 10                                            10
   0.0                                                          0.0                                                                             0.0                                                             0.0
                                                         0                                                                             0                                                               0                                             0
                      0.0    0.2   0.4   0.6    0.8   1.0            0.0    0.2              0.4                     0.6     0.8    1.0           0.0      0.2    0.4   0.6   0.8                   1.0           0.0    0.2   0.4    0.6   0.8   1.0




Figure 4. How different methods trade-off exploration and exploitation in a one-dimensional example. Blue: Unknown function being
optimized. Green crosses: Function values at query points. Red trajectory: Query points over 50 steps.


parameters for the RNN optimization algorithm (such as                                                                                           with integer inputs, we treat them as piece-wise constant
learning rate, number of hidden units, and memory size                                                                                           functions and round the network output to the closest val-
for the DNC models) are found through grid search dur-                                                                                           ues. We evaluate the performance at a given search step
ing training. When ready to be used as an optimizer, the                                                                                         t ≤ T = 100, according to the minimum observed func-
RNN requires neither tuning of hyper-parameters nor hand-                                                                                        tion value up to step t, mini≤t f (xi ).
engineering. It is fully automatic.
In the following experiments, DNC sum refers to the DNC                                                                                          3.1. Performance on Functions Sampled from the
network trained using the summed loss Lsum , DNC OI to                                                                                                Training Distribution
the network trained using the loss LOI , and DNC EI to the                                                                                       We first evaluate performance on functions sampled from
network trained with the loss LEI .                                                                                                              the training distribution. Notice, however, that these func-
We compare our learning to learn approach with popu-                                                                                             tions are never observed during training. Figure 3 shows
lar state-of-the-art Bayesian optimization packages, includ-                                                                                     the best observed function values as a function of search
ing Spearmint with automatic inference of the GP hyper-                                                                                          step t, averaged over 10, 000 sampled functions for RNN
parameters and input warping to deal with non-stationarity                                                                                       models and 100 sampled functions for other models (we
(Snoek et al., 2014), Hyperopt (TPE) (Bergstra et al.,                                                                                           can afford to do more for RNNs because they are very fast
2011), and SMAC (Hutter et al., 2011b). For test functions                                                                                       optimizers). For Spearmint, we consider both the default

## Page 6

Learning to Learn without Gradient Descent by Gradient Descent


                       −0.80
                                               Branin dim=2                                    1.0
                                                                                                         GoldsteinPrice dim=2                                1.0
                                                                                                                                                                          GoldsteinPrice dim=2
                                                                                               0.5                                                           0.5




  Min function value                                                     Min function value                                            Min function value
                       −0.85
                                                                                               0.0                                                           0.0
                       −0.90                                                                  −0.5                                                          −0.5
                                                                                              −1.0                                                          −1.0
                       −0.95
                                                                                              −1.5                                                          −1.5
                       −1.00                                                                  −2.0                                                          −2.0
                                                                                              −2.5                                                          −2.5
                       −1.05
                                                                                              −3.0                                                          −3.0
                       −1.10                                                                  −3.5                                                          −3.5
                                      0   20     40   60      80   100                               0   20   40    60    80    100                            10 -3   10 -2   10 -1   10 0   10 1   10 2   10 3


                                0.0
                                           Hartmann3 dim=3                                     0.0
                                                                                                          Hartmann6 dim=6                                    0.0
                                                                                                                                                                               Hartmann6 dim=6
                               −0.5                        Spearmint




                                                                                                                                       Min function value
                                                                                              −0.5                                                          −0.5




          Min function value                                             Min function value
                               −1.0                        TPE
                                                                                              −1.0                                                          −1.0
                                                           SMAC
                               −1.5
                                                           DNC sum                            −1.5                                                          −1.5
                               −2.0
                                                           DNC OI                             −2.0                                                          −2.0
                               −2.5
                                                           DNC EI                                                                                           −2.5
                               −3.0                                                           −2.5

                               −3.5                                                           −3.0                                                          −3.0

                               −4.0                                                           −3.5                                                          −3.5
                                      0   20     40   60      80   100                               0   20   40    60    80    100                            10 -3   10 -2   10 -1   10 0   10 1   10 2   10 3




Figure 5. Left: Average minimum observed function value, with 95% confidence intervals, as a function of search steps on 4 benchmark
functions: Branin, Goldstein price, 3d-Hartmann and 6d-Hartmann. Again we see that as the dimension of the search space increases,
the learned DNC optimizers are more effective than the Spearmint, TPE and SMAC packages within the training horizon. Right:
Average minimum observed function value in terms of the optimizer’s run-time (seconds), illustrating the superiority in speed of the
DNC optimizers over existing black-box optimization methods.


setting with a prior distribution that estimates the GP hyper-                                                     ranging from 2 to 6. To obtain a more robust evaluation of
parameters by Monte Carlo and a setting with the same                                                              the performance of each model, we generate multiple in-
hyper-parameters as those used in training. For the second                                                         stances for each benchmark function by applying a random
setting, Spearmint knows the ground truth and thus pro-                                                            translation (−0.1–0.1), scaling (0.9–1.1), flipping, and di-
vides a very competitive baseline. As expected Spearmint                                                           mension permutation in the input domain.
with a fixed prior proves to be one of the best models
                                                                                                                   The lef hand side of Figure 5 shows the minimum observed
under most settings. When the input dimension is 6 or
                                                                                                                   function values achieved by the learned DNC optimizers,
higher, however, neural network models start to outper-
                                                                                                                   and contrasts these against the ones attained by Spearmint,
form Spearmint. We suspect it is because in higher di-
                                                                                                                   TPE and SMAC. All methods appear to have similar perfor-
mensional spaces, the RNN optimizer learns to be more
                                                                                                                   mance with Spearming doing slightly better in low dimen-
exploitative given the fixed number of iterations. Among
                                                                                                                   sions. As the dimension increases, we see that the DNC op-
all RNNs, those trained with expected/observed improve-
                                                                                                                   timizers converge at at a much faster rate within the horizon
ment perform better than those trained with direct function
                                                                                                                   of T = 100 steps.
observations.
                                                                                                                   We also observe that DNC OI and DNC EI both outperform
Figure 4 shows the query trajectories xt , t = 1, . . . , 100,
                                                                                                                   DNC with direct obsevations of the loss (DNC sum). It is
for different black-box optimizers in a one-dimensional ex-
                                                                                                                   encouraging that the curves for DNC OI and DNC EI are
ample. All of the optimizers explore initially, and later set-
                                                                                                                   so close. While DNC EI is distilling a popular acquisition
tle in one mode and search more locally. The DNCs trained
                                                                                                                   function from the EI literature, the DNC OI variant is much
with EI behave most similarly to Spearmint. DNC with di-
                                                                                                                   easier to train as it never requires the GP computations nec-
rect function observations (DNC sum) tends to explore less
                                                                                                                   essary to construct the EI acquisition function.
than the other optimizers and often misses the global opti-
mum, while the DNCs trained with the observed improve-                                                             The right hand side of Figure 5 shows that the neural net-
ment (OI) keep exploring even in later stages.                                                                     work optimizers run about 104 times faster than Spearmint
                                                                                                                   and 102 times faster than TPE and SMAC with the DNC
3.2. Transfer to Global Optimization Benchmarks                                                                    architecture. There is an additional 5 times speedup when
                                                                                                                   using the LSTM architecture, as shown in Table 1. The
We compare the algorithms on four standard bench-                                                                  negligible runtime of our optimizers suggests new areas
mark functions for black-box optimization with dimensions                                                          of application for global optimization methods that require

## Page 7

Learning to Learn without Gradient Descent by Gradient Descent

both high sample efficiency and real-time performance.                                                              sample
                                                                                                                    trajectory

Table 1. Run-time (seconds) for 100 iterations excluding the
black-box function evaluation time.
                Spearmint    TPE SMAC DNC LSTM
   Branin         1239       16.3 16.3 0.1 0.02
  Goldstein       1238       16.2 16.2 0.1 0.02
 Hartmann 3       1524       19.3 19.3 0.1 0.02
                                                                                                                repeller2
 Hartmann 6       2768       20.8 20.8 0.1 0.02


3.3. Transfer to a Simple Control Problem                                                                     contours of
                                                                                                repeller1   immediate reward
We also consider an application to a simple reinforce-
ment learning task described by (Hoffman et al., 2009).
In this problem we simulate a physical system consisting                                                     Repellers
of a number of repellers which affect the fall of particles
                                                                                       −1                                        Spearmint
through a 2D-space. The goal is to direct the path of the                                                                        TPE




                                                                  Min function value
particles through high reward regions of the state space and                                                                     SMAC
                                                                                       −2
maximize the accumulated discounted reward. The four-                                                                            DNC sum
dimensional state-space in this problem consists of a par-                                                                       DNC OI
                                                                                       −3                                        DNC EI
ticle’s position and velocity. The path of the particles can
be controlled by the placement of repellers which push the                             −4
particles directly away with a force inversely proportional
to their distance from the particle. At each time step the                             −5
particle’s position and velocity are updated using simple
deterministic physical forward simulation. The control pol-                            −6
icy for this problem consists of 3 learned parameters for                                   0       20        40       60        80      100
each repeller: 2d location and the strength of the repeller.
In our experiments we consider a problem with 2 repellers,       Figure 6. Top: An example trajectory of a falling particle in red,
i.e. 6 parameters. An example trajectory along with the re-      where solid circles show the position and strength of the two re-
ward structure (contours) and repeller positions (circles) is    pellers and contour lines show the reward function. The aim to to
displayed in Figure 6. We apply the same perturbation as in      position and choose the strength of the repellers so that the par-
                                                                 ticle spends more time in regions of high reward. Bottom: The
the previous subsection to study the average performance.
                                                                 results of each method on optimizing the controller by direct pol-
The loss (minimal negative reward) of all models are also        icy search. Here, the learned DNC OI optimizer appears to have
plotted in Figure 6. Neural network models outperform all        an edge over the other techniques.
the other competitors in this problem.

3.4. Transfer to ML Hyper-parameter Tuning                       2.3, with 5 parallel proposal mechanisms. This approach is
                                                                 about five times more efficient.
Lastly, we consider hyper-parameter tuning for machine
learning problems. We include the three standard bench-          For the first three tasks, our model is run once because
marks in the HPOLib package (Eggensperger et al., 2013):         the setup is deterministic. For the residual network task,
SVM, online LDA, and logistic regression with 3, 3, and 4        there is some random variation so we consider three runs
hyper-parameters respectively. We also consider the prob-        per method.
lem of training a 6-hyper-parameter residual network for
                                                                 The results are shown in Figure 7. The plots report the
classification on the CIFAR-100 dataset.
                                                                 negative accuracy against number of function evaluations
For the first three problems, the objective functions have al-   up to a horizon of T = 100. The neural network models
ready been pre-computed on a grid of hyper-parameter val-        especially when trained with observed improvement show
ues, and therefore evaluation with different random seeds        competitive performance against the engineered solutions.
(100 for Spearmint, 1000 for TPE and SMAC) is cheap.             In the ResNet experiment, we also compare our sequential
For the last experiment, however, it takes at least 16 GPU       DNC optimizers with the parallel versions with 5 work-
hours to evaluate one hyper-parameter setting. For this rea-     ers. In this experiment we find that the learned and engi-
son, we test the parallel proposal idea introduced in Section    neered parallel optimizers perform as well if not slightly

## Page 8

Learning to Learn without Gradient Descent by Gradient Descent


                                                SVM, dim=3                                                                 Online LDA, dim=3
                       0.280                                                                               1350
                       0.275                                                                               1340




  Min function value                                                                  Min function value
                       0.270                                                                               1330
                                                                                                           1320
                       0.265
                                                                                                           1310
                       0.260
                                                                                                           1300
                       0.255
                                                                                                           1290
                       0.250                                                                               1280
                       0.245                                                                               1270
                       0.240                                                                               1260
                                      0   20     40       60       80                                             0   20      40     60         80

                                          Logistic Regression, dim=4                                                  ResNet on Cifar-100, dim=6
                               0.12                                                                 −0.40
                                                                                                                                    Spearmint
                                                                                                                                    Spearmint Parallel




          Min function value                                                   Min function value
                               0.11                                                                 −0.45
                                                                                                                                    TPE
                                                                                                                                    SMAC
                               0.10                                                                 −0.50
                                                                                                                                    DNC sum
                                                                                                                                    DNC OI
                                                                                                    −0.55
                               0.09                                                                                                 DNC OI Parallel
                                                                                                                                    DNC EI
                                                                                                    −0.60
                               0.08                                                                                                 DNC EI Parallel

                                                                                                    −0.65
                               0.07

                                      0   20     40       60       80                                             0   20      40     60         80


Figure 7. Average test loss, with 95% confidence intervals, for the SVM, online LDA, and logistic regression hyper-parameter tuning
benchmarks. The bottom-right plot shows the performance of all methods on the problem of tuning a residual network, demonstrating
that the learned DNC optimizers are close in performance to the engineered optimizers, and that the faster parallel versions work
comparably well.


better than the sequential ones. These minor differences                                optimizers. The parallel version of the algorithm also
arise from random variation.                                                            performed well when tuning the hyper-parameters of an
                                                                                        expensive-to-train residual network.
4. Conclusions and Future Work                                                          However, the current RNN optimizers also have some
                                                                                        shortcomings. Training for very long horizons is difficult.
The experiments have shown that up to the training hori-
                                                                                        This issue was also documented recently in (Duan et al.,
zon the learned RNN optimizers are able to match the per-
                                                                                        2016). We believe curriculum learning should be investi-
formance of heavily engineered Bayesian optimization so-
                                                                                        gated as a way of overcoming this difficulty. In addition, a
lutions, including Spearmint, SMAC and TPE. The trained
                                                                                        new model has to be trained for every input dimension with
RNNs rely on neither heuristics nor hyper-parameters when
                                                                                        the current network architecture. While training optimizers
being deployed as black-box optimizers.
                                                                                        for every dimension is not prohibitive in low dimensions,
The optimizers trained on synthetic functions were able to                              future works should extend the RNN structure to allow a
transfer successfully to a very wide class of black-box func-                           variable input dimension. A promising solution is to seri-
tions, associated with GP bandits, control, global optimiza-                            alize the input vectors along the search steps.
tion benchmarks, and hyper-parameter tuning.
The experiments have also shown that the RNNs are mas-                                  References
sively faster than other Bayesian optimization methods.                                 M. Andrychowicz, M. Denil, S. Gomez, M. W. Hoffman, D. Pfau,
Hence, for applications involving a known horizon and                                     T. Schaul, B. Shillingford, and N. de Freitas. Learning to learn
where speed is crucial, we recommend the use of the RNN                                   by gradient descent by gradient descent. In Advances in Neural
                                                                                          Information Processing Systems, 2016.

## Page 9

Learning to Learn without Gradient Descent by Gradient Descent

Y. Bengio, S. Bengio, J. Cloutier, and J. Gecsei. On the optimiza-       Data mining and knowledge discovery, 18(1):140–181, 2009.
   tion of a synaptic learning rule. In Conference on Optimality      S. Li and J. Malik. Learning to optimize. In International Con-
   in Biological and Artificial Networks, 1992.                          ference on Learning Representations, 2017.
J. S. Bergstra, R. Bardenet, Y. Bengio, and B. Kégl. Algorithms      J. Močkus. The Bayesian approach to global optimization. In
   for hyper-parameter optimization. In Advances in Neural In-           Systems Modeling and Optimization, volume 38, pages 473–
   formation Processing Systems, pages 2546–2554, 2011.                  481. Springer, 1982.
E. Brochu, V. M. Cora, and N. de Freitas. A tutorial on Bayesian      D. K. Naik and R. Mammone. Meta-neural networks that learn
   optimization of expensive cost functions, with application to         by learning. In International Joint Conference on Neural Net-
   active user modeling and hierarchical reinforcement learning.         works, volume 1, pages 437–442, 1992.
   Technical Report UBC TR-2009-23 and arXiv:1012.2599v1,
                                                                      C. E. Rasmussen and C. K. I. Williams. Gaussian Processes for
   Dept. of Computer Science, University of British Columbia,
                                                                         Machine Learning. The MIT Press, 2006.
   2009.
                                                                      S. Ravi and H. Larochelle. Optimization as a model for few-shot
S. Bubeck, R. Munos, and G. Stoltz. Pure exploration in multi-
                                                                         learning. In International Conference on Learning Represen-
   armed bandits problems. In International Conference on Algo-
                                                                         tations, 2017.
   rithmic Learning Theory, 2009.
                                                                      A. Santoro, S. Bartunov, M. Botvinick, D. Wierstra, and T. Lilli-
T. Desautels, A. Krause, and J. Burdick. Parallelizing exploration-
                                                                         crap. Meta-learning with memory-augmented neural networks.
   exploitation tradeoffs with Gaussian process bandit optimiza-
                                                                         In International Conference on Machine Learning, 2016.
   tion. Journal of Machine Learning Research, 2014.
                                                                      J. Schmidhuber. Evolutionary Principles in Self-Referential
Y. Duan, J. Schulman, X. Chen, P. Bartlett, I. Sutskever, and
                                                                         Learning. On Learning how to Learn: The Meta-Meta-Meta...-
   P. Abbeel. Rl2 : Fast reinforcement learning via slow reinforce-
                                                                         Hook. PhD thesis, Institut f. Informatik, Tech. Univ. Munich,
   ment learning. Technical report, UC Berkeley and OpenAI,
                                                                         1987.
   2016.
                                                                      S. L. Scott. A modern Bayesian look at the multi-armed ban-
K. Eggensperger, M. Feurer, F. Hutter, J. Bergstra, J. Snoek,
                                                                         dit. Applied Stochastic Models in Business and Industry, 26
   H. Hoos, and K. Leyton-Brown. Towards an empirical founda-
                                                                         (6):639–658, 2010.
   tion for assessing bayesian optimization of hyperparameters.
   In NIPS workshop on Bayesian Optimization in Theory and            B. Shahriari, K. Swersky, Z. Wang, R. P. Adams, and N. de Fre-
   Practice, 2013.                                                       itas. Taking the human out of the loop: A review of Bayesian
                                                                         optimization. Proceedings of the IEEE, 104(1):148–175, 2016.
V. Gabillon, M. Ghavamzadeh, and A. Lazaric. Best arm iden-
   tification: A unified approach to fixed budget and fixed confi-    J. Snoek, H. Larochelle, and R. P. Adams. Practical Bayesian opti-
   dence. In Advances in Neural Information Processing Systems,          mization of machine learning algorithms. In Advances in Neu-
   pages 3212–3220, 2012.                                                ral Information Processing Systems, pages 2951–2959, 2012.
A. Graves, G. Wayne, M. Reynolds, T. Harley, I. Danihelka,            J. Snoek, K. Swersky, R. S. Zemel, and R. P. Adams. Input warp-
   A. Grabska-BarwiÅska, S. G. Colmenarejo, E. Grefenstette,            ing for Bayesian optimization of non-stationary functions. In
   T. Ramalho, J. Agapiou, A. A. P. Badia, K. M. Hermann,                International Conference on Machine Learning, 2014.
   Y. Zwols, G. Ostrovski, A. Cain, H. King, C. Summerfield,          E. S. Spelke and K. D. Kinzler. Core knowledge. Developmental
   P. Blunsom, K. Kavukcuoglu, and D. Hassabis. Hybrid com-              science, 10(1):89–96, 2007.
   puting using a neural network with dynamic external memory.        N. Srinivas, A. Krause, S. M. Kakade, and M. Seeger. Gaussian
   Nature, 2016.                                                         process optimization in the bandit setting: No regret and ex-
H. F. Harlow. The formation of learning sets. Psychological re-          perimental design. In International Conference on Machine
   view, 56(1):51, 1949.                                                 Learning, pages 1015–1022, 2010.
S. Hochreiter and J. Schmidhuber. Long short-term memory. Neu-        S. Thrun and L. Pratt. Learning to learn. Springer Science &
   ral computation, 9(8):1735–1780, 1997.                                Business Media, 1998.
S. Hochreiter, A. S. Younger, and P. R. Conwell. Learning to          J. X. Wang, Z. Kurth-Nelson, D. Tirumala, H. Soyer, J. Z. Leibo,
   learn using gradient descent. In International Conference on          R. Munos, C. Blundell, D. Kumaran, and M. Botvinick. Learn-
   Artificial Neural Networks, pages 87–94. Springer, 2001.              ing to reinforcement learn. arXiv Report 1611.05763, 2016.
M. W. Hoffman, H. Kueck, N. de Freitas, and A. Doucet. New in-        Z. Wang, B. Shakibi, L. Jin, and N. de Freitas. Bayesian multi-
   ference strategies for solving Markov decision processes using        scale optimistic optimization. In AI and Statistics, pages 1005–
   reversible jump MCMC. In Uncertainty in Artificial Intelli-           1014, 2014.
   gence, pages 223–231, 2009.                                        L. B. Ward. Reminiscence and rote learning. Psychological
F. Hutter, H. H. Hoos, and K. Leyton-Brown. Sequential model-            Monographs, 49(4), 1937.
   based optimization for general algorithm configuration. In         R. J. Williams. Simple statistical gradient-following algorithms
   LION, pages 507–523, 2011a.                                           for connectionist reinforcement learning. Machine learning, 8
F. Hutter, H. H. Hoos, and K. Leyton-Brown. Sequential model-            (3-4):229–256, 1992.
   based optimization for general algorithm configuration. In In-     B. Zoph and Q. V. Le. Neural architecture search with reinforce-
   ternational Conference on Learning and Intelligent Optimiza-          ment learning. In International Conference on Learning Rep-
   tion, pages 507–523. Springer, 2011b.                                 resentations, 2017.
E. J. Kehoe. A layered network model of associative learning:
   learning to learn and configuration. Psychological review, 95
   (4):411, 1988.
R. Kohavi, R. Longbotham, D. Sommerfield, and R. M. Henne.
   Controlled experiments on the web: survey and practical guide.
