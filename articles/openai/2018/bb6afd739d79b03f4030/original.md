# Evolved Policy Gradients

Source: https://arxiv.org/pdf/1802.04821

## Page 1

Evolved Policy Gradients


                                                   Rein Houthooft 1        Richard Y. Chen 1  Phillip Isola 1 2 3 Bradly C. Stadie 2             Filip Wolski 1
                                                                                                12
                                                                                    Jonathan Ho       Pieter Abbeel 1 2


                                                                  Abstract




arXiv:1802.04821v2 [cs.LG] 29 Apr 2018
                                              We propose a metalearning approach for learning
                                              gradient-based reinforcement learning (RL) algo-
                                              rithms. The idea is to evolve a differentiable loss
                                              function, such that an agent, which optimizes its
                                              policy to minimize this loss, will achieve high re-
                                              wards. The loss is parametrized via temporal con-
                                              volutions over the agent’s experience. Because               Figure 1: High-level overview of our approach. The method
                                              this loss is highly flexible in its ability to take          consists of an inner and outer optimization loop. The inner
                                              into account the agent’s history, it enables fast            loop (boxed) optimizes the agent’s policy against a loss
                                              task learning. Empirical results show that our               provided by the outer loop, using gradient descent. The
                                              evolved policy gradient algorithm (EPG) achieves             outer loop optimizes the parameters of the loss function,
                                              faster learning on several randomized environ-               such that the optimized inner-loop policy achieves high
                                              ments compared to an off-the-shelf policy gra-               performance on an arbitrary task, such as solving a control
                                              dient method. We also demonstrate that EPG’s                 task of interest. The evolved loss L can be viewed as a
                                              learned loss can generalize to out-of-distribution           surrogate whose gradient is used to update the policy, which
                                              test time tasks, and exhibits qualitatively different        is similar in spirit to policy gradients, lending the name
                                              behavior from other popular metalearning algo-               “evolved policy gradients".
                                              rithms.

                                                                                                           Our aim in this paper is to devise agents that have a prior
                                                                                                           notion of what constitutes making progress on a novel task.
                                         1. Introduction
                                                                                                           Rather than encoding this knowledge explicitly through a
                                         When a human learns to solve a new control task, such as          learned behavioral policy, we encode it implicitly through a
                                         playing the violin, they immediately have a feel for what to      learned loss function. The end goal is agents that can use
                                         try. At first, they may try a quick, rough stroke, and, produc-   this loss function to learn quickly on a novel task.
                                         ing a screech, will intuitively know this was the wrong thing
                                                                                                           This approach can be seen as a form of metalearning, in
                                         to do. Just by listening to the sounds they produce, they will
                                                                                                           which we learn a learning algorithm. Rather than mining
                                         have a sense of whether or not they are making progress
                                                                                                           rules that generalize across data points, as in traditional ma-
                                         toward the goal. Effectively, humans have access to very
                                                                                                           chine learning, metalearning concerns itself with devising
                                         well shaped internal reward functions, derived from prior
                                                                                                           algorithms that generalize across tasks, by infusing prior
                                         experience on other motor tasks, or perhaps from listening
                                                                                                           knowledge of the task distribution (12).
                                         to and playing other musical instruments (36; 49).
                                                                                                           Our method consists of two optimization loops. In the inner
                                         In contrast, most current reinforcement learning (RL) agents
                                                                                                           loop, an agent learns to solve a task, sampled from a par-
                                         approach each new task de novo. Initially, they have no
                                                                                                           ticular distribution over a family of tasks. The agent learns
                                         notion of what actions to try out, nor which outcomes are
                                                                                                           to solve this task by minimizing a loss function provided
                                         desirable. Instead, they rely entirely on external reward
                                                                                                           by the outer loop. In the outer loop, the parameters of the
                                         signals to guide their initial behavior. Coming from such a
                                                                                                           loss function are adjusted so as to maximize the final re-
                                         blank slate, it is no surprise that RL agents take far longer
                                                                                                           turns achieved after inner loop learning. Figure 1 provides a
                                         than humans to learn simple skills (21).
                                                                                                           high-level overview of this approach.
                                            1
                                              OpenAI 2 UC Berkeley 3 MIT. Correspondence to: Rein
                                         Houthooft <rein.houthooft@openai.com>.                            Although the inner loop can be optimized with stochastic
                                                                                                           gradient descent (SGD), optimizing the outer loop presents

## Page 2

Evolved Policy Gradients

substantial difficulty. Each evaluation of the outer objective       • Optimizing the parameters of this loss function via
requires training a complete inner-loop agent, and this ob-            ES, overcoming the challenge that final returns are not
jective cannot be written as an explicit function of the loss          explicit functions of the loss parameters.
parameters we are optimizing over. Due to the lack of easily
exploitable structure in this optimization problem, we turn          • Designing a loss architecture that takes into account
to evolution strategies (ES) (35; 46; 16; 37) as a blackbox            agent history via temporal convolutions.
optimizer. The evolved loss L can be viewed as a surrogate
loss (43; 44) whose gradient is used to update the policy,           • Demonstrating that EPG produces a learned loss that
which is similar in spirit to policy gradients, lending the            can train agents faster than an off-the-shelf policy gra-
name “evolved policy gradients".                                       dient method.

In addition to encoding prior knowledge, the learned loss            • Showing that EPG’s learned loss can generalize to out-
offers several advantages compared to current RL methods.              of-distribution test time tasks, exhibiting qualitatively
Since RL methods optimize for short-term returns instead               different behavior from other popular metalearning
of accounting for the complete learning process, they may              algorithms.
get stuck in local minima and fail to explore the full search
space. Prior works add auxiliary reward terms that empha-         We set forth the notation in Section 2. Section 3 explains the
size exploration (8; 19; 32; 56; 6; 33) and entropy loss terms    main algorithm and Section 4 shows its results on several
(31; 42; 15; 26). These terms are often traded off using a        randomized continuous control environments. In Section 5,
separate hyperparameter that is not only task-dependent, but      we compare our methods with the most related ideas in
also dependent on which part of the state space the agent is      literature. We conclude this paper with a discussion in
visiting. As such, it is unclear how to include these terms       Section 6. An implementation of EPG is available at
into the RL algorithm in a principled way.

Using ES to evolve the loss function allows us to optimize                  http://github.com/openai/EPG.
the true objective, namely the final trained policy perfor-
mance, rather than short-term returns. Our method also
improves on standard RL algorithms by allowing the loss           2. Notation and Background
function to be adaptive to the environment and agent his-
tory, leading to faster learning and the potential for learning   We model reinforcement learning (54) as a Markov
without external rewards. EPG can in theory be combined           decision process (MDP), defined as the tuple M =
with policy initialization metalearning algorithms, such as       (S, A, T, R, p0 , γ), where S and A are the state and ac-
MAML (11), since EPG imposes no restriction on the policy         tion space. The transition dynamic T : S × A × S 7→ R+
it optimizes.                                                     determines the distribution of the next state st+1 given the
                                                                  current state st and the action at . R : S × A 7→ R is the
There has been a flurry of recent work on metalearning            reward function and γ ∈ (0, 1) is a discount factor. p0 is
policies, e.g., (10; 59; 11; 25), and it is worth asking why      the distribution of the initial state s0 . An agent’s policy
metalearn the loss as opposed to directly metalearning the        π : S 7→ A generates an action after observing a state.
policy? Our motivation is that we expect loss functions to
be the kind of object that may generalize very well across        An episode τ ∼ M with horizon H is a sequence
substantially different tasks. This is certainly true of hand-    (s0 , a0 , r0 , . . . , sH , aH , rH ) of state, action, and reward at
engineered loss functions: a well-designed RL loss function,      each timestep t. The discounted episodic return of τ is
                                                                                            PH
such as that in (45), can be very generically applicable,         defined as Rτ = t=0 γ t rt , which depends on the initial
finding use in problems ranging from playing Atari games to       state distribution p0 , the agent’s policy π, and the transition
controlling robots (45). In Section 4, we find evidence that a    distribution T . The expected episodic return given agent’s
loss learned by EPG can train an agent to solve a task outside    policy π is Eπ [Rτ ]. The optimal policy π ∗ maximizes the
the distribution of tasks on which EPG was trained. This          expected episodic return
generalization behavior differs qualitatively from MAML
(11) and RL2 (10), methods that directly metalearn policies,                        π ∗ = arg max Eτ ∼M,π [Rτ ].
                                                                                               π
providing initial indication of the generalization potential
of loss learning.                                                 In high-dimensional reinforcement learning settings, the
                                                                  policy π is often parametrized using a deep neural network
Our contributions include the following:                          πθ with parameters θ. The goal is to solve for θ ∗ that attains
                                                                  the highest expected episodic return
  • Formulating a metalearning approach that learns a dif-
    ferentiable loss function for RL agents, called EPG.                           θ ∗ = arg max Eτ ∼M,πθ [Rτ ].                    (1)
                                                                                              θ

## Page 3

Evolved Policy Gradients

This objective can be optimized via policy gradient methods       Algorithm 1: Evolved Policy Gradients (EPG)
(60; 55) by stepping in the direction of E[Rτ ∇ log π(τ )].
                                                                   1 [Outer Loop] for epoch e = 1, . . . , E do
This gradient can be transformed into a surrogate loss func-
                                                                   2    Sample v ∼ N (0, I) and calculate the loss
tion (43; 44)
                                                                         parameter φ + σv for v = 1, . . . , V
                              "                       #
                                   XH                              3    Each worker w = 1, . . . , W gets assigned noise
   Lpg = E[Rτ log π(τ )] = E Rτ         log π(at |st ) , (2)             vector dwV /W e as w
                                     t=0                           4    for each worker w = 1, . . . , W do
such that the gradient of Lpg equals the policy gradient.          5        Sample MDP Mw ∼ p(M)
Through variance reduction techniques including actor-critic       6        Initialize buffer with N zero tuples
algorithms (20), the loss function Lpg is often changed into       7        Initialize policy parameter θ randomly
                                                                   8        [Inner Loop] for step t = 1, . . . , U do
                  X                                 
                       H                                           9             Sample initial state st ∼ p0 if Mw needs to
        Lac = E            A(st , at ) log π(at |st ) ,  (3)                       be reset
                         t=0
                                                                  10             Sample action at ∼ πθ (·|st )
that is, the log-probability of taking action at at state st is   11             Take action at in Mw and receive rt , st+1 ,
multiplied by an advantage function A(st , at ) (4).                               and termination flag dt
                                                                  12             Add tuple (st , at , rt , dt ) to buffer
However, this procedure remains limited since it relies on a      13             if t mod M = 0 then
particular form of discounting the returns, and taking a fixed    14                  With loss parameter φ + σw ,
gradient step with respect to the policy. Our approach learns                          calculate losses Li for steps
a loss rather than using a hand-defined function such as Lac .                         i = t − M, . . . , t using buffer tuples
Thus, it may be able to discover more effective surrogates                             i − N, . . . , i
for making fast progress toward the ultimate objective of         15                  Sample minibatches mb from last M
maximizing final returns.                                                              steps shuffled,   compute
                                                                                               P
                                                                                       Lmb = j∈mb Lj , and update the
3. Methodology                                                                         policy parameter θ and memory
                                                                                       parameter (Eq. (6))
Our metalearning approach aims to learn a loss function Lφ        16           In Mw , using the trained policy πθ , sample
that outperforms the usual policy gradient surrogate loss                       several trajectories and compute the mean
(43). This loss function consists of temporal convolutions                      return Rw
over the agent’s recent history. In addition to internalizing
environment rewards, this loss could, in principle, have sev-     17      Update the loss parameter φ (Eq. (7))
eral other positive effects. For example, by examining the        18   Output: Loss Lφ that trains π from scratch according
agent’s history, the loss could incentivize desirable extended         to the inner loop scheme, on MDPs from p(M)
behaviors, such as exploration. Further, the loss could per-
form a form of system identification, inferring environment
parameters and adapting how it guides the agent as a func-        Lφ rather than directly optimizing the expected episodic
tion of these parameters (e.g., by adjusting the effective        return EM,πθ [Rτ ] or other surrogate losses. The outer loop
learning rate of the agent).                                      objective is to learn Lφ such that an agent’s policy πθ∗
                                                                  trained with the loss function achieves high expected returns
The loss function parameters φ are evolved through ES and         in the MDP distribution:
the loss trains an agent’s policy πθ in an on-policy fashion
via stochastic gradient descent.                                            φ∗ = arg max EM∼p(M) Eτ ∼M,πθ∗ [Rτ ].             (5)
                                                                                       φ

3.1. Metalearning Objective
                                                                  3.2. Algorithm
In our metalearning setup, we assume access to a distribu-
tion p(M) over MDPs. Given a sampled MDP M, the inner             The final episodic return Rτ of a trained policy πθ∗ cannot
loop optimization problem is to minimize the loss Lφ with         be represented as an explicit function of the loss function Lφ .
respect to the agent’s policy πθ :                                Thus we cannot use gradient-based methods to directly solve
                                                                  Eq. (5). Our approach, summarized in Algorithm 1, relies
           θ ∗ = arg min Eτ ∼M,πθ [Lφ (πθ , τ )].          (4)    on evolution strategies (ES) to optimize the loss function in
                     θ
                                                                  the outer loop.
Note that this is similar to the usual RL objectives (Eqs.
(1) (2) (3)), except that we are optimizing a learned loss        As described by Salimans et al. (37), ES computes the gra-

## Page 4

Evolved Policy Gradients

Algorithm 2: EPG test-time training                                 final return Rw 1 to the outer loop. The outer-loop aggregates
                                                                    the final returns {Rw }W w=1 from all workers and updates the
 1 [Input]: learned loss function Lφ from EPG, MDP M
                                                                    loss function parameter φ as follows:
 2 Initialize buffer with N zero tuples
 3 Initialize policy parameter θ randomly                                                      1 XV
                                                                             φ ← φ + δout ·                F (φ + σv )v ,    (7)
 4 for step t = 1, . . . , U do                                                               Vσ       v=1
 5      Sample initial state st ∼ p0 if M needs to be reset         where
 6      Sample action at ∼ πθ (·|st )                                                      R(v−1)∗W/V +1 + · · · + Rv∗W/V
 7      Take action at in M, receive rt , st+1 , and                     F (φ + σv ) =                                      .
          termination flag dt                                                                             W/V
 8      Add tuple (st , at , rt , dt ) to buffer                    As a result, each perturbed loss function Lv is evaluated on
 9      if t mod M = 0 then                                         W/V randomly sampled MDPs from the task distribution
10           Calculate losses Li for steps i = t − M, . . . , t     using the final returns. This achieves variance reduction by
              using buffer tuples i − N, . . . , i                  preventing the outer-loop ES update from promoting loss
11           Sample minibatches mb from       P last M steps        functions that are assigned to MDPs that consistently gen-
              shuffled, compute Lmb = j∈mb Lj , and                 erate higher returns. Note that the actual implementation
              update the policy parameter θ and memory              calculates each loss function’s relative rank for the ES up-
              parameter (Eq. (6))                                   date. Algorithm 1 outputs a learned loss function Lφ after
                                                                    E epochs of ES updates.
12   [Output]: A trained policy πθ for MDP M
                                                                    At test time, we evaluate the learned loss function Lφ pro-
                                                                    duced by Algorithm 1 on a test MDP M by training a policy
dient of a function F (φ) according to                              from scratch. The test-time training schedule is the same
                                                                    as the inner loop of Algorithm 1 and we summarize it in
                                  1                                 Algorithm 2.
     ∇φ E∼N (0,I) F (φ + σ) =     E∼N (0,I) F (φ + σ).
                                  σ
Similar formulations also appear in prior works in-                 3.3. Architecture
cluding (52; 47; 27).        In our case, F (φ) =
EM∼p(M) Eτ ∼M,πθ∗ [Rτ ] (Eq. (5)). Note that the depen-             The agent is parametrized using an MLP policy with obser-
dence on φ comes through θ ∗ (Eq. (4)).                             vation space S and action space A. The loss has a memory
                                                                    unit to assist learning in the inner loop. This memory unit is
Step by step, the algorithm works as follows. At the start          a single-layer neural network to which an invariable input
of each epoch in the outer loop, for W inner-loop work-             vector of ones is fed. As such, it is essentially a layer of bias
ers, we generate V standard multivariate normal vectors             terms. Since this network has a constant input vector, we can
v ∈ N (0, I) with the same dimension as the loss function          view its weights as a very simple form of memory to which
parameter φ, assigned to V sets of W/V workers. As such,            the loss can write via emitting the right gradient signals. An
for the w-th worker, the outer loop assigns the dwV /W e-th         experience buffer stores the agent’s N most recent expe-
perturbed loss function                                             rience steps, in the form of a list of tuples (st , at , rt , dt ),
                                                                    with dt the trajectory termination flag. Since this buffer is
             Lw = Lφ+σv where v = dwV /W e                         limited in the number of steps it stores, the memory unit
                                                                    might allow the loss function to store information over a
with perturbed parameters φ + σv and σ as the standard             longer period of time.
deviation.
                                                                    The loss function Lφ consists of temporal convolutional
Given a loss function Lw , w ∈ {1, . . . , W }, from the outer      layers which generate a context vector fcontext , and dense
loop, each inner-loop worker w samples a random MDP                 layers, which output the loss. The architecture is depicted
from the task distribution, Mw ∼ p(M). The worker                   in Figure 2.
then trains a policy πθ in Mw over U steps of experience.
Whenever a termination signal is reached, the environment           At step t, the dense layers output the loss Lt by taking a
resets with state s0 sampled from the initial state distribution    batch of M sequential samples
p0 (Mw ). Every M steps the policy is updated through SGD
on the loss function Lw , using minibatches sampled from                     {si , ai , di , mem, fcontext , πθ (·|si )}ti=t−M ,    (8)
the steps t − M, . . . , t:                                         where M < N and we augment each transition with the
                                                                   memory output mem, a context vector fcontext generated
            θ ← θ − δin · ∇θ Lw πθ , τt−M,...,t .            (6)
                                                                        1
                                                                          More specifically, the average return over 3 sampled trajecto-
At the end of the inner-loop training, each worker returns the      ries using the final policy for worker w.

## Page 5

Evolved Policy Gradients

                                                                      any information that can be obtained from the environment
                                                                      could be added as an input to the loss function, e.g., ex-
                                                                      ploration signals, the current timestep number, etc, and we
                                                                      leave further such extensions as future work.

                                                                      In practice, to bootstrap the learning process, we add to Lφ
                                                                      a guidance policy gradient surrogate loss signal Lpg , such as
                                                                      the REINFORCE (60) or PPO (45) surrogate loss function,
                                                                      making the total loss

                                                                                       L̂φ = (1 − α)Lφ + αLpg ,                 (10)

                                                                      and anneal α from 1 to 0 over a finite number of outer-
                                                                      loop epochs. As such, learning is first derived mostly from
                                                                      the well-structured Lpg , while over time Lφ takes over and
                                                                      drives learning completely after α has been annealed to 0.


                                                                      4. Experiments
                                                                      We apply our method to several randomized continuous con-
                                                                      trol MuJoCo environments (5; 34; 9), namely RandomHop-
                                                                      per and RandomWalker (with randomized gravity, friction,
                                                                      body mass, and link thickness), RandomReacher (with ran-
Figure 2: Architecture of a loss computed for timestep t              domized link lengths), DirectionalHopper and Directional-
within a batch of M sequential samples (from t − M to t),             HalfCheetah (with randomized forward/backward reward
using temporal convolutions over a buffer of size N (from             function), GoalAnt (reward function based on the random-
t − N to t), with M ≤ N : dense net on the bottom is the              ized target location), and Fetch (randomized target location).
policy π(s), taking as input the observations (orange), while         We describe these environments in detail in Appendix A.
outputting action probabilities (green). The green block on           These environments are chosen because they require the
the top represents the loss output. Gray blocks are evolved,          agent to identify a randomly sampled environment at test
yellow blocks are updated through SGD.                                time via exploratory behavior. Examples of the randomized
                                                                      Hopper environments are shown in Figure 4 and the Fetch
                                                                      environment in Figure 3. The plots in this section show the
from the loss’s temporal convolutional layers, and the policy         mean value of 20 test-time training curves as a solid line,
distribution πθ (·|si ). In continuous action space, πθ is a          while the shaded area represents the interquartile range. The
Gaussian policy, i.e., πθ (·|si ) = N (·; µ(si ; θ0 ), Σ), with       dotted lines plot 5 randomly sampled curves.
µ(si ; θ0 ) the MLP output and Σ a learnable parameter vec-
tor. The policy parameter vector is defined as θ = [θ0 , Σ].

To generate the context vector, we first augment each transi-
tion in the buffer with the output of the memory unit mem
and the policy distribution πθ (·|si ) to obtain a set
             {si , ai , di , mem, πθ (·|si )}ti=t−N .         (9)
We stack these items sequentially into a matrix and the
temporal convolutional layers take it as input and output the         Figure 3: Examples of learning to reach random targets in
context vector fcontext . The memory unit’s parameters are            the Fetch environment
updated via gradient descent at each inner-loop update (Eq.
(6)).
                                                                      Implementation details In our experiments, the temporal
Note that both the temporal convolution layers and the                convolutional layers of the loss function has 3 layers. The
dense layers do not observe the environment rewards di-               first layer has a kernel size of 8, stride of 7, and outputs 10
rectly. However, in cases where the reward cannot be fully            channels. The second layer has a kernel of 4, stride of 2,
inferred from the environment, such as the DirectionalHop-            and outputs 10 channels. The third layer is fully-connected
per environment we will examine in Section 4.2, we add                with 32 output units. Leaky ReLU activation is applied to
rewards ri to the set of inputs in Eqs. (8) and (9). In fact,         each convolutional layer. The fully-connected component

## Page 6

Evolved Policy Gradients

                                                                   time training with β1 = 0.9 and β2 = 0.999, while the
                                                                   outer loop ES gradients are modified by Adam with β1 = 0
                                                                   and β2 = 0.999 (which means momentum has been turned
                                                                   off) before updating the loss function. Furthermore, L2-
                                                                   regularization over the loss function parameters with coef-
                                                                   ficient 0.001 is added to outer loop objective. The inner
                                                                   loop step size is fixed to 10−3 , while the outer loop step size
                                                                   is annealed linearly from 10−2 to 10−3 over the first 2000
                                                                   epochs.

                                                                   4.1. Performance

                                                                   We compare test-time training performance using the EPG
                                                                   loss function, Algorithm 2, against an off-the-shelf policy
                                                                   gradient method, PPO (45). Figures 5, 6, 7, and 11 show
                                                                   learning curves for these two methods on the RandomHop-
Figure 4: Example of learning to hop forward from a ran-           per, RandomWalker, RandomReacher, and Fetch environ-
domly initialized policy in RandomHopper environments              ments respectively at test time. The top plot shows the
with randomized morphology and physics parameters. Each            episodic return w.r.t. the number of environment steps taken
row is a different environment randomization, while from           so far. The bottom plot shows how much the policy changes
left to right, trajectories are recorded as learning progresses.   at every update by plotting the KL-divergence between the
                                                                   policy distributions before and after every update, w.r.t. the
                                                                   number of updates so far.
takes as input the trajectory features from the convolutional
component concatenated with state, action, termination sig-        In all of these environments, the PPO agent learns by observ-
nal, and policy output, as well as reward in experiments           ing reward signals whereas at test time, the EPG agent does
in which reward is observed. It has 1 hidden layer with            not observe rewards (note that at test time, α in Eq. (10)
16 hidden units and leaky ReLU activation, followed by             equals 0). Observing rewards is not needed in EPG, since
an output layer. The buffer size is N ∈ {512, 1024}. The           any piece of information the agent encounters forms an input
agent’s MLP policy has 2 hidden layers of 64 units with            to the EPG loss function. As long as the agent can identify
tanh activation. The memory unit is a 32-unit single layer         which task to solve within the distribution, it does not matter
with tanh activation.                                              whether this identification is done through observations or
                                                                   rewards. Keep in mind, however, that the rewards were
We use W = 256 inner-loop workers in Algorithm 1, com-             used in the ES objective function during the EPG evolution
bined with V = 64 ES noise vectors. The loss function              phase.
is evolved over 5000 epochs, with α, as in Eq. (10), an-
nealed linearly from 1 to 0 over the first 500 epochs. The         In all experiments, EPG agents learn more quickly and
off-the-shelf PG algorithm (PPO) was moderately tuned to           obtain higher returns compared to PPO agents, as expected,
perform well on these tasks, however, it is important to keep      since the EPG loss function is able to tailor itself to the
in mind that these methods inherently have trouble opti-           environment distribution it is metatrained on. This indicates
mizing when the number of samples drawn for each policy            that our method generates an objective that is more effective
update batch is low. EPG’s inner loop update frequency             at training agents, within these task distributions, than an
is set to M ∈ {32, 64, 128} and the inner loop length is           off-the-shelf on-policy policy gradient method. This is true
U ∈ {64 × M, 128 × M, 256 × M, 512 × M }. At every                 even though the learned loss does not observe rewards at
EPG inner loop update, the policy and memory parame-               test time. This demonstrates the potential to use EPG when
ters are updated by the learned loss function using shuffled       rewards are only available at training time, for example, if a
minibatches of size 32 within each set of M most recent            system were trained in simulation but deployed in the real
transition steps in the replay buffer, going over each step        world where reward signals are hard to measure.
exactly once. We tabulate the hyperparameters for each
randomized environment in Table 1 in Appendix C.                   The correlation between the gradients of our learned loss
                                                                   and the PPO objective is around ρ = 0.5 (Spearman’s rank
Normalization according to a running mean and standard             correlation coefficient) for the environments tested. This
deviation were applied to the observations, actions, and           indicates that the gradients produced by the learned loss are
rewards for each EPG inner loop worker independently (Al-          related to, but different from, those produced by the PPO
gorithm 1) and for test-time training (Algorithm 2). Adam          objective.
(18) is used for the EPG inner loop optimization and test-

## Page 7

Evolved Policy Gradients




Figure 5: RandomHopper test-time          Figure 6: RandomWalker test-time          Figure 7: RandomReacher test-time
training over 128 (policy updates) ×64    training over 256 (policy updates)        training over 512 (policy updates) ×128
(update frequency) = 8196 timesteps:      ×128 (update frequency) = 32768           (update frequency) = 65536 timesteps:
PPO vs no-reward EPG                      timesteps: PPO vs no-reward EPG           PG vs no-reward EPG.




Figure 8: DirectionalHopper environment: each Hopper environment randomly          Figure 9: Comparison with MAML
decides whether to reward forward or backward hopping. The agent needs to          (single gradient step after metalearn-
identify whether to jump forward or backwards: PPO vs EPG. Here we can             ing a policy initialization) on the Direc-
clearly see exploratory behavior, indicated by the negative spikes in the reward   tionalHalfCheetah environment from
curve, the loss forces the policy to try out backwards behavior. Each subplot      Finn et al. (11) (Fig. 5)
column corresponds to a different randomization of the environment.

## Page 8

Evolved Policy Gradients




Figure 10: GoalAnt test-time training        Figure 11: Fetch reaching environ-         Figure 12: Transferring EPG (met-
over 512 (policy updates) ×32 (update        ment learning over 256 (policy up-         alearned using 128 policy updates on
frequency) = 16384 timesteps: PPO            dates) ×32 (update frequency) = 8192       RandomHopper) to 1536 updates at
vs EPG                                       timesteps: PPO vs no-reward EPG            test time: random policy initialization
                                                                                        (A), initialization by sampled previous
                                                                                        policies (B)


Figures 8, 9, and 10 show experiments in which a signaling        policy updates during test-time training. Next, we evaluate
flag is required to identify the environment. Generally, this     the effect of evolving the policy initialization.
is done through a reward function or an observation flag,
which is why EPG takes the reward as input in case the
state space is partially-observed. Similar to the previous ex-    Learning exploratory behavior Without additional ex-
periments, EPG significantly outperforms PPO on the task          ploratory incentives, PG methods lead to suboptimal poli-
distribution it is metatrained on. Specifically, in Figure 9,     cies. To understand whether EPG is able to train agents that
we compare EPG with both MAML (data from (11)) and                explore, we test our method and PPO on the Directional-
RL2 (10). This experiment shows that, at least in this exper-     Hopper and GoalAnt environments. In DirectionalHopper,
imental setup, starting from a random policy initialization       each sampled Hopper environment either rewards the agent
can bring as much benefit as learning a good policy initial-      for forward or backward hopping. Note that without observ-
ization (MAML). In Section 4.2, we will investigate what          ing the reward, the agent cannot infer whether the Hopper
the effect of evolving the policy initialization together with    environment desires forward or backward hopping. Thus
the loss parameters is. When comparing EPG to RL2 (a              we augment the environment reward to the input batches of
method that learns a recurrent policy that does not reset the     the loss function in this setting.
internal state upon trajectory resets), we see that RL2 solves
the DirectionalHalfCheetah task almost instantly through          Figure 8 shows learning curves of both PPO agents and
system identification. By learning both the algorithm and         agents trained with the learned loss in the DirectionalHopper
the policy initialization simultaneously, it is able to signif-   environment. The learning curves give indication that the
icantly outperform both MAML and EPG. However, this               learned loss is able to train agents that exhibit exploratory
comes at the cost of generalization power, as we will discuss     behavior. We see that in most instances, PPO agents stag-
in Section 4.3.                                                   nate in learning, while agents trained with our learned loss
                                                                  manage to explore both forward and backward hopping and
                                                                  eventually hop in the correct direction. Figure 8 (right)
4.2. Analysis                                                     demonstrates the qualitative behavior of our agent during
                                                                  learning and Figure 14 visualizes the exploratory behavior.
In this section, we first analyze whether EPG produces            We see that the hopper first explores one hopping direction
a loss function that encourages exploration and adaptive          before learning to hop backwards.

## Page 9

Evolved Policy Gradients




             (a) RandomWalker                       (b) DirectionalHalfCheetah                       (c) GoalAnt

Figure 13: Effect of evolving the policy initialization (+I) on various randomized environments. test-time training curves
with evolved policy initialization start at the same return value as those without evolved initialization. This is consistent with
MAML trained on a wide task distribution (Figure 5 of (11)).


                                                                   a large learning step size leads to policy crashing during
                                                                   learning. To encourage smooth policy updates, methods
                                                                   such as TRPO (44) and PPO (45) were proposed to limit
                                                                   the distributional change from each policy update, through
                                                                   a hyperparameter constraining the KL-divergence between
Figure 14: Example of learning to hop backward from a              the policy distributions before and after each update. We
randomly initialized policy in a DirectionalHopper environ-        demonstrate that EPG produces learned loss that adaptively
ment. From left to right, trajectories are recorded as learning    scales the gradient updates.
progresses.




Figure 15: Trajectories sampled from test-time training on         Figure 16: EPG on the RandomHopper environment: the
two sampled GoalAnt environments: the Ant learns how to            KL-divergence between the policy before and after an up-
explore various directions before going to the correct target.     date at the first epoch (left) vs the final epoch (right), w.r.t
Lighter colors represent initial trajectories, darker colors are   the number of updates so far, for a single inner loop run.
later trajectories, according to the agent’s learning process.     These curves are generated with α = 0 in Eq. (10).

                                                                   Figure 16 shows the KL-divergence between policies from
The GoalAnt environment randomizes the location of the
                                                                   one update to the next during the course of training in Ran-
goal. We augment the goal location to the input batches of
                                                                   domHopper, using a randomly initialized loss (left) versus a
the loss function. Figure 15 demonstrates the exploratory
                                                                   learned loss produced by Algorithm 1 (right). With a learned
behavior of a learning ant trained by EPG. We see that the
                                                                   loss function, the policy updates tend to shift the policy dis-
ant first learns to walk and explore various directions, before
                                                                   tribution less on each step, but sometimes produce sudden
finally converging on the correct goal location. The ant
                                                                   changes, indicated by the spikes. These spikes are highly
first explores in various directions, including the opposite
                                                                   noticeable in Figure 22 of Appendix B, in which we plot
direction of the target location. However, it quickly figures
                                                                   individual test-time training curves for several randomized
out in which quadrant to explore, before it fully learns the
                                                                   environments. The loss function has evolved in such a way
correct direction to walk in.
                                                                   to adapt its gradient magnitude to the current agent state:
                                                                   for example in the DirectionalHalfCheetah experiments, the
Learning adaptive policy updates PG methods such as                agent first ramps up its velocity in one direction (visible by
REINFORCE (60) suffer from unstable learning, such that            a increasing KL-divergence) until it realizes whether it is

## Page 10

Evolved Policy Gradients




        (a) 2 layers of 256 tanh units              (b) 2 layers of 64 ReLU units               (c) 4 layers of 64 tanh units

Figure 17: Transferring EPG (metalearned using 2-layer 64 tanh-unit policies on RandomWalker as in Figure 6) to policies
of unseen configurations at test time


going in the right/wrong direction. Then it either further           leads to qualitatively different behavior than PPO+I. In
ramps up the velocity through stronger gradients, or emits           PPO+I, the initialization enables fast learning initially, be-
a turning signal via a strong gradient spike (e.g., visible by       fore the return curves saturate. Obtaining a policy initializa-
the spikes in Figure 22 (a) in column three).                        tion that performs well without learning updates was impos-
                                                                     sible, since there is no single initialization that performs well
In other experiments, such as Figures 8, 9, and 10, we see           for all tasks M sampled from the task distribution p(M).
a similar pattern. Based on the agent’s learning history,            In the EPG case however, we see that the return curves are
the gradient magnitudes are scaled accordingly. Often the            often lower initially, but higher at the end of learning. By
gradient will be small initially, and it gets increasingly larger    feeding the final return value as the objective function to
the more environment information it has encountered.                 the ES outer loop, the algorithm is able to avoid myopic
                                                                     return optimization. EPG+I sets the policy up for initial
Effect of evolving policy initialization Prior works such            exploratory behavior which, although not beneficial in the
as MAML (11) metalearn the policy initialization over a task         short term, improves ultimate agent behavior.
distribution. While our proposed method, EPG, evolves the
loss function parameters, we can also augment Algorithm 1            4.3. Generalization
with simultaneously evolving the policy initialization in
the ES outer loop. We investigate the benefits of evolving           Key components of Algorithm 1 include inner-loop training
the policy initialization on top of EPG and PPO on our               horizon U , the agent’s policy architecture πθ , and the task
randomized environments. Figure 13 shows the compari-                distribution p(M). In this section, we investigate the test-
son between EPG, EPG with evolved policy initialization              time generalization properties of EPG: generalization to
(EPG+I), PPO, and PPO with evolved policy initialization             longer training horizons, to different policy architectures,
(PPO+I). Evolving the policy initialization seems to help the        and to out-of-distribution tasks.
most when the environments require little exploration, such
as RandomWalker. However, the initialization plays a far
less important role in DirectionalHalfCheetah and especially         Longer training horizons We evaluate the effect of trans-
the GoalAnt environment. Hence the smaller performance               ferring to longer agent training periods at test time on the
difference between EPG and EPG+I.                                    RandomHopper environment by increasing the test-time
                                                                     training steps U in Algorithm 2 beyond the inner-loop train-
Another interesting observation is that evolving the policy          ing steps U of Algorithm 1. Figure 12 (A) shows that
initialization, together with the EPG loss function (EPG+I),         the learning curve declines and eventually crashes past the

## Page 11

Evolved Policy Gradients




                (a) Task illustration
                                                     (b) Right direction (as metatrained)     (c) Left direction (generalization)

Figure 18: Generalization in the GoalAnt experiment: the ant has only been metatrained to reach target on the positive
x-axis (its right side). Can it generalize to targets on the negative x-axis (its left side)?


train-time horizon, which demonstrates that Algorithm 1              when the test-time task is sampled from the training-time
has limited generalization beyond EPG’s inner-loop train-            task distribution. Figure 18 (b) shows the test-time training
ing steps. However, we can overcome this limitation by               curve of both RL2 and EPG when the test-time goals are
initializing each inner-loop policy with randomly sampled            sampled from the positive x-axis. As expected, RL2 solves
policies that have been obtained by inner-loop training in           this task extremely fast, since it couples both the learning al-
past epochs. Figure 12 (B) illustrates continued learning            gorithm and the policy. EPG performs very well on this task
past the train-time horizon, validating that this modification       as well, learning an effective policy from scratch (random
effectively makes the learned loss function robust to longer         initialization) in 8192 steps, with final performance match-
training length at test time.                                        ing that of RL2 . MAML achieves approximately the same
                                                                     final performance after taking a single SGD step (based on
                                                                     8192 sampled steps).
Different policy architectures We evaluate EPG’s trans-
fer to different policy architectures by varying the number          Next, we look at the generalization setting with test-time
of hidden layers, the activation function, and hidden units          goals sampled from the negative x-axis. Figure 18 (c) dis-
of the agent’s policy at test time (Algorithm 2), while keep-        plays the test-time training curves of both methods. RL2
ing the agent’s policy fixed at 2-layer with 64 tanh units           seems to have completely overfit to the task distribution, it
during training time (Algorithm 1) on the RandomWalker               has not succeeded in learning a general learning algorithm.
environment. The test-time training curves on varied pol-            Note that, although the RL2 agent still walks in the wrong
icy architectures are shown in Figure 17. Compared to the            direction, it does so at a lower speed, indicating that it no-
learning curve Figure 6 with the same train-time and test-           tices a deviation from the expected reward signal. When
time policy architecture, the transfer performance is inferior.      looking at MAML, we see that MAML has also overfit to
However, we still see that EPG produces a learned loss func-         the metatraining distribution, resulting in a walking speed in
tion that generalizes to policies other than it was trained on,      the wrong direction similar to the non-generalization setting.
achieving non-trivial walking behavior.                              The plot also depicts the result of performing 10 gradient
                                                                     updates from the MAML init, denoted MAML10 (note that
                                                                     each gradient update uses a batch of 8192 steps). With
Out-of-distribution task learning We evaluate general-
                                                                     multiple gradient steps, MAML is able to outperform RL2 ,
ization to out-of-distribution task learning on the GoalAnt
                                                                     consistent with (12), but still learns at a far slower rate than
environment. During metatraining, goals are randomly sam-
                                                                     EPG (in terms of number of timesteps of experience re-
pled on the positive x-axis (ant walking to the right) and
                                                                     quired). MAML can achieve this because it uses a standard
at test time, we sample goals from the negative x-axis (ant
                                                                     PG learning algorithm to make progress beyond its init, and
walking to the left). Achieving generalization to the left side
                                                                     therefore enjoys the generalization property of generic PG
is not trivial, since it may be easy for a metalearner to overfit
                                                                     methods.
to the task metatraining distribution. Figure 18 (a) illustrates
this generalization task. We compare the performance of              In contrast, EPG evolves a loss function that trains agents
EPG against MAML (11) and RL2 (10). Since PPO is not                 to quickly reach goals sampled from negative x-axis, never
metatrained, there is no difference between both directions.         seen during metatraining. This demonstrates rudimentary
Therefore, the performance of PPO is the same as shown in            generalization properties, as may be expected from learning
Figure 10.                                                           a loss function that is decoupled from the policy. Figure 15
                                                                     also shows trajectories sampled during the EPG learning
First, we evaluate all metalearning methods’ performance

## Page 12

Evolved Policy Gradients

process for this exact experimental setup.2                       a vast selection. The literature’s vastness is further compli-
                                                                  cated by the fact that the research appears under many dif-
                                                                  ferent headings. Specifically, there exist relevant literature
5. Relation to Existing Literature                                on: life-long learning, learning to learn, continual learning,
                                                                  and multi-task learning. For example, (41; 40) consider
The concept of learning an algorithm for learning is quite        self-modifying learning machines (genetic programs). If we
general, and hence there exists a large body of somewhat          consider a genetic program that itself modifies the learned
disconnected literature on the topic.                             genetic program, we can subsequently derive a meta-GP ap-
                                                                  proach (See (53), for further discussion on how this method
To begin with, there are several relevant and recent publica-     relates to the more recent metalearning literature discussed
tions in the metalearning literature (11; 10; 59; 25). In (11),   above). The method described above is sufficiently general
an algorithm named MAML is introduced. MAML treats                that it encompass most modern metalearning approaches.
the metalearning problem as in initialization problem. More       For a further review of other metalearning approaches, see
specifically, MAML attempts to find a policy initialization       the review articles (48; 57; 58) and citation graph they gen-
from which only a minimal number of policy gradient steps         erate.
are required to solve new tasks. This is accomplished by per-
forming gradient descent on the original policy parameters        There are several other avenues of related work that tackle
with respect to the post policy update rewards. In Section        slightly different problems. For instance, several methods
4.1 of Finn et al. (13), learning the MAML loss via gradient      attempt to learn a reward function to drive learning. See
descent is proposed. Their loss has a more restricted for-        (7) (which suggests learning from human feedback) and
mulation than EPG and relies on loss differentiability with       the field of Inverse Reinforcement Learning (28) (which
respect to the objective function.                                recovers the reward from demonstrations). Both of these
                                                                  fields relate to our ideas on loss function learning. Similarly,
In a work concurrent with ours, Yu et al. (62) extended the       (29; 30) apply population-based evolutionary algorithms to
model from (13) to incorporate a more elaborate learned           reward function learning in gridworld environments. This al-
loss function. The proposed loss involves temporal convolu-       gorithm is encompassed by the algorithms we present in this
tions over trajectories of experience, similar to the method      paper. However, it is typically much easier since learning
proposed in this paper. However, unlike our work, (62)            just the reward function is in many cases a trivial task (e.g.,
primarily considers the problem of behavioral cloning. Typ-       in learning to walk, mapping the observation of distance to
ically, this means their method will require demonstrations,      a reward function). See also (49; 50) and (1) for additional
in contrast to our method which does not. Further, their          evolutionary perspectives on reward learning. Other reward
outer objective does not require sequential reasoning and         learning methods include the work of Guo et al. (14), which
must be differentiable and their inner loop is a single SGD       focuses on learning reward bonuses, and the work of Sorg et
step. We have no such restrictions. Our outer objective is        al. (51), which focuses on learning reward functions through
long horizon and non-differentiable and consequently our          gradient descent. These bonuses are typically designed to
inner loop can run over tens of thousands of timesteps.           augment but not replace the learned reward and have not
                                                                  been shown to easily generalize across broad task distri-
Another recent metalearning algorithm is RL2 (10) (and
                                                                  butions. Reward bonuses are closely linked to the idea of
related methods such as (59) and (25)). RL2 is essentially
                                                                  curiosity, in which an agent attempts to learn an internal
a recurrent policy learning over a task distribution. The
                                                                  reward signal to drive future exploration. Schmidhuber (39)
policy receives flags from the environment marking the end
                                                                  was perhaps the first to examine the problem of intrinsic mo-
of episodes. Using these flags and simultaneously ingesting
                                                                  tivation in a metalearning context. The proposed algorithms
data for several different tasks, it learns how to compute
                                                                  make use of dynamic programming to explicitly partition
gradient updates through its internal logic. RL2 is limited
                                                                  experience into checkpoints. Further, there is usually little
by its decision to couple the policy and learning algorithm
                                                                  focus on metalearning the curiosity signal across several
(using recurrency for both), whereas we decouple these com-
                                                                  different tasks. Finally, the work of (17; 61; 2; 22; 24) stud-
ponents. Due to RL2 ’s policy-gradient-based optimization
                                                                  ies metalearning over the optimization process in which
procedure, we see that it does not directly optimize final
                                                                  metalearner makes explicit updates to a parametrized model
policy performance nor exhibit exploration. Hence, exten-
                                                                  in supervised settings.
sions have been proposed such as E-RL2 (53) in which the
rewards of episodes sampled early in the learning process         Also worth mentioning is that approaches such as UVFA
are deliberately set to zero to drive exploratory behavior.       (38) and HER (3), which learn a universal goal-directed
                                                                  value function, somewhat resemble EPG in the sense that
Further research on meta reinforcement learning comprises
                                                                  their critic could be interpreted as a sort of loss function that
  2
    A demonstration can be viewed at http://blog.openai.          is learned according to a specific set of rules. Furthermore,
com/evolved-policy-gradients/.                                    in DDPG (23), the critic can be interpreted in a similar

## Page 13

Evolved Policy Gradients

way since it also makes use of back-propagation through a        the metalearning cycle and create large computational de-
learned function into a policy network.                          mands. Indeed, the number of sequential steps for each
                                                                 inner-loop worker in our algorithm is E × U , using nota-
                                                                 tion from Algorithm 1. In practice, this value may be very
6. Discussion                                                    high, for example, each inner-loop worker takes approxi-
                                                                 mately 196 million steps to evolve the loss function used
In this paper, we introduced a new metalearning approach         in the RandomReacher experiments (Figure 7). Finding
capable of learning a differentiable loss function over thou-    ways to parallelize parts of this process, or increase sample
sands of sequential environmental actions. Crucially, this       efficiency, could greatly improve the practical applicability
learned loss is both adaptive (allowing for quicker learning     of our algorithm. Improvements in computational efficiency
of new tasks) and instructive (sometimes eliminating the         would also allow the investigation of more challenging tasks.
need for environmental rewards at test time), while exhibit-     Nevertheless, we feel the success on the environments we
ing stronger generalization properties than contemporary         tested is non-trivial and provides a proof of concept of our
metalearning methods.                                            method’s power.
In certain cases, the adaptability of our learned loss is ap-
preciated. For example, consider the DirectionalHopper           Acknowledgments
experiments from Section 4. Here, the rewards at test time
are impossible to infer from observations of the environment     We thank Igor Mordatch, Ilya Sutskever, John Schulman,
alone. Therefore, they cannot be completely internalized.        and Karthik Narasimhan for helpful comments and conver-
However, when we do get to observe a reward signal on            sations. We thank Maruan Al-Shedivat for assisting with
these environments, then EPG does improve learning speed.        the random MuJoCo environments.
Meanwhile, in most other cases, our loss’ instructive nature –
which allows it to operate at test time without environmental    References
rewards – is interesting and desirable. This instructive na-
ture can be understood as the loss function’s internalization     [1] David Ackley and Michael Littman. Interactions be-
of the reward structures it has previously encountered under          tween learning and evolution. Artificial life II, 10:487–
the training task distribution. We see this internalization           509, 1991.
as a step toward learning intrinsic motivation. A good in-
                                                                  [2] Marcin Andrychowicz, Misha Denil, Sergio Gomez,
trinsically motivated agent would successfully infer useful
                                                                      Matthew W Hoffman, David Pfau, Tom Schaul,
actions in new situations by using heuristics it developed
                                                                      and Nando de Freitas. Learning to learn by gra-
over its entire lifetime. This ability is likely required to
                                                                      dient descent by gradient descent. arXiv preprint
achieve truly intelligent agents (39).
                                                                      arXiv:1606.04474, 2016.
Furthermore, through decoupling of the policy and learning        [3] Marcin Andrychowicz, Filip Wolski, Alex Ray, Jonas
algorithm, EPG shows rudimentary generalization proper-               Schneider, Rachel Fong, Peter Welinder, Bob Mc-
ties that go beyond current metalearning methods such as              Grew, Josh Tobin, OpenAI Pieter Abbeel, and Wo-
RL2 . Improving the generalization ability of EPG, as well            jciech Zaremba. Hindsight experience replay. In
other other metalearning algorithms, will be an important             Advances in Neural Information Processing Systems,
component of future work. Right now, we can train an                  pages 5048–5058, 2017.
EPG loss to be effective for one small family of tasks at a
time, e.g., getting an ant to walk left and right. However,       [4] Leemon C Baird III. Advantage updating. Technical
the EPG loss for this family of tasks is unlikely to be at            report, WRIGHT LAB WRIGHT-PATTERSON AFB
all effective on a wildly different kind of task, like playing        OH, 1993.
Space Invaders. In contrast, standard RL losses do have this
                                                                  [5] Greg Brockman, Vicki Cheung, Ludwig Pettersson,
level of generality – the same loss function can be used to
                                                                      Jonas Schneider, John Schulman, Jie Tang, and Wo-
learn a huge variety of skills. EPG gains on performance
                                                                      jciech Zaremba. OpenAI Gym. arXiv preprint
by losing on generality. There may be a long road ahead
                                                                      arXiv:1606.01540, 2016.
toward metalearning methods that both outperform standard
RL methods and have the same level of generality.                 [6] Richard Y Chen, John Schulman, Pieter Abbeel, and
                                                                      Szymon Sidor. UCB exploration via Q-ensembles.
Improving computational efficiency is another important               arXiv preprint arXiv:1706.01502, 2017.
direction for future work. EPG demands sequential learning.
That is to say, one must first perform outer loop update i        [7] Paul F Christiano, Jan Leike, Tom Brown, Miljan Mar-
before learning about update i + 1. This can bottleneck               tic, Shane Legg, and Dario Amodei. Deep reinforce-
                                                                      ment learning from human preferences. In Advances in

## Page 14

Evolved Policy Gradients

     Neural Information Processing Systems, pages 4302–         [19] J Zico Kolter and Andrew Y Ng. Near-bayesian explo-
     4310, 2017.                                                     ration in polynomial time. In Proceedings of the 26th
                                                                     Annual International Conference on Machine Learn-
 [8] Richard Dearden, Nir Friedman, and David Andre.                 ing, pages 513–520. ACM, 2009.
     Model based bayesian exploration. In Proceedings
     of the Fifteenth conference on Uncertainty in artifi-      [20] Vijay R Konda and John N Tsitsiklis. Actor-critic algo-
     cial intelligence, pages 150–159. Morgan Kaufmann               rithms. In Advances in Neural Information Processing
     Publishers Inc., 1999.                                          Systems, pages 1008–1014, 2000.

 [9] Yan Duan, Xi Chen, Rein Houthooft, John Schulman,          [21] Brenden M Lake, Tomer D Ullman, Joshua B Tenen-
     and Pieter Abbeel. Benchmarking deep reinforce-                 baum, and Samuel J Gershman. Building machines
     ment learning for continuous control. In International          that learn and think like people. Behavioral and Brain
     Conference on Machine Learning, pages 1329–1338,                Sciences, 40, 2017.
     2016.
                                                                [22] Ke Li and Jitendra Malik. Learning to optimize. arXiv
[10] Yan Duan, John Schulman, Xi Chen, Peter L Bartlett,             preprint arXiv:1606.01885, 2016.
     Ilya Sutskever, and Pieter Abbeel. RL2 : Fast reinforce-
     ment learning via slow reinforcement learning. arXiv       [23] Timothy P Lillicrap, Jonathan J Hunt, Alexander
     preprint arXiv:1611.02779, 2016.                                Pritzel, Nicolas Heess, Tom Erez, Yuval Tassa, David
                                                                     Silver, and Daan Wierstra. Continuous control
[11] Chelsea Finn, Pieter Abbeel, and Sergey Levine.                 with deep reinforcement learning. arXiv preprint
     Model-agnostic meta-learning for fast adaptation of             arXiv:1509.02971, 2015.
     deep networks. arXiv preprint arXiv:1703.03400,
     2017.                                                      [24] Luke Metz, Niru Maheswaranathan, Brian Cheung,
                                                                     and Jascha Sohl-Dickstein. Learning unsupervised
[12] Chelsea Finn and Sergey Levine. Meta-learning and               learning rules. arXiv preprint arXiv:1804.00222,
     universality: Deep representations and gradient de-             2018.
     scent can approximate any learning algorithm. arXiv
     preprint arXiv:1710.11622, 2017.                           [25] Nikhil Mishra, Mostafa Rohaninejad, Xi Chen, and
                                                                     Pieter Abbeel. Meta-learning with temporal convolu-
[13] Chelsea Finn, Tianhe Yu, Tianhao Zhang, Pieter                  tions. arXiv preprint arXiv:1707.03141, 2017.
     Abbeel, and Sergey Levine. One-shot visual im-
     itation learning via meta-learning. arXiv preprint         [26] Ofir Nachum, Mohammad Norouzi, Kelvin Xu, and
     arXiv:1709.04905, 2017.                                         Dale Schuurmans. Bridging the gap between value and
                                                                     policy based reinforcement learning. In Advances in
[14] Xiaoxiao Guo, Satinder Singh, Richard Lewis, and                Neural Information Processing Systems, pages 2772–
     Honglak Lee. Deep learning for reward design to                 2782, 2017.
     improve monte carlo tree search in atari games. arXiv
     preprint arXiv:1604.07095, 2016.                           [27] Yurii Nesterov and Vladimir Spokoiny. Random
                                                                     gradient-free minimization of convex functions. Foun-
[15] Tuomas Haarnoja, Haoran Tang, Pieter Abbeel,                    dations of Computational Mathematics, 17(2):527–
     and Sergey Levine.      Reinforcement learning                  566, 2017.
     with deep energy-based policies. arXiv preprint
     arXiv:1702.08165, 2017.                                    [28] Andrew Y Ng and Stuart Russell. Algorithms for
                                                                     inverse reinforcement learning. In in Proc. 17th Inter-
[16] Nikolaus Hansen and Andreas Ostermeier. Completely              national Conf. on Machine Learning. Citeseer, 2000.
     derandomized self-adaptation in evolution strategies.
     Evolutionary computation, 9(2):159–195, 2001.              [29] Scott Niekum, Andrew G Barto, and Lee Spector. Ge-
                                                                     netic programming for reward function search. IEEE
[17] Sepp Hochreiter, A Steven Younger, and Peter R Con-             Transactions on Autonomous Mental Development,
     well. Learning to learn using gradient descent. In In-          2(2):83–90, 2010.
     ternational Conference on Artificial Neural Networks,
     pages 87–94. Springer, 2001.                               [30] Scott Niekum, Lee Spector, and Andrew Barto. Evo-
                                                                     lution of reward functions for reinforcement learning.
[18] Diederik P Kingma and Jimmy Ba. Adam: A                         In Proceedings of the 13th annual conference compan-
     method for stochastic optimization. arXiv preprint              ion on Genetic and evolutionary computation, pages
     arXiv:1412.6980, 2014.                                          177–178. ACM, 2011.

## Page 15

Evolved Policy Gradients

[31] Brendan O’Donoghue, Remi Munos, Koray                     [43] John Schulman, Nicolas Heess, Theophane Weber, and
     Kavukcuoglu, and Volodymyr Mnih. Pgq: Combining                Pieter Abbeel. Gradient estimation using stochastic
     policy gradient and q-learning.   arXiv preprint               computation graphs. In Advances in Neural Informa-
     arXiv:1611.01626, 2016.                                        tion Processing Systems, pages 3528–3536, 2015.

[32] Georg Ostrovski, Marc G Bellemare, Aaron van den          [44] John Schulman, Sergey Levine, Pieter Abbeel,
     Oord, and Rémi Munos.         Count-based explo-               Michael Jordan, and Philipp Moritz. Trust region
     ration with neural density models. arXiv preprint              policy optimization. In International Conference on
     arXiv:1703.01310, 2017.                                        Machine Learning, pages 1889–1897, 2015.

[33] Deepak Pathak, Pulkit Agrawal, Alexei A Efros, and        [45] John Schulman, Filip Wolski, Prafulla Dhariwal, Alec
     Trevor Darrell. Curiosity-driven exploration by self-          Radford, and Oleg Klimov. Proximal policy optimiza-
     supervised prediction. In International Conference on          tion algorithms. arXiv preprint arXiv:1707.06347,
     Machine Learning (ICML), volume 2017, 2017.                    2017.

[34] Matthias Plappert, Marcin Andrychowicz, Alex Ray,         [46] Hans-Paul Schwefel. Numerische Optimierung von
     Bob McGrew, Bowen Baker, Glenn Powell, Jonas                   Computer-Modellen mittels der Evolutionsstrategie:
     Schneider, Josh Tobin, Maciek Chociej, Peter Welin-            mit einer vergleichenden Einführung in die Hill-
     der, et al. Multi-goal reinforcement learning: Chal-           Climbing-und Zufallsstrategie. Birkhäuser, 1977.
     lenging robotics environments and request for research.
                                                               [47] Frank Sehnke, Christian Osendorfer, Thomas Rück-
     arXiv preprint arXiv:1802.09464, 2018.
                                                                    stieß, Alex Graves, Jan Peters, and Jürgen Schmid-
[35] I. Rechenberg and M. Eigen. Evolutionsstrategie: Op-           huber. Parameter-exploring policy gradients. Neural
     timierung Technischer Systeme nach Prinzipien der              Networks, 23(4):551–559, 2010.
     Biologischen Evolution. 1973.
                                                               [48] Daniel L Silver, Qiang Yang, and Lianghao Li. Life-
                                                                    long machine learning systems: Beyond learning algo-
[36] Richard M Ryan and Edward L Deci. Intrinsic and
                                                                    rithms. In AAAI Spring Symposium: Lifelong Machine
     extrinsic motivations: Classic definitions and new
                                                                    Learning, volume 13, page 05, 2013.
     directions. Contemporary educational psychology,
     25(1):54–67, 2000.                                        [49] Satinder Singh, Richard L Lewis, and Andrew G Barto.
                                                                    Where do rewards come from.
[37] Tim Salimans, Jonathan Ho, Xi Chen, and Ilya
     Sutskever. Evolution strategies as a scalable alter-      [50] Satinder Singh, Richard L Lewis, Andrew G Barto,
     native to reinforcement learning. arXiv preprint               and Jonathan Sorg. Intrinsically motivated reinforce-
     arXiv:1703.03864, 2017.                                        ment learning: An evolutionary perspective. IEEE
                                                                    Transactions on Autonomous Mental Development,
[38] Tom Schaul, Daniel Horgan, Karol Gregor, and David             2(2):70–82, 2010.
     Silver. Universal value function approximators. In
     International Conference on Machine Learning, pages       [51] Jonathan Sorg, Richard L Lewis, and Satinder P Singh.
     1312–1320, 2015.                                               Reward design via online gradient ascent. In Ad-
                                                                    vances in Neural Information Processing Systems,
[39] Juergen Schmidhuber. Exploring the predictable. In             pages 2190–2198, 2010.
     Advances in evolutionary computing, pages 579–612.
     Springer, 2003.                                           [52] James C Spall. Multivariate stochastic approxima-
                                                                    tion using a simultaneous perturbation gradient ap-
[40] Jürgen Schmidhuber. Evolutionary principles in self-           proximation. IEEE transactions on automatic control,
     referential learning, or on learning how to learn: The         37(3):332–341, 1992.
     meta-meta-... hook. Diploma thesis, TUM, 1987.
                                                               [53] B. C. Stadie, G. Yang, R. Houthooft, X. Chen, Y. Duan,
[41] Jürgen Schmidhuber. Gödel machines: Fully self-                W. Yuhuai, P. Abbeel, and I. Sutskever. Some consid-
     referential optimal universal self-improvers. In Arti-         erations on learning to explore via meta-reinforcement
     ficial general intelligence, pages 199–226. Springer,          learning. In International Conference on Learning
     2007.                                                          Representations (ICLR), Workshop Track, 2018.

[42] John Schulman, Pieter Abbeel, and Xi Chen. Equiv-         [54] Richard S Sutton and Andrew G Barto. Reinforce-
     alence between policy gradients and soft q-learning.           ment learning: An introduction, volume 1. MIT press
     arXiv preprint arXiv:1704.06440, 2017.                         Cambridge, 1998.

## Page 16

Evolved Policy Gradients

[55] Richard S Sutton, David A McAllester, Satinder P              • DirectionalHopper and DirectionalHalfCheetah3 : ran-
     Singh, and Yishay Mansour. Policy gradient methods              domized velocity reward function.
     for reinforcement learning with function approxima-
     tion. In Advances in Neural Information Processing            • GoalAnt: ant environment with randomized target lo-
     Systems, pages 1057–1063, 2000.                                 cation and randomized initial rotation of the ant. The
                                                                     velocity to the target is fed in as a reward. The target
[56] Haoran Tang, Rein Houthooft, Davis Foote, Adam                  location is not observed.
     Stooke, Xi Chen, Yan Duan, John Schulman, Filip
     De Turck, and Pieter Abbeel. #Exploration: A study of         • Fetch: randomized target location, the reward function
     count-based exploration for deep reinforcement learn-           is the negative distance to the target. The reward func-
     ing. Advances in Neural Information Processing Sys-             tion is not an input to the EPG loss function, but the
     tems (NIPS), 2017.                                              target location is.
[57] Matthew E Taylor and Peter Stone. Transfer learning
     for reinforcement learning domains: A survey. Journal       B. Additional Experiments
     of Machine Learning Research, 10(Jul):1633–1685,
     2009.                                                       Learning without environment resets We show that it
                                                                 is straightforward to evolve a loss that is able to perform
[58] Sebastian Thrun. Is learning the n-th thing any easier
                                                                 well on no-reset learning, such that the agent is never re-
     than learning the first? In Advances in Neural Infor-
                                                                 set to a fixed starting location and configuration after each
     mation Processing Systems, pages 640–646, 1996.
                                                                 episode. Figure 19 shows the average return w.r.t. the epoch
[59] Jane X Wang, Zeb Kurth-Nelson, Dhruva Tirumala,             on the GoalAnt environment without reset. The ant con-
     Hubert Soyer, Joel Z Leibo, Remi Munos, Charles             tinues learning from the location and configuration after
     Blundell, Dharshan Kumaran, and Matt Botvinick.             each episode finishes and is reset to the starting point only
     Learning to reinforcement learn. arXiv preprint             when the target is reached. Qualitative inspection of the
     arXiv:1611.05763, 2016.                                     learned behavior shows that the agent learns how to reach
                                                                 the target multiple times during its lifetime. In comparison,
[60] Ronald J Williams. Simple statistical gradient-             running PPO in a no-reset environment is highly difficult,
     following algorithms for connectionist reinforcement        since the agent’s policy tends to get stuck in a position it
     learning. In Reinforcement Learning, pages 5–32.            cannot escape from (leading to an almost flat zero-return
     Springer, 1992.                                             learning curve). In some way, this demonstrates that EPG’s
[61] A Steven Younger, Sepp Hochreiter, and Peter R Con-         learned loss guides the agent to avoid states from which it
     well. Meta-learning with backpropagation. In Neu-           cannot escape.
     ral Networks, 2001. Proceedings. IJCNN’01. Interna-
     tional Joint Conference on, volume 3. IEEE, 2001.
[62] Tianhe Yu, Chelsea Finn, Annie Xie, Sudeep
     Dasari, Tianhao Zhang, Pieter Abbeel, and Sergey
     Levine. One-shot imitation from observing humans
     via domain-adaptive meta-learning. arXiv preprint
     arXiv:1802.01557, 2018.


A. Environment Description
                                                                 Figure 19: The average return w.r.t. the epoch on the
We describe the randomized environments used in our ex-          GoalAnt environment with no reset.
periments in the following:
                                                                 Training performance w.r.t. evolution epoch Figure 20
  • RandomHopper and RandomWalker: randomized grav-              shows the metatraining-time performance (calculated based
    ity, friction, body mass, and link thickness at metatrain-   on the noise-perturbed loss functions) w.r.t. the number
    ing time, using a forward-velocity reward. At test-time,     ES epochs so far, averaged across 256 different inner-loop
    the reward is not fed as an input to EPG.                    workers for various random seeds, on several of our en-
                                                                 vironments. This experiment highlights the stability of
  • RandomReacher: randomized link lengths, using the
                                                                 finding well-performing loss function via evolution. All
    negative distance as a reward at metatraining time. At
    test-time, the reward is not fed as an input to EPG, how-      3
                                                                     Environment sourced     from   http://github.com/
    ever, the target location is fed as an input observation.    cbfinn/maml_rl.

## Page 17

Evolved Policy Gradients




                        (a) RandomHopper                                                (b) DirectionalHopper




                            (c) GoalAnt                                                       (d) Fetch

Figure 20: Final returns averaged across 256 inner-loop workers w.r.t. the number outer-loop ES epochs so far in EPG
training (Algorithm 1). We run EPG training on each environment across 5 different random seeds and plot the mean and
standard deviation as a solid line and a shaded area respectively.


experiments use 256 workers over 64 noise vectors and 256
updates every 32 steps (8196-step inner loop).

EPG loss input sensitivity In the reward-free case (e.g.,
RandomHopper, RandomWalker, RandomReacher, and
Fetch), the EPG loss function takes four kinds of inputs: ob-
servations, actions, termination signals, and policy outputs,
and evaluates entire buffer with N transition steps. Which
types of input and which time points in the buffer matter the
most? In Figure 21, we plot the sensitivity of the learned           Figure 21: Loss input sensitivity: gradient magnitude of
loss function to each of these kinds of inputs by computing          Lt=25 w.r.t. its inputs at different time steps within the input
|| ∂L∂x
      t=25
        t
           ||2 for different kinds of input xt at different time     buffer. Notice not only the strong dependence on current
points t in the input buffer. This analysis demonstrates that        time point (t = 25), but also the dependence on the entire
the loss is especially sensitive to experience at the current        buffer window.
time step where it is being evaluated, but also depends on
the entire temporal context in the input buffer. This suggests
that the temporal convolutions are indeed making use of the          velocity of the hopper is quickly ramped up (visible by the
agent’s history (and future experience) to score the behavior.       increasing KL divergences).

Individual test-time training curves Figures 5, 9, and               C. Experiment Hyperparameters
10 show the test-time training trajectories of the EPG agent
on RandomHopper, DirectionalHalfCheetah, and GoalAnt.                The experiment hyperparameters used in Section 4 are listed
A detailed plot of how individual learners behave in each            in Table 1.
environment is shown in Figure 22. Looking at both the
return and KL plots for the DirectionalHalfCheetah and
GoalAnt environments, we see that the agent ramps up its
velocity, after which it either finds out it is going in the right
direction or not. If it is going in the wrong direction initially,
it provides a counter signal, turns, and then ramps up its
velocity in the appropriate direction, increasing its return.
This demonstrates the exploratory behavior that occurs in
these environments. In the RandomHopper case, only a
slight period of system identification exists, after which the

## Page 18

Evolved Policy Gradients


           Environment            workers W       noise vectors V     update frequency M         updates    inner loop length
         RandomHopper                 256                64                     64                 128             8196
         RandomWalker                 256                64                     128                256            32768
         RandomReacher                256                64                     128                512            65536
       DirectionalHopper              256                64                     64                 128             8196
     DirectionalHalfCheetah           256                64                     32                 256             8196
             GoalAnt                  256                64                     32                 512            16384
              Fetch                   256                64                     32                 256            8192

                                 Table 1: EPG hyperparameters for different environments




                               (a) Different runs of the learning agent in Figure 5 (RandomHopper)




                           (b) Different runs of the learning agent in Figure 9 (DirectionalHalfCheetah)




               (c) Different runs of the learning agent in Figure 10 (GoalAnt, but limited to forward/backward goals)

Figure 22: More test-time training curves in randomized environments. Each column represents a different sampled
environment. The red curves plots the return w.r.t. the number of sampled trajectories during training, while the blue curves
represent the KL divergence of the policy updates w.r.t. the number of policy updates. The number shown in each first row
plot represents the final return averaged over the final 3 trajectories. The return curve (red) x-axis represent the number of
trajectories sampled so far, while the KL-divergence (blue) x-axis represents the number of updates performed so far.
