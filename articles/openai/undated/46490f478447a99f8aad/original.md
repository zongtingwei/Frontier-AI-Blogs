# Overcoming Exploration in Reinforcement Learning with Demonstrations

Source: https://arxiv.org/pdf/1709.10089

## Page 1

Overcoming Exploration in Reinforcement Learning
                                                                         with Demonstrations
                                                    Ashvin Nair12 , Bob McGrew1 , Marcin Andrychowicz1 , Wojciech Zaremba1 , Pieter Abbeel12


                                            Abstract— Exploration in environments with sparse rewards        method, we solve the problem of stacking several blocks at
                                         has been a persistent problem in reinforcement learning (RL).       a given location from a random initial state. Stacking blocks
                                         Many tasks are natural to specify with a sparse reward, and         has been studied before in the literature [3], [4] and exhibits
                                         manually shaping a reward function can result in suboptimal
                                         performance. However, finding a non-zero reward is exponen-         many of the difficulties mentioned: long horizons, contacts,
                                                                                                             and requires generalizing to each instance of the task. We




arXiv:1709.10089v2 [cs.LG] 25 Feb 2018
                                         tially more difficult with increasing task horizon or action
                                         dimensionality. This puts many real-world tasks out of practical    limit ourselves to 100 human demonstrations collected via
                                         reach of RL methods. In this work, we use demonstrations            teleoperation in virtual reality. Using these demonstrations,
                                         to overcome the exploration problem and successfully learn to       we are able to solve a complex robotics task in simulation
                                         perform long-horizon, multi-step robotics tasks with continuous
                                         control such as stacking blocks with a robot arm. Our method,       that is beyond the capability of both reinforcement learning
                                         which builds on top of Deep Deterministic Policy Gradients and      and imitation learning.
                                         Hindsight Experience Replay, provides an order of magnitude            The primary contribution of this paper is to show that
                                         of speedup over RL on simulated robotics tasks. It is simple        demonstrations can be used with reinforcement learning
                                         to implement and makes only the additional assumption that
                                                                                                             to solve complex tasks where exploration is difficult. We
                                         we can collect a small set of demonstrations. Furthermore, our
                                         method is able to solve tasks not solvable by either RL or          introduce a simple auxiliary objective on demonstrations, a
                                         behavior cloning alone, and often ends up outperforming the         method of annealing away the effect of the demonstrations
                                         demonstrator policy.                                                when the learned policy is better than the demonstrations,
                                                                                                             and a method of resetting from demonstration states that
                                                                I. I NTRODUCTION                             significantly improves and speeds up training policies. By
                                            RL has found significant success in decision making for          effectively incorporating demonstrations into RL, we short-
                                         solving games, so what makes it more challenging to apply           circuit the random exploration phase of RL and reach
                                         in robotics? A key difference is the difficulty of exploration,     nonzero rewards and a reasonable policy early on in training.
                                         which comes from the choice of reward function and compli-          Finally, we extensively evaluate our method against other
                                         cated environment dynamics. In games, the reward function           commonly used methods, such as initialization with learning
                                         is usually given and can be directly optimized. In robotics,        from demonstrations and fine-tuning with RL, and show that
                                         we often desire behavior to achieve some binary objective           our method significantly outperforms them.
                                         (e.g., move an object to a desired location or achieve a certain
                                         state of the system) which naturally induces a sparse reward.                           II. R ELATED W ORK
                                         Sparse reward functions are easier to specify and recent work
                                         suggests that learning with a sparse reward results in learned         Learning methods for decision making problems such as
                                         policies that perform the desired objective instead of getting      robotics largely divide into two classes: imitation learning
                                         stuck in local optima [1], [2]. However, exploration in an          and reinforcement learning (RL). In imitation learning (also
                                         environment with sparse reward is difficult since with random       called learning from demonstrations) the agent receives be-
                                         exploration, the agent rarely sees a reward signal.                 havior examples from an expert and attempts to solve a task
                                            The difficulty posed by a sparse reward is exacerbated           by copying the expert’s behavior. In RL, an agent attempts
                                         by the complicated environment dynamics in robotics. For            to maximize expected reward through interaction with the
                                         example, system dynamics around contacts are difficult to           environment. Our work combines aspects of both to solve
                                         model and induce a sensitivity in the system to small errors.       complex tasks.
                                         Many robotics tasks also require executing multiple steps              Imitation Learning: Perhaps the most common form of
                                         successfully over a long horizon, involve high dimensional          imitation learning is behavior cloning (BC), which learns a
                                         control, and require generalization to varying task instances.      policy through supervised learning on demonstration state-
                                         These conditions further result in a situation where the agent      action pairs. BC has seen success in autonomous driving
                                         so rarely sees a reward initially that it is not able to learn at   [5], [6], quadcopter navigation [7], locomotion [8], [9]. BC
                                         all.                                                                struggles outside the manifold of demonstration data. Dataset
                                            All of the above means that random exploration is not a          Aggregation (DAGGER) augments the dataset by interleaving
                                         tenable solution. Instead, in this work we show that we can         the learned and expert policy to address this problem of
                                         use demonstrations as a guide for our exploration. To test our      accumulating errors [10]. However, DAGGER is difficult to
                                                                                                             use in practice as it requires access to an expert during all
                                           1 OpenAI, 2 University of California, Berkeley.                   of training, instead of just a set of demonstrations.

## Page 2

Fig. 1: We present a method using reinforcement learning to solve the task of block stacking shown above. The robot starts
with 6 blocks labelled A through F on a table in random positions and a target position for each block. The task is to move each
block to its target position. The targets are marked in the above visualization with red spheres which do not interact with the
environment. These targets are placed in order on top of block A so that the robot forms a tower of blocks. This is a complex,
multi-step task where the agent needs to learn to successfully manage multiple contacts to succeed. Frames from rollouts of
the learned policy are shown. A video of our experiments can be found at: http://ashvin.me/demoddpg-website

   Fundamentally, BC approaches are limited because they         learning forward models naturally have trouble modelling
do not take into account the task or environment. Inverse        the sharply discontinuous dynamics of contacts; although
reinforcement learning (IRL) [11] is another form of imita-      they can learn to place a block, it is a much harder problem
tion learning where a reward function is inferred from the       to grasp the block in the first place. One-shot Imitation [4]
demonstrations. Among other tasks, IRL has been applied          learns to stack blocks in a way that generalizes to new target
to navigation [12], autonomous helicopter flight [13], and       configurations, but uses more than 100,000 demonstrations
manipulation [14]. Since our work assumes knowledge of a         to train the system. A heavily shaped reward can be used
reward function, we omit comparisons to IRL approaches.          to learn to stack a Lego block on another with RL [30]. In
   Reinforcement Learning: Reinforcement learning meth-          contrast, our method can succeed from fully sparse rewards
ods have been harder to apply in robotics, but are heavily       and handle stacking several blocks.
investigated because of the autonomy they could enable.             Combining RL and Imitation Learning: Previous work
Through RL, robots have learned to play table tennis [15],       has combined reinforcement learning with demonstrations.
swing up a cartpole, and balance a unicycle [16]. A renewal      Demonstrations have been used to accelerate learning on
of interest in RL cascaded from success in games [17], [18],     classical tasks such as cart-pole swing-up and balance [31].
especially because of the ability of RL with large function      This work initialized policies and (in model-based methods)
approximators (ie. deep RL) to learn control from raw pixels.    initialized forward models with demonstrations. Initializing
Robotics has been more challenging in general but there          policies from demonstrations for RL has been used for
has been significant progress. Deep RL has been applied to       learning to hit a baseball [32] and for underactuated swing-
manipulation tasks [19], grasping [20], [21], opening a door     up [33]. Beyond initialization, we show how to extract more
[22], and locomotion [23], [24], [25]. However, results have     knowledge from demonstrations by using them effectively
been attained predominantly in simulation per high sample        throughout the entire training process.
complexity, typically caused by exploration challenges.             Our method is closest to two recent approaches —
   Robotic Block Stacking: Block stacking has been studied       Deep Q-Learning From Demonstrations (DQfD) [34] and
from the early days of AI and robotics as a task that            DDPG From Demonstrations (DDPGfD) [2] which combine
encapsulates many difficulties of more complicated tasks we      demonstrations with reinforcement learning. DQfD improves
want to solve, including multi-step planning and complex         learning speed on Atari, including a margin loss which
contacts. SHRDLU [26] was one of the pioneering works,           encourages the expert actions to have higher Q-values than
but studied block arrangements only in terms of logic and        all other actions. This loss can make improving upon the
natural language understanding. More recent work on task         demonstrator policy impossible which is not the case for
and motion planning considers both logical and physical          our method. Prior work has previously explored improving
aspects of the task [27], [28], [29], but requires domain-       beyond the demonstrator policy in simple environments by
specific engineering. In this work we study how an agent         introducing slack variables [35], but our method uses a
can learn this task without the need of domain-specific          learned value to actively inform the improvement. DDPGfD
engineering.                                                     solves simple robotics tasks akin to peg insertion using
   One RL method, PILCO [16] has been applied to a simple        DDPG with demonstrations in the replay buffer. In contrast
version of stacking blocks where the task is to place a          to this prior work, the tasks we consider exhibit additional
block on a tower [3]. Methods such as PILCO based on             difficulties that are of key interest in robotics: multi-step

## Page 3

1 X
behaviours, and generalization to varying goal states. While                       L=       (yi − Q(si , ai |θQ ))2              (4)
previous work focuses on speeding up already solvable tasks,                            N i
we show that we can extend the state of the art in RL with             The actor parameters θπ are updated using the policy
demonstrations by introducing new methods to incorporate            gradient:
demonstrations.
                                                                                 1 X
                      III. BACKGROUND                                 ∇θ π J =          ∇a Q(s, a|θQ )|s=si ,a=π(s) ∇θπ π(s|θπ )|si
                                                                                 N i
A. Reinforcement Learning                                                                                                         (5)
   We consider the standard Markov Decision Process frame-             To stabilize learning, the Q value in equation 3 is usually
work for picking optimal actions to maximize rewards over           computed using a separate network (called the target net-
discrete timesteps in an environment E. We assume that the          work) whose weights are an exponential average over time
environment is fully observable. At every timestep t, an agent      of the critic network. This results in smoother target values.
is in a state xt , takes an action at , receives a reward rt ,         Note that DDPG is a natural fit for using demonstra-
and E evolves to state xt+1 . In reinforcement learning, the        tions. Since DDPG can be trained off-policy, we can use
agent must learn a policy at = π(xt ) toPmaximize expected          demonstration data as off-policy training data. We also take
                                            T                       advantage of the action-value function Q(s, a) learned by
returns. We denote the return by Rt = i=t γ (i−t) ri where
T is the horizon that the agent optimizes over and γ is             DDPG to better use demonstrations.
a discount factor for future rewards. The agent’s objective         C. Multi-Goal RL
is to maximize expected return from the start distribution
J = Eri ,si ∼E,ai ∼π [R0 ].                                            Instead of the standard RL setting, we train agents with
   A variety of reinforcement learning algorithms have been         parametrized goals, which lead to more general policies
developed to solve this problem. Many involve constructing          [36] and have recently been shown to make learning with
an estimate of the expected return from a given state after         sparse rewards easier [1]. Goals describe the task we expect
taking an action:                                                   the agent to perform in the given episode, in our case
                                                                    they specify the desired positions of all objects. We sample
   Qπ (st , at ) = Eri ,si ∼E,ai ∼π [Rt |st , at ]            (1)   the goal g at he beginning of every episode. The function
       = Ert ,st+1 ∼E [rt + γ Eat+1 ∼π [Qπ (st+1 , at+1 )]]   (2)   approximators, here π and Q, take the current goal as an
We call Qπ the action-value function. Equation 2 is a               additional input.
recursive version of equation 1, and is known as the Bell-          D. Hindsight Experience Replay (HER)
man equation. The Bellman equation allows for methods to               To handle varying task instances and parametrized goals,
estimate Q that resemble dynamic programming.                       we use Hindsight Experience Replay (HER) [1]. The key
B. DDPG                                                             insight of HER is that even in failed rollouts where no
   Our method combines demonstrations with one such                 reward was obtained, the agent can transform them into
method: Deep Deterministic Policy Gradients (DDPG) [23].            successful ones by assuming that a state it saw in the rollout
DDPG is an off-policy model-free reinforcement learning             was the actual goal. HER can be used with any off-policy
algorithm for continuous control which can utilize large            RL algorithm assuming that for every state we can find a
function approximators such as neural networks. DDPG                goal corresponding to this state (i.e. a goal which leads to a
is an actor-critic method, which bridges the gap between            positive reward in this state).
policy gradient methods and value approximation methods                For every episode the agent experiences, we store it in
for RL. At a high level, DDPG learns an action-value                the replay buffer twice: once with the original goal pursued
function (critic) by minimizing the Bellman error, while            in the episode and once with the goal corresponding to the
simultaneously learning a policy (actor) by directly maxi-          final state achieved in the episode, as if the agent intended
mizing the estimated action-value function with respect to          on reaching this state from the very beginning.
the parameters of the policy.                                                               IV. M ETHOD
   Concretely, DDPG maintains an actor function π(s) with
parameters θπ , a critic function Q(s, a) with parameters θQ ,         Our method combines DDPG and demonstrations in sev-
and a replay buffer R as a set of tuples (st , at , rt , st+1 )     eral ways to maximally use demonstrations to improve
for each transition experienced. DDPG alternates between            learning. We describe our method below and evaluate these
running the policy to collect experience and updating the           ideas in our experiments.
parameters. Training rollouts are collected with extra noise        A. Demonstration Buffer
for exploration: at = π(s) + N , where N is a noise process.           First, we maintain a second replay buffer RD where we
   During each training step, DDPG samples a minibatch
                                                                    store our demonstration data in the same format as R. In
consisting of N tuples from R to update the actor and critic
                                                                    each minibatch, we draw an extra ND examples from RD
networks. DDPG minimizes the following loss L w.r.t. θQ
                                                                    to use as off-policy replay data for the update step. These
to update the critic:
                                                                    examples are included in both the actor and critic update.
                  yi = ri + γQ(si+1 , π(si+1 ))               (3)   This idea has been introduced in [2].

## Page 4

B. Behavior Cloning Loss                                                    The agent receives the positions of the relevant objects
  Second, we introduce a new loss computed only on the                   on the table as its observations. The control for the agent is
demonstration examples for training the actor.                           continuous and 4-dimensional: 3 dimensions that specify the
                                                                         desired end-effector position1 and 1 dimension that specifies
                             ND
                             X                      2                    the desired distance between the robot fingers. The agent is
                    LBC =          kπ(si |θπ ) − ai k              (6)   controlled at 50Hz frequency.
                             i=1
                                                                            We collect demonstrations in a virtual reality environment.
This loss is a standard loss in imitation learning, but we show          The demonstrator sees a rendering of the same observations
that using it as an auxiliary loss for RL improves learning              as the agent, and records actions through a HTC Vive
significantly. The gradient applied to the actor parameters θπ           interface at the same frequency as the agent. We have
is:                                                                      the option to accept or reject a demonstration; we only
                    λ1 ∇θπ J − λ2 ∇θπ LBC                    (7)         accept demonstrations we judge to be mostly correct. The
                                                                         demonstrations are not optimal. The most extreme example
(Note that we maximize J and minimize LBC .) Using this
                                                                         is the “sliding” task, where only 7 of the 100 demonstrations
loss directly prevents the learned policy from improving
                                                                         are successful, but the agent still sees rewards for these
significantly beyond the demonstration policy, as the actor is
                                                                         demonstrations with HER.
always tied back to the demonstrations. Next, we show how
to account for suboptimal demonstrations using the learned               B. Training Details
action-value function.
                                                                            To train our models, we use Adam [38] as the optimizer
C. Q-Filter                                                              with learning rate 10−3 . We use N = 1024, ND = 128, λ1 =
                                                                         10−3 , λ2 = 1.0/ND . The discount factor γ is 0.98. We use
   We account for the possibility that demonstrations can be
                                                                         100 demonstrations to initialize RD . The function approxi-
suboptimal by applying the behavior cloning loss only to
                                                                         mators π and Q are deep neural networks with ReLU activa-
states where the critic Q(s, a) determines that the demon-
                                                                         tions and L2 regularization with the coefficient 5×10−3 . The
strator action is better than the actor action:
                                                                         final activation function for π is tanh, and the output value
              ND
              X                        2                                 is scaled to the range of each action dimension. To explore
   LBC =            kπ(si |θπ ) − ai k 1Q(si ,ai )>Q(si ,π(si ))   (8)   during training, we sample random actions uniformly within
              i=1
                                                                         the action space with probability 0.1 at every step, and the
The gradient applied to the actor parameters is as in equation           noise process N is uniform over ±10% of the maximum
7. We label this method using the behavior cloning loss and              value of each action dimension. Task-specific information,
Q-filter “Ours” in the following experiments.                            including network architectures, are provided in the next
                                                                         section.
D. Resets to demonstration states
    To overcome the problem of sparse rewards in very long               C. Overview of Experiments
horizon tasks, we reset some training episodes using states                We perform three sets of experiments. In Sec. VI, we
and goals from demonstration episodes. Restarts from within              provide a comparison to previous work. In Sec. VII we
demonstrations expose the agent to higher reward states dur-             solve block stacking, a difficult multi-step task with complex
ing training. This method makes the additional assumption                contacts that the baselines struggle to solve. In Sec. VIII
that we can restart episodes from a given state, as is true in           we do ablations of our own method to show the effect of
simulation.                                                              individual components.
    To reset to a demonstration state, we first sample a
demonstration D = (x0 , u0 , x1 , u1 , ...xN , uN ) from the set                    VI. C OMPARISON W ITH P RIOR W ORK
of demonstrations. We then uniformly sample a state xi                   A. Tasks
from D. As in HER, we use the final state achieved in the                   We first show the results of our method on the simulated
demonstration as the goal. We roll out the trajectory with the           tasks presented in the Hindsight Experience Replay paper
given initial state and goal for the usual number of timesteps.          [1]. We apply our method to three tasks:
At evaluation time, we do not use this procedure.
                                                                            1) Pushing. A block placed randomly on the table must
    We label our method with the behavior cloning loss, Q-
                                                                               be moved to a target location on the table by the robot
filter, and resets from demonstration states as “Ours, Resets”
                                                                               (fingers are blocked to avoid grasping).
in the following experiments.
                                                                            2) Sliding. A puck placed randomly on the table must be
                    V. E XPERIMENTAL S ETUP                                    moved to a given target location. The target is outside
                                                                               the robot’s reach so it must apply enough force that
A. Environments
                                                                               the puck reaches the target and stops due to friction.
  We evaluate our method on several simulated MuJoCo [37]                   3) Pick-and-place. A block placed randomly on the table
environments. In all experiments, we use a simulated 7-DOF                     must be moved to a target location in the air. Note
Fetch Robotics arm with parallel grippers to manipulate one
or more objects placed on a table in front of the robot.                   1 In the 10cm x 10cm x 10cm cube around the current gripper position

## Page 5

Pushing                                                       Sliding                                                  Pick and Place
                     1.0                                                     1.0                                                             1.0
                                                                                        Ours
                                                                                        HER
                     0.8                                                     0.8                                                             0.8
                                                                                        BC




      Success Rate                                            Success Rate                                                    Success Rate
                     0.6                                                     0.6                                                             0.6



                     0.4                                                     0.4                                                             0.4



                     0.2                                                     0.2                                                             0.2



                     0.0                                                     0.0                                                             0.0
                           0M   2M   4M       6M   8M   10M                        0M     2M   4M             6M   8M   10M                        0M   2M    4M       6M     8M   10M
                                      Timesteps                                                 Timesteps                                                      Timesteps


Fig. 2: Baseline comparisons on tasks from [1]. Frames from the learned policy are shown above each task. Our method
significantly outperforms the baselines. On the right plot, the HER baseline always fails.

      that the original paper used a form of initializing from                                           the block through demonstrations. Providing demonstrations
      favorable states to solve this task. We omit this for our                                          does not require expert knowledge of the learning system,
      experiment but discuss and evaluate the initialization                                             which makes it a more compelling way to provide prior
      idea in an ablation.                                                                               information.
   As in the prior work, we use a fully sparse reward for this
task. The agent is penalized if the object is not at its goal                                                           VII. M ULTI -S TEP E XPERIMENTS
position:            (                                                                                   A. Block Stacking Task
                       0,     if ||xi − gi || < δ                                                           To show that our method can solve more complex tasks
                rt =                                        (9)
                       −1, otherwise                                                                     with longer horizon and sparser reward, we study the task
                                                                                                         of block stacking in a simulated environment as shown in
where the threshold δ is 5cm.
                                                                                                         Fig. 1 with the same physical properties as the previous
B. Results                                                                                               experiments. Our experiments show that our approach can
   Fig. 2 compares our method to HER without demonstra-                                                  solve the task in full and learn a policy to stack 6 blocks
tions and behavior cloning. Our method is significantly faster                                           with demonstrations and RL. To measure and communicate
at learning these tasks than HER, and achieves significantly                                             various properties of our method, we also show experiments
better policies than behavior cloning does. Measuring the                                                on stacking fewer blocks, a subset of the full task.
number of timesteps to get to convergence, we exhibit a 4x                                                  We initialize the task with blocks at 6 random locations
speedup over HER in pushing, a 2x speedup over HER in                                                    x1 ...x6 . We also provide 6 goal locations g1 ...g6 . To form a
sliding, and our method solves the pick-and-place task while                                             tower of blocks, we let g1 = x1 and gi = gi−1 + (0, 0, 5cm)
HER baseline cannot solve it at all.                                                                     for i ∈ 2, 3, 4, 5.
   The pick-and-place task showcases the shortcoming of RL                                                  By stacking N blocks, we mean N blocks reach their
in sparse reward settings, even with HER. In pick-and-place,                                             target locations. Since the target locations are always on top
the key action is to grasp the block. If the robot could manage                                          of x1 , we start with the first block already in position. So
to grasp it a small fraction of the time, HER discovers                                                  stacking N blocks involves N −1 pick-and-place actions. To
how to achieve goals in the air and reinforces the grasping                                              solve stacking N , we allow the agent 50 ∗ (N − 1) timesteps.
behavior. However, grasping the block with random actions                                                This means that to stack 6 blocks, the robot executes 250
is extremely unlikely. Our method pushes the policy towards                                              actions or 5 seconds.
demonstration actions, which are more likely to succeed.                                                    We recorded 100 demonstrations to stack 6 blocks, and
   In the HER paper, HER solves the pick-and-place task                                                  use subsets of these demonstrations as demonstrations for
by initializing half of the rollouts with the gripper grasping                                           stacking fewer blocks. The demonstrations are not perfect;
the block. With this addition, pick-and-place becomes the                                                they include occasionally dropping blocks, but our method
easiest of the three tasks tested. This initialization is similar                                        can handle suboptimal demonstrations. We still rejected more
in spirit to our initialization idea, but takes advantage of the                                         than half the demonstrations and excluded them from the
fact that pick-and-place with any goal can be solved starting                                            demonstration data because we knocked down the tower of
from a block grasped at a certain location. This is not always                                           blocks when releasing a block.
true (for example, if there are multiple objects to be moved)
and finding such a keyframe for other tasks would be dif-                                                B. Rewards
ficult, requiring some engineering and sacrificing autonomy.                                               Two different reward functions are used. To test the
Instead, our method guides the exploration towards grasping                                              performance of our method under fully sparse reward, we

## Page 6

Ours,                        BC+                                     1.0
                                                                                                                             Stack 3, Sparse Reward
        Task              Ours                  BC      HER                                                           Ours
                                     Resets                       HER                                                 Ours, Resets
                                                                                                          0.8
                                                                                                                      No Q-Filter
  Stack 2, Sparse         99%         97%      65%       0%       65%                                                 No BC




                                                                                           Success Rate
                                                                                                          0.6         No HER
  Stack 3, Sparse         99%         89%       1%       0%        1%
  Stack 4, Sparse         1%          54%        -        -         -                                     0.4



   Stack 4, Step          91%         73%       0%       0%        0%                                     0.2


   Stack 5, Step          49%         50%        -        -         -                                     0.0
                                                                                                                0M   50M   100M   150M   200M   250M   300M   350M   400M
   Stack 6, Step          4%          32%        -        -         -                                                                    Timesteps



Fig. 3: Comparison of our method against baselines. The                       Fig. 4: Ablation results on stacking 3 blocks with a fully
value reported is the median of the best performance (success                 sparse reward. We run each method 5 times with random
rate) of all randomly seeded runs of each method.                             seeds. The bold line shows the median of the 5 runs while
                                                                              each training run is plotted in a lighter color. Note “No
reward the agent only if all blocks are at their goal positions:              HER” is always at 0% success rate. Our method without
                                                                              resets learns faster than the ablations. Our method with resets
                       rt = min 1||xi −gi ||<δ                       (10)     initially learns faster but converges to a worse success rate.
                                 i

The threshold δ is the size of a block, 5cm. Throughout the
paper we call this the “sparse” reward.                                       policy π by supervised learning. Behavior cloning requires
  To enable solving the longer horizon tasks of stacking 4                    much less computation than RL. For a fairer comparison,
or more blocks, we use the “step” reward :                                    we performed a large hyperparameter sweep over various
                            X                                                 networks sizes, attention hyperparameters, and learning rates
                rt = −1 +        1||xi −gi ||<δ        (11)                   and report the success rate achieved by the best policy found.
                                     i                                        HER: This method is exactly the one described in Hindsight
Note the step reward is still very sparse; the robot only                     Experience Replay [1], using HER and DDPG.
sees the reward change when it moves a block into its                         BC+HER: This method first initializes a policy (actor) with
target location. We subtract 1 only to make the reward more                   BC, then finetunes the policy with RL as described above.
interpretable, as in the initial state the first block is already
at its target.                                                                E. Results
   Regardless of the reward type, an episode is considered
                                                                                 We are able to learn much longer horizon tasks than
successful for computing success rate if all blocks are at
                                                                              the other methods, as shown in Fig. 3. The stacking task
their goal position in their final state.
                                                                              is extremely difficult using HER without demonstrations
C. Network architectures                                                      because the chance of grasping an object using random
   We use a 4 layer networks with 256 hidden units per layer                  actions is close to 0. Initializing a policy with demonstrations
for π and Q for the HER tasks and stacking 3 or fewer                         and then running RL also fails since the actor updates depend
blocks. For stacking 4 blocks or more, we use an attention                    on a reasonable critic and although the actor is pretrained,
mechanism [39] for the actor and a larger network. The                        the critic is not. The pretrained actor weights are therefore
attention mechanism uses a 3 layer network with 128 hidden                    destroyed in the very first epoch, and the result is no better
units per layer to query the states and goals with one shared                 than BC alone. We attempted variants of this method where
head. Once a state and goal is extracted, we use a 5 layer                    initially the critic was trained from replay data. However,
network with 256 hidden units per layer after the attention                   this also fails without seeing on-policy data.
mechanism. Attention speeds up training slightly but does                        The results with sparse rewards are very encouraging. We
not change training outcomes.                                                 are able to stack 3 blocks with a fully sparse reward without
                                                                              resetting to the states from demonstrations, and 4 blocks with
D. Baselines                                                                  a fully sparse reward if we use resetting. With resets from
   We include the following methods to compare our method                     demonstration states and the step reward, we are able to learn
to baselines on stacking 2 to 6 blocks. 2                                     a policy to stack 6 blocks.
Ours: Refers to our method as described in section IV-C.
Ours, Resets: Refers to our method as described in section                                     VIII. A BLATION E XPERIMENTS
IV-C with resets from demonstration states (Sec. IV-D).                          In this section we perform a series of ablation experiments
BC: This method uses behavior cloning to learn a policy.                      to measure the importance of various components of our
Given the set of demonstration transitions RD , we train the                  method. We evaluate our method on stacking 3 to 6 blocks.
  2 Because of computational constraints, we were limited to 5 random seeds      We perform the following ablations on the best performing
per method for stacking 3 blocks, 2 random seeds per method for stacking 4    of our models on each task:
and 5 blocks, and 1 random seed per method for stacking 6 blocks. Although    No BC Loss: This method does not apply the behavior
we are careful to draw conclusions from few random seeds, the results are
consistent with our collective experience training these models. We report    cloning gradient during training. It still has access to demon-
the median of the random seeds everywhere applicable.                         strations through the demonstration replay buffer.

## Page 7

Stack 4, Step Reward                                                            Stack 5, Step Reward                                                    Stack 6, Step Reward
                     1.0                                                                                                                                                      0.40
                                 Ours                                                                  0.6        Ours                                                                    Ours
                                                                                                                                                                              0.35
                                 Ours, Resets                                                                     Ours, Resets                                                            Ours, Resets
                     0.8
                                 No Q-Filter                                                           0.5        No Q-Filter                                                 0.30
                                 No BC




      Success Rate                                                                      Success Rate                                                           Success Rate
                                                                                                       0.4                                                                    0.25
                     0.6

                                                                                                                                                                              0.20
                                                                                                       0.3
                     0.4
                                                                                                                                                                              0.15
                                                                                                       0.2
                                                                                                                                                                              0.10
                     0.2
                                                                                                       0.1
                                                                                                                                                                              0.05

                     0.0                                                                               0.0                                                                    0.00
                           0M   100M   200M   300M   400M   500M   600M   700M   800M                        0M         500M         1000M       1500M                            0M          500M       1000M       1500M   2000M




                     3.0                                                                               4.0                                                                     4.0

                                                                                                       3.5                                                                     3.5
                     2.5
                                                                                                       3.0                                                                     3.0
                     2.0
                                                                                                       2.5                                                                     2.5


      Reward                                                                            Reward                                                                      Reward
                     1.5                                                                               2.0                                                                     2.0

                                                                                                       1.5                                                                     1.5
                     1.0
                                                                                                       1.0                                                                     1.0
                     0.5
                                                                                                       0.5                                                                     0.5

                     0.0                                                                               0.0                                                                     0.0
                           0M   100M   200M   300M   400M   500M   600M   700M   800M                        0M         500M         1000M       1500M                               0M       500M       1000M       1500M   2000M
                                                     Timesteps                                                                   Timesteps                                                               Timesteps


Fig. 5: Ablation results on longer horizon tasks with a step reward. The upper row shows the success rate while the lower
row shows the average reward at the final step of each episode obtained by different algorithms. For stacking 4 and 5 blocks,
we use 2 random seeds per method. The median of the runs is shown in bold and each training run is plotted in a lighter
color. Note that for stacking 4 blocks, the “No BC” method is always at 0% success rate. As the number of blocks increases,
resets from demonstrations becomes more important to learn the task.

No Q-Filter: This method uses standard behavioral cloning                                                                              by Q-value gives a natural way to anneal the effect of the
loss instead of the loss from equation Eq. 8, which means                                                                              demonstrations as it automatically disables the BC loss when
that the actor tries to mimic the demonstrator’s behaviour                                                                             a better action is found. However, it gives mixed results
regardless of the critic.                                                                                                              on the longer horizon tasks. One explanation is that in the
No HER: Hindsight Experience Replay is not used.                                                                                       step reward case, learning relies less on the demonstrations
A. Behavior Cloning Loss                                                                                                               because the reward signal is stronger. Therefore, the training
                                                                                                                                       is less affected by suboptimal demonstrations.
   Without the behavior cloning loss, the method is signifi-
cantly worse in every task we try. Fig. 4 shows the training                                                                           C. Resets From Demonstrations
curve for learning to stack 3 blocks with a fully sparse
                                                                                                                                          We find that initializing rollouts from within demonstra-
reward. Without the behavior cloning loss, the system is
                                                                                                                                       tion states greatly helps to learn to stack 5 and 6 blocks but
about 2x slower to learn. On longer horizon tasks, we do
                                                                                                                                       hurts training with fewer blocks, as shown in Fig. 5. Note that
not achieve any success without this loss.
                                                                                                                                       even where resets from demonstration states helps the final
   To see why, consider the training curves for stacking 4
                                                                                                                                       success rate, learning takes off faster when this technique
blocks shown in Fig. 5. The “No BC” policy learns to stack
                                                                                                                                       is not used. However, since stacking the tower higher is
only one additional block. Without the behavior cloning loss,
                                                                                                                                       risky, the agent learns the safer behavior of stopping after
the agent only has access to the demonstrations through the
                                                                                                                                       achieving a certain reward. Resetting from demonstration
demonstration replay buffer. This allows it to view high-
                                                                                                                                       states alleviates this problem because the agent regularly
reward states and incentivizes the agent to stack more blocks,
                                                                                                                                       experiences higher rewards.
but there is a stronger disincentive: stacking the tower higher
                                                                                                                                          This method changes the sampled state distribution, bi-
is risky and could result in lower reward if the agent knocks
                                                                                                                                       asing it towards later states. It also inflates the Q values
over a block that is already correctly placed. Because of
                                                                                                                                       unrealistically. Therefore, on tasks where the RL algorithm
this risk, which is fundamentally just another instance of
                                                                                                                                       does not get stuck in solving a subset of the full problem, it
the agent finding a local optimum in a shaped reward, the
                                                                                                                                       could hurt performance.
agent learns the safer behavior of pausing after achieving a
certain reward. Explicitly weighting behavior cloning steps                                                                                              IX. D ISCUSSION AND F UTURE W ORK
into gradient updates forces the policy to continue the task.
                                                                                                                                          We present a system to utilize demonstrations along with
B. Q-Filter                                                                                                                            reinforcement learning to solve complicated multi-step tasks.
  The Q-Filter is effective in accelerating learning and                                                                               We believe this can accelerate learning of many tasks,
achieving optimal performance. Fig. 4 shows that the method                                                                            especially those with sparse rewards or other difficulties in
without filtering is slower to learn. One issue with the                                                                               exploration. Our method is very general, and can be applied
behavior cloning loss is that if the demonstrations are sub-                                                                           on any continuous control task where a success criterion can
optimal, the learned policy will also be suboptimal. Filtering                                                                         be specified and demonstrations obtained.

## Page 8

An exciting future direction is to train policies directly on              [10] S. Ross, G. J. Gordon, and J. A. Bagnell, “A Reduction of Imitation
a physical robot. Fig. 2 shows that learning the pick-and-                         Learning and Structured Prediction to No-Regret Online Learning,”
                                                                                   in Proceedings of the 14th International Conference on Artificial
place task takes about 1 million timesteps, which is about                         Intelligence and Statistics (AISTATS), 2011.
6 hours of real world interaction time. This can realistically                [11] A. Ng and S. Russell, “Algorithms for Inverse Reinforcement Learn-
be trained on a physical robot, short-cutting the simulation-                      ing,” International Conference on Machine Learning (ICML), 2000.
                                                                              [12] B. D. Ziebart et al., “Maximum Entropy Inverse Reinforcement
reality gap entirely. Many automation tasks found in factories                     Learning.” in AAAI Conference on Artificial Intelligence, 2008, pp.
and warehouses are similar to pick-and-place but without the                       1433–1438.
variation in initial and goal states, so the samples required                 [13] P. Abbeel and A. Y. Ng, “Apprenticeship learning via inverse rein-
                                                                                   forcement learning,” in ICML, 2004, p. 1.
could be much lower. With our method, no expert needs                         [14] C. Finn, S. Levine, and P. Abbeel, “Guided Cost Learning: Deep
to be in the loop to train these systems: demonstrations                           Inverse Optimal Control via Policy Optimization,” in ICML, 2016.
can be collected by users without knowledge about machine                     [15] J. Peters, K. Mülling, and Y. Altün, “Relative Entropy Policy Search,”
                                                                                   Artificial Intelligence, pp. 1607–1612, 2010.
learning or robotics and rewards could be directly obtained                   [16] M. P. Deisenroth and C. E. Rasmussen, “Pilco: A model-based and
from human feedback.                                                               data-efficient approach to policy search,” in ICML, 2011, pp. 465–472.
   A major limitation of this work is sample efficiency                       [17] V. Mnih et al., “Human-level control through deep reinforcement
                                                                                   learning,” Nature, vol. 518, no. 7540, pp. 529–533, 2015.
on solving harder tasks. While we could not solve these                       [18] D. Silver et al., “Mastering the game of Go with deep neural networks
tasks with other learning methods, our method requires a                           and tree search,” Nature, vol. 529, no. 7587, pp. 484–489, Jan 2016.
large amount of experience which is impractical outside                       [19] S. Levine et al., “End-to-end training of deep visuomotor policies,”
                                                                                   CoRR, vol. abs/1504.00702, 2015.
of simulation. To run these tasks on physical robots, the                     [20] L. Pinto and A. Gupta, “Supersizing self-supervision: Learning
sample efficiency will have to improved considerably. We                           to grasp from 50k tries and 700 robot hours,” arXiv preprint
also require demonstrations which are not easy to collect                          arXiv:1509.06825, 2015.
                                                                              [21] S. Levine et al., “Learning hand-eye coordination for robotic grasping
for all tasks. If demonstrations are not available but the                         with deep learning and large-scale data collection,” arXiv preprint
environment can be reset to arbitrary states, one way to learn                     arXiv:1603.02199, 2016.
goal-reaching but avoid using demonstrations is to reuse                      [22] S. Gu et al., “Deep Reinforcement Learning for Robotic Ma-
                                                                                   nipulation with Asynchronous Off-Policy Updates,” arXiv preprint
successful rollouts as in [40].                                                    arXiv:1610.00633, 2016.
   Finally, our method of resets from demonstration states                    [23] T. P. Lillicrap et al., “Continuous control with deep reinforcement
requires the ability to reset to arbitrary states. Although we                     learning,” arXiv preprint arXiv:1509.02971, 2015.
                                                                              [24] V. Mnih et al., “Asynchronous methods for deep reinforcement learn-
can solve many long-horizon tasks without this ability, it is                      ing,” in ICML, 2016.
very effective for the hardest tasks. Resetting from demon-                   [25] J. Schulman et al., “Trust region policy optimization,” in Proceedings
stration rollouts resembles curriculum learning: we solve a                        of the twenty-first international conference on Machine learning, 2015.
                                                                              [26] T. Winograd, Understanding Natural Language. Academic Press,
hard task by first solving easier tasks. If the environment                        1972.
does not afford setting arbitrary states, then other curriculum               [27] L. P. Kaelbling and T. Lozano-Perez, “Hierarchical task and motion
methods will have to be used.                                                      planning in the now,” IEEE International Conference on Robotics and
                                                                                   Automation, pp. 1470–1477, 2011.
                 X. ACKNOWLEDGEMENTS                                          [28] L. Kavraki et al., “Probabilistic roadmaps for path planning in high-
                                                                                   dimensional configuration spaces,” IEEE transactions on Robotics and
We thank Vikash Kumar and Aravind Rajeswaran for valu-                             Automation, vol. 12, no. 4, pp. 566–580, 1996.
able discussions. We thank Sergey Levine, Chelsea Finn, and                   [29] S. Srivastava et al., “Combined Task and Motion Planning Through
                                                                                   an Extensible Planner-Independent Interface Layer,” in International
Carlos Florensa for feedback on initial versions of this paper.                    Conference on Robotics and Automation, 2014.
Finally, we thank OpenAI for providing a supportive research                  [30] I. Popov et al., “Data-efficient Deep Reinforcement Learning for
environment.                                                                       Dexterous Manipulation,” arXiv preprint arXiv:1704.03073, 2017.
                                                                              [31] S. Schaal, “Robot learning from demonstration,” Advances in Neural
                            R EFERENCES                                            Information Processing Systems, no. 9, pp. 1040–1046, 1997.
                                                                              [32] J. Peters and S. Schaal, “Reinforcement learning of motor skills with
 [1] M. Andrychowicz et al., “Hindsight experience replay,” in Advances            policy gradients,” Neural Networks, vol. 21, no. 4, pp. 682–697, 2008.
     in neural information processing systems, 2017.                          [33] J. Kober and J. Peter, “Policy search for motor primitives in robotics,”
 [2] M. Večerı́k et al., “Leveraging Demonstrations for Deep Reinforce-           in Advances in neural information processing systems, 2008.
     ment Learning on Robotics Problems with Sparse Rewards,” arXiv           [34] T. Hester et al., “Learning from Demonstrations for Real World
     preprint arxiv:1707.08817, 2017.                                              Reinforcement Learning,” arXiv preprint arxiv:1704.03732, 2017.
 [3] M. P. Deisenroth, C. E. Rasmussen, and D. Fox, “Learning to Control a    [35] B. Kim et al., “Learning from Limited Demonstrations,” Neural
     Low-Cost Manipulator using Data-Efficient Reinforcement Learning,”            Information Processing Systems., 2013.
     Robotics: Science and Systems, vol. VII, pp. 57–64, 2011.                [36] T. Schaul et al., “Universal Value Function Approximators,” Proceed-
 [4] Y. Duan et al., “One-shot imitation learning,” in NIPS, 2017.                 ings of The 32nd International Conference on Machine Learning, pp.
 [5] D. A. Pomerleau, “Alvinn: An autonomous land vehicle in a neural              1312–1320, 2015.
     network,” NIPS, pp. 305–313, 1989.                                       [37] E. Todorov, T. Erez, and Y. Tassa, “MuJoCo: A physics engine for
 [6] M. Bojarski et al., “End to End Learning for Self-Driving Cars,” arXiv        model-based control,” in The IEEE/RSJ International Conference on
     preprint arXiv:1604.07316, 2016.                                              Intelligent Robots and Systems, 2012.
 [7] A. Giusti et al., “A Machine Learning Approach to Visual Perception      [38] D. Kingma and J. Ba, “Adam: A method for stochastic optimization,”
     of Forest Trails for Mobile Robots,” in IEEE Robotics and Automation          International Conference on Learning Representations (ICLR), 2015.
     Letters., 2015, pp. 2377–3766.                                           [39] D. Bahdanau, K. Cho, and Y. Bengio, “Neural Machine Translation
 [8] J. Nakanishi et al., “Learning from demonstration and adaptation of           by Jointly Learning to Align and Translate,” in ICLR, 2015.
     biped locomotion,” in Robotics and Autonomous Systems, vol. 47, no.      [40] C. Florensa et al., “Reverse Curriculum Generation for Reinforcement
     2-3, 2004, pp. 79–91.                                                         Learning,” in Conference on robot learning, 2017.
 [9] M. Kalakrishnan et al., “Learning Locomotion over Rough Terrain
     using Terrain Templates,” in The 2009 IEEE/RSJ International Con-
     ference on Intelligent Robots and Systems, 2009.
