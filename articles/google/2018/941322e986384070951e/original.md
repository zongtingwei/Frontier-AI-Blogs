# Meta-Gradient Reinforcement Learning

Source: https://arxiv.org/pdf/1805.09801

## Page 1

Meta-Gradient Reinforcement Learning


                                                   Zhongwen Xu                  Hado van Hasselt                  David Silver
                                                    DeepMind                       DeepMind                        DeepMind
                                               zhongwen@google.com              hado@google.com             davidsilver@google.com




arXiv:1805.09801v1 [cs.LG] 24 May 2018
                                                                                       Abstract

                                                  The goal of reinforcement learning algorithms is to estimate and/or optimise
                                                  the value function. However, unlike supervised learning, no teacher or oracle is
                                                  available to provide the true value function. Instead, the majority of reinforcement
                                                  learning algorithms estimate and/or optimise a proxy for the value function. This
                                                  proxy is typically based on a sampled and bootstrapped approximation to the true
                                                  value function, known as a return. The particular choice of return is one of the
                                                  chief components determining the nature of the algorithm: the rate at which future
                                                  rewards are discounted; when and how values should be bootstrapped; or even the
                                                  nature of the rewards themselves. It is well-known that these decisions are crucial
                                                  to the overall success of RL algorithms. We discuss a gradient-based meta-learning
                                                  algorithm that is able to adapt the nature of the return, online, whilst interacting
                                                  and learning from the environment. When applied to 57 games on the Atari 2600
                                                  environment over 200 million frames, our algorithm achieved a new state-of-the-art
                                                  performance.

                                         The central goal of reinforcement learning (RL) is to optimise the agent’s return (cumulative reward);
                                         this is typically achieved by a combination of prediction and control. The prediction subtask is to
                                         estimate the value function – the expected return from any given state. Ideally, this would be achieved
                                         by updating an approximate value function towards the true value function. The control subtask is to
                                         optimise the agent’s policy for selecting actions, so as to maximise the value function. Ideally, the
                                         policy would simply be updated in the direction that increases the true value function. However, the
                                         true value function is unknown and therefore, for both prediction and control, a sampled return is
                                         instead used as a proxy. A large family of RL algorithms [Sutton, 1988, Rummery and Niranjan,
                                         1994, van Seijen et al., 2009, Sutton and Barto, 2018], including several state-of-the-art deep RL
                                         algorithms [Mnih et al., 2015, van Hasselt et al., 2016, Harutyunyan et al., 2016, Hessel et al., 2018,
                                         Espeholt et al., 2018], are characterised by different choices of the return.
                                         The discount factor γ determines the time-scale of the return. A discount factor close to γ = 1
                                         provides a long-sighted goal that accumulates rewards far into the future, while a discount factor
                                         close to γ = 0 provides a short-sighted goal that prioritises short-term rewards. Even in problems
                                         where long-sightedness is clearly desired, it is frequently observed that discounts γ < 1 achieve
                                         better results [Prokhorov and Wunsch, 1997], especially during early learning. It is known that many
                                         algorithms converge faster with lower discounts [Bertsekas and Tsitsiklis, 1996], but of course too
                                         low a discount can lead to highly sub-optimal policies that are too myopic. In practice it can be better
                                         to first optimise for a myopic horizon, e.g., with γ = 0 at first, and then to repeatedly increase the
                                         discount only after learning is somewhat successful [Prokhorov and Wunsch, 1997].
                                         The return may also be bootstrapped at different time horizons. An n-step return accumulates rewards
                                         over n time-steps and then adds the value function at the nth time-step. The λ-return [Sutton, 1988,
                                         Sutton and Barto, 2018] is a geometrically weighted combination of n-step returns. In either case,
                                         the meta-parameter n or λ can be important to the performance of the algorithm, trading off bias and
                                         variance. Many researchers have sought to automate the selection of these parameters [Kearns and
                                         Singh, 2000, Downey and Sanner, 2010, Konidaris et al., 2011, White and White, 2016].


                                         Preprint. Work in progress.

## Page 2

There are potentially many other design choices that may be represented in the return, including
off-policy corrections [Espeholt et al., 2018, Munos et al., 2016], target networks [Mnih et al., 2015],
emphasis on certain states [Sutton et al., 2016], reward clipping [Mnih et al., 2013], or even the nature
of the rewards themselves [Randløv and Alstrøm, 1998, Singh et al., 2005, Zheng et al., 2018].
In this work, we are interested in one of the fundamental problems in reinforcement learning: what
would be the best form of return for the agent to maximise? Specifically, we propose to learn the
return function by treating it as a parametric function with tunable meta-parameters η, for instance
including the discount factor γ, or the bootstrapping parameter λ [Sutton, 1988]. The meta-parameters
η are adjusted online during the agent’s interaction with the environment, allowing the return to
both adapt to the specific problem, and also to dynamically adapt over time to the changing context
of learning. We derive a practical gradient-based meta-learning algorithm and show that this can
significantly improve performance on large-scale deep reinforcement learning applications.

1    Meta-Gradient Reinforcement Learning Algorithms
In deep reinforcement learning, the value function and policy are approximated by a neural network
with parameters θ, denoted by vθ (S) and πθ (A|S) respectively. At the core of the algorithm is an
update function,
                                        θ0 = θ + f (τ, θ, η) ,                                       (1)
that adjusts parameters from a sequence of experience τt = {St , At , Rt+1 , . . .} consisting of states
S, actions A and rewards R. The nature of the function is determined by meta-parameters η.
Our meta-gradient RL approach is based on the principle of online cross-validation [Sutton, 1992],
using successive samples of experience. The underlying RL algorithm is applied to the first sample
(or samples), and its performance is measured in a subsequent sample. Specifically, the algorithm
starts with parameters θ, and applies the update function to the first sample(s), resulting in new
parameters θ0 ; the gradient dθ0 /dη of these updates indicates how the meta-parameters affected
these new parameters. The algorithm then measures the performance of the new parameters θ0 on
a subsequent, independent sample τ 0 , utilising a differentiable meta-objective J 0 (τ 0 , θ0 , η 0 ). When
validating the performance on the second sample, we use a fixed meta-parameter η 0 in J 0 as a
reference value. In this way, we form a differentiable function of the meta-parameters, and obtain the
gradient of η by taking the derivative of meta-objective J 0 w.r.t. η and applying the chain rule:
                                   ∂J 0 (τ 0 , θ0 , η 0 )   ∂J 0 (τ 0 , θ0 , η 0 ) dθ0
                                                          =                            .                (2)
                                          ∂η                      ∂θ0              dη
To compute the gradient of the updates, dθ0 /dη, we note that the parameters form an additive sequence,
and the gradient can therefore be accumulated online,
        dθ0
                                                                           
               dθ     ∂f (τ, θ, η) ∂f (τ, θ, η) dθ              ∂f (τ, θ, η) dθ    ∂f (τ, θ, η)
            =      +              +                  = I+                        +                  (3)
        dη     dη         ∂η             ∂θ      dη                 ∂θ        dη       ∂η
The gradient ∂f (τ, θ, η)/∂θ is large and challenging to compute in practice. Instead we approximate
the gradient using an accumulative trace z ≈ dθ/dη,
                                                             ∂f (τ, θ, η)
                                             z 0 = µz +                                                 (4)
                                                                 ∂η
The gradient in Equation (3) is defined for fixed meta-parameters η. In practice, the meta-parameters
will adapt online. To allow for this adaptation, the parameter µ ∈ [0, 1] decays the trace and focuses on
recent updates. Choosing µ = 0 results in a greedy meta-gradient that considers only the immediate
effect of the meta-parameters η on the parameters θ; this may often be sufficient.
Finally, the meta-parameters η are updated to optimise the meta-objective, for example by applying
stochastic gradient descent (SGD) to update η in the direction of the meta-gradient,
                                               ∂J 0 (τ 0 , θ0 , η 0 ) 0
                                         ∆η = −β                     z,                                 (5)
                                                     ∂θ0
where β is the learning rate for updating meta parameter η.
In the following sections we instantiate this idea more specifically to RL algorithms based on
predicting or controlling returns. We begin with a pedagogical example of using meta-gradients for


                                                            2

## Page 3

prediction using a temporal-difference update. We then consider meta-gradients for control, using a
canonical actor-critic update function and a policy gradient meta-objective. Many other instantiations
of meta-gradient RL would be possible, since the majority of deep reinforcement learning updates are
differentiable functions of the return, including, for instance, value-based methods like SARSA(λ)
[Rummery and Niranjan, 1994, Sutton and Barto, 2018] and DQN [Mnih et al., 2015], policy-
gradient methods [Williams, 1992], or actor-critic algorithms like A3C [Mnih et al., 2016] and
IMPALA [Espeholt et al., 2018].

1.1   Applying Meta-Gradients to Returns

We define the return gη (τt ) to be a function of an episode or a truncated n-step sequence of experience
τt = {St , At , Rt+1 , . . . , St+n }. The nature of the return is determined by the meta-parameters η.
The n-step return [Sutton and Barto, 2018] accumulates rewards over the sequence and then bootstraps
from the value function,
              gη (τt ) = Rt+1 + γRt+2 + γ 2 Rt+3 + . . . , +γ n−1 Rt+n + γ n vθ (St+n )               (6)
where η = {γ, n}.
The λ-return is a geometric mixture of n-step returns, [Sutton, 1988]
                         gη (τt ) = Rt+1 + γ(1 − λ)vθ (St+1 ) + γλgη (τt+1 )                          (7)
where η = {γ, λ}. The λ-return has the advantage of being fully differentiable with respect to the
meta-parameters. The meta-parameters η may be viewed as gates that cause the return to terminate
(γ = 0) or bootstrap (λ = 0), or to continue onto the next step (γ = 1 and λ = 1). The n-step
or λ-return can be augmented with off-policy corrections [Precup et al., 2000, Sutton et al., 2014,
Espeholt et al., 2018] if it is necessary to correct for the distribution used to generate the data.
A typical RL algorithm would hand-select the meta-parameters, such as the discount factor γ and
bootstrapping parameter λ, and these would be held fixed throughout training. Instead, we view the
return g as a function parameterised by meta-parameters η, which may be differentiated to understand
its dependence on η. This in turn allows us to compute the gradient ∂f /∂η of the update function
with respect to the meta-parameters η, and hence the meta-gradient ∂J 0 (τ 0 , θ0 , η 0 )/∂η. In essence,
our agent asks itself the question, “which return results in the best performance?", and adjusts its
meta-parameters accordingly.

1.2   Meta-Gradient Prediction

We begin with a simple instantiation of the idea, based on the canonical TD(λ) algorithm for prediction.
The objective of the TD(λ) algorithm (according to the forward view [Sutton and Barto, 2018]) is to
minimise the squared error between the value function approximator vθ (S) and the λ-return gη (τ ),
                                                        ∂J(τ, θ, η)                        ∂vθ (S)
      J(τ, θ, η) = (gη (τ ) − vθ (S))2                              = −2(gη (τ ) − vθ (S))            (8)
                                                           ∂θ                                ∂θ
where τ is a sampled trajectory starting with state S, and ∂J(τ, θ, η)/∂θ is a semi-gradient [Sutton
and Barto, 2018], i.e. the λ-return is treated as constant with respect to θ.
The TD(λ) update function f (·) applies SGD to update the agent’s parameters θ to descend the
gradient of the objective with respect to the parameters,
                                       α ∂J(τ, θ, η)                       ∂vθ (S)
                     f (τ, θ, η) = −                 = α(gη (τ ) − vθ (S))                            (9)
                                       2    ∂θ                               ∂θ
where α is the learning rate for updating agent θ. We note that this update is itself a differentiable
function of the meta-parameters η,
                         ∂f (τ, θ, η)    α ∂ 2 J(τ, θ, η)    ∂gη (τ ) ∂vθ (S)
                                      =−                  =α                                         (10)
                             ∂η          2     ∂θ ∂η           ∂η       ∂θ
The key idea of the meta-gradient prediction algorithm is to adjust meta-parameters η in the direction
that achieves the best predictive accuracy. This is measured by cross-validating the new parameters θ0


                                                    3

## Page 4

on a second trajectory τ 0 that starts from state S 0 , using a mean squared error (MSE) meta-objective
and taking its semi-gradient,
                                                       ∂J 0 (τ 0 , θ0 , η 0 )             0
                                                                                                                0
                                                                                                      0 ∂vθ 0 (S )
  J 0 (τ 0 , θ0 , η 0 ) = (gη0 (τ 0 ) − vθ0 (S 0 ))2                          = −2(gη 0 (τ ) − vθ 0 (S ))          (11)
                                                             ∂θ0                                          ∂θ0
The meta-objective in this case could make use of an unbiased and long-sighted return1 , for example
using η 0 = {γ 0 , λ0 } where γ 0 = 1 and λ0 = 1.

1.3       Meta-Gradient Control

We now provide a practical example of meta-gradients applied to control. We focus on the A2C
algorithm – an actor-critic update function that combines both prediction and control into a single
update. This update function is widely used in several state-of-the-art agents [Mnih et al., 2016, Jader-
berg et al., 2017b, Espeholt et al., 2018]. The semi-gradient of the A2C objective, ∂J(τ ; θ, η)/∂θ, is
defined as follows,
      ∂J(τ, θ, η)                    ∂log πθ (A|S)                    ∂vθ (S)    ∂H(πθ (·|S))
 −                = (gη (τ )−vθ (S))               +b(gη (τ )−vθ (S))         +c              . (12)
         ∂θ                               ∂θ                            ∂θ          ∂θ
The first term represents a control objective, encouraging the policy πθ to select actions that maximise
the return. The second term represents a prediction objective, encouraging the value function
approximator vθ to more accurately estimate the return gη (τ ). The third term regularises the policy
according to its entropy H(πθ ), and b, c are scalar coefficients that weight the different components
in the objective function.
The A2C update function f (·) applies SGD to update the agent’s parameters θ. This update function
is a differentiable function of the meta-parameters η,
                                                                                         
                      ∂J(τ, θ, η)       ∂f (τ, θ, η)    ∂gη (τ ) ∂log πθ (A|S)    ∂vθ (S)
    f (τ, θ, η) = −α                                 =α                        +c             (13)
                          ∂θ                ∂η            ∂η          ∂θ            ∂θ
Now we come to the choice of meta-objective J 0 to use for control. Our goal is to identify the return
function that maximises overall performance in our agents. This may be directly measured by a
meta-objective focused exclusively on optimising returns – in other words a policy gradient objective,
                              ∂J 0 (τ 0 , θ0 , η 0 )           0
                                                                                         0 0
                                                                           0 ∂log πθ 0 (A |S )
                                                     = (gη 0 (τ ) − vθ 0 (S ))                 .                  (14)
                                    ∂θ0                                            ∂θ0
This equation evaluates how good the updated policy θ0 is in terms of returns computed under η 0 , when
measured on “held-out” experiences τ 0 , e.g. the subsequent n-step trajectory. When cross-validating
performance using this meta-objective, we use fixed meta-parameters η 0 , ideally representing a good
proxy to the true objective of the agent. In practice this typically means selecting reasonable values of
η 0 ; the agent is free to adapt its meta-parameters η and choose values that perform better in practice.
We now put the meta-gradient control algorithm together. First, the parameters θ are updated on
a sample of experience τ using the A2C update function (Equation (12)), and the gradient of the
update (Equation (13)) is accumulated into trace z. Second, the performance is cross-validated on a
subsequent sample of experience τ 0 using the policy gradient meta-objective (Equation (14)). Finally,
the meta-parameters η are updated according to the gradient of the meta-objective (Equation (5)).

1.4       Conditioned Value and Policy Functions

One complication of the approach outlined above is that the return function gη (τ ) is non-stationary,
adapting along with the meta-parameters throughout the training process. As a result, there is a
danger that the value function vθ becomes inaccurate, since it may be approximating old returns.
For example, the value function may initially form a good approximation of a short-sighted return
with γ = 0, but if γ subsequently adapts to γ = 1 then the value function may suddenly find its
approximation is rather poor. The same principle applies for the policy π, which again may have
specialised to old returns.
      1
    The meta-objective could even use a discount factor that is longer-sighted than the original problem, perhaps
spanning over many episodes.


                                                              4

## Page 5

r1          -r1 r1    -r1          r1

                                                                   rn          -rn rn    -rn          rn


(a) Rewards alternate between +0.1 or randomly sam- (b) Bottleneck states transition randomly to one of n
pling from a zero-mean Gaussian.                    states; these states (shaded rectangles) are aliased.


      1.0
            γ during training          γ after training           1.0
                                                                        λ during training      λ after training
      0.8                                                         0.8
      0.6                                                         0.6
      0.4                                                         0.4
γ                                                             λ
      0.2                                                         0.2
      0.0                                                         0.0
            0       1000      2000 1 2 3 4 5 6 7 8 9                    0       1000    2000 1 2 3 4 5 6 7 8
                 episodes                   state                           episodes                state
Figure 1: Illustrative results of meta-gradient learning of a state-dependent (a) bootstrapping parameter
λ or (b) discount factor γ, in the respective Markov reward processes (top). In each of the subplot
shown in the bottom, the first one shows how the meta-parameter γ or λ adapts over the course of
training (averaged over 10 seeds - shaded regions cover 20%–80% percentiles). The second plot
shows the final value of γ or λ in each state, identifying appropriately high/low values for odd/even
states respectively (violin plots show distribution over seeds).


To deal with non-stationarity in the value function and policy, we utilise an idea similar to universal
value function approximation (UVFA) [Schaul et al., 2015]. The key idea is to provide the meta-
parameters η as an additional input to condition the value function and policy, as follows:
            vθη (S) = vθ ([S; eη ]),                πθη (S) = πθ ([S; eη ]),                eη = Wη η,
where eη is the embedding of η, [s; eη ] denotes concatenation of vectors s and eη , Wη is the
embedding matrix (or row vector, for scalar η) that is updated by backpropagation during training.
In this way, the agent explicitly learns value functions and policies that are appropriate for various η.
The approximation problem becomes a little harder, but the payoff is that the algorithm can freely
shift the meta-parameters without needing to wait for the approximator to “catch up".

1.5     Meta-Gradient Reinforcement Learning in Practice

To scale up the meta-gradient approach, several additional steps were taken. For efficiency, the A2C
objective and meta-objective were accumulated over all time-steps within an n-step trajectory of
experience. The A2C objective was optimised by RMSProp [Tieleman and Hinton, 2012] without
momentum [Mnih et al., 2015, 2016, Espeholt et al., 2018]. This is a differentiable function of
the meta-parameters, and can therefore be substituted similarly to SGD (see Equation (13)); this
process may be simplified by automatic differentiation (Appendix B.2). As in IMPALA, an off-policy
correction was used, based on a V-trace return (see Appendix B.1). For efficient implementation,
mini-batches of trajectories were computed in parallel; trajectories were reused twice for both the
update function and for cross-validation (see Appendix B.3).

2     Illustrative Examples
To illustrate the key idea of our meta-gradient approach, we provide two examples that show how
the discount factor γ and temporal difference parameter λ, respectively, can be meta-learned. We
focus on meta-gradient prediction using the TD(λ) algorithm and a MSE meta-objective with γ 0 = 1
and λ0 = 1, as described in Section 1.2. For these illustrative examples, we consider state-dependent
meta-parameters that can take on a different value in each state.


                                                          5

## Page 6

The first example is a 10-step Markov reward process (MRP), that alternates between “signal” and
“noise” transitions. Transitions from odd-numbered “signal” states receive a small positive reward,
R = +0.1. Transitions from even-numbered “noise” states receive a random reward, R ∼ N (0, 1).
To ensure that the signal can overwhelm the noise, it is beneficial to terminate the return (low γ) in
“noise” states, but to continue the return (high γ) in “signal” states.
The second example is a 9-step MRP, that alternates between “fan-out” and “fan-in” transitions. At
odd-numbered “fan-out” time-steps, the state transitions to a randomly sampled successor, all of
which are aliased. At even-numbered “fan-in” time-steps, the state deterministically transitions back
to a bottleneck state. The transition to a “fan-out” state yields a deterministic reward unique to that
state. The transition away from that state yields the negation of that same reward. Each pair of “fan-in”
and “fan-out" time-steps is zero-mean in expected reward. The fully observed bottleneck states are
visited frequently and tend to have more accurate value functions. To predict accurately, it is therefore
beneficial to bootstrap (low λ) in bottleneck states for which the value function is well-known, but to
avoid bootstrapping (high λ) in the noisier, partially observed, fanned-out states.
Figure 1 shows the results of meta-gradient prediction using the TD(λ) algorithm. The meta-gradient
algorithm was able to adapt both λ and γ to form returns that alternate between high or low values in
odd or even states respectively.

3         Deep Reinforcement Learning Experiments
In this section, we demonstrate the advantages of the proposed meta-gradient learning approach using
a state-of-the-art actor-critic framework IMPALA [Espeholt et al., 2018]. We focused on adapting the
discount factor η = {γ} (which we found to be the most effective meta-parameter in preliminary
experiments), and the bootstrapping parameter λ. For these experiments, the meta-parameters
were state-independent, adapting one scalar value for γ and λ respectively (state-dependent meta-
parameters did not provide significant benefit in preliminary experiments).2

3.1       Experiment Setup

We validate the proposed approach on Atari 2600 video games from Arcade Learning Environment
(ALE) [Bellemare et al., 2013], a standard benchmark for deep reinforcement learning algorithms.
We build our agent with the IMPALA framework [Espeholt et al., 2018], an efficient distributed
implementation of actor-critic architecture [Sutton and Barto, 2018, Mnih et al., 2016]. We utilise the
deep ResNet architecture [He et al., 2016] specified in Espeholt et al. [2018], which has shown great
advantages over the shallow architecture [Mnih et al., 2015]. Following Espeholt et al., we train our
agent for 200 million frames. Our algorithm does not require extra data compared to the baseline
algorithms, as each experience can be utilised in both training the agent itself and training the meta
parameters η (i.e., each experience can serve as validation data of other experiences). We describe
the detailed implementation in the Appendix B.3. For full details about the IMPALA implementation
and the specific off-policy correction gη (τ ), please refer to Espeholt et al. [2018].
The agents are evaluated on 57 different Atari games and the median of human-normalised scores [Nair
et al., 2015, van Hasselt et al., 2016, Wang et al., 2016b, Mnih et al., 2016] are reported. There are
two different evaluation protocols. The first protocol is is “human starts” [Nair et al., 2015, Wang
et al., 2016b, van Hasselt et al., 2016], which initialises episodes to a state that is randomly sampled
from human play. The second protocol is “no-ops starts”, which initialises each episode with a
random sequence of no-op actions; this protocol is also used during training. We keep all of the
hyper-parameters (e.g., batch size, unroll length, learning rate, entropy cost) the same as specified
in Espeholt et al. [2018] for a fair comparison. For self-contained purpose, we provide all of the
important hyper-parameters used in this paper, including the ones following Espeholt et al. [2018] and
the additional meta-learning optimisation hyper-parameters (i.e., meta batch size, meta learning rate
α0 , embedding size for η), in Appendix A. The meta-learning hyper-parameters are chosen according
to the performance of six Atari games as common practice in Deep RL Atari experiments [van Hasselt
et al., 2016, Mnih et al., 2016, Wang et al., 2016b]. Additional implementation details are provided
in Appendix B.
      2
    In practice we parameterise η = σ(x), where σ is the logistic function σ(x) = 1+e1−x ; i.e. the meta-
parameters are actually the logits of γ and λ.


                                                   6

## Page 7

η         Human starts                 No-op starts
                                       γ = 0.99        γ = 0.995   γ = 0.99     γ = 0.995
          IMPALA                {}      144.4%           211.9%      191.8%         257.1%
          Meta-gradient        {λ}      156.6%           214.2%      185.5%         246.5%
                                      γ 0 = 0.99   γ 0 = 0.995     γ 0 = 0.99   γ 0 = 0.995
          Meta-gradient       {γ}       233.2%           267.9%      280.9%         275.5%
          Meta-gradient     {γ, λ}      221.6%           292.9%      242.6%         287.6%
Table 1: Results of meta-learning the discount parameter γ, the temporal-difference learning parameter
λ, or both γ and λ, compared to the baseline IMPALA algorithm which meta-learns neither. Results
are given both for the discount factor γ = 0.99 originally reported in [Espeholt et al., 2018] and also
for a tuned discount factor γ = 0.995 (see Appendix C); the cross-validated discount factor γ 0 in the
meta-objective was set to the same value for a fair comparison.



3.2   Experiment Results

We compared four variants of the IMPALA algorithm: the original baseline algorithm without meta-
gradients, i.e. η = {}; using meta-gradients with η = {λ}; using meta-gradients with η = {γ}; and
using meta-gradients with η = {γ, λ}. The original IMPALA algorithm used a discount factor of
γ = 0.99; however, when we manually tuned the discount factor and found that a discount factor of
γ = 0.995 performed considerably better (see Appendix C). For a fair comparison, we tested our
meta-gradient algorithm in both cases. When the discount factor is not adapted, η = {} or η = {λ},
we used a fixed value of γ = 0.99 or γ = 0.995. When the discount factor is adapted, η = {γ} or
η = {γ, λ}, we cross-validate with a meta-parameter of γ 0 = 0.99 or γ 0 = 0.995 accordingly in
the meta-objective J 0 (Equation (14)). Manual tuning of the λ parameter did not have a significant
impact on performance and we therefore compared only to the original value of λ = 1.
We summarise the median human-normalised scores in Table 1; individual improvements on each
game, compared to the IMPALA baseline, are given in Appendix D.1; and individual plots demon-
strating the adaptation of γ and λ are provided in Appendix D.2. The meta-gradient RL algorithm
increased the median performance, compared to the baseline algorithm, by a margin between 30%
and 80% across “human starts” and “no-op starts" conditions, and with both γ = 0.99 and γ = 0.995.
We also verified the architecture choice of conditioning the value function v and policy π on the meta-
parameters η. We compared the proposed algorithm with an identical meta-gradient algorithm that
adapts the discount factor η = {γ}, but does not provide an embedding of the discount factor as an
input to π and v. For this experiment, we used a cross-validation discount factor of γ 0 = 0.995. The
human-normalised median score was only 183%, well below the IMPALA baseline with γ = 0.995
(211.9%), and much worse than the full meta-gradient algorithm that includes the discount factor
embedding (267.9%).
Finally, we compare against the state-of-the-art agent trained on Atari games, namely Rainbow [Hessel
et al., 2018], which combines DQN [Mnih et al., 2015] with double Q-learning [van Hasselt et al.,
2016, van Hasselt, 2010], prioritised replay [Schaul et al., 2016], dueling networks [Wang et al.,
2016b], multi-step targets [Sutton, 1988, Sutton and Barto, 2018], distributional RL [Bellemare
et al., 2017], and parameter noise for exploration [Fortunato et al., 2018]. Rainbow obtains median
human-normalised score of 153% on the human starts protocol and 223% on the no-ops protocol. In
contrast, the meta-gradient agent achieved a median score of 292.9% on human starts and 287.6% on
no-ops, with the same number (200M) of frames. We note, however, that there are many differences
between the two algorithms, including the deeper neural network architecture used in our work.

4     Related Work
Among the earliest studies on meta learning (or learning to learn [Thrun and Pratt, 1998]), Schmid-
huber [1987] applied genetic programming to itself to evolve better genetic programming algo-
rithms. Hochreiter et al. [2001] used recurrent neural networks like Long Short-Term Memory
(LSTM) [Hochreiter and Schmidhuber, 1997] as meta-learners. A recent direction of research has


                                                   7

## Page 8

been to meta-learn an optimiser using a recurrent parameterisation [Andrychowicz et al., 2016,
Wichrowska et al., 2017]. Duan et al. [2016] and Wang et al. [2016a] proposed to learn a recurrent
meta-policy that itself learns to solve the reinforcement learning problem, so that the recurrent
policy can generalise into new tasks faster than learning the policy from scratch. Model-Agnostic
Meta-Learning (MAML) [Finn et al., 2017a, Finn and Levine, 2018, Finn et al., 2017b, Grant et al.,
2018, Al-Shedivat et al., 2018] learns a good initialisation of the model that can adapt quickly to
other tasks within a few gradient update steps. These works focus on a multi-task setting in which
meta-learning takes place on a distribution of training tasks, to facilitate fast adaptation on an unseen
test task. In contrast, our work emphasises the (arguably) more fundamental problem of meta-learning
within a single task. In other words we return to the standard formulation of RL as maximising
rewards during a single lifetime of interactions with an environment.
Contemporaneously with our own work, Zheng et al. [2018] also propose a similar algorithm to learn
meta-parameters of the return: in their case an auxiliary reward function that is added to the external
rewards. They do not condition their value function or policy, and reuse the same samples for both
the update function and the cross-validation step – which may be problematic in stochastic domains
when the noise these updates becomes highly correlated.
There are many works focusing on adapting learning rate through gradient-based methods [Sutton,
1992, Schraudolph, 1999, Maclaurin et al., 2015, Pedregosa, 2016, Franceschi et al., 2017], Bayesian
optimisation methods [Snoek et al., 2012], or evolution based hyper-parameter tuning [Jaderberg
et al., 2017a, Elfwing et al., 2017]. In particular, Sutton [1992], introduced the idea of online cross-
validation; however, this method was limited in scope to adapting the learning rate for linear updates
in supervised learning (later extended to non-linear updates by Schraudolph [1999]); whereas we
focus on the fundamental problem of reinforcement learning, i.e., adapting the return function to
maximise the proxy returns we can achieve from the environment.
There has also been significant prior work on automatically adapting the bootstrapping parameter
λ. Singh and Dayan [1998] empirically analyse the effect of λ in terms of bias, variance and MSE.
Kearns and Singh [2000] derive upper bounds on the error of temporal-difference algorithms, and use
these bounds to derive schedules for λ. Downey and Sanner [2010] introduced a Bayesian model
averaging approach to scheduling λ. Konidaris et al. [2011] derive a maximum-likelihood estimator,
TD(γ), that weights the n-step returns according to the discount factor, leading to a parameter-free
algorithm for temporal-difference learning with linear function approximation. White and White
[2016] introduce an algorithm that explicitly estimates the bias and variance, and greedily adapts λ to
locally minimise the MSE of the λ-return. Unlike our meta-gradient approach, these prior approaches
exploit i.i.d. assumptions on the trajectory of experience that are not realistic in many applications.

5   Conclusion
In this work, we discussed how to learn the meta-parameters of a return function. Our meta-learning
algorithm runs online, while interacting with a single environment, and successfully adapts the return
to produce better performance. We demonstrated, by adjusting the meta-parameters of a state-of-
the-art deep learning algorithm, that we could achieve much higher performance than previously
observed on 57 Atari 2600 games from the Arcade Learning Environment.
Our proposed method is more general, and can be applied not just to the discount factor or bootstrap-
ping parameter, but also to other components of the return, and even more generally to the learning
update itself. Hyper-parameter tuning has been a thorn in the side of reinforcement learning research
for several decades. Our hope is that this approach will allow agents to automatically tune their own
hyper-parameters, by exposing them as meta-parameters of the learning update. This may also result
in better performance because the parameters can change over time and adapt to novel environments.

Acknowledgements
The authors would like to thank Matteo Hessel, Lasse Espeholt, Hubert Soyer, Dan Horgan, Aedan
Pope and Tim Harley for their kind engineering support; and Joseph Modayil, Andre Barreto for their
suggestions and comments on an early version of the paper.




                                                   8

## Page 9

References
M. Abadi, P. Barham, J. Chen, Z. Chen, A. Davis, J. Dean, M. Devin, S. Ghemawat, G. Irving,
 M. Isard, et al. TensorFlow: A system for large-scale machine learning. In OSDI, volume 16,
 pages 265–283, 2016.
M. Al-Shedivat, T. Bansal, Y. Burda, I. Sutskever, I. Mordatch, and P. Abbeel. Continuous adaptation
 via meta-learning in nonstationary and competitive environments. In ICLR, 2018.
M. Andrychowicz, M. Denil, S. Gomez, M. W. Hoffman, D. Pfau, T. Schaul, and N. de Freitas.
 Learning to learn by gradient descent by gradient descent. In NIPS, pages 3981–3989, 2016.
M. G. Bellemare, Y. Naddaf, J. Veness, and M. Bowling. The arcade learning environment: An
 evaluation platform for general agents. J. Artif. Intell. Res.(JAIR), 47:253–279, 2013.
M. G. Bellemare, W. Dabney, and R. Munos. A distributional perspective on reinforcement learning.
 In ICML, 2017.
D. P. Bertsekas and J. N. Tsitsiklis. Neuro-Dynamic Programming. Athena Scientific, 1996.
C. Downey and S. Sanner. Temporal difference bayesian model averaging: A bayesian perspective
  on adapting lambda. In ICML, pages 311–318. Citeseer, 2010.
Y. Duan, J. Schulman, X. Chen, P. L. Bartlett, I. Sutskever, and P. Abbeel. RL2 : Fast reinforcement
   learning via slow reinforcement learning. arXiv preprint arXiv:1611.02779, 2016.
S. Elfwing, E. Uchibe, and K. Doya. Online meta-learning by parallel algorithm competition. CoRR,
   abs/1702.07490, 2017.
L. Espeholt, H. Soyer, R. Munos, K. Simonyan, V. Mnih, T. Ward, Y. Doron, V. Firoiu, T. Harley,
  I. Dunning, et al. IMPALA: Scalable distributed Deep-RL with importance weighted actor-learner
  architectures. ICML, 2018.
C. Finn and S. Levine. Meta-learning and universality: Deep representations and gradient descent
  can approximate any learning algorithm. ICLR, 2018.
C. Finn, P. Abbeel, and S. Levine. Model-agnostic meta-learning for fast adaptation of deep networks.
  In ICML, 2017a.
C. Finn, T. Yu, T. Zhang, P. Abbeel, and S. Levine. One-shot visual imitation learning via meta-
  learning. In CoRL, 2017b.
M. Fortunato, M. G. Azar, B. Piot, J. Menick, I. Osband, A. Graves, V. Mnih, R. Munos, D. Hassabis,
  O. Pietquin, et al. Noisy networks for exploration. In ICLR, 2018.
L. Franceschi, M. Donini, P. Frasconi, and M. Pontil. Forward and reverse gradient-based hyperpa-
   rameter optimization. In ICML, 2017.
E. Grant, C. Finn, S. Levine, T. Darrell, and T. Griffiths. Recasting gradient-based meta-learning as
   hierarchical Bayes. ICLR, 2018.
A. Harutyunyan, M. G. Bellemare, T. Stepleton, and R. Munos. Q(λ) with off-policy corrections. In
  ALT, pages 305–320. Springer, 2016.
K. He, X. Zhang, S. Ren, and J. Sun. Deep residual learning for image recognition. In CVPR, pages
  770–778, 2016.
M. Hessel, J. Modayil, H. van Hasselt, T. Schaul, G. Ostrovski, W. Dabney, D. Horgan, B. Piot,
 M. Azar, and D. Silver. Rainbow: Combining improvements in deep reinforcement learning. In
 AAAI, 2018.
S. Hochreiter and J. Schmidhuber. Long short-term memory. Neural computation, 9(8):1735–1780,
  1997.
S. Hochreiter, A. S. Younger, and P. R. Conwell. Learning to learn using gradient descent. In ICANN,
   pages 87–94. Springer, 2001.


                                                 9

## Page 10

M. Jaderberg, V. Dalibard, S. Osindero, W. M. Czarnecki, J. Donahue, A. Razavi, O. Vinyals,
 T. Green, I. Dunning, K. Simonyan, et al. Population based training of neural networks. arXiv
 preprint arXiv:1711.09846, 2017a.
M. Jaderberg, V. Mnih, W. M. Czarnecki, T. Schaul, J. Z. Leibo, D. Silver, and K. Kavukcuoglu.
 Reinforcement learning with unsupervised auxiliary tasks. In ICLR, 2017b.
M. J. Kearns and S. P. Singh. Bias-variance error bounds for temporal difference updates. In COLT,
 pages 142–147, 2000.
D. P. Kingma and J. Ba. ADAM: A method for stochastic optimization. ICLR, 2015.
G. Konidaris, S. Niekum, and P. S. Thomas. TDγ : Re-evaluating complex backups in temporal
  difference learning. In NIPS, pages 2402–2410, 2011.
D. Maclaurin, D. Duvenaud, and R. Adams. Gradient-based hyperparameter optimization through
  reversible learning. In ICML, pages 2113–2122, 2015.
A. Mahmood. Incremental Off-policy Reinforcement Learning Algorithms. PhD thesis, University of
  Alberta, 2017.
V. Mnih, K. Kavukcuoglu, D. Silver, A. Graves, I. Antonoglou, D. Wierstra, and M. Riedmiller.
  Playing atari with deep reinforcement learning. NIPS workshop, 2013.
V. Mnih, K. Kavukcuoglu, D. Silver, A. A. Rusu, J. Veness, M. G. Bellemare, A. Graves, M. Ried-
   miller, A. K. Fidjeland, G. Ostrovski, et al. Human-level control through deep reinforcement
   learning. Nature, 518(7540):529, 2015.
V. Mnih, A. P. Badia, M. Mirza, A. Graves, T. Lillicrap, T. Harley, D. Silver, and K. Kavukcuoglu.
  Asynchronous methods for deep reinforcement learning. In ICML, pages 1928–1937, 2016.
R. Munos, T. Stepleton, A. Harutyunyan, and M. Bellemare. Safe and efficient off-policy reinforce-
  ment learning. In NIPS, pages 1054–1062, 2016.
A. Nair, P. Srinivasan, S. Blackwell, C. Alcicek, R. Fearon, A. De Maria, V. Panneershelvam,
  M. Suleyman, C. Beattie, S. Petersen, et al. Massively parallel methods for deep reinforcement
  learning. arXiv preprint arXiv:1507.04296, 2015.
F. Pedregosa. Hyperparameter optimization with approximate gradient. In ICML, pages 737–746,
   2016.
D. Precup, R. S. Sutton, and S. P. Singh. Eligibility traces for off-policy policy evaluation. In ICML,
  pages 759–766, 2000.
D. V. Prokhorov and D. C. Wunsch. Adaptive critic designs. TNN, 8(5):997–1007, 1997.
J. Randløv and P. Alstrøm. Learning to drive a bicycle using reinforcement learning and shaping. In
   ICML, volume 98, pages 463–471, 1998.
G. A. Rummery and M. Niranjan. On-line Q-learning using connectionist sytems. Technical Report
  CUED/F-INFENG-TR 166, Cambridge University, UK, 1994.
T. Schaul, D. Horgan, K. Gregor, and D. Silver. Universal value function approximators. In ICML,
   pages 1312–1320, 2015.
T. Schaul, J. Quan, I. Antonoglou, and D. Silver. Prioritized experience replay. In ICLR, 2016.
J. Schmidhuber. Evolutionary principles in self-referential learning, or on learning how to learn: the
   meta-meta-... hook. PhD thesis, Technische Universität München, 1987.
N. N. Schraudolph. Local gain adaptation in stochastic gradient descent. In ICANN. IET, 1999.
S. Singh and P. Dayan. Analytical mean squared error curves for temporal difference learning.
  Machine Learning, 32(1):5–40, 1998.


                                                  10

## Page 11

S. P. Singh, A. G. Barto, and N. Chentanez. Intrinsically motivated reinforcement learning. In NIPS,
   pages 1281–1288, 2005.
J. Snoek, H. Larochelle, and R. P. Adams. Practical Bayesian optimization of machine learning
   algorithms. In NIPS, pages 2951–2959, 2012.
R. S. Sutton. Learning to predict by the methods of temporal differences. Machine learning, 3(1):
  9–44, 1988.
R. S. Sutton. Adapting bias by gradient descent: An incremental version of delta-bar-delta. In AAAI,
  pages 171–176, 1992.
R. S. Sutton and A. G. Barto. Reinforcement learning: An introduction. MIT press Cambridge, 2018.
R. S. Sutton, A. R. Mahmood, D. Precup, and H. van Hasselt. A new Q(λ) with interim forward view
  and Monte Carlo equivalence. In ICML, pages 568–576, 2014.
R. S. Sutton, A. R. Mahmood, and M. White. An emphatic approach to the problem of off-policy
  temporal-difference learning. JMLR, 17(1):2603–2631, 2016.
S. Thrun and L. Pratt. Learning to learn. Springer Science & Business Media, 1998.
T. Tieleman and G. Hinton. Lecture 6.5-RMSProp: Divide the gradient by a running average of its
   recent magnitude. COURSERA: Neural networks for machine learning, 4(2):26–31, 2012.
H. van Hasselt. Double Q-learning. In NIPS, pages 2613–2621, 2010.
H. van Hasselt, A. Guez, and D. Silver. Deep reinforcement learning with double Q-learning. In
  AAAI, volume 16, pages 2094–2100, 2016.
H. van Seijen, H. van Hasselt, S. Whiteson, and M. Wiering. A theoretical and empirical analysis of
  Expected Sarsa. In ADPRL, pages 177–184, 2009.
J. X. Wang, Z. Kurth-Nelson, D. Tirumala, H. Soyer, J. Z. Leibo, R. Munos, C. Blundell, D. Kumaran,
   and M. Botvinick. Learning to reinforcement learn. arXiv preprint arXiv:1611.05763, 2016a.
Z. Wang, T. Schaul, M. Hessel, H. van Hasselt, M. Lanctot, and N. De Freitas. Dueling network
  architectures for deep reinforcement learning. ICML, 2016b.
M. White and A. White. A greedy approach to adapting the trace parameter for temporal difference
 learning. In AAMAS, pages 557–565, 2016.
O. Wichrowska, N. Maheswaranathan, M. W. Hoffman, S. G. Colmenarejo, M. Denil, N. de Freitas,
  and J. Sohl-Dickstein. Learned optimizers that scale and generalize. In ICML, 2017.
R. J. Williams. Simple statistical gradient-following algorithms for connectionist reinforcement
  learning. Machine Learning, 8(3-4):229–256, May 1992.
Z. Zheng, J. Oh, and S. Singh. On learning intrinsic rewards for policy gradient methods. arXiv
  preprint arXiv:1804.06459, 2018.




                                                11

## Page 12

A     Detailed Hyper-Parameters used in the Atari Experiments
In Table 2, we describe the details of the important hyper-parameters used in the Atari experiments.
The IMPALA hyper-parameter section is following Espeholt et al. [2018], which is provided here for
self-contained purpose. The hyper-parameters in meta-gradient section are obtained by a search on
six games (Beamrider, Breakout, Pong, Q*bert, Seaquest and Space Invaders) following common
practice in Deep RL Atari experiments [van Hasselt et al., 2016, Mnih et al., 2016, Wang et al.,
2016b]. All of the hyper-parameters are fixed across all Atari games.

         IMPALA hyper-parameter                               Value
         Network architecture                                 Deep ResNet
         Unroll length                                        20
         Batch size                                           32
         Baseline loss scaling (c)                            0.5
         Entropy cost (d)                                     0.01
         Learning rate (α)                                    0.0006
         RMSProp momentum                                     0.0
         RMSProp decay                                        0.99
         RMSProp                                             0.1
         Clip global gradient norm                            40.0
         Learning rate schedule                               Anneal linearly to 0
                                                              from beginning to end of training.
         Number of learners                                   1 (NVIDIA P100)
         Number of actors                                     80
         Meta-gradient hyper-parameter                        Value
         Trace decay (µ)                                      0
         Meta learning rate (β)                               0.001
         Meta optimiser                                       ADAM [Kingma and Ba, 2015]
         Meta batch size                                      8
         Meta update frequency                                along with every agent update
         Embedding size for η                                 16

                     Table 2: Detailed hyper-parameters for Atari experiments.



B     Implementation Details
B.1   V-trace Return

The λ-return [Sutton, 1988] is defined as
                     Gλt = Rt+1 + γt+1 (1 − λt+1 )v(St+1 ) + γt+1 λt+1 Gλt+1 .
This can be rewritten [Sutton et al., 2014] as
                            Gλt = v(St ) + δt + γt+1 λt+1 δt+1 + . . .
                                                              
                                             X ∞   k
                                                   Y
                                 = v(St ) +         γt+j λt+j  δt+k ,
                                             k=0    j=1
                                                                                   Q0
where δt = Rt+1 + γt+1 v(St+1 ) − v(St ), where we use the convention that           j=1 · = 1.

This return is on-policy. For some algorithms, especially policy-gradient methods, it is important that
we have an estimate for the current policy. But in the IMPALA architecture, the data may be slightly
stale before the learning algorithms consumes it. Then, off-policy corrections can be applied to make
the data on-policy again. In particular, IMPALA uses a v-trace return, defined by
                                                                   
                                           ∞
                                           X          Y k
                           Gλt = v(St ) +     ct+k       γt+j ct+j  δt+k ,
                                          k=0           j=1



                                                   12

## Page 13

t |St )
where ct = min (1, ρt ) and ρt = ππ(A                                             0
                                   0 (A |S ) , where π is the current policy and π is the (older) policy
                                       t   t
that was used to generate the data. Note that this return can be interpreted as an adaptive-λ return,
with a fixed adaptation scheme that depends only on the off-policy nature of the trajectory. A similar
scheme was proposed by Mahmood [2017].


B.2   Calculate the Meta-Gradient with Auto-Diff

An important fact to note in the proposed approach is that, the update rule for θ → θ0 in first-order
optimiser like Equation (9) is linear and differentiable. In modern machine learning frameworks
like TensorFlow [Abadi et al., 2016], we can alternatively obtain the meta-gradient specified in
Equation (2), by utilising the automatic differentiation functionality in the framework. The only
requirement is to rewrite the update operations so that the agent update can allow the gradient to
flow through, since the build-in update operations are typically not differentiable in the common
implementations.


B.3   Data Efficiency

In order to reduce the data we needed for meta learning, we can reuse the experiences for both agent
training and meta learning. For example, we can use experiences τ for updating θ into θ0 , validate the
performance of this update via evaluating J 0 on experiences τ 0 . Vice versa, we can swap the roles
of τ and τ 0 , then use experiences τ 0 for updating θ, and validate the performance of this update via
evaluating J 0 on experiences τ . In this way, the proposed algorithm does not require extra data other
than the ones used to train the agent parameter θ to conduct the meta learning update to η.


B.4   Running Speed

As for running speed, with one learner on NVIDIA P100 GPU and 80 actors on 80 CPU cores, our
method runs around 13k environment steps/second, compared to around 20k environment steps/second
of IMPALA baseline on the same hardware and software environments. We introduce around 35%
additional compute overhead from the meta-gradient updates, however with this minor overhead
we can boost the performance significantly. We’d like to highlight that the total wall clock time for
finishing 200 Million frames in each game is about 4 hours.


B.5   IMPALA

We used the IMPALA algorithm with the deep architecture and the experts mode of training. In this
mode, a separate agent is trained on each environment (i.e. the standard RL setting), as opposed to a
multi-task setting. Population-based training was not utilised by the IMPALA experts in Espeholt
et al. [2018]; we follow this convention. In principle, γ and λ could be exposed to population-based
training (PBT) [Jaderberg et al., 2017a], however, this would blow up the computation time by the
size of the population (24 in Espeholt et al. [2018]), which is beyond reach for typical experiments;
furthermore adaptation by PBT does not exploit the gradient and is therefore perhaps less likely scale
to larger meta-parameterisations.


C     Results of Grid Search of Discount Factor γ on Atari Experiments

We conduct simple grid search on the discount factor γ, i.e., let γ = 0.99, 0.995, 0.998, 0.999
respectively, and apply it in the IMPALA framework. The grid search of discount factor γ is to find
some good γ 0 (η 0 = γ 0 in this case) to be used in the meta-objective J 0 (τ 0 , θ0 , η 0 ), so that the meta
learning approach can have a good proxy to the true return to learn from.
As we can see from Table 3, the discount factor γ has huge impact on the agent performance.


                                                      13

## Page 14

Table 3: Performance comparison of IMPALA baseline with different discount factor γ, all scores are
human-normalised [Mnih et al., 2015, Wang et al., 2016b, van Hasselt et al., 2016].
                                                     Human starts    No-ops starts
                            Agents                     median          median
                 γ = 0.99 [Espeholt et al., 2018]      144.4%          191.8%
                           γ = 0.995                   211.9%          257.1%
                           γ = 0.998                   208.5%          210.7%
                           γ = 0.999                   114.9%          153.0%


D     Additional Experiment Results
D.1   Relative Performance Improvement in Individual Games

In this section, we provide the relative performance improvement of the meta-gradient algorithm
compared to the IMPALA baselines in individual Atari 2600 games. We show the results of adapt-
ing discount factor, i.e., η = {γ}, in Figure 2, and results of adapting both discount factor and
bootstrapping parameter, i.e., η = {γ, λ}, in Figure 3.




    -159% skiing
     -89% qbert
     -83% alien
     -56% zaxxon
     -33% ms_pacman
     -18% bowling
     -10% battle_zone
      -7% amidar
      -5% asterix
      -4% breakout
      -3% solaris
      -2% seaquest
      -1% road_runner
      -1% surround
      -0% montezuma_revenge
      -0% fishing_derby
       0% enduro
                                              freeway 0%
                                               atlantis 0%
                                                   krull 0%
                                              venture 0%
                                             frostbite 0%
                                    demon_attack 0%
                                        private_eye 0%
                                                  pong 1%
                                              gravitar 1%
                                     crazy_climber 1%
                                                boxing 1%
                                                 pitfall 1%
                                      double_dunk 2%
                                      video_pinball 2%
                                         tutankham 3%
                                         bank_heist 5%
                                 name_this_game 8%
                                                 hero 11%
                                       star_gunner 14%
                                  space_invaders 16%
                                        ice_hockey 17%
                                            riverraid 17%
                                          time_pilot 18%
                                             phoenix 20%
                                           defender 22%
                                  kung_fu_master 22%
                                        up_n_down 23%
                                           asteroids 24%
                                              assault 29%
                                          centipede 33%
                                        beam_rider 46%
                                              gopher 73%
                                    yars_revenge 91%
                                    wizard_of_wor 94%
                                               tennis 104%
                                         kangaroo 170%
                                          robotank 182%
                                            berzerk 686%
                              chopper_command 1226%
                                      jamesbond 2353%


Figure 2: The relative performance improvement of the meta-gradient algorithm, adapting discount
factor, i.e., η = {γ}, compared to the baseline IMPALA (γ = 0.99) in individual Atari 2600 games,
                                proposed−baseline
where the gain is given by max(human,baseline)−random [Wang et al., 2016b]. Improvement over 200% is
capped into 200% for visualisation.




                                                14

## Page 15

D.2
                                                                                                                                                                                                                                                                   -93% space_invaders
                                                                                                                                                                                                                                                                   -73% centipede
                                                                                                                                                                                                                                                                   -58% defender
                                                                                                                                                                                                                                                                   -50% qbert
                                                                                                                                                                                                                                                                   -46% alien
                                                                                                                                                                                                                                                                   -39% zaxxon
                                                                                                                                                                                                                                                                   -25% krull
                                                                                                                                                                                                                                                                   -18% bowling
                                                                                                                                                                                                                                                                   -13% bank_heist
                                                                                                                              Figure 3: The relative performance improvement of the meta-gradient algorithm, adapting both
                                                                                                                                                                                                                                                                   -12% beam_rider
                                                                                                                                                                                                                                                                   -10% time_pilot
                                                                                                                                                                                                                                                                    -9% robotank
                                                                                                            Training Curves
                                                                                                                                                                                                                                                                    -9% tutankham
                                                                                                                                                                                                                                                                    -8% ice_hockey
                                                                                                                                                                                                                                                                    -6% kung_fu_master
                                                                                                                                                                                                                                                                    -4% ms_pacman
                                                                                                                                                                                                                                                                    -3% battle_zone
                                                                                                                                                                                                                                            star_gunner -2%
                                                                                                                                                                                                                                                surround -2%
                                                                                                                                                                                                                                                    solaris -1%
                                                                                                                                                                                                                                           double_dunk -1%
                                                                                                                                                                                                                                                     pitfall -1%
                                                                                                                                                                                                                                                seaquest -1%
                                                                                                                                                                                                                                          fishing_derby -1%
                                                                                                                              discount factor and bootstrapping parameter, η = {γ, λ}, compared to the baseline IMPALA (γ =
                                                                                                                                                                                                                                   montezuma_revenge -0%
                                                                                                                                                                                                                                                  gravitar -0%
     In this section, we provide the training curves for two representative experiments: adapting η = {γ}



                                                                                                                                                                                                                                                  venture -0%
                                                                                                                                                                                                                                        demon_attack -0%
15                                                                                                                                                                                                                                                    pong -0%
                                                                                                                                                                                                                                                   enduro -0%
                                                                                                                                                                                                                                                  freeway 0%
                                                                                                                                                                                                                                                     skiing 0%
                                                                                                                                                                                                                                                   atlantis 0%
                                                                                                                                                                                                                                                breakout 1%
                                                                                                                                                                                                     proposed−baseline
                                                                                                                                                                                                                                                 frostbite 2%
                                                                                                                                                                                                                                             private_eye 2%
                                                                                                                                                                                                                                         crazy_climber 2%
                                                                                                                                                                                                                                      name_this_game 6%
                                                                                                                                                                                                                                            road_runner 8%
                                                                                                                                                                                                                                                  assault 10%
                                                                                                                                                                                                                                                  amidar 12%
                                                                                                                                                                                                                           [Wang
                                                                                                                                                                                                                                             jamesbond 15%
                                                                                                                                                                                                                                                riverraid 16%
                                                                                                                                                                                                                                         video_pinball 17%
                                                                                                                                                                                                                                         yars_revenge 23%
                                                                                                                              0.995) in individual Atari 2600 games, where the gain is given by max(human,baseline)−random



                                                                                                                                                                                                                                                      hero 33%
                                                                                                                                                                                                                                                  gopher 34%
                                                                                                                                                                                                                                                   asterix 35%
                                                                                                                                                                                                                                            up_n_down 36%
                                                                                                                                                                                                                                                   boxing 39%
                                                                                                                                                                                                                                        wizard_of_wor 57%
                                                                                                                                                                                                                                                phoenix 118%
                                                                                                                                                                                                                                                   tennis 130%
                                                                                                                                                                                                                                               asteroids 184%
                                                                                                                                                                                                                                              kangaroo 230%
                                                                                                                                                                                                                                   chopper_command 303%
                                                                                                                                                                                                                                                berzerk 748%
     with γ 0 = 0.99 (Figure 4) and adapting η = {γ, λ} with γ 0 = 0.995 (Figure 5).

                                                                                                                              et al., 2016b]. Improvement over 200% is capped into 200% for visualisation.

## Page 16

game                                                     γ                                    game                                                 γ                                               game                                                   γ                                           game                                                   γ
 18000
                        alien                              1.000
                                                                         γ
                                                                                              1400
                                                                                                                  amidar                         1.000
                                                                                                                                                                       γ
                                                                                                                                                                                                  35000
                                                                                                                                                                                                                      assault                       1.000
                                                                                                                                                                                                                                                                          γ
                                                                                                                                                                                                                                                                                                    800000
                                                                                                                                                                                                                                                                                                                        asterix                       1.000
                                                                                                                                                                                                                                                                                                                                                                            γ
              © ª
 16000   meta γ                                                                                                                                                                                                                                                                                     700000
         baseline                                                                             1200                                                                                                30000
 14000                                                     0.995                                                                                 0.995                                                                                              0.995                                                                                             0.995
                                                                                                                                                                                                                                                                                                    600000
                                                                                              1000                                                                                                25000
 12000
                                                           0.990                                                                                 0.990                                                                                              0.990                                           500000                                            0.990
 10000                                                                                         800                                                                                                20000
                                                                                                                                                                                                                                                                                                    400000
  8000                                                                                         600                                                                                                15000
                                                           0.985                                                                                 0.985                                                                                              0.985                                           300000                                            0.985
  6000
                                                                                               400                                                                                                10000
  4000                                                                                                                                                                                                                                                                                              200000
                                                           0.980                                                                                 0.980                                                                                              0.980                                                                                             0.980
  2000                                                                                         200                                                                                                 5000                                                                                             100000
     0                                                     0.975                                 0                                               0.975                                                0                                             0.975                                                0                                            0.975
              0.5        1.0        1.5              2.0           0.5   1.0   1.5                      0.5           1.0          1.5                     0.5         1.0         1.5                      0.5           1.0         1.5                     0.5         1.0         1.5                      0.5          1.0         1.5     2.0             0.5         1.0         1.5
140000
                      asteroids                  1e8
                                                           1.000
                                                                         γ           1e8
                                                                                           1000000
                                                                                                                  atlantis                1e8
                                                                                                                                                 1.000
                                                                                                                                                                       γ                  1e8
                                                                                                                                                                                                   1400
                                                                                                                                                                                                                     bank_heist              1e8
                                                                                                                                                                                                                                                    1.000
                                                                                                                                                                                                                                                                          γ                  1e8
                                                                                                                                                                                                                                                                                                     25000
                                                                                                                                                                                                                                                                                                                      battle_zone              1e8
                                                                                                                                                                                                                                                                                                                                                      1.000
                                                                                                                                                                                                                                                                                                                                                                            γ                  1e8
              © ª
         meta γ
120000   baseline                                                                                                                                                                                  1200
                                                           0.995                            800000                                               0.995                                                                                              0.995                                            20000                                            0.995
100000                                                                                                                                                                                             1000

 80000                                                     0.990                            600000                                               0.990                                              800                                             0.990                                            15000                                            0.990

 60000                                                     0.985                            400000                                               0.985                                              600                                             0.985                                            10000                                            0.985
 40000                                                                                                                                                                                              400
                                                           0.980                            200000                                               0.980                                                                                              0.980                                             5000                                            0.980
 20000                                                                                                                                                                                              200

     0                                                     0.975                                 0                                               0.975                                                0                                             0.975                                                0                                            0.975
              0.5        1.0        1.5                            0.5   1.0   1.5                      0.5           1.0          1.5                     0.5         1.0         1.5                      0.5           1.0         1.5     2.0             0.5         1.0         1.5                      0.5          1.0         1.5     2.0             0.5         1.0         1.5
 70000
                    beam_rider                   1e8
                                                           1.000
                                                                         γ           1e8
                                                                                             20000
                                                                                                                 berzerk                  1e8
                                                                                                                                                 1.000
                                                                                                                                                                       γ                  1e8
                                                                                                                                                                                                     65
                                                                                                                                                                                                                      bowling                1e8
                                                                                                                                                                                                                                                    1.000
                                                                                                                                                                                                                                                                          γ                  1e8
                                                                                                                                                                                                                                                                                                       100
                                                                                                                                                                                                                                                                                                                        boxing                 1e8
                                                                                                                                                                                                                                                                                                                                                      1.000
                                                                                                                                                                                                                                                                                                                                                                            γ                  1e8
              © ª
         meta γ                                                                                                                                                                                      60
 60000   baseline                                                                                                                                                                                                                                                                                       80
                                                           0.995                                                                                 0.995                                               55                                             0.995                                                                                             0.995
                                                                                             15000
 50000
                                                                                                                                                                                                     50                                                                                                 60
 40000                                                     0.990                                                                                 0.990                                                                                              0.990                                                                                             0.990
                                                                                                                                                                                                     45
                                                                                             10000                                                                                                                                                                                                      40
 30000                                                                                                                                                                                               40
                                                           0.985                                                                                 0.985                                                                                              0.985                                                                                             0.985
                                                                                                                                                                                                     35                                                                                                 20
 20000
                                                                                              5000                                                                                                   30
                                                           0.980                                                                                 0.980                                                                                              0.980                                                0                                            0.980
 10000                                                                                                                                                                                               25
     0                                                     0.975                                 0                                               0.975                                               20                                             0.975                                               20                                            0.975
              0.5        1.0        1.5                            0.5   1.0   1.5                      0.5           1.0          1.5     2.0             0.5         1.0         1.5                      0.5           1.0         1.5     2.0             0.5         1.0         1.5                      0.5          1.0         1.5     2.0             0.5         1.0         1.5
   900
                      breakout                   1e8
                                                           1.000
                                                                         γ           1e8
                                                                                             18000
                                                                                                                centipede                 1e8
                                                                                                                                                 1.000
                                                                                                                                                                       γ                  1e8
                                                                                                                                                                                                 350000
                                                                                                                                                                                                                  chopper_command            1e8
                                                                                                                                                                                                                                                    1.000
                                                                                                                                                                                                                                                                          γ                  1e8
                                                                                                                                                                                                                                                                                                    160000
                                                                                                                                                                                                                                                                                                                     crazy_climber             1e8
                                                                                                                                                                                                                                                                                                                                                      1.000
                                                                                                                                                                                                                                                                                                                                                                            γ                  1e8
              © ª
   800   meta γ                                                                              16000                                                                                                                                                                                                  140000
         baseline                                                                                                                                                                                300000
   700                                                     0.995                                                                                 0.995                                                                                              0.995                                                                                             0.995
                                                                                             14000                                                                                                                                                                                                  120000
                                                                                                                                                                                                 250000
   600
                                                           0.990                             12000                                               0.990                                                                                              0.990                                           100000                                            0.990
   500                                                                                                                                                                                           200000
                                                                                             10000                                                                                                                                                                                                   80000
   400                                                                                                                                                                                           150000
                                                           0.985                              8000                                               0.985                                                                                              0.985                                            60000                                            0.985
   300
                                                                                                                                                                                                 100000
   200                                                                                        6000                                                                                                                                                                                                   40000
                                                           0.980                                                                                 0.980                                                                                              0.980                                                                                             0.980
   100                                                                                        4000                                                                                                50000                                                                                              20000
     0                                                     0.975                              2000                                               0.975                                                0                                             0.975                                                0                                            0.975
              0.5        1.0        1.5                            0.5   1.0   1.5                      0.5           1.0          1.5                     0.5         1.0         1.5                      0.5           1.0         1.5                     0.5         1.0         1.5                      0.5          1.0         1.5                     0.5         1.0         1.5
450000
                      defender                   1e8
                                                           1.000
                                                                         γ           1e8
                                                                                            140000
                                                                                                               demon_attack               1e8
                                                                                                                                                 1.000
                                                                                                                                                                       γ                  1e8
                                                                                                                                                                                                      5
                                                                                                                                                                                                                    double_dunk              1e8
                                                                                                                                                                                                                                                    1.000
                                                                                                                                                                                                                                                                          γ                  1e8
                                                                                                                                                                                                                                                                                                      0.06
                                                                                                                                                                                                                                                                                                                        enduro                 1e8
                                                                                                                                                                                                                                                                                                                                                      1.000
                                                                                                                                                                                                                                                                                                                                                                            γ                  1e8
              © ª
400000   meta γ
         baseline                                                                           120000                                                                                                                                                                                                    0.04
350000                                                     0.995                                                                                 0.995                                                0                                             0.995                                                                                             0.995
                                                                                            100000
300000                                                                                                                                                                                                                                                                                                0.02
                                                           0.990                             80000                                               0.990                                                5                                             0.990                                                                                             0.990
250000
                                                                                                                                                                                                                                                                                                      0.00
200000                                                                                       60000
                                                           0.985                                                                                 0.985                                               10                                             0.985                                                                                             0.985
150000                                                                                                                                                                                                                                                                                                0.02
                                                                                             40000
100000                                                     0.980                                                                                 0.980                                               15                                             0.980                                                                                             0.980
                                                                                             20000                                                                                                                                                                                                    0.04
 50000
     0                                                     0.975                                 0                                               0.975                                               20                                             0.975                                             0.06                                            0.975
              0.5        1.0        1.5                            0.5   1.0   1.5                      0.5           1.0          1.5                     0.5         1.0         1.5                      0.5           1.0         1.5                     0.5         1.0         1.5                      0.5          1.0         1.5     2.0             0.5         1.0         1.5
    60
                    fishing_derby                1e8
                                                           1.000
                                                                         γ           1e8
                                                                                             0.045
                                                                                                                 freeway                  1e8
                                                                                                                                                 1.000
                                                                                                                                                                       γ                  1e8
                                                                                                                                                                                                    400
                                                                                                                                                                                                                      frostbite              1e8
                                                                                                                                                                                                                                                    1.000
                                                                                                                                                                                                                                                                          γ                  1e8
                                                                                                                                                                                                                                                                                                    120000
                                                                                                                                                                                                                                                                                                                        gopher                 1e8
                                                                                                                                                                                                                                                                                                                                                      1.000
                                                                                                                                                                                                                                                                                                                                                                            γ                  1e8

    40                                                                                       0.040                                                                                                  350
                                                           0.995                                                                                 0.995                                                                                              0.995                                           100000                                            0.995
    20                                                                                       0.035
                                                                                                                                                                                                    300
                                                                                             0.030                                                                                                                                                                                                   80000
     0                                                     0.990                                                                                 0.990                                                                                              0.990                                                                                             0.990
                                                                                             0.025                                                                                                  250
    20                                                                                                                                                                                                                                                                                               60000
                                                                                             0.020                                                                                                  200
    40                                                     0.985                                                                                 0.985                                                                                              0.985                                                                                             0.985
                                                                                             0.015                                                                                                                                                                                                   40000
                                                                                                                                                                                                    150
    60                                                                                       0.010
                                               © ª         0.980                                                                                 0.980                                                                                              0.980                                            20000                                            0.980
    80                                    meta γ                                             0.005                                                                                                  100
                                          baseline
   100                                                     0.975                             0.000                                               0.975                                               50                                             0.975                                                0                                            0.975
              0.5        1.0        1.5              2.0           0.5   1.0   1.5                      0.5           1.0          1.5     2.0             0.5         1.0         1.5                      0.5           1.0         1.5     2.0             0.5         1.0         1.5                      0.5          1.0         1.5                     0.5         1.0         1.5
   700
                      gravitar                   1e8
                                                           1.000
                                                                         γ           1e8
                                                                                             40000
                                                                                                                     hero                 1e8
                                                                                                                                                 1.000
                                                                                                                                                                       γ                  1e8
                                                                                                                                                                                                     10
                                                                                                                                                                                                                     ice_hockey              1e8
                                                                                                                                                                                                                                                    1.000
                                                                                                                                                                                                                                                                          γ                  1e8
                                                                                                                                                                                                                                                                                                     16000
                                                                                                                                                                                                                                                                                                                       jamesbond               1e8
                                                                                                                                                                                                                                                                                                                                                      1.000
                                                                                                                                                                                                                                                                                                                                                                            γ                  1e8
              © ª
         meta γ                                                                              35000                                                                                                                                                                                                   14000
   600   baseline                                          0.995                                                                                 0.995                                                5                                             0.995                                                                                             0.995
                                                                                             30000                                                                                                                                                                                                   12000
   500
                                                           0.990                             25000                                               0.990                                                0                                             0.990                                            10000                                            0.990
   400                                                                                       20000                                                                                                                                                                                                    8000
                                                           0.985                             15000                                               0.985                                                5                                             0.985                                             6000                                            0.985
   300
                                                                                             10000                                                                                                                                                                                                    4000
   200                                                     0.980                                                                                 0.980                                               10                                             0.980                                                                                             0.980
                                                                                              5000                                                                                                                                                                                                    2000
   100                                                     0.975                                 0                                               0.975                                               15                                             0.975                                                0                                            0.975
              0.5        1.0        1.5              2.0           0.5   1.0   1.5                      0.5           1.0          1.5     2.0             0.5         1.0         1.5                      0.5           1.0         1.5                     0.5         1.0         1.5                      0.5          1.0         1.5                     0.5         1.0         1.5
 12000
                     kangaroo                    1e8
                                                           1.000
                                                                         γ           1e8
                                                                                              9000
                                                                                                                     krull                1e8
                                                                                                                                                 1.000
                                                                                                                                                                       γ                  1e8
                                                                                                                                                                                                  70000
                                                                                                                                                                                                                   kung_fu_master            1e8
                                                                                                                                                                                                                                                    1.000
                                                                                                                                                                                                                                                                          γ                  1e8
                                                                                                                                                                                                                                                                                                         6
                                                                                                                                                                                                                                                                                                                   montezuma_revenge           1e8
                                                                                                                                                                                                                                                                                                                                                      1.000
                                                                                                                                                                                                                                                                                                                                                                            γ                  1e8
              © ª
         meta γ
 10000   baseline                                                                             8000                                                                                                60000                                                                                                  5
                                                           0.995                                                                                 0.995                                                                                              0.995                                                                                             0.995
                                                                                              7000                                                                                                50000
  8000                                                                                                                                                                                                                                                                                                   4
                                                           0.990                              6000                                               0.990                                            40000                                             0.990                                                                                             0.990
  6000                                                                                                                                                                                                                                                                                                   3
                                                           0.985                              5000                                               0.985                                            30000                                             0.985                                                                                             0.985
  4000                                                                                                                                                                                                                                                                                                   2
                                                                                              4000                                                                                                20000
  2000                                                     0.980                                                                                 0.980                                                                                              0.980                                                1                                            0.980
                                                                                              3000                                                                                                10000

     0                                                     0.975                              2000                                               0.975                                                0                                             0.975                                                0                                            0.975
              0.5        1.0        1.5                            0.5   1.0   1.5                      0.5           1.0          1.5     2.0             0.5         1.0         1.5                      0.5           1.0         1.5                     0.5         1.0         1.5                      0.5          1.0         1.5                     0.5         1.0         1.5
  7000
                    ms_pacman                    1e8
                                                           1.000
                                                                         γ           1e8
                                                                                             25000
                                                                                                              name_this_game              1e8
                                                                                                                                                 1.000
                                                                                                                                                                       γ                  1e8
                                                                                                                                                                                                 400000
                                                                                                                                                                                                                      phoenix                1e8
                                                                                                                                                                                                                                                    1.000
                                                                                                                                                                                                                                                                          γ                  1e8
                                                                                                                                                                                                                                                                                                         0
                                                                                                                                                                                                                                                                                                                         pitfall               1e8
                                                                                                                                                                                                                                                                                                                                                      1.000
                                                                                                                                                                                                                                                                                                                                                                            γ                  1e8
              © ª
         meta γ                                                                                                                                                                                  350000                                                                                                 20
  6000   baseline                                          0.995                             20000                                               0.995                                                                                              0.995                                                                                             0.995
                                                                                                                                                                                                 300000                                                                                                 40
  5000
                                                           0.990                             15000                                               0.990                                           250000                                             0.990                                               60                                            0.990
  4000
                                                                                                                                                                                                 200000                                                                                                 80
  3000                                                     0.985                             10000                                               0.985                                                                                              0.985                                                                                             0.985
                                                                                                                                                                                                 150000                                                                                                100
  2000
                                                                                                                                                                                                 100000                                                                                                120
                                                           0.980                              5000                                               0.980                                                                                              0.980                                                                                             0.980
  1000                                                                                                                                                                                            50000                                                                                                140
     0                                                     0.975                                 0                                               0.975                                                0                                             0.975                                              160                                            0.975
              0.5        1.0        1.5              2.0           0.5   1.0   1.5                      0.5           1.0          1.5                     0.5         1.0         1.5                      0.5           1.0         1.5                     0.5         1.0         1.5                      0.5          1.0         1.5                     0.5         1.0         1.5
    30
                        pong                     1e8
                                                           1.000
                                                                         γ           1e8
                                                                                               400
                                                                                                                private_eye               1e8
                                                                                                                                                 1.000
                                                                                                                                                                       γ                  1e8
                                                                                                                                                                                                  30000
                                                                                                                                                                                                                       qbert                 1e8
                                                                                                                                                                                                                                                    1.000
                                                                                                                                                                                                                                                                          γ                  1e8
                                                                                                                                                                                                                                                                                                     35000
                                                                                                                                                                                                                                                                                                                        riverraid              1e8
                                                                                                                                                                                                                                                                                                                                                      1.000
                                                                                                                                                                                                                                                                                                                                                                            γ                  1e8
                                                                                               350                                                                                                                                                                                                   30000
    20                                                     0.995                                                                                 0.995                                            25000                                             0.995                                                                                             0.995
                                                                                               300
                                                                                                                                                                                                                                                                                                     25000
    10                                                                                         250                                                                                                20000
                                                           0.990                                                                                 0.990                                                                                              0.990                                            20000                                            0.990
                                                                                               200
     0                                                                                                                                                                                            15000
                                                                                               150                                                                                                                                                                                                   15000
                                                           0.985                                                                                 0.985                                                                                              0.985                                                                                             0.985
    10                                                                                         100                                                                                                10000
                                                                                                                                                                                                                                                                                                     10000
                                               © ª         0.980                                50                                               0.980                                                                                              0.980                                                                                             0.980
    20                                    meta γ                                                                                                                                                   5000                                                                                               5000
                                                                                                 0
                                          baseline
    30                                                     0.975                                50                                               0.975                                                0                                             0.975                                                0                                            0.975
              0.5        1.0        1.5                            0.5   1.0   1.5                      0.5           1.0          1.5                     0.5         1.0         1.5                      0.5           1.0         1.5     2.0             0.5         1.0         1.5                      0.5          1.0         1.5                     0.5         1.0         1.5
 60000
                    road_runner                  1e8
                                                           1.000
                                                                         γ           1e8
                                                                                                35
                                                                                                                 robotank                 1e8
                                                                                                                                                 1.000
                                                                                                                                                                       γ                  1e8
                                                                                                                                                                                                   1800
                                                                                                                                                                                                                      seaquest               1e8
                                                                                                                                                                                                                                                    1.000
                                                                                                                                                                                                                                                                          γ                  1e8
                                                                                                                                                                                                                                                                                                      5000
                                                                                                                                                                                                                                                                                                                         skiing                1e8
                                                                                                                                                                                                                                                                                                                                                      1.000
                                                                                                                                                                                                                                                                                                                                                                            γ                  1e8
              © ª
         meta γ                                                                                                                                                                                    1600
 50000   baseline                                                                               30                                                                                                                                                                                                   10000
                                                           0.995                                                                                 0.995                                             1400                                             0.995                                                                                             0.995
                                                                                                25
 40000                                                                                                                                                                                             1200                                                                                              15000
                                                           0.990                                20                                               0.990                                                                                              0.990                                                                                             0.990
                                                                                                                                                                                                   1000
 30000                                                                                                                                                                                                                                                                                               20000
                                                                                                15                                                                                                  800
                                                           0.985                                                                                 0.985                                                                                              0.985                                                                                             0.985
 20000                                                                                                                                                                                              600                                                                                              25000
                                                                                                10
                                                           0.980                                                                                 0.980                                              400                                             0.980                                                                                             0.980
 10000                                                                                           5                                                                                                                                                                                                   30000
                                                                                                                                                                                                    200
     0                                                     0.975                                 0                                               0.975                                                0                                             0.975                                            35000                                            0.975
              0.5        1.0        1.5              2.0           0.5   1.0   1.5                      0.5           1.0          1.5                     0.5         1.0         1.5     2.0              0.5           1.0         1.5     2.0             0.5         1.0         1.5                      0.5          1.0         1.5     2.0             0.5         1.0         1.5
  3000
                       solaris                   1e8
                                                           1.000
                                                                         γ           1e8
                                                                                             50000
                                                                                                              space_invaders              1e8
                                                                                                                                                 1.000
                                                                                                                                                                       γ                  1e8
                                                                                                                                                                                                 250000
                                                                                                                                                                                                                    star_gunner              1e8
                                                                                                                                                                                                                                                    1.000
                                                                                                                                                                                                                                                                          γ                  1e8
                                                                                                                                                                                                                                                                                                         8
                                                                                                                                                                                                                                                                                                                        surround               1e8
                                                                                                                                                                                                                                                                                                                                                      1.000
                                                                                                                                                                                                                                                                                                                                                                            γ                  1e8
              © ª
         meta γ                                                                                                                                                                                                                                                                                          6
  2800   baseline                                          0.995                             40000                                               0.995                                           200000                                             0.995                                                                                             0.995
                                                                                                                                                                                                                                                                                                         4
  2600                                                                                                                                                                                                                                                                                                   2
                                                           0.990                             30000                                               0.990                                           150000                                             0.990                                                                                             0.990
                                                                                                                                                                                                                                                                                                         0
  2400
                                                                                                                                                                                                                                                                                                         2
                                                           0.985                             20000                                               0.985                                           100000                                             0.985                                                                                             0.985
  2200                                                                                                                                                                                                                                                                                                   4
                                                           0.980                             10000                                               0.980                                            50000                                             0.980                                                6                                            0.980
  2000
                                                                                                                                                                                                                                                                                                         8
  1800                                                     0.975                                 0                                               0.975                                                0                                             0.975                                               10                                            0.975
              0.5        1.0        1.5                            0.5   1.0   1.5                      0.5           1.0          1.5                     0.5         1.0         1.5                      0.5           1.0         1.5                     0.5         1.0         1.5     2.0              0.5          1.0         1.5                     0.5         1.0         1.5
    30
                       tennis                    1e8
                                                           1.000
                                                                         γ           1e8
                                                                                             60000
                                                                                                                time_pilot                1e8
                                                                                                                                                 1.000
                                                                                                                                                                       γ                  1e8
                                                                                                                                                                                                    350
                                                                                                                                                                                                                     tutankham               1e8
                                                                                                                                                                                                                                                    1.000
                                                                                                                                                                                                                                                                          γ                  1e8
                                                                                                                                                                                                                                                                                                    350000
                                                                                                                                                                                                                                                                                                                       up_n_down               1e8
                                                                                                                                                                                                                                                                                                                                                      1.000
                                                                                                                                                                                                                                                                                                                                                                            γ                  1e8
              © ª
         meta γ
    20   baseline                                                                            50000                                                                                                  300                                                                                             300000
                                                           0.995                                                                                 0.995                                                                                              0.995                                                                                             0.995
                                                                                                                                                                                                    250                                                                                             250000
    10                                                                                       40000
                                                           0.990                                                                                 0.990                                              200                                             0.990                                           200000                                            0.990
     0                                                                                       30000
                                                           0.985                                                                                 0.985                                              150                                             0.985                                           150000                                            0.985
    10                                                                                       20000
                                                                                                                                                                                                    100                                                                                             100000
    20                                                     0.980                             10000                                               0.980                                                                                              0.980                                                                                             0.980
                                                                                                                                                                                                     50                                                                                              50000

    30                                                     0.975                                 0                                               0.975                                                0                                             0.975                                                0                                            0.975
              0.5        1.0        1.5                            0.5   1.0   1.5                      0.5           1.0          1.5                     0.5         1.0         1.5                      0.5           1.0         1.5     2.0             0.5         1.0         1.5                      0.5          1.0         1.5                     0.5         1.0         1.5
  0.06
                      venture                    1e8
                                                           1.000
                                                                         γ           1e8
                                                                                            600000
                                                                                                               video_pinball              1e8
                                                                                                                                                 1.000
                                                                                                                                                                       γ                  1e8
                                                                                                                                                                                                  25000
                                                                                                                                                                                                                   wizard_of_wor             1e8
                                                                                                                                                                                                                                                    1.000
                                                                                                                                                                                                                                                                          γ                  1e8
                                                                                                                                                                                                                                                                                                    160000
                                                                                                                                                                                                                                                                                                                      yars_revenge             1e8
                                                                                                                                                                                                                                                                                                                                                      1.000
                                                                                                                                                                                                                                                                                                                                                                            γ                  1e8
                                               © ª
                                          meta γ                                                                                                                                                                                                                                                    140000
  0.04                                    baseline         0.995                            500000                                               0.995                                            20000                                             0.995                                                                                             0.995
                                                                                                                                                                                                                                                                                                    120000
  0.02                                                                                      400000
                                                           0.990                                                                                 0.990                                            15000                                             0.990                                           100000                                            0.990
  0.00                                                                                      300000                                                                                                                                                                                                   80000
                                                           0.985                                                                                 0.985                                            10000                                             0.985                                            60000                                            0.985
  0.02                                                                                      200000
                                                                                                                                                                                                                                                                                                     40000
  0.04                                                     0.980                            100000                                               0.980                                             5000                                             0.980                                                                                             0.980
                                                                                                                                                                                                                                                                                                     20000
  0.06                                                     0.975                                 0                                               0.975                                                0                                             0.975                                                0                                            0.975
              0.5        1.0        1.5                            0.5   1.0   1.5                      0.5           1.0          1.5                     0.5         1.0         1.5                      0.5           1.0         1.5                     0.5         1.0         1.5                      0.5          1.0         1.5                     0.5         1.0         1.5
                       zaxxon                    1e8                     γ           1e8                                                  1e8                                             1e8                                                1e8                                             1e8                                               1e8                                             1e8
 35000
              © ª
                                                           1.000                             1.0                                             1.0                                             1.0                                                1.0                                             1.0                                               1.0
         meta γ
 30000   baseline                                          0.995                             0.8                                             0.8                                             0.8                                                0.8                                             0.8                                               0.8
 25000

 20000                                                     0.990                             0.6                                             0.6                                             0.6                                                0.6                                             0.6                                               0.6
 15000                                                     0.985                             0.4                                             0.4                                             0.4                                                0.4                                             0.4                                               0.4
 10000

  5000
                                                           0.980                             0.2                                             0.2                                             0.2                                                0.2                                             0.2                                               0.2
     0                                                     0.975                             0.0                                             0.0                                             0.0                                                0.0                                             0.0                                               0.0
              0.5        1.0        1.5
                                                 1e8
                                                                   0.5   1.0   1.5
                                                                                     1e8        0.0   0.2      0.4           0.6    0.8   1.0 0.0        0.2     0.4         0.6    0.8   1.0 0.0         0.2       0.4         0.6    0.8   1.0 0.0        0.2     0.4         0.6    0.8   1.0 0.0         0.2      0.4         0.6    0.8   1.0 0.0        0.2     0.4         0.6    0.8   1.0


                                                                                                                                                                                                                                      0
Figure 4: Training curves for meta learning η = {γ} on γ = 0.99. We provide the comparison of
scores against baseline, and the change of γ for each game. Best viewed in electronic version.




                                                                                                                                                                                          16

## Page 17

game                                                        γ                                    λ                          game                                              γ                              λ                           game                                              γ                                λ
 25000
                           alien                             1.000
                                                                           γ
                                                                                               1.00
                                                                                                            λ
                                                                                                                                    1200
                                                                                                                                                   amidar                     1.000
                                                                                                                                                                                             γ
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ
                                                                                                                                                                                                                                                30000
                                                                                                                                                                                                                                                                 assault                    1.000
                                                                                                                                                                                                                                                                                                          γ
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ
              ©      ª
         meta γ, λ
 20000
         baseline                                            0.995                             0.99
                                                                                                                                    1000
                                                                                                                                                                              0.995                            0.99
                                                                                                                                                                                                                                                25000
                                                                                                                                                                                                                                                                                            0.995                             0.99

                                                                                                                                     800                                                                                                        20000
 15000                                                       0.990                             0.98                                                                           0.990                            0.98                                                                         0.990                             0.98
                                                                                                                                     600                                                                                                        15000
 10000                                                       0.985                             0.97                                                                           0.985                            0.97                                                                         0.985                             0.97
                                                                                                                                     400                                                                                                        10000

  5000                                                       0.980                             0.96                                                                           0.980                            0.96                                                                         0.980                             0.96
                                                                                                                                     200                                                                                                         5000


     0                                                       0.975                             0.95                                    0                                      0.975                            0.95                                 0                                       0.975                             0.95
             0.5             1.0      1.5                            0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5                   0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5                   0.5   1.0   1.5                  0.5   1.0   1.5

900000
                          asterix               1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                  140000
                                                                                                                                                  asteroids           1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8
                                                                                                                                                                                                                                              1000000
                                                                                                                                                                                                                                                                atlantis            1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8
                                            ©      ª
800000                                 meta γ, λ
                                       baseline                                                                                   120000
700000                                                       0.995                             0.99                                                                           0.995                            0.99                            800000                                       0.995                             0.99
                                                                                                                                  100000
600000
                                                             0.990                             0.98                                                                           0.990                            0.98                            600000                                       0.990                             0.98
500000                                                                                                                             80000

400000                                                                                                                             60000
                                                             0.985                             0.97                                                                           0.985                            0.97                            400000                                       0.985                             0.97
300000
                                                                                                                                   40000
200000                                                       0.980                             0.96                                                                           0.980                            0.96                            200000                                       0.980                             0.96
                                                                                                                                   20000
100000

     0                                                       0.975                             0.95                                    0                                      0.975                            0.95                                 0                                       0.975                             0.95
             0.5             1.0      1.5                            0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5                   0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5                   0.5   1.0   1.5                  0.5   1.0   1.5

  1400
                         bank_heist             1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                   20000
                                                                                                                                                 battle_zone          1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8
                                                                                                                                                                                                                                                70000
                                                                                                                                                                                                                                                               beam_rider           1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8

  1200                                                                                                                                                                                                                                          60000
                                                             0.995                             0.99                                                                           0.995                            0.99                                                                         0.995                             0.99
                                                                                                                                   15000
  1000                                                                                                                                                                                                                                          50000

                                                             0.990                             0.98                                                                           0.990                            0.98                                                                         0.990                             0.98
   800                                                                                                                                                                                                                                          40000
                                                                                                                                   10000
   600                                                                                                                                                                                                                                          30000
                                                             0.985                             0.97                                                                           0.985                            0.97                                                                         0.985                             0.97

   400                                                                                                                                                                                                                                          20000
                                                                                                                                    5000
                                            ©      ª         0.980                             0.96                                                                           0.980                            0.96                                                                         0.980                             0.96
   200                                 meta γ, λ                                                                                                                                                                                                10000
                                       baseline
     0                                                       0.975                             0.95                                    0                                      0.975                            0.95                                 0                                       0.975                             0.95
             0.5             1.0      1.5              2.0           0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5     2.0           0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5                   0.5   1.0   1.5                  0.5   1.0   1.5

 25000
                          berzerk               1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                      80
                                                                                                                                                   bowling            1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8
                                                                                                                                                                                                                                                  100
                                                                                                                                                                                                                                                                 boxing             1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8
              ©      ª
         meta γ, λ
 20000
         baseline                                            0.995                             0.99
                                                                                                                                      70
                                                                                                                                                                              0.995                            0.99
                                                                                                                                                                                                                                                   80
                                                                                                                                                                                                                                                                                            0.995                             0.99

                                                                                                                                      60                                                                                                           60
 15000                                                       0.990                             0.98                                                                           0.990                            0.98                                                                         0.990                             0.98
                                                                                                                                      50                                                                                                           40
 10000                                                       0.985                             0.97                                                                           0.985                            0.97                                                                         0.985                             0.97
                                                                                                                                      40                                                                                                           20

  5000                                                       0.980                             0.96                                                                           0.980                            0.96                                                                         0.980                             0.96
                                                                                                                                      30                                                                                                            0


     0                                                       0.975                             0.95                                   20                                      0.975                            0.95                                20                                       0.975                             0.95
             0.5             1.0      1.5              2.0           0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5                   0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5     2.0           0.5   1.0   1.5                  0.5   1.0   1.5

   800
                         breakout               1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                  250000
                                                                                                                                                  centipede           1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8
                                                                                                                                                                                                                                               400000
                                                                                                                                                                                                                                                          chopper_command           1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8

   700                                                                                                                                                                                                                                         350000
                                                             0.995                             0.99                               200000                                      0.995                            0.99                                                                         0.995                             0.99
   600                                                                                                                                                                                                                                         300000

   500                                                       0.990                             0.98                               150000                                      0.990                            0.98                            250000                                       0.990                             0.98
   400                                                                                                                                                                                                                                         200000

   300                                                       0.985                             0.97                               100000                                      0.985                            0.97                            150000                                       0.985                             0.97

   200                                                                                                                                                                                                                                         100000
                                            ©      ª         0.980                             0.96                                50000                                      0.980                            0.96                                                                         0.980                             0.96
   100                                 meta γ, λ                                                                                                                                                                                                50000
                                       baseline
     0                                                       0.975                             0.95                                    0                                      0.975                            0.95                                 0                                       0.975                             0.95
             0.5             1.0      1.5              2.0           0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5                   0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5                   0.5   1.0   1.5                  0.5   1.0   1.5

160000
                    crazy_climber               1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                  450000
                                                                                                                                                  defender            1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8
                                                                                                                                                                                                                                               140000
                                                                                                                                                                                                                                                              demon_attack          1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8

140000                                                                                                                            400000
                                                                                                                                                                                                                                               120000
                                                             0.995                             0.99                               350000                                      0.995                            0.99                                                                         0.995                             0.99
120000
                                                                                                                                                                                                                                               100000
                                                                                                                                  300000
100000                                                       0.990                             0.98                                                                           0.990                            0.98                                                                         0.990                             0.98
                                                                                                                                  250000                                                                                                        80000
 80000
                                                                                                                                  200000                                                                                                        60000
 60000                                                       0.985                             0.97                                                                           0.985                            0.97                                                                         0.985                             0.97
                                                                                                                                  150000
                                                                                                                                                                                                                                                40000
 40000
              ©      ª                                       0.980                             0.96                               100000                                      0.980                            0.96                                                                         0.980                             0.96
 20000   meta γ, λ                                                                                                                 50000
                                                                                                                                                                                                                                                20000
         baseline
     0                                                       0.975                             0.95                                    0                                      0.975                            0.95                                 0                                       0.975                             0.95
             0.5             1.0      1.5                            0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5                   0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5                   0.5   1.0   1.5                  0.5   1.0   1.5

     5
                     double_dunk                1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                    0.06
                                                                                                                                                   enduro             1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8
                                                                                                                                                                                                                                                   60
                                                                                                                                                                                                                                                              fishing_derby         1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8
              ©      ª
         meta γ, λ                                                                                                                                                                                                                                 40
     0
         baseline                                            0.995                             0.99
                                                                                                                                    0.04
                                                                                                                                                                              0.995                            0.99                                                                         0.995                             0.99
                                                                                                                                                                                                                                                   20
                                                                                                                                    0.02
     5                                                       0.990                             0.98                                                                           0.990                            0.98                                 0                                       0.990                             0.98
                                                                                                                                    0.00                                                                                                           20
    10                                                       0.985                             0.97                                                                           0.985                            0.97                                40                                       0.985                             0.97
                                                                                                                                    0.02
                                                                                                                                                                                                                                                   60
    15                                                       0.980                             0.96                                                                           0.980                            0.96                                                                         0.980                             0.96
                                                                                                                                    0.04
                                                                                                                                                                                                                                                   80

    20                                                       0.975                             0.95                                 0.06                                      0.975                            0.95                               100                                       0.975                             0.95
             0.5             1.0      1.5                            0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5     2.0           0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5     2.0           0.5   1.0   1.5                  0.5   1.0   1.5

 0.035
                          freeway               1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                    4000
                                                                                                                                                   frostbite          1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8
                                                                                                                                                                                                                                                90000
                                                                                                                                                                                                                                                                 gopher             1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8
                                            ©      ª
                                       meta γ, λ                                                                                    3500                                                                                                        80000
 0.030                                 baseline              0.995                             0.99                                                                           0.995                            0.99                             70000                                       0.995                             0.99
                                                                                                                                    3000
 0.025
                                                                                                                                                                                                                                                60000
                                                             0.990                             0.98                                 2500                                      0.990                            0.98                                                                         0.990                             0.98
 0.020                                                                                                                                                                                                                                          50000
                                                                                                                                    2000
 0.015                                                                                                                                                                                                                                          40000
                                                             0.985                             0.97                                 1500                                      0.985                            0.97                                                                         0.985                             0.97
                                                                                                                                                                                                                                                30000
 0.010
                                                                                                                                    1000
                                                             0.980                             0.96                                                                           0.980                            0.96                             20000                                       0.980                             0.96
 0.005                                                                                                                               500                                                                                                        10000

 0.000                                                       0.975                             0.95                                    0                                      0.975                            0.95                                 0                                       0.975                             0.95
             0.5             1.0      1.5              2.0           0.5   1.0   1.5     2.0          0.5   1.0     1.5     2.0            0.5        1.0       1.5     2.0           0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5                   0.5   1.0   1.5                  0.5   1.0   1.5

   700
                          gravitar              1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                   40000
                                                                                                                                                     hero             1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8
                                                                                                                                                                                                                                                   10
                                                                                                                                                                                                                                                               ice_hockey           1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8
              ©      ª
         meta γ, λ                                                                                                                 35000
   600   baseline                                            0.995                             0.99                                                                           0.995                            0.99                                 5                                       0.995                             0.99
                                                                                                                                   30000
   500
                                                             0.990                             0.98                                25000                                      0.990                            0.98                                 0                                       0.990                             0.98
   400                                                                                                                             20000
                                                             0.985                             0.97                                15000                                      0.985                            0.97                                 5                                       0.985                             0.97
   300
                                                                                                                                   10000
                                                             0.980                             0.96                                                                           0.980                            0.96                                10                                       0.980                             0.96
   200
                                                                                                                                    5000

   100                                                       0.975                             0.95                                    0                                      0.975                            0.95                                15                                       0.975                             0.95
             0.5             1.0      1.5              2.0           0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5                   0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5                   0.5   1.0   1.5                  0.5   1.0   1.5

 10000
                         jamesbond              1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                   14000
                                                                                                                                                  kangaroo            1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8                       krull             1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8
              ©      ª
         meta γ, λ                                                                                                                                                                                                                              10000
         baseline                                                                                                                  12000
  8000                                                       0.995                             0.99                                                                           0.995                            0.99                                                                         0.995                             0.99
                                                                                                                                   10000                                                                                                         8000
  6000                                                       0.990                             0.98                                                                           0.990                            0.98                                                                         0.990                             0.98
                                                                                                                                    8000
                                                                                                                                                                                                                                                 6000
                                                                                                                                    6000
  4000                                                       0.985                             0.97                                                                           0.985                            0.97                                                                         0.985                             0.97

                                                                                                                                    4000                                                                                                         4000
  2000                                                       0.980                             0.96                                                                           0.980                            0.96                                                                         0.980                             0.96
                                                                                                                                    2000
                                                                                                                                                                                                                                                 2000
     0                                                       0.975                             0.95                                    0                                      0.975                            0.95                                                                         0.975                             0.95
             0.5             1.0      1.5              2.0           0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5                   0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5     2.0           0.5   1.0   1.5                  0.5   1.0   1.5

 70000
                   kung_fu_master               1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                       6
                                                                                                                                           montezuma_revenge          1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8
                                                                                                                                                                                                                                                 8000
                                                                                                                                                                                                                                                              ms_pacman             1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8
              ©      ª
         meta γ, λ                                                                                                                                                                                                                               7000
 60000   baseline                                                                                                                      5
                                                             0.995                             0.99                                                                           0.995                            0.99                                                                         0.995                             0.99
                                                                                                                                                                                                                                                 6000
 50000
                                                                                                                                       4
                                                             0.990                             0.98                                                                           0.990                            0.98                              5000                                       0.990                             0.98
 40000
                                                                                                                                       3                                                                                                         4000
 30000
                                                             0.985                             0.97                                                                           0.985                            0.97                              3000                                       0.985                             0.97
                                                                                                                                       2
 20000
                                                                                                                                                                                                                                                 2000
                                                             0.980                             0.96                                                                           0.980                            0.96                                                                         0.980                             0.96
 10000                                                                                                                                 1
                                                                                                                                                                                                                                                 1000

     0                                                       0.975                             0.95                                    0                                      0.975                            0.95                                 0                                       0.975                             0.95
             0.5             1.0      1.5                            0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5     2.0           0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5     2.0           0.5   1.0   1.5                  0.5   1.0   1.5

 25000
                   name_this_game               1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                  350000
                                                                                                                                                   phoenix            1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8
                                                                                                                                                                                                                                                    0
                                                                                                                                                                                                                                                                 pitfall            1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8
              ©      ª
         meta γ, λ                                                                                                                                                                                                                                 20
         baseline                                                                                                                 300000
 20000                                                       0.995                             0.99                                                                           0.995                            0.99                                40                                       0.995                             0.99
                                                                                                                                  250000
                                                                                                                                                                                                                                                   60
 15000                                                       0.990                             0.98                                                                           0.990                            0.98                                                                         0.990                             0.98
                                                                                                                                  200000                                                                                                           80

                                                                                                                                  150000                                                                                                          100
 10000                                                       0.985                             0.97                                                                           0.985                            0.97                                                                         0.985                             0.97
                                                                                                                                                                                                                                                  120
                                                                                                                                  100000
  5000                                                       0.980                             0.96                                                                           0.980                            0.96                               140                                       0.980                             0.96
                                                                                                                                   50000
                                                                                                                                                                                                                                                  160

     0                                                       0.975                             0.95                                    0                                      0.975                            0.95                               180                                       0.975                             0.95
             0.5             1.0      1.5                            0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5                   0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5     2.0           0.5   1.0   1.5                  0.5   1.0   1.5

    30
                           pong                 1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                     120
                                                                                                                                                 private_eye          1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8
                                                                                                                                                                                                                                                20000
                                                                                                                                                                                                                                                                 qbert              1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8

                                                                                                                                     100
    20
                                                             0.995                             0.99                                                                           0.995                            0.99                                                                         0.995                             0.99
                                                                                                                                      80                                                                                                        15000
    10
                                                             0.990                             0.98                                   60                                      0.990                            0.98                                                                         0.990                             0.98
     0                                                                                                                                40                                                                                                        10000
                                                             0.985                             0.97                                   20                                      0.985                            0.97                                                                         0.985                             0.97
    10
                                                                                                                                       0                                                                                                         5000
                                            ©      ª         0.980                             0.96                                                                           0.980                            0.96                                                                         0.980                             0.96
    20                                 meta γ, λ                                                                                      20
                                       baseline
    30                                                       0.975                             0.95                                   40                                      0.975                            0.95                                 0                                       0.975                             0.95
             0.5             1.0      1.5              2.0           0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5     2.0           0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5                   0.5   1.0   1.5                  0.5   1.0   1.5

 45000
                          riverraid             1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                   60000
                                                                                                                                                 road_runner          1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8
                                                                                                                                                                                                                                                   40
                                                                                                                                                                                                                                                                robotank            1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8
              ©      ª
 40000   meta γ, λ                                                                                                                                                                                                                                 35
         baseline                                            0.995                             0.99
                                                                                                                                   50000
                                                                                                                                                                              0.995                            0.99                                                                         0.995                             0.99
 35000
                                                                                                                                                                                                                                                   30
 30000                                                                                                                             40000
                                                             0.990                             0.98                                                                           0.990                            0.98                                25                                       0.990                             0.98
 25000
                                                                                                                                   30000                                                                                                           20
 20000
                                                             0.985                             0.97                                                                           0.985                            0.97                                15                                       0.985                             0.97
 15000                                                                                                                             20000
                                                                                                                                                                                                                                                   10
 10000                                                       0.980                             0.96                                                                           0.980                            0.96                                                                         0.980                             0.96
                                                                                                                                   10000
  5000                                                                                                                                                                                                                                              5

     0                                                       0.975                             0.95                                    0                                      0.975                            0.95                                 0                                       0.975                             0.95
             0.5             1.0      1.5                            0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5     2.0           0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5                   0.5   1.0   1.5     2.0          0.5   1.0   1.5     2.0

  1800
                         seaquest               1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                   5000
                                                                                                                                                    skiing            1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8
                                                                                                                                                                                                                                                 3000
                                                                                                                                                                                                                                                                 solaris            1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8
  1600
                                                                                                                                                                                                                                                 2800
  1400                                                       0.995                             0.99                               10000                                       0.995                            0.99                                                                         0.995                             0.99
                                                                                                                                                                                                                                                 2600
  1200
                                                             0.990                             0.98                               15000                                       0.990                            0.98                                                                         0.990                             0.98
  1000                                                                                                                                                                                                                                           2400

   800                                                                                                                                                                                                                                           2200
                                                             0.985                             0.97                               20000                                       0.985                            0.97                                                                         0.985                             0.97
   600
                                                                                                                                                                                                                                                 2000
   400        ©      ª                                       0.980                             0.96                               25000                                       0.980                            0.96                                                                         0.980                             0.96
   200
         meta γ, λ                                                                                                                                                                                                                               1800
         baseline
     0                                                       0.975                             0.95                               30000                                       0.975                            0.95                              1600                                       0.975                             0.95
             0.5             1.0      1.5                            0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5     2.0           0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5                   0.5   1.0   1.5                  0.5   1.0   1.5

 45000
                   space_invaders               1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                  250000
                                                                                                                                                 star_gunner          1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8
                                                                                                                                                                                                                                                    8
                                                                                                                                                                                                                                                                surround            1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8
              ©      ª
 40000   meta γ, λ                                                                                                                                                                                                                                  6
         baseline                                            0.995                             0.99                               200000                                      0.995                            0.99                                                                         0.995                             0.99
 35000                                                                                                                                                                                                                                              4

 30000                                                                                                                                                                                                                                              2
                                                             0.990                             0.98                               150000                                      0.990                            0.98                                                                         0.990                             0.98
 25000                                                                                                                                                                                                                                              0

 20000                                                                                                                                                                                                                                              2
                                                             0.985                             0.97                               100000                                      0.985                            0.97                                                                         0.985                             0.97
 15000                                                                                                                                                                                                                                              4

 10000                                                       0.980                             0.96                                50000                                      0.980                            0.96                                 6                                       0.980                             0.96
  5000                                                                                                                                                                                                                                              8

     0                                                       0.975                             0.95                                    0                                      0.975                            0.95                                10                                       0.975                             0.95
             0.5             1.0      1.5              2.0           0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5                   0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5                   0.5   1.0   1.5                  0.5   1.0   1.5

    30
                           tennis               1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                   80000
                                                                                                                                                  time_pilot          1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8
                                                                                                                                                                                                                                                  350
                                                                                                                                                                                                                                                               tutankham            1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8
              ©      ª
         meta γ, λ                                                                                                                 70000
    20   baseline                                                                                                                                                                                                                                 300
                                                             0.995                             0.99                                                                           0.995                            0.99                                                                         0.995                             0.99
                                                                                                                                   60000
                                                                                                                                                                                                                                                  250
    10
                                                             0.990                             0.98                                50000                                      0.990                            0.98                                                                         0.990                             0.98
                                                                                                                                                                                                                                                  200
     0                                                                                                                             40000
                                                                                                                                                                                                                                                  150
                                                             0.985                             0.97                                30000                                      0.985                            0.97                                                                         0.985                             0.97
    10
                                                                                                                                                                                                                                                  100
                                                                                                                                   20000
                                                             0.980                             0.96                                                                           0.980                            0.96                                                                         0.980                             0.96
    20                                                                                                                                                                                                                                             50
                                                                                                                                   10000

    30                                                       0.975                             0.95                                    0                                      0.975                            0.95                                 0                                       0.975                             0.95
             0.5             1.0      1.5                            0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5     2.0           0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5     2.0           0.5   1.0   1.5                  0.5   1.0   1.5

350000
                         up_n_down              1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                    0.06
                                                                                                                                                   venture            1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8
                                                                                                                                                                                                                                               600000
                                                                                                                                                                                                                                                              video_pinball         1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8
              ©      ª
         meta γ, λ
300000   baseline                                                                                                                   0.04                                                                                                       500000
                                                             0.995                             0.99                                                                           0.995                            0.99                                                                         0.995                             0.99
250000
                                                                                                                                    0.02                                                                                                       400000
                                                             0.990                             0.98                                                                           0.990                            0.98                                                                         0.990                             0.98
200000
                                                                                                                                    0.00                                                                                                       300000
150000
                                                             0.985                             0.97                                                                           0.985                            0.97                                                                         0.985                             0.97
                                                                                                                                    0.02                                                                                                       200000
100000
                                                             0.980                             0.96                                                                           0.980                            0.96                                                                         0.980                             0.96
 50000                                                                                                                              0.04                                                                                                       100000


     0                                                       0.975                             0.95                                 0.06                                      0.975                            0.95                                 0                                       0.975                             0.95
             0.5             1.0      1.5                            0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5     2.0           0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5                   0.5   1.0   1.5                  0.5   1.0   1.5

 25000
                    wizard_of_wor               1e8
                                                             1.000
                                                                           γ           1e8
                                                                                               1.00
                                                                                                            λ             1e8
                                                                                                                                  160000
                                                                                                                                                 yars_revenge         1e8
                                                                                                                                                                              1.000
                                                                                                                                                                                             γ           1e8
                                                                                                                                                                                                               1.00
                                                                                                                                                                                                                            λ           1e8
                                                                                                                                                                                                                                                30000
                                                                                                                                                                                                                                                                 zaxxon             1e8
                                                                                                                                                                                                                                                                                            1.000
                                                                                                                                                                                                                                                                                                          γ           1e8
                                                                                                                                                                                                                                                                                                                              1.00
                                                                                                                                                                                                                                                                                                                                           λ           1e8
              ©      ª
         meta γ, λ                                                                                                                140000
 20000
         baseline                                            0.995                             0.99                                                                           0.995                            0.99
                                                                                                                                                                                                                                                25000
                                                                                                                                                                                                                                                                                            0.995                             0.99
                                                                                                                                  120000
                                                                                                                                                                                                                                                20000
 15000                                                       0.990                             0.98                               100000                                      0.990                            0.98                                                                         0.990                             0.98
                                                                                                                                   80000                                                                                                        15000
 10000                                                       0.985                             0.97                                60000                                      0.985                            0.97                                                                         0.985                             0.97
                                                                                                                                                                                                                                                10000
                                                                                                                                   40000
  5000                                                       0.980                             0.96                                                                           0.980                            0.96                                                                         0.980                             0.96
                                                                                                                                                                                                                                                 5000
                                                                                                                                   20000

     0                                                       0.975                             0.95                                    0                                      0.975                            0.95                                 0                                       0.975                             0.95
             0.5             1.0      1.5              2.0           0.5   1.0   1.5                  0.5   1.0     1.5                    0.5        1.0       1.5                   0.5    1.0   1.5                0.5   1.0   1.5                   0.5        1.0        1.5                   0.5   1.0   1.5                  0.5   1.0   1.5
                                                1e8                                    1e8                                1e8                                         1e8                                1e8                            1e8                                         1e8                               1e8                              1e8




Figure 5: Training curves for meta learning η = {γ, λ}. We provide the comparison of scores against
baseline, the change of γ, and the change of λ for each game. Best viewed in electronic version.
                                                                                                                                                                                            17
