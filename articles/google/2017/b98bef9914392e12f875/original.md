# Automated Curriculum Learning for Neural Networks

Source: https://arxiv.org/pdf/1704.03003

## Page 1

Automated Curriculum Learning for Neural Networks


                                         Alex Graves, Marc G. Bellemare, Jacob Menick, Rémi Munos, Koray Kavukcuoglu
                                         {gravesa, bellemare, jmenick, munos, korayk}@google.com
                                         Google DeepMind, London UK



                                                                 Abstract                               turning to earlier tasks, to prevent forgetting (Sutskever and




arXiv:1704.03003v1 [cs.NE] 10 Apr 2017
                                                                                                        Zaremba, 2014). However, as well as introducing hard-to-
                                              We introduce a method for automatically select-
                                                                                                        tune parameters, this poses problems for curricula where
                                              ing the path, or syllabus, that a neural network
                                                                                                        appropriate thresholds may be unknown or variable across
                                              follows through a curriculum so as to maximise
                                                                                                        tasks. More fundamentally, it presupposes that the tasks
                                              learning efficiency. A measure of the amount that
                                                                                                        can be ordered by difficulty, when in reality they may vary
                                              the network learns from each data sample is pro-
                                                                                                        along multiple axes of difficulty, or have no predefined or-
                                              vided as a reward signal to a nonstationary multi-
                                                                                                        der at all.
                                              armed bandit algorithm, which then determines a
                                              stochastic syllabus. We consider a range of sig-          We propose to instead treat the decision about which task
                                              nals derived from two distinct indicators of learn-       to study next as a stochastic policy, continuously adapted to
                                              ing progress: rate of increase in prediction accu-        optimise some notion of what Oudeyer et al. (2007) termed
                                              racy, and rate of increase in network complex-            learning progress. Doing so brings us into contact with
                                              ity. Experimental results for LSTM networks on            the intrinsic motivation literature (Barto, 2013), where var-
                                              three curricula demonstrate that our approach can         ious indicators of learning progress have been used as re-
                                              significantly accelerate learning, in some cases          ward signals to encourage exploration, including compres-
                                              halving the time required to attain a satisfactory        sion progress (Schmidhuber, 1991), information acquisi-
                                              performance level.                                        tion (Storck et al., 1995), Bayesian surprise (Itti and Baldi,
                                                                                                        2009), prediction gain (Bellemare et al., 2016) and varia-
                                                                                                        tional information maximisation (Houthooft et al., 2016).
                                         1. Introduction                                                We focus on variants of prediction gain, and also introduce
                                                                                                        a novel class of progress signals which we refer to as com-
                                         Over two decades ago, in The importance of starting small,     plexity gain. Derived from minimum description length
                                         Elman put forward the idea that a curriculum of progres-       principles, complexity gain equates acquisition of knowl-
                                         sively harder tasks could significantly accelerate a neural    edge with an increase in effective information encoded in
                                         network’s training (Elman, 1993). However curriculum           the network weights.
                                         learning has only recently become prevalent in the field
                                         (e.g., Bengio et al., 2009), due in part to the greater com-   Given a progress signal that can be evaluated for each
                                         plexity of problems now being considered. In particular, re-   training example, we use a multi-armed bandit algorithm
                                         cent work on learning programs with neural networks has        to find a stochastic policy over the tasks that maximises
                                         relied on curricula to scale up to longer or more compli-      overall progress. The bandit is nonstationary because the
                                         cated programs (Sutskever and Zaremba, 2014; Reed and          behaviour of the network, and hence the optimal policy,
                                         de Freitas, 2015; Graves et al., 2016). We expect this trend   evolves during training. We take inspiration from a previ-
                                         to continue as the scope of neural networks widens.            ous work that modelled an adaptive student with a multi-
                                                                                                        armed bandit in the context of developmental learning
                                         One reason for the slow adoption of curriculum learning        (Lopes and Oudeyer, 2012). Another related area is the
                                         is that its effectiveness is highly sensitive to the mode of   field of active learning, where similar gain signals have
                                         progression through the tasks. One popular approach is to      been used to guide decisions about which data point to la-
                                         define a hand-chosen performance threshold for advance-        bel next (Settles, 2010). Lastly, there are parallels with re-
                                         ment to the next task, along with a fixed probability of re-   cent work on using Bayesian optimisation to find the best
                                                                                                        order in which to train a word embedding network on a lan-
                                                                                                        guage corpus (Tsvetkov, 2016); however this differs from
                                                                                                        our work in that the ordering was entirely determined be-

## Page 2

Automated Curriculum Learning

fore each training run, rather than adaptively altered in re-        this bandit. In the bandit setting, an agent selects a se-
sponse to the model’s progress.                                      quence of arms (actions) a1 . . . aT over T rounds of play
                                                                     (at ∈ {1, . . . , N }). After each round, the selected arm
2. Background                                                        yields a payoff rt ; the payoffs for the other arms are not
                                                                     observed.
We consider supervised or unsupervised learning problems
                                                                     The classic algorithm for adversarial bandits is Exp3 (Auer
where target sequences b1 , b2 , . . . are conditionally mod-
                                                                     et al., 2002), which uses multiplicative weight updates to
elled given their respective input sequences a1 , a2 , . . . . For
                                                                     guarantee low regret with respect to the best arm. On round
convenience we suppose that the targets are drawn from a
                                                                     t, the agent selects an arm stochastically according to a pol-
finite set B, noting our framework extends to continuous
                                                                     icy πt . This policy is defined by a set of weights wt,i :
targets, with densities taking the place of probabilities. As
is typical for neural networks, sequences may be grouped
                                                                                                         ewt,i
together in batches (b1:B , a1:B ) to accelerate training. The                          πtEXP 3 (i) := PN          .
                                                                                                              wt,j
conditional probability output by the model is                                                          j=1 e

                           Y
        p(b1:B | a1:B ) =      p(bij | bi1:j−1 , ai1:j−1 ).          The weights are the sum of importance-sampled rewards:
                            i,j
                                                                                            X                        rs I[as =i]
From here onwards, we consider each batch as a single                           wt,i := η         r̃s,i   r̃s,i :=               .
                                                                                            s<t
                                                                                                                       πs (i)
example x from X := (A × B)N , and write p(x) :=
p(b1:B | a1:B ) for its probability. Under this notation, a
                                                                     Exp3 acts so as to minimize regret with respect to the single
task is a distribution D over sequences from X . A curricu-
                                                                     best arm evaluated over the whole history. However, a com-
lum is an ensemble of tasks D1 , . . . , DN , and a sample is
                                                                     mon occurrence is for an arm to be optimal for a portion of
an example drawn from one of the tasks of the curriculum.
                                                                     the history, then another arm, and so on; the best strategy
Finally, a syllabus is a time-varying sequence of distribu-
                                                                     is then piecewise stationary. This is generally the case in
tions over tasks.
                                                                     our setting, as the expected reward for each task changes as
We consider a neural network to be a parametric probabilis-          the model learns. The Fixed Share method (Herbster and
tic model pθ over X , whose parameters are denoted θ. The            Warmuth, 1998) addresses this issue by using an -greedy
expected loss of the network on the k th task is                     strategy and mixing in the weights additively. In the ban-
                                                                     dit setting, this is known as the Exp3.S algorithm (also by
                   Lk (θ) :=      E L(x, θ),                         Auer et al. (2002)):
                               x∼Dk

where L(x, θ) := − log pθ (x) is the sample loss on x.                                                        
                                                                     πtEXP 3. P (i) := (1 − )πtEXP 3 (i) +                             (1)
Whenever unambiguous, we will simply denote the ex-                                        h                nN                 o
                                                                                                                          β
pected and sample losses by Lk and L(x) respectively.                        wt,iS
                                                                                    := log (1 − αt ) exp wt−1,i S
                                                                                                                    + ηr̃t−1,i
                                                                                         αt X           n
                                                                                                            S          β
                                                                                                                             oi
2.1. Curriculum Learning                                                            +             exp wt−1,j      + ηr̃t−1,j
                                                                                      N −1
                                                                                              j6=i
We consider two related settings. In the multiple tasks set-                                                              rs I[as =i] + β
                                                                                                                 β
ting, The goal is to perform as well as possible on all tasks                S
                                                                            w1,i := 0        αt := t−1         r̃s,i :=                   .
                                                                                                                               πs (i)
in the ensemble {Dk }; this is captured by the objective
function
                                 N
                             1 X                                     2.3. Reward Scaling
                     LMT :=         Lk .
                             N                                       The appropriate step size η depends on the magnitudes of
                                   k=1

In the target task setting, we are only interested in mini-          the rewards, which may not be known a priori. The prob-
mizing the loss on the final task DN . The other tasks then          lem is particularly acute in our setting, where the magni-
act as a series of stepping stones to the real problem. The          tude depends on how learning progress is measured, and
objective function in this setting is simply LTT := LN .             varies over time as the model learns. To address this is-
                                                                     sue, we adaptively rescale all rewards to lie in the interval
                                                                     [−1, 1] using the following procedure: Let Rt be the his-
2.2. Adversarial Multi-Armed Bandits
                                                                     tory of unscaled rewards up to time t, i.e. Rt = {r̂i }t−1    i=1 .
We view a curriculum containing N tasks as an N -armed               Let qtlo and qthi be quantiles of Rt , which we choose here
bandit (Bubeck and Cesa-Bianchi, 2012), and a syllabus as            to be the 20th and 80th percentiles respectively. The scaled
an adaptive policy which seeks to maximize payoffs from              reward rt is obtained by clipping r̂t to the interval [qtlo , q hit ]

## Page 3

Automated Curriculum Learning

and then linearly mapping the result to lie in [−1, 1]:         Algorithm 1 Intrinsically Motivated Curriculum Learning

                                      if r̂t < qtlo             Initially: wi = 0 for i ∈ [N ]
                  
                  −1
                  
             rt = 1                   if r̂t > qthi       (2)     for t = 1 . . . T do
                                                                                       wk
                   2(r̂t −qtlo )
                  
                                                                    π(k) := (1 − ) Pe ewi + N
                     q hi −q lo
                                  − 1 otherwise.                                       i
                       t   t
                                                                    Draw task index k from π
Rather than keeping the entire history of rewards, we use           Draw training sample x from Dk
reservoir sampling to maintain a representative sample, and         Train network pθ on x
compute approximate quantiles from this sample. These               Compute learning progress ν (Sections 3.1 & 3.2)
quantiles can be obtained in Θ(log|Rt |) time.                      Map r̂ = ν/τ (x) to r ∈ [−1, 1] (Section 2.3)
                                                                    Update wi with reward r using Exp3.S (1)
3. Learning Progress Signals                                      end for

Our goal is to use the policy output by Exp3.S as a syllabus
for training our models. Ideally we would like the policy       Prediction gain (PG). Prediction gain is defined as the
to maximize the rate at which we minimize the loss, and         instantaneous change in loss for a sample x, before and
the reward should reflect this rate – what Oudeyer et al.       after training on x:
(2007) calls learning progress. However, it usually is com-
putationally undesirable or even impossible to measure the                     νP G := L(x, θ) − L(x, θ0 ).
effect of a training sample on the target objective, and we
therefore turn to surrogate measures of progress. Broadly,      When pθ is a Bayesian mixture model, prediction gain up-
these measures are either 1) loss-driven, in the sense that     per bounds the model’s information gain (Bellemare et al.,
they equate reward with a decrease in some loss; or 2)          2016), and is therefore closely related to the Bayesian pre-
complexity-driven, when they equate reward with an in-          cept that learning is a change in posterior.
crease in model complexity.
Training proceeds as follows: at each time t, we first sam-     Gradient prediction gain (GPG). Computing predic-
ple a task index k ∼ πt . We then generate a sample from        tion gain requires an additional forward pass. When pθ is
this task, i.e. x ∼ Dk . Note that each x is in general         differentiable, an alternative is to consider the first-order
a batch of training sequences, and that in order to reduce      Taylor series approximation to prediction gain:
noise in the gain signal we draw the whole batch from a
                                                                                                            >
single task. We compute the chosen measure of learning                    L(x, θ0 ) ≈ L(x, θ) + [∇L(x, θ)] ∆θ ,
progress ν then divide by the time τ (x) required to process
the sample (since it is the rate of progress we are concerned   where ∆θ is the descent step. Taking this step to be the
with, and processing time may vary from task to task) to get    negative gradient −∇θ L(x, θ) we obtain the gradient pre-
the raw reward r̂ = ν/τ (x) For the purposes of this work,      diction gain
τ (x) was simply the length of the longest input sequence
                                                                                  νGP G := k∇L(x, θ)k22 .
in x; for other tasks or architectures a more complex cal-
culation may be required. We then rescale r̂ into a reward      This measures the magnitude of the gradient vector, which
rt ∈ [−1, 1], and provide it to Exp3.S. The procedure is        has been used an indicator of data salience in the active
summarized as Algorithm 1.                                      learning literature (Settles et al., 2008). We will show be-
                                                                low that gradient prediction gain is a biased estimate true
3.1. Loss-driven Progress                                       expected learning progress, and in particular favours tasks
We consider five loss-driven progress signals, all which        whose loss has higher variance.
compare the predictions made by the model before and af-
ter training on some sample x. The first two signals we         Self prediction gain (SPG). Prediction gain is a biased
present are instantaneous in the sense that they only depend    estimate of the change in Lk (θ), the expected loss on task
on x. Such signals are appealing because they are typically     k. Having trained on x, we naturally expect the sample loss
cheaper to evaluate, and are agnostic about the overall goal    L(x, θ) to decrease, even though the loss at other points
of the curriculum. The remaining three signals more di-         may increase. Self prediction gain addresses this issue by
rectly measure the effect of training on the desired objec-     sampling a second time from the same task and estimating
tive, but require an additional sample x0 . In what follows     progress on the new sample:
we denote the model parameters before and after training
on x by θ and θ0 respectively.                                         νSP G := L(x0 , θ) − L(x0 , θ0 )     x0 ∼ Dk .

## Page 4

Automated Curriculum Learning

Target prediction gain (TPG). We can take the self-                     curriculum), plus the KL-divergence between the posterior
prediction gain idea further and evaluate directly on the               and some fixed (Blundell et al., 2015) or adaptive (Graves,
loss of interest, which has has also been considered in ac-             2011) prior Qψ (θ):
tive learning (Roy and Mccallum, 2001). In the target task                                                X X
setting, this becomes                                                    LV I (φ, ψ) = KL(Pφ k Qψ ) +                 E L(x, θ) .
                                                                                       |       {z       }   k       θ∼Pφ
                                                                                                              x∈Dk
         νT P G := L(x0 , θ) − L(x0 , θ0 )       x0 ∼ D N .                             model complexity  |         {z         }
                                                                                                                        data cost

Although this might seem like the most accurate measure                 Since we are using stochastic gradient descent we need to
so far, it tends to suffer from high variance, and also runs            determine the per-sample loss forPboth the model complex-
counter to the premise that, early in training, the model can-          ity and the data. Defining S := k |Dk | as the total num-
not improve on the difficult target task and should instead             ber of samples in the curriculum we obtain
train on a task that it can master.
                                                                                              1
                                                                          LV I (x, φ, ψ) :=     KL(Pφ k Qψ ) + E L(x, θ), (3)
Mean prediction gain (MPG). Mean prediction gain is                                          S                  θ∼Pφ
the analogue of target prediction gain in the multiple tasks                                P P
setting, where it is natural to evaluate our progress across            with LV I (φ, ψ) = k x∼Dk LV I (x, φ, ψ). Some of the
all tasks. We write                                                     curricula we consider are algorithmically generated, mean-
                                                                        ing that the number of samples in each task is undefined.
 νM P G := L(x0 , θ) − L(x0 , θ0 )           x0 ∼ Dk , k ∼ UN ,         The treatment suggested by the MDL principle is to divide
                                                                        the complexity cost by the total number of samples gener-
where UN denotes the uniform distribution over                          ated so far. However we simplified matters by setting S to a
{1, . . . , N }. Mean prediction gain has additional                    large constant that roughly matches the number of samples
variance from sampling an evaluation task k ∼ UN .                      we expect to see during training.

3.2. Complexity-driven Progress                                         We used a diagonal Gaussian for both P and Q, allowing us
                                                                        to determine the complexity cost analytically:
So far we have considered gains that gauge the network’s
                                                                                        (µφ − µψ )2 + σφ2 − σψ2
                                                                                                                                            
learning progress directly, by observing the rate of change                                                                             σψ
in its predictive ability. We now turn to a novel set of                 KL(Pφ k Qψ ) =                         + ln                             ,
                                                                                                 2σψ2                                   σφ
gains that instead measure the rate at which the network’s
complexity increases. These gains are underpinned by the                where µφ , σφ2 and µψ , σψ2 are the mean and variance
Minimum Description Length (MDL) principle (Rissanen,                   vectors for Pφ and Qψ respectively. We adapted ψ
1986; Grünwald, 2007): in order to best generalise from a              with gradient descent along with φ, and the gradient
particular dataset, one should minimise the number of bits              of Eθ∼Pφ L(x, θ) with respect to φ was estimated using
required to describe the model parameters plus the number               the reparameterisation trick2 (Kingma and Welling, 2013)
of bits required for the model to describe the data.                    with a single Monte-Carlo sample. The SoftPlus function
According to the MDL principle, increasing the model                    y = ln(1 + ex ) was used to ensure that the variances were
complexity by a certain amount is only worthwhile if it                 positive (Blundell et al., 2015).
compresses the data by a greater amount. We would there-
fore expect the complexity to increase most in response to              Variational complexity gain (VCG). The increase of
the training examples from which the network is best able               model complexity induced by a training example can be es-
to generalise. These examples are exactly what we seek                  timated from the change in complexity following a single
when attempting to maximise learning progress.                          parameter update from φ to φ0 and ψ to ψ 0 , yielding

MDL training for neural networks (Hinton and Van Camp,                          νV CG := KL(Pφ0 k Qψ0 ) − KL(Pφ k Qψ )
1993) can be practically realised with stochastic variational
inference (Graves, 2011; Kingma et al., 2015; Blundell                  Gradient variational complexity gain (GVCG). As
et al., 2015). In this framework a variational posterior                with prediction gain, we can derive a first order Taylor ap-
Pφ (θ) over the network weights is maintained during train-
                                                                        we consider each Dk in the curriculum to be a dataset sampled
ing, with a single weight sample drawn for each training                from the task distribution, rather than the distribution itself
example. The parameters φ of the posterior are optimised,                   2
                                                                              The reparameterisation trick yields a better gradient estimator
rather than θ itself. The total loss is the expected log-loss           for the posterior variance than that used in (Graves, 2011), which
of the training dataset1 (which in our case is the complete             requires either calculation of the diagonal of the Hessian, or a
                                                                        biased approximation using the empirical Fisher. The gradient
   1
       MDL deals with sets rather than distributions; in this context   estimator for the posterior mean is the same in both cases.

## Page 5

Automated Curriculum Learning

proximation using the direction of gradient descent:            3.3. Prediction Gain Bias
KL(Pφ0 k Qψ0 ) ≈ KL(Pφ k Qψ )                                   Prediction gain, self prediction gain and gradient prediction
                            >                                   gain are all closely related, but incur varying degrees of
     − [∇φ,ψ KL(Pφ k Qψ )] ∇ψ,φ LM DL (x, φ, ψ)
 =⇒ νV CG ≈ C − [∇φ,ψ KL(Pφ k Qψ )]> ∇φ E L(x, θ),
                                                                bias and variance. We now present a formal analysis of the
                                               θ∼Pφ             biases present in each, noting that a similar treatment can
 where C is a term that does not depend on x and is there-      be applied to our complexity gains.
fore irrelevant to the gain signal. We define the gradient      We assume that the loss L is locally well-approximated by
variational complexity gain as                                  its first-order Taylor expansion:
                                     >
   νGV CG := [∇φ,ψ KL(Pφ k Qψ )] ∇φ E L(x, θ),                              L(x, θ0 ) ≈ L(x, θ) + ∇L(x, θ)> ∆θ                       (7)
                                            θ∼Pφ

which is the directional derivative of the KL along the gra-    where ∆θ := θ0 − θ. For ease of exposition, we also sup-
dient descent direction. We believe that the linear approxi-    pose the network is trained with stochastic gradient descent
mation is more reliable here than for prediction gain, as the   (the same argument leads to similar conclusions when con-
model complexity has less curvature than the loss surface.      sider higher-order optimization methods):

Relationship to VIME. Variational Information Maxi-                                ∆θ := −α∇L(x, θ).                                 (8)
mizing Exploration (VIME) (Houthooft et al., 2016), uses
a reward signal that is closely related to variational com-     We define the true expected learning progress as
plexity gain. The difference is that while VIME measures
                                                                                                                             2
the KL between the posterior before and after a step in pa-        ν := 0E [L(θ) − L(θ0 )] = α             E ∇L(x, θ)            ,
                                                                           x ∼D                          x0 ∼D
rameter space, we consider the change in KL between the
posterior and prior induced by the step. Therefore, while       with the identity following from (8) (recall that L(θ) =
VIME looks for any change to the posterior, we focus only       Ex L(θ)). The expected prediction gain is then
on changes that alter the divergence from the prior. Further
                                                                                                                                     2
research will be needed to assess the relative merits of the    νPG = 0E [L(x, θ) − L(x, θ0 )] = α 0E              ∇L(x, θ)              .
                                                                       x ∼D                                x ∼D
two signals.
                                                                Defining
L2 gain (L2G). Variational inference tends to slow down
                                                                    V ∇L(x, θ) := E ∇L(x, θ) − E ∇L(x0 , θ)k2 ,
                                                                              
learning, making it appealing to define a complexity-based
progress signal applicable to more conventionally trained
networks. Many of the standard neural network regularisa-       we find that prediction gain is the sum of two terms: true
tion terms, such as Lp-norms, can be viewed as defining an      expected learning progress, plus the gradient variance:
upper bound on model description length (Graves, 2011).                                                 
We therefore hypothesize that the increase in regularisation                    νPG = ν + V ∇L(x, θ) .
cost will be indicative of the increase in model complexity.
To test this hypothesis we consider training with a standard    We conclude that for equal learning progress, a prediction
L2 regularisation term added to the loss:                       gain-based curriculum maximizes variance. The problem
                                                                is made worse when using gradient prediction gain, which
                                         α
               LL2 (x, θ) = L(x, θ) + kθk22              (4)    actually relies on the Taylor approximation (7). On the
                                         2                      other hand, self prediction gain is an unbiased estimate of
where α is an empirically chosen constant. In this case the     expected learning progress:
complexity gain can be defined as
                                                                       E νSPG =     E       [L(x0 , θ) − L(x0 , θ0 )] = ν.
                  νL2G := kθ0 k22 − kθk22                (5)           x          x,x0 ∼D

where we have dropped the α/2 term as the gain will any-        Naturally, its use of two samples results in higher variance
way be rescaled to [−1, 1] before use. The corresponding        than prediction gain, suggesting a bias-variance trade off
first-order approximation is                                    between the two estimates.
                                >
                νGL2G := [θ] ∇θ L(x, θ)                  (6)
                                                                4. Experiments
It is possible to calculate L2 gain for unregularized net-
works; however we found this an unreliable signal, pre-         To test the efficacy of our approach, we applied all the
sumably because the network has no incentive to decrease        gains defined in the previous section to three task suites:
complexity when faced with uninformative data.                  synthetic language modelling on text generated by n-gram

## Page 6

Automated Curriculum Learning

models, repeat copy (Graves et al., 2014) and the bAbI
tasks (Weston et al., 2015)
The network architecture was stacked unidirectional
LSTM (Graves, 2013) for all experiments, and the training
loss was cross-entropy with either categorical targets and
softmax output, or Bernoulli targets and sigmoid outputs,
optimised by RMSProp with momentum (Tieleman, 2012;
Graves, 2013), using a momentum of 0.9 and a learning
rate of 10−5 unless specified otherwise. The parameters
for the Exp3.S algorithm were η = 10−3 , β = 0,  = 0.05.
For all experiments, one set of networks was trained with
variational inference (VI) to test the variational complexity
gain signals, and another set was trained with normal max-
imum likelihood (ML) for the other signals; both sets were
repeated 10 times with different random seeds to initialise
the network weights. The α regularisation parameter from
Eq. (4) for the networks trained with L2 gain signals was
10−4 for all experiments. For all plots with a time axis,
time is defined as the total number of input steps processed
so far. In the absence of hand-designed curricula for these
tasks, our performance benchmarks are 1) a fixed uniform
policy over all the tasks and 2) directly training on the tar-
get task (where applicable). All losses and error rates are
measured on independent samples not used for training or
reward calculation.
                                                                 Figure 1. N-gram policies for different gain signals, truncated at
4.1. N-Gram Language Modelling                                   2 × 108 steps. All curves are averages over 10 runs

Our first experiment aims to illustrate and compare the be-
haviour induced by different gains. We trained character-
                                                                 through the curriculum before focusing strongly on the 10-
level Kneser-Ney n-gram models (Kneser and Ney, 1995)
                                                                 gram task (though interestingly, GVCG appears to revisit 0-
on the King James Bible data from the Canterbury corpus
                                                                 gram later on in training). The clarity of the result is strik-
(Arnold and Bell, 1997), with the maximum depth param-
                                                                 ing, given that sequences generated from models beyond
eter n ranging between 0 to 10. We then used each model
                                                                 about 6-gram are difficult to distinguish by eye. VCG fol-
to generate a separate dataset of 1M characters, which we
                                                                 lows a similar path, but with much less confidence, presum-
divided into disjoint sequences of 150 characters. The first
                                                                 ably due to the increased noise. The loss-based measures
50 characters of each sequence were used as burn-in con-
                                                                 (PG, GPG, SPG, TG) also tend to move towards higher n,
text for the next 100, which the network was trained to pre-
                                                                 although more slowly and with less certainty. Unlike the
dict. The LSTM network had two layers of 512 cells, and
                                                                 complexity gains, they tend to initially favour the lower-n
the batch size was 32.
                                                                 tasks, which may be desirable as we would expect early
An important characteristic of this dataset is that the          learning to be more efficient with simpler data.
amount of linguistic structure increases monotonically with
n. Simultaneously, the entropy – and hence, minimum              4.2. Repeat Copy
achievable loss – decreases almost monotonically in n. If
we believe that learning progress should be higher for in-       In the repeat copy task (Graves et al., 2014) the network
teresting data than for data that is difficult to predict, we    receives an input sequence of random bit vectors, and is
would expect the gain signals to be drawn to higher n: they      then asked to output that sequence a given number of times.
should favour structure over noise. We note that in this ex-     The task has two main dimensions of difficulty: the length
periment the curriculum is superfluous: the most efficient       of the input sequence and the required number of repeats,
strategy for learning the 10-gram source is to directly train    both of which increase the demand on the models memory.
on it.                                                           Neural Turing machines are able to learn a ‘for-loop’ like
                                                                 algorithm on simple examples that can directly generalise
Fig. 1 shows that most of the complexity-based gain signals      to much harder examples (Graves et al., 2014). For LSTM
from Section 3.2 (L2G, GL2G, GVCG) progress rapidly              networks without access to external memory, however, sig-

## Page 7

Automated Curriculum Learning

                                                                      and GL2G were much worse than uniform, suggesting that
                                                                      (1) the bias induced by the gradient approximation has a
                                                                      pernicious effect on learning and (2) that the increase in L2
                                                                      norm is not a reliable measure of increased network com-
                                                                      plexity. Training directly on the target task failed to learn
                                                                      at all, underlining the necessity of curriculum learning for
                                                                      this problem.
                                                                      Fig. 3 reveals a consistent strategy for the GVCG syl-
                                                                      labuses, first focusing on short sequences with high repeats,
                                                                      then long sequences with low repeats, thereby decoupling
                                                                      the two dimensions of difficulty. At each stage the loss is
                                                                      substantially reduced across many tasks that the policy does
                                                                      not focus on. Crucially, this means that the network does
                                                                      not have to visit each of the 169 tasks to solve them all, and
                                                                      the syllabus is able to exploit this fact to more efficiently
                                                                      complete the curriculum.

                                                                      4.3. Babi
                                                                      The bAbI dataset (Weston et al., 2015) consists of 20 syn-
                                                                      thetic question-answering problems designed to probe the
                                                                      basic reasoning capabilities of machine learning models.
                                                                      Although bAbI was not specifically designed for curricu-
                                                                      lum learning, some of the tasks follow a natural ordering
                                                                      of complexity (e.g. ‘Two Arg Relations’, ‘Three Arg Rela-
                                                                      tions’) and all are based on a consistent probabilistic gram-
                                                                      mar, leading us to hope that an efficient syllabus could be
Figure 2. Target task loss (per output), policy entropy and network
complexity for the repeat copy task, truncated at 1.1 × 109 steps.
                                                                      found for learning the whole set. The usual performance
Curves are averages over 10 runs, shaded areas show the standard      measure for bAbI is the number of tasks ‘completed’ by
deviation. Network complexity was computed by multiplying the         the model, where completion is defined as getting less than
per-sample complexity cost by the total size of the training set.     5% of the test set questions wrong.
                                                                      The data representation followed (Graves et al., 2016), with
                                                                      each word in the observation and target sequences repre-
nificant retraining is required to adapt to harder tasks.             sented as a 1-hot vector, along with an extra binary channel
We devised a curriculum with both the sequence length and             to mark answer prompts. The original datasets were small,
the number of repeats varying from 1 to 13, giving 169                with either 1K or 10K questions per task, so as to test gener-
tasks in all, with length 13, repeats 13 defined as the target        alisation from limited samples. However LSTM is known
task. The LSTM network had a single layer of 512 cells,               to perform poorly in this setting (Sukhbaatar et al., 2015;
and the batch size was 32. As the data was generated on-              Graves et al., 2016), and we wished to avoid the confound-
line, the number of samples S in Eq. (3) (the per-sample VI           ing effect of overfitting on curriculum learning. We there-
loss) was undefined; we arbitrarily set it to 169M (1M per            fore used the bAbI code (Weston et al., 2015) to gener-
task in the curriculum).                                              ate 1M stories (each containing one or more questions) for
                                                                      each of the 20 tasks. With so many examples, we found
Fig. 2 shows that GVCG solves the target task about twice             that training and evaluation set performance were indistin-
as fast as uniform sampling for VI training, and that the             guishable, and therefore report training performance only.
PG, SPG and TPG gains are somewhat faster than uni-                   The LSTM network had two layer of 512 cells, the batch
form for ML training, especially in the early stages. From            size was 16, and the RMSProp learning rate was 3 × 10−5 .
the entropy plots it is clear that these signals all lead to
strongly non-uniform policies. The VI complexity curves               Fig. 4 shows that prediction gain (PG) clearly improved on
also demonstrate that GVCG yields significantly higher                uniform sampling in terms of both learning speed and num-
network complexity than uniform sampling, supporting our              ber of tasks completed; for self-prediction gain (SPG) the
hypothesis that increased complexity correlates with learn-           same benefits were visible, though less pronounced. The
ing progress. Unlike GVCG, the VCG signal did not devi-               other gains were either roughly equal to or worse than uni-
ate far from a uniform policy,. L2G and particularly GPG              form. For variational inference training, GVCG was faster

## Page 8

Automated Curriculum Learning




Figure 3. Average policy and loss per output over time for GVCG networks on the repeat copy task. Plots were made by dividing the
first 4 × 108 steps into five equal bins, then averaging over the policies of all 10 networks over all times within each bin.




Figure 4. Completion and entropy curves for the bAbI curriculum,
truncated at 3.5 × 108 steps. Curves are means over ten runs,
shaded areas show standard deviation.



than uniform at first, then slightly worse later on, while
VCG performed poorly for reasons that are unclear to us.
                                                                   Figure 5. Per-task policy and error curves for bAbI, truncated at
In general, training with variational inference appeared to
                                                                   2 × 108 steps. All plots are averaged over 10 runs. Black dashed
hamper progress on the bAbI tasks.
                                                                   lines show the 5% error threshold for task completion.
Fig. 5 shows how the PG and GVCG syllabuses acceler-
ate the network’s progress by selectively focusing on spe-
cific tasks until completion. For example, they both solve         5. Conclusion
‘Time Reasoning’ much faster than uniform sampling by
concentrating on it early in training; similarly, PG focuses       Our experiments suggest that using a stochastic syllabus
strongly on ‘Path Finding’ (one of the harder bAbI tasks)          to maximise learning progress can lead to significant gains
until it solves it. Also noteworthy is the way the syllabuses      in curriculum learning efficiency, so long as a suitable
progress from ‘Single Supporting Fact’ to ‘Three Support-          progress signal is used. We note however that uniformly
ing Facts’ in order; this shows that our gain signals can          sampling from all tasks is a surprisingly strong benchmark.
discover implicit orderings, and hence opportunities for ef-       We speculate that this is because learning is dominated by
ficient transfer, in an unsorted curriculum.                       gradients from the tasks on which the network is making

## Page 9

Automated Curriculum Learning

fastest progress, inducing a kind of implicit curriculum, al-   Graves, A., Wayne, G., and Danihelka, I. (2014). Neural
beit with the inefficiency of unnecessary samples. For max-       turing machines. arXiv preprint arXiv:1410.5401.
imum likelihood training, we found prediction gain to be
the most consistent signal, while for variational inference     Graves, A., Wayne, G., Reynolds, M., Harley, T., Dani-
training, gradient variational complexity gain performed          helka, I., Grabska-Barwińska, A., Colmenarejo, S. G.,
best. Importantly, both are instantaneous, in the sense that      Grefenstette, E., Ramalho, T., Agapiou, J., et al. (2016).
they can be evaluated using only the samples used for train-      Hybrid computing using a neural network with dynamic
ing. As well as being more efficient, this has broader appli-     external memory. Nature, 538(7626):471–476.
cability to tasks where external evaluation is difficult, and
suggests that learning progress is best assessed on a local,    Grünwald, P. D. (2007). The minimum description length
rather than global basis.                                         principle. The MIT Press.

                                                                Herbster, M. and Warmuth, M. K. (1998). Tracking the best
References                                                        expert. Machine Learning, 32(2):151–178.
Arnold, R. and Bell, T. (1997). A corpus for the evaluation     Hinton, G. E. and Van Camp, D. (1993). Keeping the neu-
  of lossless compression algorithms. In Data Compres-            ral networks simple by minimizing the description length
  sion Conference, 1997. DCC’97. Proceedings, pages               of the weights. In Proceedings of the sixth annual con-
  201–210. IEEE.                                                  ference on Computational learning theory, pages 5–13.
Auer, P., Cesa-Bianchi, N., Freund, Y., and Schapire, R. E.       ACM.
  (2002). The nonstochastic multiarmed bandit problem.
                                                                Houthooft, R., Chen, X., Duan, Y., Schulman, J., De Turck,
  SIAM Journal on Computing, 32(1):48–77.
                                                                  F., and Abbeel, P. (2016). Vime: Variational information
Barto, A. G. (2013). Intrinsic motivation and reinforcement       maximizing exploration. In Advances In Neural Infor-
  learning. In Intrinsically Motivated Learning in Natural        mation Processing Systems, pages 1109–1117.
  and Artificial Systems, pages 17–47. Springer.
                                                                Itti, L. and Baldi, P. (2009). Bayesian surprise attracts hu-
Bellemare, M. G., Srinivasan, S., Ostrovski, G., Schaul,           man attention. Vision research, 49(10):1295–1306.
  T., Saxton, D., and Munos, R. (2016). Unifying count-
  based exploration and intrinsic motivation. In Advances       Kingma, D. P., Salimans, T., and Welling, M. (2015). Vari-
  in Neural Information Processing Systems.                       ational dropout and the local reparameterization trick.
                                                                  In Advances in Neural Information Processing Systems,
Bengio, Y., Louradour, J., Collobert, R., and Weston, J.          pages 2575–2583.
  (2009). Curriculum learning. In Proceedings of the 26th
  Annual International Conference on Machine Learning,          Kingma, D. P. and Welling, M. (2013). Auto-encoding vari-
  ICML ’09, pages 41–48, New York, NY, USA. ACM.                  ational bayes. arXiv preprint arXiv:1312.6114.
Blundell, C., Cornebise, J., Kavukcuoglu, K., and Wier-         Kneser, R. and Ney, H. (1995). Improved backing-off for
  stra, D. (2015). Weight uncertainty in neural networks.         m-gram language modeling. In IEEE International Con-
  In Proceedings of The 32nd International Conference on          ference on Acoustics, Speech, and Signal Processing,
  Machine Learning, pages 1613–1622.                              pages 181–184, Detroit, Michigan, USA.
Bubeck, S. and Cesa-Bianchi, N. (2012). Regret analysis
                                                                Lopes, M. and Oudeyer, P.-Y. (2012). The strategic student
  of stochastic and nonstochastic multi-armed bandit prob-
                                                                  approach for life-long exploration and learning. In IEEE
  lems. Machine Learning, 5(1):1–122.
                                                                  International Conference on Development and Learning
Elman, J. L. (1993). Learning and development in neural           and Epigenetic Robotics (ICDL).
  networks: The importance of starting small. Cognition,
  48(1):71–99.                                                  Oudeyer, P., Kaplan, F., and Hafner, V. (2007). Intrin-
                                                                  sic motivation systems for autonomous mental develop-
Graves, A. (2011). Practical variational inference for neu-       ment. IEEE Transactions on Evolutionary Computation,
  ral networks. In Shawe-Taylor, J., Zemel, R. S., Bartlett,      11(2):265–286.
  P. L., Pereira, F., and Weinberger, K. Q., editors, Ad-
  vances in Neural Information Processing Systems 24,           Reed, S. and de Freitas, N. (2015). Neural programmer-
  pages 2348–2356. Curran Associates, Inc.                        interpreters. arXiv preprint arXiv:1511.06279.

Graves, A. (2013). Generating sequences with recurrent          Rissanen, J. (1986). Stochastic complexity and modeling.
  neural networks. arXiv preprint arXiv:1308.0850.                Ann. Statist., 14(3):1080–1100.

## Page 10

Automated Curriculum Learning

Roy, N. and Mccallum, A. (2001). Toward optimal active
  learning through sampling estimation of error reduction.
  In In Proc. 18th International Conf. on Machine Learn-
  ing.
Schmidhuber, J. (1991). A possibility for implementing
  curiosity and boredom in model-building neural con-
  trollers. In From animals to animats: proceedings of the
  first international conference on simulation of adaptive
  behavior.
Settles, B. (2010). Active learning literature survey. Uni-
  versity of Wisconsin, Madison, 52(55-66):11.

Settles, B., Craven, M., and Ray, S. (2008). Multiple-
  instance active learning. In Advances in neural infor-
  mation processing systems, pages 1289–1296.
Storck, J., Hochreiter, J., and Schmidhuber, J. (1995).
  Reinforcement driven information acquisition in non-
  deterministic environments. In Proceedings of the Inter-
  national Conference on Artificial Neural Networks, vol.
  2.
Sukhbaatar, S., Weston, J., Fergus, R., et al. (2015). End-
  to-end memory networks. In Advances in neural infor-
  mation processing systems, pages 2440–2448.
Sutskever, I. and Zaremba, W. (2014). Learning to execute.
  arXiv preprint arXiv:1410.4615.
Tieleman, T., H. G. (2012). Lecture 6.5-rmsprop: Divide
  the gradient by a running average of its recent magni-
  tude. COURSERA: Neural Networks for Machine Learn-
  ing.
Tsvetkov, Yulia, F. M. L. W. M. B. D. C. (2016). Learn-
  ing the curriculum with bayesian optimization for task-
  specific word representation learning. arXiv preprint
  arXiv:1605.03852.
Weston, J., Bordes, A., Chopra, S., and Mikolov, T. (2015).
 Towards ai-complete question answering: A set of pre-
 requisite toy tasks. CoRR, abs/1502.05698.
