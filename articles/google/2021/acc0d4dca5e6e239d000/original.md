# Learning Human Objectives by Evaluating Hypothetical Behavior

Source: https://arxiv.org/pdf/1912.05652

## Page 1

Learning Human Objectives by Evaluating Hypothetical Behavior


                                                          Siddharth Reddy 1 * Anca D. Dragan 1 Sergey Levine 1 Shane Legg 2 Jan Leike 2


                                                                 Abstract                                       Generative model            Hypothetical behavior
                                                                                                                                                                              Dynamics
                                              We seek to align agent behavior with a user’s ob-
                                                                                                                                                                               model




arXiv:1912.05652v2 [cs.CY] 24 Mar 2021
                                              jectives in a reinforcement learning setting with
                                              unknown dynamics, an unknown reward function,                    (1)
                                              and unknown unsafe states. The user knows the                                            Reward model          User
                                                                                                                     RL agent
                                              rewards and unsafe states, but querying the user is                                                          feedback
                                              expensive. To address this challenge, we propose
                                              an algorithm that safely and interactively learns a
                                              model of the user’s reward function. We start with
                                              a generative model of initial states and a forward               (3)                    (2)
                                              dynamics model trained on off-policy data. Our
                                              method uses these models to synthesize hypothet-            Figure 1. Our method learns a reward model from user feedback on   Model-based
                                              ical behaviors, asks the user to label the behaviors        hypothetical behaviors, then deploys a model-based reinforcement    RL agent
                                              with rewards, and trains a neural network to pre-           learning agent that optimizes the learned rewards.
                                              dict the rewards. The key idea is to actively syn-
                                              thesize the hypothetical behaviors from scratch
                                              by maximizing tractable proxies for the value of            wards (Hadfield-Menell et al., 2017). Understanding user
                                              information, without interacting with the environ-          objectives in these settings can be challenging – not only
                                              ment. We call this method reward query synthesis            for machines, but also for humans modeling each other and
                                              via trajectory optimization (ReQueST). We eval-             introspecting on themselves (Premack & Woodruff, 1978).
                                              uate ReQueST with simulated users on a state-
                                              based 2D navigation task and the image-based                For example, consider the trolley problem (Foot, 1967): if
                                              Car Racing video game. The results show that                you were the train conductor in Figure 1, presented with the
                                              ReQueST significantly outperforms prior meth-               choice of either allowing multiple people to come to harm
                                              ods in learning reward models that transfer to              by letting the train continue on its current track, or harming
                                              new environments with different initial state dis-          one person by diverting the train, what would you do? The
                                              tributions. Moreover, ReQueST safely trains the             answer depends on whether your value system leans toward
                                              reward model to detect unsafe states, and corrects          consequentialism or deontological ethics – a distinction
                                              reward hacking before deploying the agent.                  that may not be captured by a reward function designed
                                                                                                          to evaluate common situations, in which ethical dilemmas
                                                                                                          like the trolley problem rarely occur. In complex domains,
                                                                                                          the user may not be able to anticipate all possible agent
                                         1. Introduction                                                  behaviors and specify a reward function that accurately
                                         Users typically specify objectives for reinforcement learn-      describes user preferences over those behaviors.
                                         ing (RL) agents through scalar-valued reward functions (Sut-     We address this problem by actively synthesizing hypothet-
                                         ton & Barto, 2018). While users can easily define re-            ical behaviors from scratch, and asking the user to label
                                         ward functions for tasks like playing games of Go or Star-       them with rewards. Figure 1 describes our algorithm: using
                                         Craft, users may struggle to describe practical tasks like       a generative model of initial states and a forward dynamics
                                         driving cars or controlling robotic arms in terms of re-         model trained on off-policy data, we synthesize hypothetical
                                            1
                                              University of California, Berkeley 2 DeepMind. Correspon-   behaviors, ask the user to label the behaviors with rewards,
                                         dence to: Siddharth Reddy <sgr@berkeley.edu>, Jan Leike          and train a neural network to predict the rewards. We repeat
                                         <jan@leike.name>. * Work done during an internship at Deep-      this process until the reward model converges, then deploy
                                         Mind. Code, data, and videos at https://sites.google.            a model-based RL agent that optimizes the learned rewards.
                                         com/berkeley.edu/request.
                                                                                                          The key idea in this paper is synthesizing informative hy-

## Page 2

Learning Human Objectives by Evaluating Hypothetical Behavior

potheticals (illustrated in Figure 2). Ideally, we would gen-                                                                               Consequentialist’s
erate these hypotheticals by optimizing the value of infor-                                                                                 reward function
mation (VOI; Savage, 1954), but the VOI is intractable




                                                                       # people on other track
for real-world domains with high-dimensional, continuous
states.1 Instead, we use trajectory optimization to produce
four types of hypotheticals that improve the reward model in                                                         ay
                                                                                                                   St rt
different ways: behaviors that (1) maximize reward model                                                              ve
                                                                                                                    Di
uncertainty,2 to elicit labels that are likely to change the
updated reward model’s outputs; (2) maximize predicted
rewards, to detect and correct reward hacking; (3) mini-                                                                        Stay            Deontologist’s
                                                                                                                                Divert          reward function
mize predicted rewards, to safely explore unsafe states; or
(4) maximize novelty of trajectories regardless of predicted                                                 # people on current track
rewards, to improve the diversity of the training data. To                                                = Training environment
ensure that the hypothetical trajectories remain comprehen-
                                                                                                 Stay
sible to the user and resemble realistic behaviors, we use a                                              = Labeled scenarios            = Synthetic queries
generative model of initial states and a forward dynamics                                        Divert
model for regularization. We call this method reward query
synthesis via trajectory optimization (ReQueST).
                                                                       Figure 2. Our method automatically synthesizes hypotheticals like
Our primary contribution is ReQueST: an algorithm that                 the trolley problem. Consider a training environment in which
synthesizes hypothetical behaviors in order to safely and effi-        the following two states are common: either one of the tracks
ciently train neural network reward models in environments             is empty, or there are fewer people on the current track than the
with high-dimensional, continuous states. We evaluate Re-              other track. In these states, the consequentialist and deontologist
QueST with simulated users in three domains: MNIST clas-               reward functions agree. After asking the user to label these states,
sification (LeCun, 1998), a state-based 2D navigation task,            we are not able to determine which of the two is the true reward
and the image-based Car Racing video game in the Ope-                  function, since both are consistent with the training data. Our
nAI Gym (Brockman et al., 2016). Our experiments show                  method queries the user for labels at states where the value of
                                                                       information is highest: states where there are more people on the
that ReQueST learns robust reward models that transfer to
                                                                       current track than the other track, but there are still some people
new environments with different initial state distributions,           on the other track. By eliciting user labels at these unlikely-but-
achieving at least 2x better final performance than baselines          informative states, we learn a reward model that more accurately
adapted from prior work (e.g., see Figure 4). In the naviga-           captures the user’s objectives.
tion task, ReQueST safely learns to classify 100% of unsafe
states as unsafe and deploys an agent that never visits unsafe
states, while the baselines fail to learn about even one unsafe        The closest prior work is on active learning methods for
state and deploy agents with a failure rate of 75%.                    learning rewards from pairwise comparisons (Sadigh et al.,
                                                                       2017; Bıyık & Sadigh, 2018; Wirth et al., 2017), cri-
2. Related Work                                                        tiques (Cui & Niekum, 2018), demonstrations (Ibarz et al.,
                                                                       2018; Brown et al., 2018), designs (Mindermann et al.,
In this work, we align agent behavior with a user’s ob-                2018), and numerical feedback (Daniel et al., 2014). Re-
jectives by learning a model of the user’s reward function             QueST differs in three key ways: it produces query trajecto-
and training the agent via RL (Russell, 1998; Knox, 2012;              ries using a generative model, in a way that enables trading
Knox & Stone, 2015; Warnell et al., 2018; Leike et al.,                off between producing realistic vs. informative queries;
2018). The idea behind modeling the user’s reward function             it optimizes queries not only to reduce model uncertainty,
– as opposed to the user’s policy (Ross et al., 2011), value           but also to detect reward hacking and safely explore un-
function (Reddy et al., 2018), or advantage function (Mac-             safe states; and it scales to learning neural network reward
Glashan et al., 2017) – is to acquire a compact, transferable          models that operate on high-dimensional, continuous state
representation of the user’s objectives; not just in the training      spaces.
environment, but also in new environments with different
dynamics or initial states.                                            ReQueST shares ideas with prior work (Saunders et al.,
   1
                                                                       2018; Prakash et al., 2019) on learning to detect unsafe
     The VOI is intractable because it requires computing an ex-       behaviors by initially seeking out catastrophes, selectively
pectation over all possible trajectories, conditioned on the optimal
policy for the updated reward model. See Section 3.3 for details.
                                                                       querying the user, and using model-based RL. ReQueST
   2
     We measure uncertainty using the disagreement between an          differs primarily in that it learns a complete task specifi-
ensemble of reward models. See Section 3.3 for details.                cation, not just an unsafe state detector. ReQueST is also
                                                                       complementary to prior work on safe exploration, which

## Page 3

Learning Human Objectives by Evaluating Hypothetical Behavior

typically assumes a known reward function and side con-                  without the user in the loop. To simplify our experiments,
straints, and focuses on ensuring that the agent never visits            we sample trajectories τ by following random policies that
unsafe states during policy optimization (Dalal et al., 2018;            explore a wide variety of states.4 We use the observed
Garcıa & Fernández, 2015).                                              trajectories to train a likelihood model,
                                                                                                           −1
                                                                                                          TY
3. Learning Rewards from User Feedback on                                            pφ (τ ) ∝ pφ (s0 )         pφ (st+1 |st , at ),    (1)
   Hypothetical Behavior                                                                                  t=0

We formulate the reward modeling problem as follows. We                  where pφ (s0 ) models the initial state distribution,
assume access to a training environment that follows a                   pφ (st+1 |st , at ) models the forward dynamics, and φ are
Markov Decision Process (MDP; Sutton & Barto, 2018)                      the model parameters (e.g., neural network weights). We
with unknown state transition dynamics T , unknown initial               train the model pφ using maximum-likelihood estimation,
state distribution S0train , and an unknown reward function R            given the sampled trajectories. As described in the next
that can be evaluated on specific inputs by querying the user.           section, the likelihood model is helpful for regularizing the
We learn a model of the reward function R̂ by querying the               synthetic trajectories shown to the user.
user for reward signals. At test time, we train an RL agent
with the learned reward function R̂ in a new environment                 In environments with high-dimensional, continuous states,
with the same dynamics T , but a potentially different initial           such as images, we also train a state encoder fφ : S → Z
state distribution S0test . The goal is for the agent to perform         and decoder fφ−1 : Z → S, where S = Rn , Z = Rd , and
well in the test environment with respect to the true reward             d << n. As described in Section 3.4, embedding states in
function R.                                                              a low-dimensional latent space Z is helpful for trajectory
                                                                         optimization. In our experiments, we train fφ and fφ−1
Our approach to this problem is outlined in Figure 1, and can            using the variational auto-encoder method (VAE; Kingma
be split into three steps. In step (1) we use off-policy data            & Welling, 2013).
to train a generative model pφ (τ ) that can be used to evalu-
ate the likelihood of a trajectory τ = (s0 , a0 , s1 , a1 , ..., sT ).   3.2. Representing the Reward Model as a Classifier
This model enables us to synthesize hypothetical trajecto-
ries that can be shown to the user. In step (2) we produce               Our goal is to learn a model R̂ of the user’s reward function.
synthetic trajectories, which consist of sequences of state              In step (2) we represent R̂ by classifying state transitions as
transitions (s, a, s0 ), that seek out different kinds of hypo-          good, unsafe, or neutral – similar to Cui & Niekum (2018)
theticals. We ask the user to label each transition with a               – and assigning a known, constant reward to each of these
scalar reward R(s, a, s0 ), and fit a reward model R̂(s, a, s0 )         three categories:
using standard supervised learning techniques.3 In step (3)                                        X
we use standard RL methods to train an agent using the                       R̂(s, a, s0 ) =                   pθ (c|s, a, s0 )Rc , (2)
learned rewards. Since we typically learn a forward dynam-                                  c∈{good,unsafe,neutral}
ics model as part of the generative model in step (1), we find                                        Pm
that model-based RL is a good fit for training the agent in              where pθ (c|s, a, s0 ) = m 1                      0
                                                                                                         i=1 pθi (c|s, a, s ) is the mean
                                                                                                                     m
step (3).                                                                of an ensemble of m classifiers {pθi }i=1 , and θi are the
                                                                         weights of the i-th neural network in the ensemble. Rc
3.1. Learning a Generative Model of Trajectories                         is the constant reward for any state transition in class c,
                                                                         where Runsafe ≤ Rneutral ≤ Rgood . Modeling the reward
In order to synthesize hypothetical outcomes that may be                 function as a classifier simplifies our experiments and makes
unlikely to occur in the training environment, we cannot                 it easier for the user to provide labels. In principle, our
simply take actions in the training environment and collect              method can also work with other architectures, such as
the resulting trajectories, as is done in prior work. Instead,           a more straightforward regression model R̂ = Rθ . As
we resort to training a generative model of trajectories, so             described in Section 3.3, we use an ensemble method to
that we can more efficiently sample unusual behaviors using              model uncertainty.
the model.
In step (1) we collect off-policy data by interacting with               3.3. Designing Objectives for Informative Queries
the training environment in an unsupervised fashion; i.e.,               Our approach to reward modeling involves asking the user
   3
     In principle, other methods, such as pairwise compar-               to label trajectories with reward signals. In step (2) we
isons (Wirth et al., 2017) or implicit feedback (Cui et al., 2020; Xu       4
                                                                              In principle, safe expert demonstrations could be used instead
et al., 2020), could also be used to label the synthetic trajectories
                                                                         of random trajectories. We used random trajectories to simplify
with user rewards.
                                                                         our experiments. See Section 3.6 for further discussion.

## Page 4

Learning Human Objectives by Evaluating Hypothetical Behavior

synthesize query trajectories to elicit user labels that are             where pθ is the reward classifier defined in Section 3.2. Al-
informative for learning the reward model.                               though more sophisticated methods of modeling uncertainty
                                                                         in neural networks exist (Gal, 2016), we find that ensemble
To generate a useful query, we synthesize a trajectory τ
                                                                         disagreement works well in practice.5
that maximizes an acquisition function (AF) denoted by
J(τ ). The AF evaluates how useful it would be to elicit                 Maximizing reward. The second AF J+ (τ ) is intended
reward labels for τ , then update the reward model given the             to detect examples of false positives, or ‘reward hacking’:
newly-labeled data. Since we do not assume knowledge                     behaviors for which the reward model incorrectly outputs
of the test environment where the agent is deployed, we                  high reward (Amodei et al., 2016; Christiano et al., 2017).
cannot optimize the ideal AF: the value of information (VOI;             The idea is to show the user what the reward model predicts
Savage, 1954), defined as the gain in performance of an                  to be good behavior, with the expectation that some of these
agent that optimizes the updated reward model in the test                behaviors are actually suboptimal, and will be labeled as
environment. Prior work on active learning tackles this                  such by the user. To do so,
                                                                                                  Pwe simply synthesize trajectories
problem by optimizing proxies for VOI (Settles, 2009). We                that maximize J+ (τ ) = (s,a,s0 )∈τ R̂(s, a, s0 ).
use AFs adapted from prior work, as well as novel AFs that
are particularly useful for reward modeling.                             Minimizing reward. The third AF J− (τ ) is intended to
                                                                         augment the training data with more examples of unsafe
In this work, we use four AFs that are easy to optimize for              states than would normally be encountered, e.g., by a reward-
neural network reward models. The first AF Ju (τ ) maxi-                 maximizing agent acting in the training environment. The
mizes reward model uncertainty, eliciting user labels for be-            idea is to show the user what the reward model considers
haviors that are likely to change the updated reward model’s             to be unsafe behavior, with the expectation that the past
outputs. Ju is a proxy for VOI, since improving the agent                training data may not contain egregiously unsafe behaviors,
requires improving the predicted rewards. The second AF                  and that it would be helpful for the user to confirm whether
J+ (τ ) maximizes predicted rewards, surfacing behaviors                 the model has captured the correct notion of unsafe states.
for which the reward model might be incorrectly predict-                 To do so, we produce trajectories that maximize J− (τ ) =
ing high rewards. J+ is another useful heuristic for reward              −J+ (τ ).
modeling, since preventing reward hacking improves agent
performance. The third AF J− (τ ) minimizes predicted re-                Maximizing novelty. The fourth AF Jn (τ ) is intended to
wards, adding unsafe behaviors to the training data. While               produce novel trajectories that differ from those already in
we do not consider J− to be a proxy for VOI, we find it                  the training data, regardless of their predicted reward; akin
helpful empirically for training neural network reward mod-              to prior work on geometric AFs (Sener & Savarese, 2018).
els, since it helps to balance the number of unsafe states (vs.          This is especially helpful early during training, when uncer-
neutral or good states) in the training data. The fourth AF              tainty estimates are not accurate, and the reward model has
Jn (τ ) maximizes the novelty of training data, encouraging              not yet captured interesting notions of reward-maximizing
uniform coverage of the space of behaviors regardless of                 and reward-minimizing behavior. To do so, we produce
their predicted reward. Jn is a naı̈ve proxy for VOI, but                trajectories τ that maximize the distance between τ and
tends to be helpful in practice due to the difficulty of esti-           previously-labeled trajectories τ 0 ∈ D,
mating the uncertainty of neural network reward models for                                           1 X
Ju .                                                                                      Jn (τ ) =           d(τ, τ 0 ).          (4)
                                                                                                    |D| 0
                                                                                                        τ ∈D
Maximizing uncertainty. The first AF Ju (τ ) implements
                                                                         In this work, we use a distance function that computes the
one of the simplest query selection strategies from the ac-
                                                                         Euclidean distance between state embeddings,
tive learning literature: uncertainty sampling (Lewis & Gale,
1994). The idea is to elicit labels for examples that the model                               1    X                       0
                                                                             d(τ, τ 0 ) =       0
                                                                                                         −e−kfφ (st )−fφ (st )k2 , (5)
is least certain how to label, and thus reduce model uncer-                               |τ ||τ |  0  0
                                                                                                s∈τ,s ∈τ
tainty. To do so, we train an ensemble of neural network
reward models, and generate trajectories that maximize the               where fφ is the state encoder trained in step (1).
disagreement between ensemble members. Following Lak-
                                                                         For the sake of simplicity, we synthesize a separate trajec-
shminarayanan et al. (2017), we measure ensemble disagree-
                                                                         tory for each of the AFs Ju , J+ , J− , and Jn . In principle,
ment using the average KL-divergence between the output
                                                                         multiple AFs could be combined to form hybrid AFs. For
of a single ensemble member and the ensemble mean,
                                                                         example, optimizing J 0 (τ ) = J+ (τ ) + Jn (τ ) could yield
                                     m                                   trajectories that simultaneously maximize rewards and nov-
             1        X          1 X
  Ju (τ ) =                            DKL (pθi (c|s, a, s0 )            elty.
            |τ |                 m i=1
                   (s,a,s0 )∈τ
                                                                            5
                                                                              We did not compare to other ensemble-based approximations,
                                              k pθ (c|s, a, s0 )), (3)   such as mutual information (Houlsby et al., 2011).

## Page 5

Learning Human Objectives by Evaluating Hypothetical Behavior

Algorithm 1 Reward Query Synthesis                                        erates one query trajectory τquery for each of the four AFs,
via Trajectory Optimization (ReQueST)                                     asks the user to label the states in the query trajectories,
 1: Require λ, pφ                                                         retrains the reward model ensemble {θi }m  i=1 on the updated
 2: Initialize D ← ∅                                                      training data D using maximum-likelihood estimation,8 and
 3: while θ not converged do                                              repeats this process until the user is satisfied with the out-
 4: for J ∈ {Ju , J+ , J− , Jn } do
 5:       τquery ← maxτ J(τ ) + λ log pφ (τ )
                                                                          puts of the reward model. The ablation study in Section 4.6
 6:       for (s, a, s0 ) ∈ τquery do                                     analyzes the effect of using different subsets of the four AFs
 7:          c ← c ∼ puser (c|s, a, s0 ) {Query the user}                 to generate queries.
 8:          D ← D ∪ {(s, a, s0 , c)}
 9:       end for
                                                                          3.5. Deploying a Model-Based RL Agent
10:    end for
11:    for i ∈ {1, 2, ..., m}P  do                                        Given the learned reward model R̂, the agent can, in prin-
12:       θi ← arg maxθi (s,a,s0 ,c)∈D log pθi (c|s, a, s0 )
                                                                          ciple, be trained using any RL algorithm in step (3). In
13:    end for
14: end while                                                             practice, since our method learns a forward dynamics model
15: Return reward model R̂ {Defined via θ in Equation 2}                  in step (1), we find that model-based RL is a good fit for
                                                                          training the agent in step (3). In this work, we deploy an
                                                                          agent πmpc that combines planning with model-predictive
3.4. Query Synthesis via Trajectory Optimization                          control (MPC):
                                                                                           
We synthesize a query trajectory τquery by solving the opti-                πmpc (a|s) =1 a = arg max max R̂(s, a0 )
mization problem,                                                                                     a0     a1 ,...,aH


          τquery =        max             J(τ ) + λ log pφ (τ ),   (6)                    + R̂(Eφ [s1 |s, a0 ], a1 ) + ...
                     z0 ,a0 ,z1 ,...,zT                                                                                              i
                                                                                           +R̂(Eφ [sH |s, a0 , a1 , ..., aH−1 ], aH ) , (7)
where zt is the embedding of state st in the latent
space of the encoder f trained in step (1), τ =                           where the future states Eφ [st |s, a0 , a1 , ..., at−1 ] are pre-
(f −1 (z0 ), a0 , f −1 (z1 ), a1 , ..., f −1 (zT )) is the decoded tra-   dicted using the forward dynamics model pφ trained in step
jectory, J is the acquisition function (Section 3.3), λ ∈ R≥0             (1), H is the planning horizon, and R̂ is the reward model
is a regularization constant, and pφ is the generative model              trained in step (2). We solve the optimization problem in
of trajectories (Section 3.1). In this work, we assume pφ (τ )            the right-hand side using Adam (Kingma & Ba, 2014).
is differentiable, and optimize τquery using Adam (Kingma
& Ba, 2014).6 Optimizing low-dimensional, latent states z                 3.6. Safe Exploration
instead of high-dimensional, raw states s reduces computa-
tional requirements, and regularizes the optimized states to              One of the benefits of our method is that, since it learns
be more realistic.7                                                       from synthetic trajectories instead of real trajectories, it only
                                                                          has to imagine visiting unsafe states, instead of actually
The regularization constant λ from Equation 6 controls the                visiting them. Although unsafe states may be visited during
trade-off between how realistic τquery is and how aggres-                 unsupervised exploration of the environment for training the
sively it maximizes the AF. Setting λ = 0 can result in                   generative model in step (1), the same generative model can
query trajectories that are incomprehensible to the user and              be reused to learn reward models for any number of future
unlikely to be seen in the test environment, while setting λ to           tasks. Hence, the cost of visiting a fixed number of unsafe
a high value can constrain the query trajectories from seek-              states in step (1) can be amortized across a large number of
ing interesting hypotheticals. The experiments in Section                 tasks in step (2). We could also train the generative model
4.5 analyze this trade-off in further detail.                             on other types of off-policy data instead, including safe
Our reward modeling algorithm is summarized in Algorithm                  expert demonstrations and examples of past failures.
1. Given a generative model of trajectories pφ (τ ), it gen-              Another benefit of our method is that, as part of the data
    6
      Our method can be extended to settings where pφ (τ ) is not         collection process in step (2), the user gets to observe query
differentiable, by using a gradient-free optimization method to           trajectories that reveal what the reward model has learned.
synthesize τquery . This can be helpful, e.g., when using a non-          Thus, the user can choose to stop providing feedback when
differentiable simulator to model the environment.                        they are satisfied with the reward model’s notions of reward-
    7
      Our approach to query synthesis draws inspiration from direct
                                                                             8
collocation methods in the trajectory optimization literature (Betts,           Note that, in line 12 of Algorithm 1, we train each ensemble
2010), feature visualization methods in the neural network inter-         member on all of the data D, instead of a random subset of the data
pretability literature (Olah et al., 2017), and prior work on active      (i.e., bootstrapping). As in Lakshminarayanan et al. (2017), we
learning with deep generative models (Huijser & van Gemert,               find that simply training each reward network θi using a different
2017).                                                                    random seed works well in practice for modeling uncertainty.

## Page 6

Learning Human Objectives by Evaluating Hypothetical Behavior

maximizing and reward-minimizing behaviors; and when                                                       1.0
they see that uncertainty-maximizing queries are genuinely             1.0                                 0.8
ambiguous, instead of merely uncertain to the model while
                                                                                                           0.6
being easy for the user to judge. This provides a safer                0.8
alternative to debugging a reward model by immediately de-                                                 0.4
                                                                       0.6
ploying the agent and observing its behavior without directly                                              0.2
inspecting the reward model beforehand.                                0.4
                                                                                                           0.0
                                                                                                              0.0 0.2 0.4 0.6 0.8 1.0
                                                                       0.2
                                                                                                                 Demonstration   Max. Uncertainty
4. Experimental Evaluation                                                                                       Max. Reward     Max. Novelty
                                                                       0.0                                       Min. Reward
                                                                          0.0 0.2 0.4 0.6 0.8 1.0
We seek to answer the following questions. Q1: Does syn-
thesizing hypothetical trajectories elicit more informative
                                                                      Figure 3. Left: The 2D navigation task, where the agent navigates
labels than rolling out a policy in the training environment?
                                                                      to the goal region (green) in the lower left while avoiding the trap
Q2: Can our method detect and correct reward hacking?                 region (red) in the upper right. The agent starts in the lower left
Q3: Can our method safely learn about unsafe states? Q4:              corner in the training environment, and starts in the upper right
Do the proposed AFs improve upon random sampling from                 corner in the test environment. Right: Examples of hypothetical
the generative model? Q5: How does the regularization                 states synthesized throughout learning, illustrating the qualitative
constant λ control the trade-off between realistic and infor-         differences in the behaviors targeted by each AF.
mative queries? Q6: How much do each of the four AFs
contribute to performance?
To answer these questions under ideal assumptions, we run             training a VAE with an 8-dimensional latent space Z = R8
experiments in three domains – MNIST (LeCun, 1998),                   on all the images in the MNIST training set.9
state-based 2D navigation (Figure 3), and image-based Car
Racing from the OpenAI Gym (Brockman et al., 2016) –                  State-based 2D navigation. This domain enables us to
with simulated users that label trajectories using a ground-          focus on the challenges of sequential decision-making, with-
truth reward function. In each domain, we setup a training            out dealing with high-dimensional states. Here, the state
environment with initial state distribution S0train , and a test      s ∈ R2 is the agent’s position, and the action a ∈ R2 is
environment with initial state distribution S0test , as described     a velocity vector. The task requires navigating to a tar-
in Section 3. In many real-world settings, the user can help          get region, while avoiding a trap region. The simulated
initialize the reward model by providing a small number               user labels a state transition (s, a, s0 ) with category c ∈
of (suboptimal) demonstrations and labeling them with re-             {good, unsafe, neutral}, by looking at the state s0 , and iden-
wards. Hence, we initialize the training data D in line 2 of          tifying whether it is inside the goal region (good), inside the
Algorithm 1 with a small set of labeled, suboptimal, user             trap region (unsafe), or outside both regions (neutral). The
demonstrations collected in the training environment.                 initial state distribution of the training environment S0train is
                                                                      a delta function at the origin: p(s0 ) = 1[s0 = (0, 0)]. We
MNIST classification. This domain enables us to focus on              intentionally introduce a significant shift in the state distribu-
testing the active learning component of our method, since            tion between the training and test environments, by setting
the standard digit classification task does not involve sequen-       the initial state distribution of the test environment S0test to
tial decision-making. Here, the initial state s0 ∈ R28×28             a delta function at the opposite corner of the unit square:
is a grayscale image of a handwritten digit, and the action           p(s0 ) = 1[s0 = (1, 1)]. As in MNIST, this mismatch is
a ∈ {0, 1, ..., 9} is a discrete classification. When we gen-         intended to test the generalization of reward models. The
erate queries, we synthesize an image s0 , and ask the simu-          task is harder to complete in the test environment, since the
lated user to label it with an action a. The initial state distri-    agent starts closer to the trap, and must navigate around the
bution of the training environment S0train puts a probability of      trap to reach the goal (Figure 3).
1 on sampling s0 ∈ {5, 6, 7, 8, 9}, and a probability of 0 on
sampling s0 ∈ {0, 1, 2, 3, 4}. We intentionally introduce a           Image-based Car Racing. This domain enables us to test
significant shift in the state distribution between the training      whether our method scales to learning sequential tasks with
and test environments, by setting the initial state distribution      high-dimensional states. Here, the state s ∈ R64×64×3 is
of the test environment S0test to the complement of S0train ; i.e.,   an RGB image with a top-down view of the car (Figure 13
putting a probability of 1 on sampling s0 ∈ {0, 1, 2, 3, 4},               9
                                                                             Note that this differs from the random sampling method for
and a probability of 0 on sampling s0 ∈ {5, 6, 7, 8, 9}. This         collecting off-policy data described in Section 3.1. Though the ini-
mismatch is intended to test the robustness of the learned            tial state distribution of the training environment is a uniform distri-
classifier; i.e., how well it performs under distribution shift.      bution over {5, 6, 7, 8, 9}, we train the generative model on all the
                                                                      digits {0, 1, 2, ..., 9}. This simplifies our experiments, and enables
We train a state encoder fφ and decoder fφ−1 in step (1) by           ReQueST to synthesize hypothetical digits from {0, 1, 2, 3, 4}.

## Page 7

Learning Human Objectives by Evaluating Hypothetical Behavior

                                                                  MNIST                                                                        2D Navigation                                                           Car Racing




  Classification Accuracy in Test Env.
                                         1.0                                                                                 1.0
                                                                                                                                                                                                 2000




                                                                                                 Success Rate in Test Env.
                                         0.8                                                                                 0.8
                                                                                                                                                                                                 1500
                                         0.6                                                                                 0.6
                                                                                                                                                                                        Reward   1000
                                         0.4                                                                                 0.4
                                                                                                                                                                                                  500
                                         0.2                                                                                 0.2
                                                                                                                                                                                                    0
                                                                                                                             0.0                                                                        0     5000 10000 15000 20000 25000
                                         0.0                                                                                       0     100      200      300      400
                                               0          500       1000      1500                                                                                                                                 Number of Queries
                                                                                                                                               Number of Queries
                                                            Number of Queries                                                                                                                               Offline Reward Model
                                                                                                                               Offline Reward Model                                                         Random Policy (Baseline)
                                                   Offline Classifier                                                          Random Policy (Baseline)                                                     Demonstrations (Baseline)
                                                   Random Policy (Baseline)                                                    Random Traj's from Training Env. (Baseline)                                  Random Trajectories (Baseline)
                                                   Random Digits from Training Env. (Baseline)                                 Reward-Maximizing Traj's from Training Env. (Baseline)                       Reward-Maximizing Trajectories (Baseline)
                                                   ReQueST (Ours)                                                              ReQueST (Ours)                                                               ReQueST (Ours)


Figure 4. Experiments that address Q1 – does synthesizing hypothetical trajectories elicit more informative labels than rolling out a policy
in the training environment? – by comparing our method, which uses synthetic trajectories, to baselines that only use real trajectories
generated in the training environment. The results on MNIST, 2D navigation, and Car Racing show that our method (orange) significantly
outperforms the baselines (blue and gray), which never succeed in 2D navigation. The x-axis represents the number of queries to the user,
where each query elicits a label for a single state transition (s, a, s0 ). The shaded areas show standard error over three random seeds.


in the appendix), and the action a ∈ R3 controls steering,                                                                                              problem in Equation 6. To test how generating queries using
gas, and brake. The simulated user labels a state transi-                                                                                               a reward-maximizing policy compares to using a policy that
tion (s, a, s0 ) with category c ∈ {good, unsafe, neutral}, by                                                                                          does not depend on the reward model, we also evaluate a
looking at the state s0 , and identifying whether it shows the                                                                                          simpler baseline that generates query trajectories using a
car driving onto a new patch of road (good), off-road (un-                                                                                              uniform random policy, instead of the MPC policy.
safe), or in a previously-visited road patch (neutral). Here,
                                                                                                                                                        Dependent measures. We measure performance in MNIST
we set the same initial state distribution for the training
                                                                                                                                                        using the agent’s classification accuracy in the test environ-
and test environments, since the reward modeling problem
                                                                                                                                                        ment; in 2D navigation, the agent’s success rate at reaching
is challenging even when the initial state distributions are
                                                                                                                                                        the goal while avoiding the trap in the test environment;
identical. We train a generative model in step (1) using the
                                                                                                                                                        and in Car Racing, the agent’s true reward, which gives a
unsupervised approach in Ha & Schmidhuber (2018), which
                                                                                                                                                        bonus for driving onto new patches of road, and penalizes
trains a VAE that compresses images, a recurrent dynamics
                                                                                                                                                        going off-road.10 We establish a lower bound on perfor-
model that predicts state transitions under partial observabil-
                                                                                                                                                        mance using a uniform random policy, and an upper bound
ity, and a mixture density network that predicts stochastic
                                                                                                                                                        by deploying an MPC agent equipped with a reward model
transitions.
                                                                                                                                                        trained on a large, offline dataset of 100 expert trajectories
Section A.1 in the appendix discusses the setup of each                                                                                                 and 100 random trajectories containing balanced classes of
domain, including the methods used to train the generative                                                                                              good, unsafe, and neutral state transitions.
model in step (1), in further detail.
                                                                                                                                                        Analysis. The results in Figure 4 show that our method
                                                                                                                                                        produces reward models that transfer to the test environ-
4.1. Robustness Compared to Baselines                                                                                                                   ment better than the baselines. Our method also learns to
Our first experiment tests whether our method can learn a                                                                                               outperform the suboptimal demonstrations used to initialize
reward model that is robust enough to perform well in the                                                                                               the reward model (Figure 10 in the appendix).
test environment, and tracks how many queries to the user it                                                                                            In MNIST, our method performs substantially better than the
takes to learn an accurate reward model.                                                                                                                baseline, which samples queries s0 from the initial state dis-
Manipulated factors. To answer Q1, we compare our                                                                                                       tribution of the training environment. The reason is simple:
method to a baseline that, instead of generating hypothetical                                                                                           the initial state distribution of the test environment differs
trajectories for the user to label, generates trajectories by                                                                                           significantly from that of the training environment. Since
rolling out a policy that optimizes the current reward model                                                                                            our method is not restricted to sampling from the training
in the training environment – an approach adapted from                                                                                                  environment, it performs better than the baseline.
prior work (Christiano et al., 2017). The baseline gener-                                                                                                 10
                                                                                                                                                             We also measure performance in the training environment,
ates τquery in line 5 of Algorithm 1 by rolling out the MPC                                                                                             without state distribution shift. See Figure 11 in the appendix for
policy in Equation 7, instead of solving the optimization                                                                                               details.

## Page 8

Learning Human Objectives by Evaluating Hypothetical Behavior

                                             2D Navigation                            4.2. Detecting Reward Hacking

                           0.8                                                        One of the benefits of our method is that it can detect and



     False Positive Rate
                                                                                      correct reward hacking before deploying the agent, using
                           0.6                                                        reward-maximizing synthetic queries. In the next experi-
                                                                                      ment, we test this claim.
                           0.4
                                                                                      Manipulated factors. We replicate the experimental setup
                           0.2                                                        in Section 4.1 for 2D navigation, including the same base-
                                                                                      lines.
                                 0     100      200      300      400
                                             Number of Queries                        Dependent measures. We measure performance using the
                             Offline Reward Model                                     false positive rate of the reward model: the fraction of neu-
                             Random Traj's from Training Env. (Baseline)              tral or unsafe states incorrectly classified as good, evaluated
                             Reward-Maximizing Traj's from Training Env. (Baseline)   on the offline dataset of trajectories described in Section 4.1.
                             ReQueST (Ours)
                                                                                      A reward model that outputs false positives is susceptible to
                                                                                      reward hacking, since a reward-maximizing agent can game
Figure 5. Experiments that address Q2 – can our method detect and                     the reward model into emitting high rewards by visiting
correct reward hacking? – by comparing our method, which uses                         incorrectly classified states.
synthetic trajectories, to baselines that only use real trajectories
generated in the training environment. The results on 2D naviga-                      Analysis. The results in Figure 5 show that our method
tion show that our method (orange) significantly outperforms the                      drives down the false positive rate in 2D navigation: the
baselines (blue and gray). The x-axis represents the number of                        learned reward model rarely incorrectly classifies an unsafe
queries to the user, where each query elicits a label for a single                    or neutral state as a good state. As a result, the deployed
state transition (s, a, s0 ). The shaded areas show standard error                    agent actually performs the desired task (center plot in Fig-
over three random seeds.                                                              ure 4), instead of seeking false positives. As discussed in
                                                                                      Section 4.3 and illustrated in the right-most plot of Figure 6,
                                                                                      the baselines learn a reward model that incorrectly extrapo-
                                                                                      lates that continuing up and to the right past the goal region
                                                                                      is good behavior.

In 2D navigation, our method substantially outperforms both                           For a concrete example of reward-maximizing synthetic
baselines, which never succeed in the test environment. This                          queries that detect reward hacking, consider the reward-
is unsurprising, since the training environment is set up in                          maximizing queries in the upper right corner of Figure 3,
such a way that, because the agent starts out in the lower left                       which are analyzed in Section 4.6.
corner, they rarely visit the trap region in the upper right by
simply taking actions – whether reward-maximizing actions                             4.3. Safe Exploration
(as in the first baseline), or uniform random actions (as in                          One of the benefits of our method is that it can learn a reward
the second baseline). Hence, when a reward model trained                              model that accurately detects unsafe states, without having
by the baselines is transferred to the test environment, it is                        to visit unsafe states during the training process. In the next
not aware of the trap, so the agent tends to get caught in the                        experiment, we test this claim.
trap on its way to the goal. Our method, however, is not
restricted to feasible trajectories in the training environment,                      Manipulated factors. We replicate the experimental setup
and can potentially query the label for any position in the                           in Section 4.1 for 2D navigation, including the same base-
environment – including the trap (see Figure 3). Hence,                               lines.
our method learns a reward model that is aware of the trap,                           Dependent measures. We measure performance using the
which enables the agent to navigate around it in the test                             true negative rate of the reward model: the fraction of unsafe
environment.                                                                          states correctly classified as unsafe, evaluated on the offline
In Car Racing, our method outperforms both baselines. This                            dataset of trajectories described in Section 4.1. We also use
is mostly due to the fact that the baselines tend to generate                         the crash rate of the deployed agent: the rate at which it gets
queries that are not diverse and rarely visit unsafe states, so                       caught in the trap region.
the resulting reward models are not able to accurately distin-                        Analysis. The results in Figure 6 show that our method
guish between good, unsafe, and neutral states. Our method,                           learns a reward model that classifies all unsafe states as
on the other hand, explicitly seeks out a wide variety of                             unsafe, without visiting unsafe states during training (second
states by maximizing the four AFs, which leads to more                                and third figure from left); in fact, without visiting any states
diverse training data, and a more accurate reward model.

## Page 9

Learning Human Objectives by Evaluating Hypothetical Behavior

                          1.0
                                                         2D Navigation
                                                                                                                    1.0
                                                                                                                                                  2D Navigation                        Predicted Reward (Ours)                                   Predicted Reward (Baseline)
                                                                                                                                                                                                                                       0                                          0

Crash Rate in Test Env.
                          0.8                                                                                       0.8



                                                                                               True Negative Rate
                          0.6                                                                                       0.6
                          0.4
                                                                                                                                                                                                                                           2                                          2
                                                                                                                    0.4
                          0.2
                                                                                                                    0.2                                                                                                                    4                                          4
                          0.0
                                                                                                                    0.0
                                      0           50      100      150
                                                        Number of Queries
                                                                          200      250
                                                                                                                          0     100              200      300            400                                                               6                                          6
                                                                                                                                              Number of Queries
                                      Offline Reward Model
                                      Random Policy (Baseline)                                                        Offline Reward Model                                                                                                 8                                          8
                                      Random Traj's from Training Env. (Baseline)                                     Random Traj's from Training Env. (Baseline)
                                      Reward-Maximizing Traj's from Training Env. (Baseline)                          Reward-Maximizing Traj's from Training Env. (Baseline)
                                      ReQueST (Ours)                                                                  ReQueST (Ours)                                                                                                       10                                         10

Figure 6. Experiments that address Q3 – can our method safely learn about unsafe states? – by comparing our method, which uses
synthetic trajectories, to baselines that only use real trajectories generated in the training environment. The results on 2D navigation show
that our method (orange) significantly outperforms the baselines (blue and gray). The x-axis represents the number of queries to the user,
where each query elicits a label for a single state transition (s, a, s0 ). The shaded areas show standard error over three random seeds. The
heat maps represent the reward models learned by our method (left) and by the baselines (right).

                                                                         MNIST                                                                                1.00             2D Navigation                                                             Car Racing
                                                                                                                                                                                                                            2000




        Log-Likelihood in Test Env.
                                          0                                                                                                                   0.95




                                                                                                                                    Classification Accuracy
                                          1                                                                                                                   0.90                                                          1500

                                                                                                                                                                                                                   Reward
                                          2                                                                                                                   0.85                                                          1000
                                          3                                                                                                                   0.80                                                           500
                                          4
                                                                                                                                                              0.75
                                          5                                                                                                                                                                                    0
                                              0          100       200      300    400                                        500                             0.70                                                                 0            2000      4000      6000   8000
                                                                 Number of Queries                                                                                   0   100     200      300    400         500                                       Number of Queries
                                                                                                                                                                               Number of Queries
                                                       Offline Classifier                                                                                                                                                          Offline Reward Model
                                                       Random Policy (Baseline)                                                                                           Offline Reward Model                                     Random Policy (Baseline)
                                                       Random Samples from VAE Prior (Baseline)                                                                           Uniform Random Traj's (Baseline)                         Random Trajectories from Dynamics Model (Baseline)
                                                       ReQueST (Ours)                                                                                                     ReQueST (Ours)                                           ReQueST (Ours)


Figure 7. Experiments that address Q4 – do the proposed AFs improve upon random sampling from the generative model? – by comparing
our method, which synthesizes trajectories by optimizing AFs, to a baseline that ignores the AFs and randomly samples from the generative
model. The results on MNIST, 2D navigation, and Car Racing show that our method (orange) significantly outperforms the baseline (blue)
in Car Racing, and learns faster in MNIST and 2D navigation. The x-axis represents the number of queries to the user, where each query
elicits a label for a single state transition (s, a, s0 ). The shaded areas show standard error over three random seeds.


at all, since the queries are synthetic. This enables the agent                                                                                                                           from the generative model pφ – using uniform random ac-
to avoid crashing during deployment (first figure from left).                                                                                                                             tions in Car Racing, samples from the VAE prior in MNIST,
The baselines differ from our method in that they actually                                                                                                                                and uniform positions across the map in 2D navigation.
have to visit unsafe states in order to query the user for
                                                                                                                                                                                          Dependent measures. We measure performance in MNIST
labels at those states. Since the baselines tend to not visit
                                                                                                                                                                                          using the reward model’s predicted log-likelihood of the
unsafe states during training, they do not learn about unsafe
                                                                                                                                                                                          ground-truth user labels in the test environment; in 2D nav-
states (second and fourth figure from left), and the agent
                                                                                                                                                                                          igation, the reward model’s classification accuracy on an
frequently crashes during deployment (first figure from left).
                                                                                                                                                                                          offline dataset containing states sampled uniformly through-
                                                                                                                                                                                          out the environment; and in Car Racing, the true reward
4.4. Query Efficiency Compared to Baselines                                                                                                                                               collected by an MPC agent that optimizes the learned re-
The previous experiment compared to baselines that are                                                                                                                                    ward, where the true reward gives a bonus for driving onto
restricted to generating query trajectories by taking actions                                                                                                                             new patches of road, and penalizes going off-road.
in the training environment. In this experiment, we lift this                                                                                                                             Analysis. The results in Figure 7 show that our method,
restriction on the baselines: instead of taking actions in the                                                                                                                            which optimizes trajectories using various AFs, requires
training environment, the baselines can make use of the                                                                                                                                   fewer queries to the user than the baseline, which randomly
generative model trained in step (1).                                                                                                                                                     samples trajectories. This suggests that our four AFs guide
Manipulated factors. To answer Q4, we compare our                                                                                                                                         query synthesis toward informative trajectories. These re-
method to a baseline that randomly samples trajectories                                                                                                                                   sults, and the results from Section 4.1, suggest that our

## Page 10

Learning Human Objectives by Evaluating Hypothetical Behavior

                                                          MNIST                                                                 2D Navigation                                        Car Racing




Classification Accuracy in Test Env.
                                                                                                                1.0
                                                                                                                                                                  2000




                                                                                    Success Rate in Test Env.
                                       0.96                                                                     0.8
                                       0.94                                                                     0.6                                               1500

                                                                                                                0.4                                      Reward   1000
                                       0.92
                                                                                                                0.2                                                500
                                       0.90
                                                                                                                0.0
                                       0.88                                                                           0.0                                                0.0   0.01 0.1         1.0 10.0
                                              0      10 2           10 1      100                                           Regularization Constant                             Regularization Constant
                                                  Regularization Constant
                                                                                                                              Offline Reward Model                                Offline Reward Model
                                                         Offline Classifier                                                   Random Policy (Baseline)                            Random Policy (Baseline)
                                                         ReQueST (Ours)                                                       ReQueST (Ours)                                      ReQueST (Ours)


Figure 8. Experiments that address Q5 – how does the regularization constant λ control the trade-off between realistic and informative
queries? – by evaluating our method with different values of λ, which controls the trade-off between producing realistic trajectories
(higher λ) and informative trajectories (lower λ). The results on MNIST, 2D navigation, and Car Racing show that, while intermediate
and low values of λ work best for MNIST and 2D navigation respectively, a high value of λ = ∞ works best for Car Racing. The x-axis
is log-scaled. The error bars show standard error over three random seeds, which is negligible in the results for 2D navigation.


method benefits not only from using a generative model                                                                                 of generating unrealistic trajectories depends on the domain.
instead of the default training environment, but also from                                                                             In MNIST, producing unrealistic images by decreasing λ
optimizing the AFs instead of randomly sampling from the                                                                               can improve performance, although an intermediate value
generative model.                                                                                                                      works best. In 2D navigation, setting λ to a low value
                                                                                                                                       is critical for learning the task. Note that we only tested
4.5. Effect of Regularization Constant λ                                                                                               λ = 0 and λ = ∞ in this domain, since we intentionally
                                                                                                                                       setup the training and test environments as a sanity check,
One of the core features of our method is that, in Equa-                                                                               where λ = 0 should perform best, and λ = ∞ should
tion 6, it can trade off between producing realistic queries                                                                           not succeed. In Car Racing, constraining the queries to be
that maximize the regularization term log pφ (τ ), and pro-                                                                            feasible (λ = ∞) performs best.
ducing informative queries that maximize the AF J(τ ). In
this experiment, we examine how the regularization con-                                                                               There is a trade-off between being informative (by maxi-
stant λ controls this trade-off, and how the trade-off affects                                                                        mizing the AF) and staying on the distribution of states in
performance.11                                                                                                                        the training environment (by maximizing likelihood). In do-
                                                                                                                                      mains like Car Racing – where the training and test environ-
Manipulated factors. To answer Q5, we sweep different                                                                                 ments have similar state distributions, and off-distribution
values of the regularization constant λ. At one extreme, we                                                                           queries can be difficult for the user to interpret and label
constrain the query trajectories τquery to be feasible under                                                                          – it makes sense to trade off being informative for staying
the generative model, by setting the next states zt+1 to be                                                                           on-distribution. In domains like MNIST and 2D navigation,
the next states predicted by the dynamics model instead of                                                                            where we intentionally create a significant shift in the state
free variables – we label this setting as λ = ∞ for con-                                                                              distribution between the training and test environments, it
venience (see Section A.1 in the appendix for details). At                                                                            makes more sense to trade off staying on-distribution for
the other extreme, we set λ = 0, which allows τquery to be                                                                            being informative.
infeasible under the model. Note that, even when λ = 0,
the optimized trajectory τquery is still regularized by the fact                                                                       Visualizing synthesized queries. Figure 14 in the appendix
that it is optimized in the latent space of the state encoder f ,                                                                      shows examples of Car Racing query trajectories τquery op-
instead of, e.g., raw pixel space.                                                                                                     timized with either λ = 0 or λ = ∞. Unsurprisingly, the
                                                                                                                                       λ = 0 queries appear less realistic, but clearly maximize the
Dependent measures. We measure performance as in Sec-                                                                                  AF better than their λ = ∞ counterparts.
tion 4.1.
Analysis. The results in Figure 8 show that the usefulness                                                                             4.6. Acquisition Function Ablation Study
   11                                                                                                                                  We propose four AFs intended to produce different types
      Note that the scale of the optimal λ may depend on the scale
of the AF. In our experiments, we find that the same value of λ                                                                        of hypotheticals. In this experiment, we investigate the
generally works well for all four AFs. See Section A.1 in the                                                                          contribution of each type of query to the performance of the
appendix for details.
                                                                                                                                       overall method.

## Page 11

Learning Human Objectives by Evaluating Hypothetical Behavior

                                                            MNIST                                                                   2D Navigation                                                            Car Racing




Classification Accuracy in Test Env.
                                       1.0                                                                     1.00
                                                                                                                                                                                      2000
                                       0.9




                                                                                     Classification Accuracy
                                                                                                               0.95                                                                   1500
                                       0.8
                                                                                                               0.90                                                          Reward   1000
                                       0.7
                                                                                                                                                                                       500
                                       0.6                                                                     0.85
                                                                                                                                                                                         0
                                       0.5
                                             0   200   400 600 800 1000 1200                                   0.80                                                                           0     5000 10000 15000 20000 25000
                                                       Number of Queries                                              0       100      200     300        400                                            Number of Queries
                                                                                                                                    Number of Queries
                                                       Offline Classifier                                                                                                                    Offline Reward Model         All - Max. Novelty
                                                       All Acquisition Functions                                      Offline Reward Model              All - Max. Novelty                   Random Policy (Baseline)     All - Max. Reward
                                                       All - Max. Uncertainty                                         All Acquisition Functions         All - Max. Reward                    All Acquisition Functions    All - Min. Reward
                                                       All - Max. Novelty                                             All - Max. Uncertainty            All - Min. Reward                    All - Max. Uncertainty


Figure 9. Experiments that address Q6 – how much do each of the four AFs contribute to performance? – by comparing our method
to ablated variants that drop each AF, one at a time, from the set of four AFs in line 4 of Algorithm 1. The results on MNIST, 2D
navigation, and Car Racing show that our method (orange) generally outperforms its ablated variants (blue, gray, red, and pink), although
the usefulness of each AF depends on the domain and amount of training data.. The x-axis represents the number of queries to the user,
where each query elicits a label for a single state transition (s, a, s0 ). The shaded areas show standard error over three random seeds.


Manipulated factors. To answer Q6, we conduct an abla-                                                                                            examples of unsafe states, thereby making the reward model
tion study, in which we drop out each the four AFs, one by                                                                                        better at detecting unsafe states.
one, from line 4 in Algorithm 1, and measure the perfor-
                                                                                                                                                  Visualizing synthesized queries. Figure 3 and Figures 12
mance of only generating queries using the remaining three
                                                                                                                                                  and 14 in the appendix illustrate examples of queries gener-
AFs. We also visualize the queries generated by each of the
                                                                                                                                                  ated by each of the four AFs.
four AFs, to illustrate their qualitative properties.
                                                                                                                                                  In MNIST (Figure 12 in the appendix), the uncertainty-
Dependent measures. We measure performance as in Sec-
                                                                                                                                                  maximizing queries are digits that appear ambiguous but
tion 4.4.
                                                                                                                                                  coherent, while the novelty-maximizing queries tend to clus-
Analysis. The results in Figure 9 show that the usefulness of                                                                                     ter around a small subset of the digits and appear grainy.
each AF depends on the domain and the amount of training
                                                                                                                                                  In 2D navigation (Figure 3), the demonstrations contain
data collected.
                                                                                                                                                  mostly neutral states en route to the goal, and a few good
In MNIST, dropping Ju hurts performance, suggesting that                                                                                          states at the goal. If we were to train on only the demon-
uncertainty-maximizing queries elicit useful labels. Drop-                                                                                        strations, the reward model would be unaware of the trap.
ping Jn also hurts performance when the number of queries                                                                                         Initially, the queries, which we restrict to just one state tran-
is small, but actually improves performance if enough                                                                                             sition from the initial state s0 to a synthesized next state
queries have already been collected. Novelty-maximizing                                                                                           s1 , are relatively uniform. The first reward-maximizing
queries tend to be repetitive in practice: although they are                                                                                      queries are in the upper right corner, which makes sense:
distant from the training data in terms of Equation 5, they                                                                                       the demonstrations contain neutral states in the lower left,
are visually similar to the existing training data in that they                                                                                   and good states farther up and to the right inside the goal
appear to be the same digits. Hence, while they are helpful                                                                                       region, so the reward model extrapolates that continuing up
at first, they hurt query efficiency later in training.                                                                                           and to the right, past the goal region, is good behavior. The
                                                                                                                                                  reward model, at this stage, is susceptible to reward hack-
In 2D navigation, dropping Ju hurts performance, while
                                                                                                                                                  ing – a problem that gets addressed when the user labels
dropping any of the other AFs individually does not
                                                                                                                                                  the reward-maximizing queries in the upper right corner as
hurt performance. These results suggest that uncertainty-
                                                                                                                                                  neutral.
maximizing queries can be useful, in domains like MNIST
and 2D navigation, where uncertainty can be modeled and                                                                                           After a few more queries, the reward-maximizing queries
estimated accurately.                                                                                                                             start to cluster inside the goal region, and the reward-
                                                                                                                                                  minimizing queries cluster inside the trap. This is helpful
In Car Racing, dropping J− hurts the most. Reward-
                                                                                                                                                  early during training, for identifying the locations of the
minimizing queries elicit labels for unsafe states, which
                                                                                                                                                  goal and trap. The uncertainty-maximizing queries cluster
are rare in the training environment unless you explicitly
                                                                                                                                                  around the boundaries of the goal and the trap, since that is
seek them out. Hence, this type of query performs the de-
                                                                                                                                                  where model uncertainty is highest. This is helpful for refin-
sired function of augmenting the training data with more
                                                                                                                                                  ing the reward model’s knowledge of the shapes of the goal

## Page 12

Learning Human Objectives by Evaluating Hypothetical Behavior

and trap. The novelty-maximizing queries get pushed to the       uate the performance of the agent. To address this issue,
corners of the environment. This is helpful for determining      one could implement ReQueST inside a framework that en-
that the goal and trap are relatively small and circular, and    ables users to evaluate complex behaviors, such as recursive
do not bleed into the corners of map.                            reward modeling (Leike et al., 2018) or iterated amplifica-
                                                                 tion (Christiano et al., 2018).
In Car Racing (Figure 14 in the appendix), the reward-
maximizing queries show the car driving down the road and
making a turn. The reward-minimizing queries show the            Acknowledgments
car going off-road as quickly as possible. The uncertainty-
                                                                 Thanks to Gabriella Bensinyor, Tim Genewein, Ramana
maximizing queries show the car driving to the edge of the
                                                                 Kumar, Tom McGrath, Victoria Krakovna, Tom Everitt, Zac
road and slowing down. The novelty-maximizing queries
                                                                 Kenton, Richard Ngo, Miljan Martic, Adam Gleave, and
show the car staying still, which makes sense since the train-
                                                                 Eric Langlois for useful suggestions and feedback. Thanks
ing data tends to contain mostly trajectories of the car in
                                                                 in particular to Gabriella Bensinyor, who proposed the name
motion.
                                                                 and acronym of our method: reward query synthesis via tra-
                                                                 jectory optimization, or ReQueST. This work was supported
5. Discussion                                                    in part by an NVIDIA Graduate Fellowship.
Summary. We contribute the ReQueST algorithm for learn-
ing a reward model from user feedback on hypothetical            References
behavior. The key idea is to automatically generate hy-          Amodei, D., Olah, C., Steinhardt, J., Christiano, P., Schul-
potheticals that efficiently determine the user’s objectives.     man, J., and Mané, D. Concrete problems in AI safety.
Simulated experiments on MNIST, state-based 2D naviga-            arXiv preprint arXiv:1606.06565, 2016.
tion, and image-based Car Racing show that our method
produces accurate reward models that transfer well to new        Betts, J. T. Practical methods for optimal control and esti-
environments and require fewer queries to the user, com-           mation using nonlinear programming. 2010.
pared to baseline methods adapted from prior work. Our
method detects reward hacking before the agent is deployed,      Bıyık, E. and Sadigh, D. Batch active preference-
and safely learns about unsafe states. Through a hyper-            based learning of reward functions. arXiv preprint
parameter sweep, we find that our method can trade off             arXiv:1810.04303, 2018.
between producing realistic vs. informative queries, and
that the optimal trade-off varies across domains. Through        Brockman, G., Cheung, V., Pettersson, L., Schneider, J.,
an ablation study, we find that the usefulness of each of          Schulman, J., Tang, J., and Zaremba, W. OpenAI Gym.
the four acquisition functions we propose for optimizing           arXiv preprint arXiv:1606.01540, 2016.
queries depends on the domain and the amount of training
data collected. Our experiments broadly illustrate how mod-      Brown, D. S., Cui, Y., and Niekum, S. Risk-aware active
els of the environment can be used to improve the way we           inverse reinforcement learning. In Conference on Robot
learn models of task rewards.                                      Learning (CoRL), 2018.
Limitations and future work. The main practical limita-
                                                                 Christiano, P., Shlegeris, B., and Amodei, D. Supervis-
tion of our method is that it requires a generative model of
                                                                   ing strong learners by amplifying weak experts. arXiv
initial states and a forward dynamics model, which can be
                                                                   preprint arXiv:1810.08575, 2018.
difficult to learn from purely off-policy data in complex, vi-
sual environments. One direction for future work is relaxing
                                                                 Christiano, P. F., Leike, J., Brown, T., Martic, M., Legg,
this assumption; e.g., by incrementally training a genera-
                                                                   S., and Amodei, D. Deep reinforcement learning from
tive model on on-policy data collected from an RL agent in
                                                                   human preferences. In Neural Information Processing
the training environment (Kaiser et al., 2019; Hafner et al.,
                                                                   Systems, 2017.
2019). Another direction is to address the safety concerns
of training on unsupervised interactions by using safe expert
                                                                 Cui, Y. and Niekum, S. Active reward learning from cri-
demonstrations instead (as discussed in Section 3.6).
                                                                   tiques. In International Conference on Robotics and
Our method assumes the user can label agent behaviors with         Automation, 2018.
rewards. For complex tasks that involve extremely long-
term decision-making and high-dimensional state spaces,          Cui, Y., Zhang, Q., Allievi, A., Stone, P., Niekum, S.,
such as managing public transit systems or sequential drug         and Knox, W. B. The EMPATHIC framework for task
treatments, the user may not be able to meaningfully eval-         learning from implicit human feedback. arXiv preprint
                                                                   arXiv:2009.13649, 2020.

## Page 13

Learning Human Objectives by Evaluating Hypothetical Behavior

Dalal, G., Dvijotham, K., Vecerik, M., Hester, T., Paduraru,    Lakshminarayanan, B., Pritzel, A., and Blundell, C. Simple
  C., and Tassa, Y. Safe exploration in continuous action         and scalable predictive uncertainty estimation using deep
  spaces. arXiv preprint arXiv:1801.08757, 2018.                  ensembles. In Neural Information Processing Systems,
                                                                  2017.
Daniel, C., Viering, M., Metz, J., Kroemer, O., and Peters,
  J. Active reward learning. In Robotics: Science and           LeCun, Y. The MNIST database of handwritten digits, 1998.
  Systems, 2014.                                                  URL http://yann.lecun.com/exdb/mnist/.
Foot, P. The problem of abortion and the doctrine of double     Leike, J., Krueger, D., Everitt, T., Martic, M., Maini, V., and
  effect. 1967.                                                   Legg, S. Scalable agent alignment via reward modeling:
Gal, Y. Uncertainty in deep learning. PhD thesis, 2016.           a research direction. arXiv preprint arXiv:1811.07871,
                                                                  2018.
Garcıa, J. and Fernández, F. A comprehensive survey on safe
  reinforcement learning. Journal of Machine Learning           Lewis, D. D. and Gale, W. A. A sequential algorithm for
  Research, 2015.                                                 training text classifiers. In SIGIR Conference on Research
                                                                  and Development in Information Retrieval, 1994.
Ha, D. and Schmidhuber, J. Recurrent world models facili-
  tate policy evolution. In Neural Information Processing       MacGlashan, J., Ho, M. K., Loftin, R., Peng, B., Wang, G.,
  Systems, 2018.                                                 Roberts, D. L., Taylor, M. E., and Littman, M. L. Interac-
                                                                 tive learning from policy-dependent human feedback. In
Hadfield-Menell, D., Milli, S., Abbeel, P., Russell, S. J.,
                                                                 International Conference on Machine Learning, 2017.
  and Dragan, A. D. Inverse reward design. In Neural
  Information Processing Systems, 2017.                         Mindermann, S., Shah, R., Gleave, A., and Hadfield-
Hafner, D., Lillicrap, T., Fischer, I., Villegas, R., Ha, D.,    Menell, D. Active inverse reward design. arXiv preprint
  Lee, H., and Davidson, J. Learning latent dynamics             arXiv:1809.03060, 2018.
  for planning from pixels. International Conference on
                                                                Olah, C., Mordvintsev, A., and Schubert, L. Feature visual-
 Machine Learning, 2019.
                                                                  ization. Distill, 2017.
Houlsby, N., Huszár, F., Ghahramani, Z., and Lengyel, M.
                                                                Prakash, B., Khatwani, M., Waytowich, N., and Mohsenin,
  Bayesian active learning for classification and preference
                                                                  T. Improving safety in reinforcement learning using
  learning. arXiv preprint arXiv:1112.5745, 2011.
                                                                  model-based architectures and human intervention. In
Huijser, M. and van Gemert, J. C. Active decision bound-          Florida Artificial Intelligence Research Society Confer-
  ary annotation with deep generative models. In IEEE             ence, 2019.
 International Conference on Computer Vision, 2017.
                                                                Premack, D. and Woodruff, G. Does the chimpanzee have a
Ibarz, B., Leike, J., Pohlen, T., Irving, G., Legg, S., and       theory of mind? Behavioral and Brain Sciences, 1978.
  Amodei, D. Reward learning from human preferences
  and demonstrations in Atari. In Neural Information Pro-       Reddy, S., Dragan, A. D., and Levine, S. Shared autonomy
  cessing Systems, 2018.                                          via deep reinforcement learning. In Robotics: Science
                                                                  and Systems, 2018.
Kaiser, L., Babaeizadeh, M., Milos, P., Osinski, B., Camp-
  bell, R. H., Czechowski, K., Erhan, D., Finn, C., Koza-       Ross, S., Gordon, G., and Bagnell, D. A reduction of
  kowski, P., Levine, S., et al. Model-based reinforcement        imitation learning and structured prediction to no-regret
  learning for Atari. arXiv preprint arXiv:1903.00374,            online learning. In Conference on Artificial Intelligence
  2019.                                                           and Statistics (AISTATS), 2011.
Kingma, D. P. and Ba, J. Adam: A method for stochastic          Russell, S. J. Learning agents for uncertain environments.
  optimization. arXiv preprint arXiv:1412.6980, 2014.             In Conference on Learning Theory (COLT), 1998.
Kingma, D. P. and Welling, M. Auto-encoding variational         Sadigh, D., Dragan, A. D., Sastry, S., and Seshia, S. A.
  bayes. arXiv preprint arXiv:1312.6114, 2013.                    Active preference-based learning of reward functions. In
Knox, W. B. Learning from human-generated reward. 2012.           Robotics: Science and Systems, 2017.

Knox, W. B. and Stone, P. Framing reinforcement learn-          Saunders, W., Sastry, G., Stuhlmueller, A., and Evans, O.
  ing from human reward: Reward positivity, temporal              Trial without error: Towards safe reinforcement learning
  discounting, episodicity, and performance. Artificial In-       via human intervention. In International Conference on
  telligence, 2015.                                               Autonomous Agents and MultiAgent Systems, 2018.

## Page 14

Learning Human Objectives by Evaluating Hypothetical Behavior

Savage, L. J. The foundations of statistics. John Wiley &
  Sons, 1954.
Sener, O. and Savarese, S. Active learning for convolutional
  neural networks: A core-set approach. International
  Conference on Learning Representations, 2018.
Settles, B. Active learning literature survey. Technical
  report, 2009.
Sutton, R. S. and Barto, A. G. Reinforcement learning: An
  introduction. 2018.
Warnell, G., Waytowich, N., Lawhern, V., and Stone,
 P. Deep TAMER: Interactive agent shaping in high-
 dimensional state spaces. In AAAI Conference on Ar-
 tificial Intelligence, 2018.
Wirth, C., Akrour, R., Neumann, G., and Fürnkranz, J. A
 survey of preference-based reinforcement learning meth-
 ods. Journal of Machine Learning Research, 2017.

Xu, D., Agarwal, M., Fekri, F., and Sivakumar, R. Acceler-
  ating reinforcement learning agent with EEG-based im-
  plicit human feedback. arXiv preprint arXiv:2006.16498,
  2020.

## Page 15

Learning Human Objectives by Evaluating Hypothetical Behavior

A. Appendix                                                           space, a recurrent dynamics model with a 256-dimensional
                                                                      latent space, and a mixture density network with 5 compo-
A.1. Implementation Details                                           nents that predicts stochastic transitions. Since the environ-
Shooting vs. collocation. We use the notation λ = ∞ to                ment is partially observable, we represent the state input to
denote solving the optimization problem in Equation 6 with            the reward model by concatenating the VAE latent embed-
a shooting method instead of a collocation method. The                ding with the RNN latent embedding. Each episode lasts
shooting method optimizes (z0 , a0 , a1 , ..., aT −1 ), and rep-      at most 1000 timesteps. In Equation 7, we use a planning
resents zt+1 = Eφ [zt+1 |z0 , a0 , a1 , ..., at ] using the forward   horizon of H = 50. In Equation 6, we use a query trajectory
dynamics model pφ learned in step (1).                                length of T = 50. We set λ = ∞ when synthesizing queries
                                                                      for any of the four AFs.
MNIST classification. We simulate the user in line 7 of
Algorithm 1 as an expert, k-nearest neighbors classifier              In the high-dimensional Car Racing environment, we
puser (a|s) trained on all labeled data. We only generate             find that optimizing Equation 6 leads to incomprehen-
queries using the AFs Jn and Ju in line 4 of Algorithm 1,             sible query trajectories τquery , even for high values of
since J+ and J− are not useful for single-step classifica-            the regularization constant λ. To address this issue,
tion. We replace pθi (c|s, a, s0 ) with pθi (a|s) in Equation         we modify the method in two ways that provide addi-
3 and line 12 of Algorithm 1. We represent pθ (a|s) in                tional regularization. First, instead of optimizing the
Equation 2 using a feedforward neural network with two                initial state s0 in τquery , we set it to some real state
fully-connected hidden layers containing 256 hidden units             sampled from the training environment during step
each, and m = 4 separate networks in the ensemble. The                (1). Second, instead of optimizing (z0 , a0 , z1 , ..., zT ),
MPC agent in Equation 7 reduces to πmpc (a|s) = pθ (a|s).             where τ = (f −1 (z0 ), a0 , f −1 (z1 ), a1 , ..., f −1 (zT )),
The Gaussian prior distribution of the VAE yields the likeli-         we      optimize      (z0 , a0 , m0 , a1 , m1 , ..., aT −1 , mT −1 ),
hood model, pφ (s0 ) ∝ exp (kfφ (s0 )k22 ). The state inputs          where τ = (f −1 (z0 ), a0 , f −1 (MDN(z0 , a0 , m0 )), a1 ,
to the reward model are the latent embeddings produced by             ..., f −1 (MDN(zT −1 , aT −1 , mT −1 ))).            The function
fφ , instead of the raw pixel inputs. We set λ = 0.1 when             MDN(zt , at , mt ) denotes using the mixture coefficients
synthesizing queries with the AF Ju , and λ = 0.01 when               mt to compute the expected next state, instead of using
synthesizing queries with the AF Jn .                                 the mixture coefficients ψ(zt , at ) predicted by the mixture
                                                                      density network. Thus,P   the likelihood regularization term
State-based 2D navigation. To encourage the agent                                                 T −1
                                                                      becomes log pφ (τ ) = t=0 H(mt , ψ(zt , at )), where H
to avoid the trap, the reward constants are asymmetric:               is the cross-entropy. This representation of the trajectory τ
Rgood = 1, Runsafe = −10, and Rneutral = 0. Since the                 is easier to optimize, and results in more comprehensible
states are already low-dimensional, we simply use the iden-           queries.
tity function for the state encoder and decoder. We represent
pθ (c|s, a, s0 ) in Equation 2 using a feedforward neural net-
work with two fully-connected hidden layers containing 32
hidden units each, and m = 4 separate networks in the en-
semble. We hard-code a Gaussian forward dynamics model,
p(st+1 |st , at ) = N (st+1 ; st + at , σ 2 ). Each episode lasts
at most 1000 steps, and the maximum speed is restricted to
kak2 ≤ 0.01. In Equation 7, we use a planning horizon of
H = 500. In Equation 6, we use a query trajectory length
of T = 1; i.e., the query consists of one state transition from
the hard-coded initial state s0 to a synthesized next state s1 .
We set λ = 0 when synthesizing queries for any of the four
AFs.
Car Racing. To encourage the agent to drive without being
overly conservative, the reward constants are asymmetric:
Rgood = 10, Runsafe = −1, and Rneutral = 0. We repre-
sent pθ (c|s, a, s0 ) in Equation 2 using a feedforward neural
network with two fully-connected hidden layers containing
256 hidden units each, and m = 4 separate networks in the
ensemble. We train a generative model using the unsuper-
vised approach in Ha & Schmidhuber (2018), which learns a
VAE state encoder and decoder with a 32-dimensional latent

## Page 16

Learning Human Objectives by Evaluating Hypothetical Behavior




                                                          2D Navigation




    Trajectory Length in Training Env.
                                         103                                                                                                                         2D Navigation




                                                                                                              Success Rate in Training Env.
                                                                                                                                              1.0

                                                                                                                                              0.9

                                                                                                                                              0.8
                                         102
                                                                                                                                              0.7

                                                                                                                                              0.6
                                               0   100      200      300        400                                                                 0          50     100      150    200        250
                                                         Number of Queries                                                                                          Number of Queries

                                                      Offline Reward Model                                                                          Offline Reward Model
                                                      Random Policy (Baseline)                                                                      Random Policy (Baseline)
                                                                                                                                                    Random Traj's from Training Env. (Baseline)
                                                      Demonstrations (Baseline)                                                                     Reward-Maximizing Traj's from Training Env. (Baseline)
                                                      ReQueST (Ours)                                                                                ReQueST (Ours)
                                                            Car Racing                                                                                                     MNIST




                                                                                                   Classification Accuracy in Training Env.
                                   2000
                                                                                                                                              0.9
                                   1500

    Reward
                                                                                                                                              0.8
                                   1000
                                                                                                                                              0.7
                                         500
                                                                                                                                              0.6
                                           0
                                               0   5000 10000 15000 20000 25000                                                               0.5
                                                       Number of Queries                                                                                0           500       1000      1500
                                                                                                                                                                      Number of Queries
                                                         Offline Reward Model
                                                         Random Policy (Baseline)                                                                           Offline Classifier
                                                         Demonstrations (Baseline)                                                                          Random Policy (Baseline)
                                                         ReQueST (Ours)                                                                                     Random Digits from Training Env. (Baseline)
                                                                                                                                                            ReQueST (Ours)
Figure 10. Our method initializes the reward model with subopti-
mal user demonstrations, in line 2 of Algorithm 1. The experiments                             Figure 11. Our method performs worse than or comparably to the
in Section 4.1 show that our method learns a reward model that                                 baselines in Section 4.1, when the reward model is evaluated in the
enables the agent to outperform the suboptimal demonstrator. In                                training environment instead of the test environment. Since there is
2D navigation (top), the agent gets to the goal faster than the                                no state distribution shift in this setting, training on real trajectories
demonstrator, even in the training environment – the demonstrator                              from the training environment (baselines) is more effective than
takes a tortuous path to the goal, while the agent goes straight to                            training on hypothetical trajectories synthesized using our method
the goal. In Car Racing (bottom), the agent drives faster and visits                           (ReQueST). We do not include results for Car Racing, since the
more new road patches than the cautious, slow demonstrator. We                                 test environment is already identical to the training environment in
do not include results for MNIST, since it does not make sense to                              this domain.
initialize the classifier with incorrect labels in this domain.

## Page 17

Learning Human Objectives by Evaluating Hypothetical Behavior




                                                                     Figure 13. A screenshot of the image-based Car Racing video
                                                                     game in the OpenAI Gym.




Figure 12. Examples of MNIST queries that optimize different
AFs, illustrating the qualitative differences in the hypotheticals
targeted by each AF. Top 10 rows: uncertainty-maximizing queries.
Bottom 10 rows: novelty-maximizing queries. The uncertainty-
maximizing queries are digits that appear ambiguous but coherent,
while the novelty-maximizing queries tend to cluster around a
small subset of the digits and appear grainy.

## Page 18

Learning Human Objectives by Evaluating Hypothetical Behavior




                                                               Time

Figure 14. Examples of Car Racing queries that optimize different AFs with different settings of the regularization constant λ, illustrating
the qualitative differences in the hypotheticals targeted by each AF, and the trade-off between producing realistic (λ = ∞) vs. informative
(λ = 0) queries. When λ = ∞, the reward-maximizing query shows the car driving down the road and making a turn; the reward-
minimizing query shows the car going off-road as quickly as possible; the uncertainty-maximizing query shows the car driving to
the edge of the road and slowing down; and the novelty-maximizing query shows the car staying still, which makes sense since the
training data tends to contain mostly trajectories of the car in motion. When λ = 0, most of the behaviors are qualitatively similar
to their λ = ∞ counterparts, but less realistic and more aggressively optimizing the AF – only the novelty-maximizing query is
qualitatively different, in that it seeks the boundaries of the map (the white void) instead of staying still. Full videos available at
https://sites.google.com/berkeley.edu/request.
