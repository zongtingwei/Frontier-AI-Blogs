# Prediction and Control with Temporal Segment Models

Source: https://arxiv.org/pdf/1703.04070

## Page 1

Prediction and Control with Temporal Segment Models


                                                                              Nikhil Mishra 1 Pieter Abbeel 1 2 Igor Mordatch 2


                                                                   Abstract                                  tasks in the same environment. Additionally, learning dif-
                                              We introduce a method for learning the dynamics                ferentiable dynamics models (such as those based on neural
                                              of complex nonlinear systems based on deep gen-                networks) enables the use of end-to-end backpropagation-
                                              erative models over temporal segments of states                based methods for policy and trajectory optimization that




arXiv:1703.04070v2 [cs.LG] 13 Jul 2017
                                              and actions. Unlike dynamics models that oper-                 are much more efficient than model-free methods.
                                              ate over individual discrete timesteps, we learn               Typical approaches to dynamics learning build a one-step
                                              the distribution over future state trajectories con-           model of the dynamics, predicting the next state as a func-
                                              ditioned on past state, past action, and planned               tion of the current state and the current action. However,
                                              future action trajectories, as well as a latent prior          when chained successively for many timesteps into the fu-
                                              over action trajectories. Our approach is based                ture, the predictions from a one-step model tend to diverge
                                              on convolutional autoregressive models and vari-               from the true dynamics, either due to the accumulation of
                                              ational autoencoders. It makes stable and accu-                small errors or deviation from the regime represented by
                                              rate predictions over long horizons for complex,               the data the model was trained on. Any learned dynamics
                                              stochastic systems, effectively expressing uncer-              model is only valid under the distribution of states and ac-
                                              tainty and modeling the effects of collisions, sen-            tions represented by its training data, and one-step models
                                              sory noise, and action delays. The learned dy-                 make no attempt to deal with the fact that they cannot make
                                              namics model and action prior can be used for                  accurate predictions far outside this distribution.
                                              end-to-end, fully differentiable trajectory opti-
                                              mization and model-based policy optimization,                  When the true dynamics are stochastic, or the sensory mea-
                                              which we use to evaluate the performance and                   surements noisy or unreliable, these problems are only ex-
                                              sample-efficiency of our method.                               acerbated. Moreover, the dynamics may be inherently dif-
                                                                                                             ficult to learn: bifurcations such as collisions induce sharp
                                                                                                             changes in state that are hard to model with certainty when
                                                                                                             looking at a single timestep. There may also be hystere-
                                         1. Introduction
                                                                                                             sis effects such as gear backlash in robots, or high-order
                                         The problem of learning dynamics – where an agent learns            dynamics in hydraulic robot actuators and human muscles
                                         a model of how its actions will affect its state and that of        that require looking at a history of past states.
                                         its environment – is a key open problem in robotics and
                                                                                                             We present a novel approach to learning dynamics based on
                                         reinforcement learning. An agent equipped with a dynam-
                                                                                                             a deep generative model over temporal segments: we wish
                                         ics model can leverage model-predictive control or model-
                                                                                                             to model the distribution over possible future state trajec-
                                         based reinforcement learning (RL) to perform a wide va-
                                                                                                             tories conditioned on planned future actions and a history
                                         riety of tasks, whose exact nature need not be known in
                                                                                                             of past states and actions. By considering an entire seg-
                                         advance, and without additional access to the environment.
                                                                                                             ment of future states, our approach can model both uncer-
                                         In contrast with model-free RL, which seeks to directly             tainty and complex interactions (like collisions) holistically
                                         learn a policy (mapping from states to actions) in order to         over a segment, even if it makes small errors at individual
                                         accomplish a specific task, learning dynamics has the ad-           timesteps. We also model a prior over action segments us-
                                         vantage that dynamics models can be learned without task-           ing a similar generative model, which can be used to ensure
                                         specific supervision. Since dynamics models are decoupled           that the action distribution explored during planning is the
                                         from any particular task, they can be reused across different       same as the one the model was trained on. We show that
                                             1
                                                                                                             that our method makes better predictions over long hori-
                                               University of California, Berkeley 2 OpenAI. Correspondence   zons than one-step models, is robust to stochastic dynam-
                                         to: Nikhil Mishra <nmishra@berkeley.edu>.
                                                                                                             ics and measurements, and can be used in a variety of con-
                                         Proceedings of the 34 th International Conference on Machine        trol settings while only considering actions from the regime
                                         Learning, Sydney, Australia, PMLR 70, 2017. Copyright 2017          where the model is valid.
                                         by the author(s).

## Page 2

Prediction and Control with Temporal Segment Models

2. Related Work                                                   Temporally-extended actions were shown to be effective
A number of options are available for representation of           in reinforcement learning, such as the options framework
learned dynamics models, including linear functions (Mor-         (Sutton et al., 1999b) or sequencing of sub-plans (Vezhn-
datch et al., 2016; Yip & Camarillo, 2014), Gaussian pro-         evets et al., 2016). Considering entire trajectories as op-
cesses (Boedecker et al., 2014; Ko & Fox, 2009; Deisen-           posed to single timesteps can also lead to simpler con-
roth & Rasmussen, 2011), predictive state representations         trol policies. For example, there are effective and sim-
(PSRs) (Littman et al., 2002; Rosencrantz et al., 2004), and      ple manually-designed control laws (Raibert, 1986), (Pratt
deep neural networks (Punjani & Abbeel, 2015; Fragki-             et al., 2006) that formulate optimal actions as a function of
adaki et al., 2015; Agrawal et al., 2016). Linear functions       the entire future trajectory rather than a single future state.
are efficient to evaluate and solve controls for, but have
limited expressive power. Gaussian processes (Williams &          3. Segment-Based Dynamics Model
Rasmussen, 1996) provide uncertainty estimates, but scal-
ing them to large datasets remains a challenge (Shen et al.;      Suppose we have a non-linear dynamical system with states
Lawrence et al., 2003). PSRs and variants make multi-step         xt and actions ut . The conventional approach to learning
predictions, but suffer from the same scalability challenges      dynamics is to learn a function xt+1 = f (xt , ut ) using an
as Gaussian processes. Our method combines the expres-            approximator such as a neural network (possibly recurrent).
siveness and scalability of neural networks with the ability      We consider a more general formulation of the problem,
to provide sampling and uncertainty estimates, modeling           which is depicted in Figure 1: given segments (of length H)
entire segments to improve stability and robustness.              of past states X − = {xt−H , . . . , xt−1 } and actions U − =
An alternative is to learn dynamics models in an online           {ut−H , . . . , ut−1 }, we wish to predict the entire segment of
fashion, constantly adapting the model based on an incom-         future states X + = {xt , . . . , xt+H } that would result from
ing stream of observed states and actions (Fu et al., 2016;       taking actions U + = {ut , . . . , ut+H−1 }. Treating these
Mordatch et al., 2016; Yip & Camarillo, 2014; Lenz et al.,        four temporal segments as random variables, then we wish
2015). However, such approaches are slow to adapt to              to learn the conditional distribution P (X + |X − , U − , U + ).
rapidly-changing dynamics modes (such as those arising            We introduce dependency on past actions U − to support
when making or breaking contact) and may be problematic           dynamics with delayed or filtered actions.
when applied on robots performing rapid motions.
Several approaches exist to improve the stability of models
that make sequential predictions. Abbeel & Ng (2004) and                          X                         P(X+)
Venkatraman et al. (2015) consider alternative loss func-
tions that improve robustness over long prediction hori-
zons. Bengio et al. (2015) and Venkatraman et al. (2016)
also use simple curricula for a similar effect. While they all
consider multi-step prediction losses, they only do so in the
context of training models that are intrinsically one-step.
Existing methods for video prediction (Finn & Levine,
2016; Oh et al., 2015) look at a history of previous states
and actions to predict the next frame; we take this a step                       U                            U+
further by modeling a distribution over an entire segment              t H                        t                       t+H
of future states that is also conditioned on future actions. In
this work, we focus on demonstrating the benefits of a prob-      Figure 1. An overview of the probabilistic model we wish to
abilistic segment-based approach; these methods could eas-        learn. Given observed past states and actions X − , U − (blue), and
ily be incorporated with ours to learn dynamics from im-          planned future actions U + (green), we wish to sample possible
ages, but we leave this to future work.                           future state trajectories X + (red).
Watter et al. (2015) and Johnson et al. (2016) use varia-         With this in mind, we propose the use of a deep
tional autoencoders to learn a low-dimensional latent-space       conditional variational autoencoder (Kingma &
representation of image observations. Finn et al. (2016)          Welling, 2014): our encoder will learn the distribu-
takes a similar approach, but without the variational as-         tion Q(x) (Z|X + , X − , U − , U + ) over latent codes Z,
pect. These works utilized autoencoders as a means of di-         and our decoder will learn to reconstruct X + from
mensionality reduction (rather than for temporal coherence        X − , U − , U + and a sample from Z, modeling the distri-
like we do) to enable the use of existing control algorithms      bution P (x) (X + |X − , U − , U + , Z). Note that the random
based on locally-linear one-step dynamics models.                 variable Z is a vector that describes an entire segment of
                                                                  states, X + . After training is complete, we can discard the

## Page 3

Prediction and Control with Temporal Segment Models

encoder, and the decoder will allow us to predict the future          affected by the ones that occur before it) suggests that an
state trajectory Xˆ+ using X − , U −, U + , as desired, sam-          autoregressive model with dilated convolutions is appro-
pling latent codes from an enforced prior P (Z) = N (0, I).           priate, similar to architectures previously used for model-
Empirically, we observe that having the encoder model                 ing audio (van den Oord et al., 2016a) and image (van den
Q(x) (Z|X + ) instead of Q(x) (Z|X + , X − , U − , U + ) gives        Oord et al., 2016b) data. Like these works, we use layers
equivalent performance, and so we take this approach in               with the following activation function:
all of our experiments for simplicity.
                                                                                            T                                T
                                                                          tanh(Wf,k ∗ s + Vf,k z)             σ(Wg,k ∗ s + Vg,k z)   (1)
3.1. Model Architecture and Training
                                                                      where ∗ denotes convolution, denotes elementwise mul-
In the previous section we discussed a conditional vari-              tiplication, σ(·) is the sigmoid function, s is the input to
ational autoencoder whose generative path serves as a                 the layer, z is a latent code sampled from the output of
stochastic dynamics model. Here we will expand on some                the decoder, and W, V are network weights to be learned.
of the architectural details. A diagram of the entire training        We found that residual layers and skip connections between
setup is shown in Figure 2. For more details of the archi-            layers give slightly better performance but are not essential.
tectures used in our experiments, see Appendix A.
                                                                      We train the model parameters end-to-end, minimizing the
                                                                      l2 -loss between X + and its reconstruction Xˆ+ , along with
                                                                      the KL-divergence of the latent code Z ∼ N (µZ , σZ  2
                                                                                                                             ) from
                                                                      N (0, I) similarly to Kingma & Welling (2014).

                                                                      4. Control with Segment-Based Models
            X
                                                                      Once we have learned a dynamics model, we want to utilize
                                                                      it in order to accomplish different tasks, each of which can
                                                                      be expressed as reward function r(xt , ut ). Trajectory op-
           U                                                          timization and policy optimization are two settings where
                                                                      a dynamics model would commonly be used, and provide
                                                         P(x)         meaningful ways with which to evaluate a dynamics model.

           U+                                                         4.1. Trajectory Optimization
                                                                      In trajectory optimization, we wish to find a sequence of
                                                                      actions that can be applied to accomplish a particular in-
                                       Z                              stance of a task. Specifically, given a reward function r, we
           X+                Q(x)              Z                      want to maximize the sum of rewards along the trajectory
                                       2
                                           Z
                                                                      that results from applying the actions u1 , . . . , uT , begin-
                                                                      ning from an initial state x0 . This can be summarized by
                                                                      the following optimization problem:
Figure 2. The dynamics model that we learn. The encoder Q(x)
parametrizes a diagonal Gaussian distribution Z ∼ N (µZ , σZ    2
                                                                  )                             X
                                                                                                 T                 
over latent codes describing a state trajectory X + . The autore-                 max E                 r(xt , ut )
gressive decoder P (x) takes in segments of past states X − , past
                                                                                u1 ,...,uT
                                                                                                  t=1                                (2)
actions U − , and future actions U + , along with a sample from Z,                           with xt ∼ P (x) (xt |x0:t−1 , u1:t )
and uses dilated causal convolutions to reconstruct X + .
The encoder network Q(x) explicitly parametrizes a Gaus-              where r(xt , ut ) is the reward received at time t, and X =
sian distribution over latent codes Z with diagonal covari-           {x1 , . . . , xT } is the sequence of states that would result
ance. It consists of a stack of 1D-convolutional layers,              from taking actions U = {u1 , . . . , uT } from initial state
whose output is flattened and projected into a single vec-            x0 , under dynamics model P (x) . The expectation is taken
tor containing a mean µZ and variance σZ  2
                                            . We then sam-            over state trajectories sampled from the model.
ple z ∼ N (µZ , σZ ) in a differentiable manner using the
                   2

reparametrization trick (Kingma & Welling, 2014).                     4.2. Latent Action Priors
The decoder network P       seeks to model a distribution
                            (x)
                                                                      If we attempt to solve the optimization problem as posed
over a segment of states P (X + ) = P (xt , . . . , xt+H ). The       in (2), the solution will often attempt to apply action se-
causal nature of this segment (a particular timestep is only          quences outside the manifold where the dynamics model

## Page 4

Prediction and Control with Temporal Segment Models

is valid: these actions come from a very different distribu-                         X0
tion than the action distribution of the training data. This
can be problematic: the optimization may find actions that
achieve high rewards under the model (by exploiting it in
a regime where it is invalid) but that do not accomplish the
goal when they are executed in the real environment.
To mitigate this problem, we propose the use of another                                        P(x)                      P(x)
conditional variational autoencoder, this one over segments
of actions. In particular, given sequences of past ac-
tions U − = {ut−H , . . . , ut−1 }, and future actions U + =
{ut , . . . , ut+H }, we wish to model the the conditional dis-
tribution P (U + |U − ). The encoder learns Q(u) (Z|U + ) and                        U0                                            U2
the decoder learns P (u) (U + |Z, U − ). We condition on U −
to support temporal coherence in the generated action se-                                      P(u)                    P(u)
quence. Like the dynamics model introduced in Section
3.1, the encoder uses 1D-convolutional layers, and the de-
coder is autoregressive, with dilated causal convolutions.
                                                                                               z(1)                    z(2)
The latent space that this autoencoder learns describes a
prior over actions that can be used when planning with a
dynamics model; hence we refer to this autoencoder over                    t                  t+H                    t+2H           t+3H
action sequences as a latent action prior.                               Figure 3. Trajectory optimization over latent codes (blue). The
To incorporate a latent action prior, we divide an action                action sequences are generated using the latent codes and the la-
sequence U = {u1 , . . . , uT } into segments U1 , . . . UK of           tent action prior P (u) , and the state trajectory using the generated
length H (where K is determined such that T = HK, and                    actions and the dynamics model P (x) .
U0 = 0). Then we can generate action sequences that are
similar to the ones in our training set by sampling different
latent codes z1 , . . . , zK and using the decoder to sample             in policy optimization, where the agent learns a policy that
from P (u) (Uk |Uk−1 , zk ), ∀k = 1, . . . , K. The optimiza-            dictates optimal behavior in order to accomplish the task in
tion problem posed in (2) can then be expressed as:                      the general case. In particular, a policy is a learned function
                                                                         (with parameters θ) that defines a conditional distribution
                            X
                             T                                          over actions given states, denoted πθ (u|x). The value of a
              max E                r(xt , ut )                           policy is defined as the expected sum of discounted rewards
             z1 ,...,zK
                             t=1                                         when acting under the policy, and can be expressed as:
                                                                  (3)
                                (x)
                with xt ∼ P              (xt |x0:t−1 , u1:t )                                         X
                                                                                                       ∞                       
                          ut ∼ P   (u)
                                         (ut |u1:t−1 , z1:K )                             η(θ) = E            γ t · r(xt , ut )            (4)
                                                                                                        t=1
where the actions u1 , . . . , uT and states x1 , . . . , xT are
generated by the latent action prior and dynamics model                  where the actions are sampled from πθ (ut |xt ), and γ is a
(see Figure 3 for an illustration). Since the dynamics model             discount factor. The goal of policy optimization is to max-
is differentiable, the above optimization problem can be                 imize the value of the policy with respect to its parameters.
solved end-to-end with backpropagation. While it is still                The class of algorithms known as policy gradient meth-
nonconvex, we are optimizing over fewer variables, and the               ods (Sutton et al., 1999a; Peters & Schaal, 2006) attempt
possible action sequences that are explored will be from the             to solve this optimization problem without considering a
same distribution as the model’s training data. Moreover,                dynamics model. They execute a policy πθ to get samples
the gradients of the rewards with respect to the latent codes            x1 , u1 , r1 , . . . , xT , uT , rT from the environment, and then
are likely to have stronger signal than those with respect to            update θ to get an improved policy, relying on likelihood
a single action. We used Adam (Kingma & Ba, 2015) with                   ratio methods (Williams, 1992) to estimate the gradient ∂η        ∂θ
step size 0.01 to perform this optimization and found that               because they cannot directly compute the derivatives of the
it generally converged in around 100 iterations.                         rewards r(xt , ut ) with respect to the actions u1 , . . . , ut .
                                                                         Model-based policy optimization can be more efficient than
4.3. Policy Optimization
                                                                         traditional policy-gradient methods, because the gradient
                                                                         ∂η
Trajectory optimization enables an agent to accomplish a                 ∂θ can be computed directly by backpropagation through
single instance of a task, but more often, we are interested             a differentiable model. However, its success hinges on the

## Page 5

Prediction and Control with Temporal Segment Models

accuracy of the dynamics model, as the optimization can             drical object around the arena.
exploit flaws in the model in the same way as discussed
in Section 4.2. Heess et al. (2015) use a model-based ap-
proach where a one-step dynamics model is learned jointly
with a policy in an online manner. To evaluate the robust-
ness of our models, we experiment with learning policies
offline, where the dynamics model is learned through un-
supervised exploration of the environment, and no environ-
ment interaction is allowed beyond this exploration.
                                                                    Figure 4. The environments we used in our experiments. From
Instead of a one-step policy of the form πθ (ut |xt ), we also      left to right: (i) the unmodified Reacher environment, (ii) a ver-
explored using a segment-based policy πθ (Z|X − , U − ) that        sion with an obstacle, (iii) a version with an object to push. The
generates actions using latent action prior P (u) as follows:       blue marker is used to visualize the goal during experiments in-
                                                                    volving control but has no effect on the dynamics.
       X − , U − = {xt−H , . . . , xt−1 }, {ut−H , . . . , ut−1 }   To learn a dynamics model, the training data consists of a
       sample Z ∼ πθ (Z|X − , U − )                                 collection of trajectories x1 , u1 , . . . , xT , uT from the envi-
                                                                    ronment we wish to model. We used 500 trajectories in
{ut , . . . , ut+H } = U + ∼ P (u) (U + |Z, U − )
                                                                    the basic environment, and 5000 in the other two. For all
and then acts according to action ut . The resulting policy         environments, the state representation consists of the joint
will learn to accomplish the task while only considering            angles, the joint velocities, and the end-effector position;
actions for which the dynamics model is valid. In terms             when obstacles are present, their positions and velocities
of the options framework (Sutton et al., 1999b), we can             are also included. The actions are always the torques for
think of this policy as considering a continuous spectrum of        the arm’s joints. In all experiments, the training set is com-
options, all of which are consistent with both past observed        prised of trajectories of length T = 100 of the arm exe-
states and actions, and the data distribution under which the       cuting smooth random torques, and we used segments of
dynamics model makes good predictions.                              length H = 10 and 8-dimensional latent spaces.

5. Experiments                                                      While the segment length and dimensionality of the latent
                                                                    space could be varied, we found that these values were rea-
Our experiments investigate the following questions:
                                                                    sonable choices for these environments. As the segment
(i) How well do segment-based models predict dynamics?              length approaches 1, the model degenerates into a one-step
(ii) How does prediction accuracy transfer to control appli-        model, and for longer segments, its performance plateaus
cations? How does this scale with the difficulty of the task        because the states towards the end of the segment become
and stochasticity in the dynamics?                                  independent of those at the beginning. Likewise, we ob-
(iii) How is this affected by the use of latent action priors?      served that this latent-space dimensionality was a good
(iv) Is there any meaning or structure encoded by the latent        trade-off between expressiveness and information density.
space learned by the dynamics model?
                                                                    5.2. Baselines
5.1. Environments
                                                                    We compare our method against the following baselines:
In order for a dynamics model to be versatile enough for
                                                                    (i) A one-step model: a learned function xt+1 = f (xt , ut ),
use in control settings, the training data needs to contain a
                                                                    where f is a fully-connected neural network. It is trained
variety of actions that explore a diverse subset of the state
                                                                    using a one-step-prediction l2 -loss on tuples (xt , ut , xt+1 ).
space. Efficient exploration strategies are an open prob-
lem in reinforcement learning and are not the focus of this         (ii) A one-step model that is rolled out several timesteps
work. With this in mind, we base our experiments on a               at training time. The model is still a learned function
simulated 2-DOF arm moving in a plane (as implemented               xt+1 = f (xt , ut ), but it is trained with a multi-step pre-
in the Reacher environment in OpenAI Gym), because per-             diction loss, over a horizon of length 2H. While this does
forming random actions in this environment results in suffi-        not increase the model’s expressive power, we expect it to
cient exploration. We consider the following environments           be more robust to the accumulation of small errors (e.g.,
throughout our experiments (illustrated in Figure 4):               Venkatraman et al. (2015); Abbeel & Ng (2004)).
(i) The basic, unmodified Reacher environment.                      (iii) An LSTM model, which can store information about
                                                                    the past in a hidden state ht : xt+1 , ht+1 = f (xt , ut , ht ),
(ii) A version containing an obstacle that the arm can col-
                                                                    and is trained with the same multi-step prediction loss (also
lide with: the obstacle cannot move, but its position is ran-
                                                                    over a horizon of 2H). We expect that the LSTM can learn
domly chosen at the start of each episode.
                                                                    fairly complex dynamics, but the hidden state dependencies
(iii) A version in which the arm can push a damped cylin-
                                                                    can make trajectory and policy optimization more difficult.

## Page 6

Prediction and Control with Temporal Segment Models

5.3. Results                                                                                 (ii) Pushing Task: the arm must push a cylindrical object to
5.3.1. DYNAMICS P REDICTION                                                                  the desired position. Like in the reaching task, the reward
                                                                                             function is the negative distance between the object and the
After learning a dynamics model, we evaluate it on a test                                    target, again minus a penalty on large torques.
set of held-out trajectories by computing the average log-
likelihood of the test data under the model.                                                 The trajectory-optimization results are summarized in Fig-
                                                                                             ure 6. For each task and dynamics model, we sampled 100
For our method, we do this by obtaining samples from the                                     target positions uniformly at random, solved the optimiza-
model, fitting a Gaussian to the samples, and determin-                                      tion problem as described in (2) or (3), and then executed
ing the log-likelihood of the true trajectory under the fitted                               the action sequences in the environment in open loop.
Gaussian. Since the baseline methods do not express uncer-
                                                                                             Under each model, the optimization finds actions that
tainty, but are trained using l2 -loss, we interpret their pre-
                                                                                             achieve similar model-predicted rewards, but the baselines
dictions as the mean of a Gaussian distribution whose vari-
                                                                                             suffer from large discrepancies between model prediction
ance is constant across all state dimensions and timesteps
                                                                                             and the true dynamics. Qualitatively, we notice that, on the
(since minimizing l2 -loss is equivalent to maximizing this
                                                                                             pushing task, the optimization exploits the LSTM and one-
log-likelihood). We then fit the value of the variance con-
                                                                                             step models to predict unrealistic state trajectories, such as
stant to maximize the log-likelihood on the test set.
                                                                                             the object moving without being touched or the arm passing
Figure 5 compares our method to the baselines in each                                        through the object instead of colliding with it. Our model
environment. The values reported are log-likelihoods per                                     consistently performs better, and, with a latent action prior,
timestep, averaged over a test set of 1000 trajectories. Our                                 the true execution closely matches the model’s prediction.
model and the LSTM are competitive in the basic environ-                                     When it makes inaccurate predictions, it respects physi-
ment (and both substantially better than the one-step mod-                                   cal invariants, such as objects staying still unless they are
els), but the LSTM’s performance degrades on more chal-                                      touched, or not penetrating each other when they collide.
lenging environments with collisions.
                                                                                                                          Negative Reward in Environment
   32.16                                                          Ours                                                                                                19.65 19.01
           28.44                                                  LSTM                                                                                       16.06
                                   26.55
                                                                  One Step                                                                          12.15
                                                                  One Step, rolled out                  7.38     8.15     8.69   7.89        7.91
                                                                                                 7.23
                           19.93
                   18.49                                         17.95
                                           16.42
                                                   13.02 13.98           11.96 11.36 12.55                     Reaching                                     Pushing

                                                                                                                Ours, with latent prior          One Step
                                                                                                                Ours, without latent prior       One Step, rolled out
                                                                                                                LSTM
             Basic                    Pushing Object                 With Obstacle                                 Discrepancy between Model and Environment
                                       Environment


                                                                                                                                                                      11.71 11.47
Figure 5. Prediction quality of our method compared to several                                                                                               8.44
baselines in a range of environments. The reported values are the                                                1.65     2.27   1.58
                                                                                                                                                    4.30
                                                                                                 0.21   1.01                                 0.13
average log-likelihood per timestep on a test set (higher is better).                                          Reaching                                     Pushing
Our method significantly outperforms the baseline methods, even
in environments with complex dynamics such as collisions.
                                                                                             Figure 6. Trajectory optimization on the reaching and pushing
5.3.2. C ONTROL1                                                                             tasks. The top plot reports the negative reward from open-loop ex-
Next, we compare our method to the baselines on trajec-                                      ecution of the returned action sequences (lower is better, averaged
tory and policy optimization. Of interest is both the actual                                 over 100 trials), and the bottom shows the difference between true
                                                                                             reward and model-predicted reward. Our model, with a latent ac-
reward achieved in the environment, and the difference be-
                                                                                             tion prior, achieves both the best in-environment performance and
tween the true reward and the expected reward under the
                                                                                             the smallest discrepancy between environment and model.
model. If a control algorithm exploits the model to predict
unrealistic behavior, then the latter will be large.                                         Figure 7 depicts the results from policy-optimization (Sec-
                                                                                             tion 4.3) in the form of learning curves for each task and
We consider two tasks:
                                                                                             dynamics model. See Appendix A for model architectures
(i) Reaching Task: the arm must move its end effector to a
                                                                                             and hyperparameters. For comparison, we also plot the
desired position. The reward function is the negative dis-
                                                                                             performance of a traditional policy gradient method. Al-
tance between the end effector and the target position, mi-
                                                                                             though this method and ours eventually achieve similar per-
nus a quadratic penalty on applying large torques.
                                                                                             formance, ours does so much more efficiently, learning the
    1
       Videos of our experimental results can be seen here:                                  policy offline with fewer samples from the model than the
https://sites.google.com/site/temporalsegmentmodels/.                                        traditional method needed from the environment.

## Page 7

Prediction and Control with Temporal Segment Models

                                  Reaching Task                                                                  Sensory Noise
     4                                                                            4


     6                                                                            6


     8                                                                            8


    10                                                                           10


    12                                                                           12


    14                                                                           14

         0              5000           10000         15000          20000             0              5000             10000          15000      20000
                                     Episode #                                                                      Episode #
             LSTM                                     One Step, rolled out                LSTM                            Ours, with prior
             Likelihood Ratio Policy Gradient         Ours, with prior                    One Step                        Ours, without prior
             One Step                                 Ours, without prior                 One Step, rolled out
                                                                                                                 Delayed Actions
                                  Pushing Task
                                                                                  4
     6
                                                                                  6

     8
                                                                                  8

    10                                                                           10


    12                                                                           12


                                                                                 14
    14

                                                                                      0              5000             10000          15000      20000
         0              5000           10000         15000          20000
                                                                                                                    Episode #
                                     Episode #


                                                                             Figure 8. Our dynamics model, both with and without a latent
Figure 7. Learning curves of policy optimization on the reaching
                                                                             action prior, can gracefully deal with noisy state observations and
and pushing tasks (top and bottom, respectively). The quantities
                                                                             delayed actions, as depicted by these learning curves from the
plotted are the true performance in the environment (100-episode
                                                                             reaching task. Although the average rewards are slightly lower
average reward). Not only does our dynamics model, with an
                                                                             than in the absence of noise or delays, policies trained with the
action prior, consistently perform the best, it is considerably faster
                                                                             baseline models generally fail to perform the task.
than a model-free policy gradient method.

5.3.3. S ENSORY N OISE AND D ELAYED ACTIONS
                                                                             5.3.4. A NALYSIS OF L ATENT S PACE
To explore the effects of stochastic dynamics and de-
layed actions, we consider two more modifications of the                     Variational autoencoders are known for learning lossy la-
Reacher environment, one in which there is considerable                      tent codes that preserve high-level semantics of the data,
Gaussian noise in the state observations (σ = 0.25 on data                   leaving the decoder to determine the low-level details. As
in the range [−1, +1]), and one in which actions are de-                     a result, we are curious to see whether our dynamics model
layed: they do not take effect for τ = 5 timesteps after                     learns a latent space that possesses similar properties.
they are applied. These challenges commonly arise in real-
                                                                             Applied to dynamics data, one might expect a latent code to
world robotics applications (Atkeson et al., 2016), and so it
                                                                             provide an overall description of what happens in the state
is important to be able to learn a useful dynamics model
                                                                             trajectory X + it encodes. Alternatively, per the argument
in either setting. For both the noisy-state and delayed-
                                                                             made by Chen et al. (2016), it is also conceivable that the
action environments, we learn a dynamics model with each
                                                                             decoder would ignore the latent code entirely, because the
method, and then use it to learn a policy for the reaching
                                                                             segments X − , U − , U + provide better information than Z
task. Figure 8 displays the resulting learning curves. Our
                                                                             about X + . However, we observe that our model does learn
dynamics model performs much better than the baselines,
                                                                             a meaningful latent space: one that encodes uncertainty
both with and without an action prior. Notably, using the
                                                                             about the future. A particular latent code corresponds to
LSTM model results in a substantially worse policy than
                                                                             a particular future within the space of possible ones consis-
ours even though its prediction accuracy is only slightly
                                                                             tent with the given X − , U − , U + .
lower. Because our model operates over segments, it im-
plicitly learns to filter noisy observations. This removes                   When the dynamics are simple and deterministic (such as
the need to explicitly apply and tune a filtering process, as                in the original Reacher environment), the model does ex-
is traditionally done.                                                       press certainty by ignoring the latent code. With stochas-

## Page 8

Prediction and Control with Temporal Segment Models

ticity (such as in the previous section), it provides a spread                                      Sample of Actions from Training Data

of reasonable state trajectories. Interestingly, when the dy-
namics are deterministic but complex, the model also uses
the latent codes to express uncertainty. This can occur re-
garding the orientations and velocities of objects immedi-
ately following a collision, as illustrated in Figure 9.
                                                                         0                20                40               60                   80             100
                                                                                                                 Timestep
                                                                         Optimize latent codes (with action prior)       Optimize actions directly (without prior)




                                                                         0     10    20        30    40    50    60      0    10     20      30        40   50   60
                                                                                          Timestep                                        Timestep



                                                                       Figure 10. The qualitative effects of using a latent action prior,
                                                                       as seen during trajectory optimization. The top plot shows an
                                                                       example of action sequences from the training data. When we
                                                                       optimize over latent codes, the actions look similar (bottom left),
                                                                       but when we directly optimize over actions, the resulting sequence
                                                                       looks unlike anything the model has seen before.
                                                                       6. Conclusion and Future Work
                                                                       We presented a novel approach to dynamics learning based
                                                                       on temporal segments, using a variational autoencoder to
                                                                       learn the distribution over future state trajectories condi-
Figure 9. An episode from the pushing environment. The arm             tioned on past states, past actions, and planned future ac-
is about to swing counterclockwise and push the brown object;          tions. We also introduced the latent action prior, a vari-
the red path indicates the observed motion of the object. The blue     ational autoencoder that models a prior over action seg-
paths are samples from our model, given the same action sequence       ments, and showed how it can be used to perform con-
and initial state. It correctly predicts collisions between arm and    trol using actions from the same distribution as a dynamics
object, and between object and wall, but expresses some uncer-         model’s training data. Finally, through experiments involv-
tainty in the deflection angles and how far the object travels after   ing trajectory optimization and model-based policy opti-
bouncing off the wall.                                                 mization, we showed that the resulting method can model
                                                                       complex phenomena such as collisions, is robust to sen-
5.3.5. E FFECT OF L ATENT ACTION P RIOR                                sory noise and action delays, and learns a meaningful latent
                                                                       space that expresses uncertainty about the future.
Our earlier experiments demonstrated the benefits of a la-
                                                                       The most prominent direction for future work that we plan
tent action prior: by only considering actions for which
                                                                       to explore, is the data collection procedure. In our ex-
the dynamics model is valid, the discrepancy between the
                                                                       periments, correlated random actions resulted in sufficient
model and the true dynamics is minimized, resulting in
                                                                       exploration for the tasks we considered and allowed us
higher rewards achieved in the actual environment.
                                                                       to demonstrate the benefits of a segment-based approach.
In this section, we qualitatively examine how the actions              However, incorporating a more sophisticated exploration
returned by control algorithms differ as a consequence of              strategy to gather data (in an iterative procedure, potentially
the latent action prior. An example is illustrated in Figure           using the model’s predictions to guide exploration) would
10. In the training data, the actions that the agent takes are         allow us to tackle a more diverse set of environments, both
smooth, random torques, and we observe that when we use                simulated and real-world. The action prior and segment-
an action prior, solutions from trajectory optimization look           based policy could be used as a starting point for hierarchi-
similar. We contrast this with the solutions from optimizing           cal reinforcement-learning algorithms. Leveraging existing
directly over actions, which are sharp and discontinuous,              work on few-shot learning could help finetune a dynamics
unlike anything the dynamics model has seen before. This               model during the policy learning process. Such approaches
lets us infer that the baselines perform poorly on the push-           could yield significant advances in reinforcement learning,
ing task (as shown in Figure 6) because of large discrepan-            improving both sample efficiency and knowledge transfer
cies between the model prediction and the true execution.              between related tasks.

## Page 9

Prediction and Control with Temporal Segment Models

Acknowledgements                                               Fu, Justin, Levine, Sergey, and Abbeel, Pieter. One-shot
                                                                 learning of manipulation skills with online dynamics
Work done at Berkeley was supported in part by an ONR            adaptation and neural network priors. In International
PECASE award.                                                    Conference on Intelligent Robots and Systems (IROS),
                                                                 2016.
References
                                                               Heess, Nicolas, Wayne, Gregory, Silver, David, Lillicrap,
Abbeel, Pieter and Ng, Andrew Y. Learning first-order            Tim, Erez, Tom, and Tassa, Yuval. Learning con-
  markov models for control. In Advances in Neural In-           tinuous control policies by stochastic value gradients.
  formation Processing Systems (NIPS), 2004.                     In Advances in Neural Information Processing Systems
                                                                 (NIPS), 2015.
Agrawal, Pulkit, Nair, Ashvin, Abbeel, Pieter, Malik, Ji-
  tendra, and Levine, Sergey. Learning to poke by poking:      Johnson, Matthew, Duvenaud, David K, Wiltschko, Alex,
  Experiential learning of intuitive physics. In Advances        Adams, Ryan P, and Datta, Sandeep R. Composing
  in Neural Information Processing Systems (NIPS), 2016.         graphical models with neural networks for structured
                                                                 representations and fast inference. In Advances in Neu-
Atkeson, Christopher G, Babu, BPW, Banerjee, N, Beren-           ral Information Processing Systems (NIPS), 2016.
  son, D, Bove, CP, Cui, X, DeDonato, M, Du, R, Feng, S,
  Franklin, P, et al. What happened at the darpa robotics      Kingma, Diederik and Ba, Jimmy. Adam: A method for
  challenge, and why. submitted to the DRC Finals Special        stochastic optimization. In International Conference on
  Issue of the Journal of Field Robotics, 2016.                  Learning Representations (ICLR), 2015.

Bengio, Samy, Vinyals, Oriol, Jaitly, Navdeep, and             Kingma, Diederik P and Welling, Max. Auto-encoding
  Shazeer, Noam. Scheduled sampling for sequence pre-            variational bayes. In International Conference on Learn-
  diction with recurrent neural networks. In Advances in         ing Representations (ICLR), 2014.
  Neural Information Processing Systems (NIPS), 2015.
                                                               Ko, Jonathan and Fox, Dieter. Gp-bayesfilters: Bayesian
Boedecker, Joschka, Springenberg, Jost Tobias, Wlfing,           filtering using gaussian process prediction and ob-
  Jan, and Riedmiller, Martin. Approximate real-time op-         servation models.       Auton. Robots, 27(1):75–90,
  timal control based on sparse gaussian process models.         2009. URL http://dblp.uni-trier.de/db/
  In Adaptive Dynamic Programming and Reinforcement              journals/arobots/arobots27.html#KoF09.
  Learning (ADPRL), 2014.
                                                               Lawrence, Neil, Seeger, Matthias, Herbrich, Ralf, et al.
                                                                 Fast sparse gaussian process methods: The informative
Chen, Xi, Kingma, Diederik P, Salimans, Tim, Duan, Yan,
                                                                 vector machine. Advances in Neural Information Pro-
  Dhariwal, Prafulla, Schulman, John, Sutskever, Ilya, and
                                                                 cessing Systems (NIPS), 2003.
  Abbeel, Pieter. Variational lossy autoencoder. arXiv
  preprint arXiv:1611.02731, 2016.                             Lenz, Ian, Knepper, Ross, and Saxena, Ashutosh.
                                                                 Deepmpc: Learning deep latent features for model pre-
Deisenroth, Marc Peter and Rasmussen, Carl Edward.               dictive control. In Robotics: Science and Systems (RSS),
  Pilco: A model-based and data-efficient approach to pol-       2015.
  icy search. In International Conference on Machine
  Learning (ICML), 2011.                                       Littman, Michael L, Sutton, Richard S, Singh, Satinder,
                                                                 et al. Predictive representations of state. Advances in
Finn, Chelsea and Levine, Sergey. Deep visual fore-              Neural Information Processing Systems (NIPS), 2002.
  sight for planning robot motion.  arXiv preprint
  arXiv:1610.00696, 2016.                                      Mordatch, Igor, Mishra, Nikhil, Eppner, Clemens, and
                                                                Abbeel, Pieter. Combining model-based policy search
Finn, Chelsea, Tan, Xin Yu, Duan, Yan, Darrell, Trevor,         with online model learning for control of physical hu-
  Levine, Sergey, and Abbeel, Pieter. Deep spatial autoen-      manoids. In International Conference on Robotics and
  coders for visuomotor learning. In International Confer-      Automation (ICRA), 2016.
  ence on Robotics and Automation (ICRA), 2016.
                                                               Oh, Junhyuk, Guo, Xiaoxiao, Lee, Honglak, Lewis,
Fragkiadaki, Katerina, Agrawal, Pulkit, Levine, Sergey,          Richard L, and Singh, Satinder. Action-conditional
  and Malik, Jitendra. Learning visual predictive models         video prediction using deep networks in atari games.
  of physics for playing billiards. In International Confer-     In Advances in Neural Information Processing Systems
  ence on Learning Representations (ICLR), 2015.                 (NIPS), 2015.

## Page 10

Prediction and Control with Temporal Segment Models

Peters, Jan and Schaal, Stefan. Policy gradient methods      Venkatraman, Arun, Capobianco, Roberto, Pinto, Lerrel,
  for robotics. In International Conference on Intelligent     Hebert, Martial, Nardi, Daniele, and Bagnell, J An-
  Robots and Systems (IROS), 2006.                             drew. Improved learning of dynamics models for control.
                                                               In International Symposium on Experimental Robotics
Pratt, Jerry, Carff, John, Drakunov, Sergey, and
                                                               (ISER), 2016.
  Goswami, Ambarish.     Capture point: A step to-
  ward humanoid push recovery.       In Proceedings          Vezhnevets, Alexander (Sasha), Mnih, Volodymyr, Aga-
  of the Sixth IEEE-RAS International Conference on            piou, John, Osindero, Simon, Graves, Alex, Vinyals,
  Humanoid Robots (Humanoids 2006), pp. 200–207.               Oriol, and Kavukcuoglu, Koray. Strategic attentive
  IEEE, 2006. URL http://www.ambarish.com/                     writer for learning macro-actions. In Advances in Neural
  paper/Pratt_Goswami_Humanoids2006.pdf.                       Information Processing Systems (NIPS), 2016.
Punjani, Ali and Abbeel, Pieter. Deep learning heli-         Watter, Manuel, Springenberg, Jost, Boedecker, Joschka,
  copter dynamics models. In International Conference         and Riedmiller, Martin. Embed to control: A locally lin-
  on Robotics and Automation (ICRA), 2015.                    ear latent dynamics model for control from raw images.
Raibert, M.H. Legged Robots that Balance. Artificial          In Advances in Neural Information Processing Systems
  Intelligence. MIT Press, 1986. ISBN 9780262181174.          (NIPS), 2015.
  URL       https://books.google.com/books?                  Williams, Christopher KI and Rasmussen, Carl Edward.
  id=EXRiBnQ37RwC.                                            Gaussian processes for regression. Advances in neural
Rosencrantz, Matthew, Gordon, Geoff, and Thrun, Sebas-        information processing systems, pp. 514–520, 1996.
  tian. Learning low dimensional predictive representa-
                                                             Williams, Ronald J. Simple statistical gradient-following
  tions. In International Conference on Machine Learning
                                                              algorithms for connectionist reinforcement learning.
  (ICML), 2004.
                                                              Machine learning, 8(3-4):229–256, 1992.
Shen, Yirong, Ng, Andrew, and Seeger, Matthias. Fast
  gaussian process regression using kd-trees. Advances in    Yip, Michael C. and Camarillo, David B. Model-Less
  Neural Information Processing Systems (NIPS).                Feedback Control of Continuum Manipulators in Con-
                                                               strained Environments. IEEE Transactions on Robotics,
Sutton, Richard S, McAllester, David A, Singh, Satin-          30(4):880–889, August 2014. ISSN 1552-3098, 1941-
  der P, Mansour, Yishay, et al. Policy gradient methods       0468. doi: 10.1109/TRO.2014.2309194. 00005.
  for reinforcement learning with function approximation.
  In Advances in Neural Information Processing Systems
  (NIPS), 1999a.
Sutton, Richard S., Precup, Doina, and Singh, Satinder.
  Between mdps and semi-mdps: A framework for tem-
  poral abstraction in reinforcement learning. Artificial
  Intelligence, 112(1):181 – 211, 1999b. ISSN 0004-3702.
  doi: http://dx.doi.org/10.1016/S0004-3702(99)00052-1.
  URL           http://www.sciencedirect.com/
  science/article/pii/S0004370299000521.
van den Oord, Aäron, Dieleman, Sander, Zen, Heiga, Si-
  monyan, Karen, Vinyals, Oriol, Graves, Alex, Kalch-
  brenner, Nal, Senior, Andrew W., and Kavukcuoglu, Ko-
  ray. Wavenet: A generative model for raw audio. CoRR,
  abs/1609.03499, 2016a. URL http://arxiv.org/
  abs/1609.03499.
van den Oord, Aaron, Kalchbrenner, Nal, Espeholt, Lasse,
  Vinyals, Oriol, Graves, Alex, et al. Conditional image
  generation with pixelcnn decoders. In Advances in Neu-
  ral Information Processing Systems (NIPS), 2016b.
Venkatraman, Arun, Hebert, Martial, and Bagnell, J An-
  drew. Improving multi-step prediction of learned time
  series models. In AAAI, pp. 3024–3030, 2015.

## Page 11

Prediction and Control with Temporal Segment Models

A. Appendix

Here we give a more precise description of the architec-
tures of the models we introduced in the paper. Both the
dynamics model and the latent action prior were trained
using Adam with the default parameters.

A.1. Dynamics Model

The following figure depicts the detailed encoder and de-
coder architectures for our dynamics models. The encoder
uses 1D-convolutions (across the temporal dimension) and
the ReLU activation function. The decoder is autoregres-
sive, using dilated causal 1D-convolutions and the gated
activation function described in Section 3.1.
The layer sizes indicated below correspond to the model we
trained for the basic Reacher environment. For the obsta-
cle and pushing environments, we used the same encoder
architecture. The decoder for those environments had 64
channels in all layers, and had an additional 1 × 1 convolu-
tion with 128 channels before the final layer.



                                                           Dynamics Model
 Encoder, Q(x)
     Input                 32 c                  16 c                                   Sampled Output

                                                                                Z
              2 x 1 conv            2 x 1 conv           atten,
               stride 1              stride 2           project
       X+
                                                                                                 Z
                                                                                2
                                                                                    Z




 Decoder, P(x)
     Input                                                                                                                                Output

      X

                                                        32 c                              32 c                        32 c


                                  2 x 1 dilated conv              3 x 1 dilated conv             2 x 1 dilated conv
      U                                 rate 1                          rate 2                         rate 4                1 x 1 conv     X+



      U+




     Z

## Page 12

Prediction and Control with Temporal Segment Models

A.2. Latent Action Prior
The architecture for the latent action prior is quite similar
to that of our dynamics models as depicted on the previous
page. We used the same architecture for all experiments.


                                                       Latent Action Prior
 Encoder, Q(u)
      Input                12 c                 12 c                                   Sampled Output

                                                                               Z
              2 x 1 conv           2 x 1 conv           atten,
               stride 1             stride 2           project

                                                                                                Z
                                                                               2
                                                                                   Z




 Decoder, P(u)

     Input                                                                                                                               Output
                                                       32 c                              32 c                        32 c


                                  2 x 1 dilated conv             3 x 1 dilated conv             2 x 1 dilated conv
       U                                rate 1                         rate 2                         rate 4                1 x 1 conv




     Z

## Page 13

Prediction and Control with Temporal Segment Models

A.3. Policy Optimization
The one-step policies had two hidden layers of size 64, and
used the ReLU activation function.
The following figure illustrates the architecture of the
segment-based policy, as introduced in Section 4.3. It uses
the same gated activation function as the decoders of the
other two models. The latent code that the policy produces
is used by the action prior to generate a sequence of actions,
of which the first one is executed.


                                                         Segment-Based Policy

   Input                             Policy           (Z | X , U )                                                                Output
     X                            16 c                16 c
                                                                                                 Latent Action Prior, P(u)
                     2 x 1 conv          3 x 1 conv           atten,
                                                                                   Sample                                    U+
                                                                                                                                    ut
                                                                                                            P(u)
                      stride 1            stride 2           project
     U                                                                 Z                           Z

                                                                           2
                                                                               Z   is constant




For all policy optimization experiments, we used a discount
factor γ = 0.99, and computed the gradient of the policy’s
value with respect to its parameters (as discussed in Section
4.3) using backpropagation through time over 50 timesteps.
We interpreted each policy’s output as the mean of a di-
agonal Gaussian distribution, and sampled actions using a
constant standard deviation of 0.01. Policy updates were
computed using Adam over 20-episode batches, where the
step size was initialized to 10−3 and decayed by a factor
of 0.9 per 100 iterations until it reached 10−4 (all other pa-
rameters were left at the defaults).
