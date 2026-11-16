# A Laplacian Framework for Option Discovery in Reinforcement Learning

Source: https://proceedings.mlr.press/v70/machado17a/machado17a.pdf

## Page 1

A Laplacian Framework for Option Discovery in Reinforcement Learning


                            Marlos C. Machado 1 Marc G. Bellemare 2 Michael Bowling 1


                        Abstract                                the optimal policy for that reward function. In this paper we
                                                                introduce an algorithm for option discovery that leverages
     Representation learning and option discovery are
                                                                these ideas. The options we discover are task-independent
     two of the biggest challenges in reinforcement
                                                                because, as PVFs, the eigenpurposes are obtained without
     learning (RL). Proto-value functions (PVFs) are
                                                                any information about the environment’s reward structure.
     a well-known approach for representation learn-
                                                                We first present these ideas in the tabular case and then
     ing in MDPs. In this paper we address the op-
                                                                show how they can be generalized to the function approxi-
     tion discovery problem by showing how PVFs
                                                                mation case.
     implicitly define options. We do it by introduc-
     ing eigenpurposes, intrinsic reward functions de-          Exploration, while traditionally a separate problem from
     rived from the learned representations. The op-            option discovery, can also be addressed through the careful
     tions discovered from eigenpurposes traverse the           construction of options (McGovern & Barto, 2001; Şimşek
     principal directions of the state space. They are          et al., 2005; Solway et al., 2014; Kulkarni et al., 2016).
     useful for multiple tasks because they are discov-         In this paper, we provide evidence that not all options ca-
     ered without taking the environment’s rewards              pable of accelerating planning are useful for exploration.
     into consideration. Moreover, different options            We show that options traditionally used in the literature to
     act at different time scales, making them help-            speed up planning hinder the agents’ performance if used
     ful for exploration. We demonstrate features of            for random exploration during learning. Our options have
     eigenpurposes in traditional tabular domains as            two important properties that allow them to improve explo-
     well as in Atari 2600 games.                               ration: (i) they operate at different time scales, and (ii) they
                                                                can be easily sequenced. Having options that operate at
                                                                different time scales allows agents to make finely timed ac-
1. Introduction                                                 tions while also decreasing the likelihood the agent will ex-
                                                                plore only a small portion of the state space. Moreover, be-
Two important challenges in reinforcement learning (RL)
                                                                cause our options are defined across the whole state space,
are the problems of representation learning and of auto-
                                                                multiple options are available in every state, which allows
matic discovery of skills. Proto-value functions (PVFs)
                                                                them to be easily sequenced.
are a well-known solution for the problem of representa-
tion learning (Mahadevan, 2005; Mahadevan & Maggioni,
2007); while the problem of skill discovery is generally        2. Background
posed under the options framework (Sutton et al., 1999;
                                                                We generally indicate random variables by capital letters
Precup, 2000), which models skills as options.
                                                                (e.g., Rt ), vectors by bold letters (e.g., ✓), functions by low-
In this paper, we tie together representation learning and      ercase letters (e.g., v), and sets by calligraphic font (e.g., S).
option discovery by showing how PVFs implicitly define
options. One of our main contributions is to introduce          2.1. Reinforcement Learning
the concepts of eigenpurpose and eigenbehavior. Eigen-
purposes are intrinsic reward functions that incentivize the    In the RL framework (Sutton & Barto, 1998), an agent aims
agent to traverse the state space by following the principal    to maximize cumulative reward by taking actions in an en-
directions of the learned representation. Each intrinsic re-    vironment. These actions affect the agent’s next state and
ward function leads to a different eigenbehavior, which is      the rewards it experiences. We use the MDP formalism
                                                                throughout this paper. An MDP is a 5-tuple hS, A, r, p, i.
    1
      University of Alberta 2 Google DeepMind. Correspondence   At time t the agent is in state st 2 S where it takes action
to: Marlos C. Machado <machado@ualberta.ca>.                    at 2 A that leads to the next state st+1 2 S according to
                                                                the transition probability kernel p(s0 |s, a), which encodes
Proceedings of the 34 th International Conference on Machine
Learning, Sydney, Australia, PMLR 70, 2017. Copyright 2017      Pr(St+1 = s0 |St = s, At = a). The agent also observes
by the author(s).                                               a reward Rt+1 ⇠ r(s, a). The agent’s goal is to learn a

## Page 2

A Laplacian Framework for Option Discovery in Reinforcement Learning

policy µ : S ⇥ A ! [0, 1] ⇥that P1maximizes   the expected
                                                   ⇤                    it is commonly defined by the combinatorial graph Lapla-
                       .
discounted return Gt = Ep,µ        k=0
                                       k
                                         Rt+k+1 |st , where             cian matrix L = D A, where A is the graph’s adja-
  2 [0, 1) is the discount factor.                                      cency matrix and D the diagonal matrix whose entries are
                                                                        the row sums of A. Notice that the adjacency matrix A
It is common to use the policy improvement theorem (Bell-
                                                                        easily generalizes to a weight matrix W . PVFs are de-
man, 1957) when learning to maximize Gt . One technique
                                                                        fined to be the eigenvectors obtained after the eigendecom-
is to alternate between solving the Bellman equations for
                                                                        position of L. Different diffusion models can be used to
the action-value function qµk (s, a),
                                                                        generate PVFs, such as the normalized graph Laplacian
           .       ⇥                   ⇤                                          1             1
qµk (s, a) = Eµk ,p Gt |St = s, At = a                                  L = D 2 (D A)D 2 , which we use in this paper.
             X                 ⇥     X                              ⇤
           =     p(s0 , r|s, a) r +      µk (a0 |s0 )qµk (s0 , a0 )
              s0 ,r                      a0                             3. Option Discovery through the Laplacian
and making the next policy, µk+1 , greedy w.r.t. qµk ,                  PVFs capture the large-scale geometry of the environment,
                  .                                                     such as symmetries and bottlenecks. They are task inde-
            µk+1 = arg max qµk (s, a),                                  pendent, in the sense that they do not use information re-
                           a2A
                                                                        lated to reward functions. Moreover, they are defined over
until converging to an optimal policy µ⇤ .                              the whole state space since each eigenvector induces a real-
                                                                        valued mapping over each state. We can imagine that op-
Sometimes it is not feasible to learn a value for each state-
                                                                        tions with these properties should also be useful. In this
action pair due to the size of the state space. Generally,
                                                                        section we show how to use PVFs to discover options.
this is addressed by parameterizing qµ (s, a) with a set of
weights ✓ 2 Rn such that qµ (s, a) ⇡ qµ (s, a, ✓). It is                Let us start with an example. Consider the traditional 4-
common to approximate qµ through a linear function, i.e.,               room domain depicted in Figure 1c. Gray squares repre-
qµ (s, a, ✓) = ✓ > (s, a), where (s, a) denotes a linear                sent walls and white squares represent accessible states.
feature representation of state s when taking action a.                 Four actions are available: up, down, right, and left. The
                                                                        transitions are deterministic and the agent is not allowed to
2.2. The Options Framework                                              move into a wall. Ideally, we would like to discover options
                                                                        that move the agent from room to room. Thus, we should
The options framework extends RL by introducing tempo-                  be able to automatically distinguish between the different
rally extended actions called skills or options. An option !            rooms in the environment. This is exactly what PVFs do,
is a 3-tuple ! = hI, ⇡, T i where I 2 S denotes the op-                 as depicted in Figure 2 (left). Instead of interpreting a PVF
tion’s initiation set, ⇡ : A ⇥ S ! [0, 1] denotes the option’s          as a basis function, we can interpret the PVF in our exam-
policy, and T 2 S denotes the option’s termination set. Af-             ple as a desire to reach the highest point of the plot, corre-
ter the agent decides to follow option ! from a state in I,             sponding to the centre of the room. Because the sign of an
actions are selected according to ⇡ until the agent reaches a           eigenvector is arbitrary, a PVF can also be interpreted as a
state in T . Intuitively, options are higher-level actions that         desire to reach the lowest point of the plot, corresponding
extend over several time steps, generalizing MDPs to semi-              to the opposite room. In this paper we use the eigenvectors
Markov decision processes (SMDPs) (Puterman, 1994).                     in both directions (i.e., both signs).
Traditionally, options capable of moving agents to bottle-              An eigenpurpose formalizes the interpretation above by
neck states are sought after. Bottleneck states are those               defining an intrinsic reward function. We can see it as
states that connect different densely connected regions of              defining a purpose for the agent, that is, to maximize the
the state space (e.g., doorways) (Şimşek & Barto, 2004;               discounted sum of these rewards.
Solway et al., 2014). They have been shown to be very
efficient for planning as these states are the states most fre-         Definition 3.1 (Eigenpurpose). An eigenpurpose is the in-
quently visited when considering the shortest distance be-              trinsic reward function rie (s, s0 ) of a proto-value function
tween any two states in an MDP (Solway et al., 2014).                   e 2 R|S| such that

                                                                                    rie (s, s0 )   =   e> ( (s0 )   (s)),         (1)
2.3. Proto-Value Functions
Proto-value functions (PVFs) are learned representations                where (x) denotes the feature representation of state x.
that capture large-scale temporal properties of an environ-
                                                                        Notice that an eigenpurpose, in the tabular case, can be
ment (Mahadevan, 2005; Mahadevan & Maggioni, 2007).
                                                                        written as rie (s, s0 ) = e[s0 ] e[s].
They are obtained by diagonalizing a diffusion model,
which is constructed from the MDP’s transition matrix. A                We can now define a new MDP to learn the option associ-
diffusion model captures information flow on a graph, and               ated with the purpose, Mei = hS, A [ {?}, rie , p, i, where

## Page 3

A Laplacian Framework for Option Discovery in Reinforcement Learning




   (a) 10⇥10 grid        (b) I-Maze       (c) 4-room domain

            Figure 1. Domains used for evaluation.
                                                                 Figure 2. Second PVF (left) and its corresponding option (right)
                                                                 in the 4-room domain. Action terminate is depicted in red (top
the reward function is defined as in (1) and the action set is   right corner), other actions are depicted as arrows.
augmented by the action terminate (?), which allows the
agent to leave Mei without any cost. The state space and                                         .
                                                                 dition by defining q (s, ?) = 0 for all e . When the ter-
the transition probability kernel remain unchanged from the      minate action is selected, control is returned to the higher
original problem. The discount rate can be chosen arbitrar-      level policy (Dietterich, 2000). An option following a pol-
ily, although it impacts the timescale the option encodes.       icy e terminates when q e (s, a)  0 for all a 2 A. We
With Mei we define a new state-value function v⇡e (s), for       define the initiation set to be all states in which there exists
policy ⇡, as the expected value of the cumulative dis-           an action a 2 A such that q e (s, a) > 0. Thus, the option’s
counted intrinsic reward if the agent starts in state s and      policy is ⇡ e (s) = arg maxa2A[{?} q⇡e (s, a). We refer to
follows policy ⇡ until termination. Similarly, we define a       the options discovered with our approach as eigenoptions.
new action-value function q⇡e (s, a) as the expected value       The eigenoption corresponding to the example at the be-
of the cumulative discounted intrinsic reward if the agent       ginning of this section is depicted in Figure 2 (right).
starts in state s, takes action a, and then follows policy ⇡     For any eigenoption, there is always at least one state in
until termination. We can also describe the optimal value        which it terminates, as we now show.
function for any eigenpurpose obtained through e:
                                                                 Theorem 3.1 (Option’s Termination). Consider an
 v⇤e (s) = max v⇡e (s)   and     q⇤e (s, a) = max q⇡e (s, a).    eigenoption o = hIo , ⇡o , To i and    < 1. Then, in an
            ⇡                                  ⇡                 MDP with finite state space, To is nonempty.
These definitions naturally lead us to eigenbehaviors.
                                                                 Proof. We can write the Bellman equation in the matrix
Definition 3.2 (Eigenbehavior). An eigenbehavior is a pol-       form: v = r + T v, where v is a finite column vector with
icy e : S ! A that is optimal with respect to the eigen-         one entry per state encoding its value function. From (1)
purpose rie , i.e., e (s) = arg maxa2A q⇤e (s, a).               we have r = T w w with w = (s)> e, where e denotes
                                                                 the eigenpurpose of interest. Therefore:
Finding the optimal policy ⇡⇤e now becomes a traditional
RL problem, with a different reward function. Importantly,                   v + w = Tw + Tv
this reward function tends to be dense, avoiding challeng-                         = (1  )T w + T (v + w)
ing situations due to exploration issues. In this paper we
use policy iteration to solve for an optimal policy.                                 = (1         )(I       T ) 1 T w.

If each eigenpurpose defines an option, its corresponding
eigenbehavior is the option’s policy. Thus, we need to de-            ||v + w||1 = (1         )||(I             T ) 1 T w||1
fine the option’s initiation and termination set. An option           ||v + w||1  (1         )||(I             T ) 1 T ||1 ||w||1
should be available in every state where it is possible to                                              1
achieve its purpose, and to terminate when it is achieved.            ||v + w||1  (1         )                 ||w||1
                                                                                                  (1        )
When defining the MDP to learn the option, we augmented               ||v + w||1  ||w||1
the agent’s action set with the terminate action, allowing
the agent to interrupt the option anytime. We want options
to terminate when the agent achieves its purpose, i.e., when     We can shift w by any finite constant without changing the
it is unable to accumulate further positive intrinsic rewards.   reward, i.e.,
                                                                           P T w w = T (w+ ) (w+ ) because T 1 =
With the defined reward function, this happens when the          1 since j Ti,j = 1. Hence, we can assume w 0. Let
agent reaches the state with largest value in the eigenpur-      s⇤ = arg maxs ws⇤ , so that ws⇤ = ||w||1 . Clearly vs⇤ 
pose (or a local maximum when < 1). Any subsequent               0, otherwise ||v + w||1      |vs⇤ + ws⇤ | = vs⇤ + ws⇤ >
reward will be negative. We are able to formalize this con-      ws⇤ = ||w||1 , arriving at a contradiction.

## Page 4

A Laplacian Framework for Option Discovery in Reinforcement Learning




         Figure 3. Options obtained from the four smallest eigenvectors in the 10⇥10 grid. Action terminate is depicted in red.




        Figure 4. Options obtained from the four smallest eigenvectors in the I-Maze domain. Action terminate is depicted in red.


This result is applicable in both the tabular and linear func-        allowing us to apply our algorithm in many environments in
tion approximation case. An algorithm that does not rely              which there are no obvious, or meaningful, bottlenecks. We
on knowing the underlying graph is provided in Section 5.             discover meaningful options in these environments, such as
                                                                      walking down a corridor, or going to the corners of an open
4. Empirical Evaluation                                               room. Interestingly, doorways are not the first options we
                                                                      discover in the 4-room domain (the fifth eigenoption is the
We used three MDPs in our empirical study (c.f. Figure 1):            first to terminate at the entrance of a doorway). In the next
an open room, an I-Maze, and the 4-room domain. Their                 sections we provide empirical evidence that eigenoptions
transitions are deterministic and gray squares denote walls.          are useful, and often more so than bottleneck options.
Agents have access to four actions: up, down, right, and
left. When an action that would have taken the agent into             4.2. Exploration
a wall is chosen, the agent’s state does not change. We
demonstrate three aspects of our framework:1                          A major challenge for agents to explore an environment
                                                                      is to be decisive, avoiding the dithering commonly ob-
  • How the eigenoptions present specific purposes. In-               served in random walks (Machado & Bowling, 2016; Os-
    terestingly, options leading to bottlenecks are not the           band et al., 2016). Options provide such decisiveness by
    first ones we discover.                                           operating in a higher level of abstraction. Agents perform-
                                                                      ing a random walk, when equipped with options, are ex-
  • How eigenoptions improve exploration by reducing                  pected to cover larger distances in the state space, navigat-
    the expected number of steps required to navigate be-             ing back and forth between subgoals instead of dithering
    tween any two states.                                             around the starting state. However, options need to satisfy
                                                                      two conditions to improve exploration: (1) they have to be
  • How eigenoptions help agents to accumulate reward
                                                                      available in several parts of the state space, ensuring the
    faster. We show how few options may hurt the agents’
                                                                      agent always has access to many different options; and (2)
    performance while enough options speed up learning.
                                                                      they have to operate at different time scales. For instance,
                                                                      in the 4-room domain, it is unlikely an agent randomly se-
4.1. Discovered Options
                                                                      lects enough primitive actions leading it to a corner if all
In the PVF theory, the “smoothest” eigenvectors, corre-               options move the agent between doorways. An important
sponding to the smallest eigenvalues, are preferred (Ma-              result in this section is to show that it is very unlikely for
hadevan & Maggioni, 2007). The same intuition applies to              an agent to explore the whole environment if it keeps going
eigenoptions, with the eigenpurposes corresponding to the             back and forth between similar high-level goals.
smallest eigenvalues being preferred. Figures 3, 4, and 5             Eigenoptions satisfy both conditions. As demonstrated in
depict the first eigenoptions discovered in the three do-             Section 4.1, eigenoptions are often defined in the whole
mains used for evaluation.                                            state space, allowing sequencing. Moreover, PVFs can be
Eigenoptions do not necessarily look for bottleneck states,           seen as a “frequency” basis, with different PVFs being as-
                                                                      sociated with different frequencies (Mahadevan & Mag-
   1
       Python code can be found at:                                   gioni, 2007). The corresponding eigenoptions also operate
       https://github.com/mcmachado/options

## Page 5

A Laplacian Framework for Option Discovery in Reinforcement Learning




Figure 5. Options obtained from the four smallest eigenvectors in the 4-room domain. Action terminate is depicted in red.


                         Primitive actions                                                                                          Options
                                                               Primitive actions
                                                                                                        Primitive actions


               Options
                                                     Options
                                                                                                                                              Primitive actions
                                                                                              Options




         (a) 10⇥10 grid                               (b) I-Maze                       (c) 4-room domain                    (d) Bottleneck options

Figure 6. Expected number of steps between any two states when following a random walk. Figure 6d shows the performance of options
that look for doorways in the 4-room domain.


at different frequencies, with the length of a trajectory until                    agents spend their time. Options that are much longer than
termination varying. This behavior can be seen when com-                           primitive actions reduce the likelihood that an agent will
paring the second and fourth eigenoptions in the 10 ⇥ 10                           deviate much from the options’ trajectories, since sampling
grid (Figure 3). The fourth eigenoption terminates, on ex-                         an option may undo dozens of primitive actions. This bias-
pectation, twice as often as the second eigenoption.                               ing is often observed when fewer options are available.
In this section we show that eigenoptions improve explo-                           The discussion above can be made clearer with an exam-
ration. We do so by introducing a new metric, which we                             ple. In the 4-room domain, if the only options available are
call diffusion time. Diffusion time encodes the expected                           those leading the agent to doorways (c.f. Appendix), it is
number of steps required to navigate between two states                            less likely the agent will reach the outer corners. To do so
randomly chosen in the MDP while following a random                                the agent would have to select enough consecutive prim-
walk. A small expected number of steps implies that it is                          itive actions without sampling an option. Also, it is very
more likely that the agent will reach all states with a ran-                       likely agents will be always moving between rooms, never
dom walk. We discuss how this metric can be computed in                            really exploring inside a room. These issues are mitigated
the Appendix.                                                                      with eigenoptions. The first eigenoptions lead agents to in-
                                                                                   dividual rooms, but other eigenoptions operate in different
Figure 6 depicts, for our the three environments, the dif-
                                                                                   time scales, allowing agents to explore different parts of
fusion time with options and the diffusion time using only
                                                                                   rooms.
primitive actions. We add options incrementally in order of
increasing eigenvalue when computing the diffusion time                            Figure 6d supports the intuition that options leading to bot-
for different sets of options.                                                     tleneck states are not sufficient, by themselves, for explo-
                                                                                   ration. It shows how the diffusion time in the 4-room do-
The first options added hurt exploration, but when enough
                                                                                   main is increased when only bottleneck options are used.
options are added, exploration is greatly improved when
                                                                                   As in the PVF literature, the ideal number of options to be
compared to a random walk using only primitive actions.
                                                                                   used by an agent can be seen as a model selection problem.
The fact that few options hurt exploration may be surpris-
ing at first, based on the fact that few useful options are gen-
erally sought after in the literature. However, this is a ma-                      4.3. Accumulating Rewards
jor difference between using options for planning and for                          We now illustrate the usefulness of our options when the
learning. In planning, options shortcut the agents’ trajec-                        agent’s goal is to accumulate reward. We also study the
tories, pruning the search space. All other actions are still                      impact of an increasing number of options in such a task.
taken into consideration. When exploring, a uniformly ran-                         In these experiments, the agent starts at the bottom left cor-
dom policy over options and primitive actions skews where

## Page 6

A Laplacian Framework for Option Discovery in Reinforcement Learning

                              128 options            64 options   64 options                                            64 options   256 options   128 options   4 options
                                                                                  128 options
               256 options


                                               2 options                                            Primitive
                                                                                                     actions

                                         Primitive                                              4 options
                                          actions                                                           2 options
                                                                                    8 options
                                  4 options
                                                                                                                                                           2 options
                             8 options                                                                                                         Primitive
                                                                                                                            8 options           actions




                         (a) 10⇥10 grid                                        (b) I-Maze                                    (c) 4-room domain

Figure 7. The agents’ performance accumulating reward as options are added to the action set in their behavior policy. These results use
the eigenpurposes directly obtained from the eigendecomposition as well as their negation.


ner and its goal is to reach the top right corner. The agent                            5.1. Sample-based Option Discovery
observes a reward of 0 until the goal is reached, when it
                                                                                        In the online setting, agents must sample trajectories. Nat-
observes a reward of +1. We used Q-Learning (Watkins &
                                                                                        urally, one can sample trajectories until one is able to per-
Dayan, 1992) (↵ = 0.1, = 0.9) to learn a policy over
                                                                                        fectly construct the MDP’s adjacency matrix, as suggested
primitive actions. The behavior policy chooses uniformly
                                                                                        by Mahadevan & Maggioni (2007). However, this ap-
over primitive actions and options, following them until ter-
                                                                                        proach does not easily extend to linear function approxi-
mination. Figure 7 depicts, after learning for a given num-
                                                                                        mation. In this section we provide an approach that does
ber of episodes, the average over 100 trials of the agents’
                                                                                        not build the adjacency matrix allowing us to extend the
final performance. Episodes were 100 time steps long, and
                                                                                        concept of eigenpurposes to linear function approximation.
we learned for 250 episodes in the 10 ⇥ 10 grid and in the
I-Maze, and for 500 episodes in the 4-room domain.                                      In our algorithm, a sample transition is added to a ma-
                                                                                        trix T if it was not previously encountered. The transi-
In most scenarios eigenoptions improve performance. As
                                                                                        tion is added as the difference between the current and
in the previous section, exceptions occur when only a few
                                                                                        previous observations, i.e., (s0 )     (s). In the tabular
options are added to the agent’s action set. The best results
                                                                                        case we define (s) to be the one-hot encoding of state s.
were obtained using 64 options. Despite being an addi-
                                                                                        Once enough transitions have been sampled, we perform
tional parameter, our results show that the agent’s perfor-
                                                                                        a singular value decomposition on the matrix T such that
mance is fairly robust across different numbers of options.
                                                                                        T = U ⌃V > . We use the columns of V , which correspond
Eigenoptions are task-independent by construction. Addi-                                to the right-eigenvectors of T , to generate the eigenpur-
tional results in the appendix show how the same set of                                 poses. The intrinsic reward and the termination criterion
eigenoptions is able to speed-up learning in different tasks.                           for an eigenbehavior are the same as before.
In the appendix we also compare eigenoptions to random
                                                                                        Matrix T is known as the incidence matrix. If all transitions
options, that is, options that use a random state as subgoal.
                                                                                        in the graph are sampled once, for tabular representations,
                                                                                        this algorithm discovers the same options we obtain with
5. Approximate Option Discovery                                                         the combinatorial Laplacian. The theorem below states the
                                                                                        equivalence between the obtained eigenpurposes.
So far we have assumed that agents have access to the adja-
cency matrix representing the underlying MDP. However,                                  Theorem 5.1. Consider the SVD of T = UT ⌃T VT> , with
in practical settings this is generally not true. In fact, the                          each row of T consisting of the difference between obser-
number of states in these settings is often so large that                               vations, i.e., (s0 )   (s). In the tabular case, if all transi-
agents rarely visit the same state twice. These problems                                tions in the MDP have been sampled once, the orthonormal
are generally tackled with sample-based methods and some                                eigenvectors of L are the columns of VT> .
sort of function approximation.
                                                                                        Proof. Given the SVD decomposition of a matrix A =
In this section we propose a sample-based approach for op-                              U ⌃V > , the columns of V are the eigenvectors of
tion discovery that asymptotically discovers eigenoptions.                              A> A (Strang, 2005). We know that T > T = 2L, where
We then extend this algorithm to linear function approx-                                L = D W (Lemma 5.1, c.f. Appendix). Thus, the
imation. We provide anecdotal evidence in Atari 2600                                    columns of VT are the eigenvectors of T > T , which can be
games that this relatively naı̈ve sample-based approach to                              rewritten as 2(D W ). Therefore, the columns of VT are
function approximation discovers purposeful options.                                    also the eigenvectors of L.

## Page 7

A Laplacian Framework for Option Discovery in Reinforcement Learning




                                                                                  Option #811                               Option #836


                                                                                                                        Option #1005


                                                                                                Option #994   Option #807
                                                                                                                            Option #455




      Figure 8. Options in F REEWAY (c.f. text for details).      Figure 9. Options in M ONTEZUMA’ S R EV. (c.f. text for details).


                                                                  were able to obtain options that clearly demonstrate intent.
There is a trade-off between reconstructing the adjacency         In F REEWAY, a game in which a chicken is expected to
matrix and constructing the incidence matrix. In MDPs in          cross the road while avoiding cars, we observe options in
which states are sparsely connected, such as the I-Maze, the      which the agent clearly wants to reach a specific lane in the
latter is preferred since it has fewer transitions than states.   street. Figure 8 (left) depicts where the chicken tends to
However, what makes this result interesting is the fact that      be when the option is executed. On the right we see a his-
our algorithm can be easily generalized to linear function        togram representing the chicken’s height during an episode.
approximation.                                                    We can clearly see how the chicken’s height varies for dif-
                                                                  ferent options, and how a random walk over primitive ac-
5.2. Function Approximation                                       tions (rand) does not explore the environment properly. Re-
                                                                  markably, option #445 scores 28 points at the end of the
An adjacency matrix is not very useful when the agent has         episode, without ever explicitly taking the reward signal
access only to features of the state. However, we can use         into consideration. This performance is very close to those
the intuition about the incidence matrix to propose an algo-      obtained by state-of-the-art algorithms.
rithm compatible with linear function approximation.
                                                                  In M ONTEZUMA’ S R EVENGE, a game in which the agent
In fact, to apply the algorithm proposed in the previous sec-     needs to navigate through a room to pickup a key so it can
tion, we just need to define what constitutes a new transi-       open a door, we also observe the agent having the clear
tion. We define two vectors, t and t0 , to be identical if        intent of reaching particular positions on the screen, such
and only if t t0 = 0. We then use a set data structure to         as staircases, ropes and doors (Figure 9). Interestingly, the
avoid duplicates when storing (s0 )       (s). This is a naı̈ve   options we discover are very similar to those handcrafted
approach, but it provides encouraging evidence eigenop-           by Kulkarni et al. (2016) when evaluating the usefulness of
tions generalize to linear function approximation. We ex-         options to tackle such a game. A video of the highlighted
pect more involved methods to perform even better.                options can be found online.2
We tested our method in the ALE (Bellemare et al., 2013).
The agent’s representation consists of the emulator’s RAM         6. Related Work
state (1,024 bits). The final incidence matrix in which we
ran the SVD had 25,000 rows, which we sampled uni-                Most algorithms for option discovery can be seen as top-
formly from the set of observed transitions. We provide           down approaches. Agents use trajectories leading to infor-
further details of the experimental setup in the appendix.        mative rewards3 as a starting point, decomposing and re-
                                                                  fining them into options. There are many approaches based
In the tabular case we start selecting eigenpurposes gener-       on this principle, such as methods that use the observed
ated by the eigenvectors with smallest eigenvalue, because        rewards to generate intrinsic rewards leading to new value
these are the “smoothest” ones. However, it is not clear          functions (e.g., McGovern & Barto, 2001; Menache et al.,
such intuition holds here because we are in the function ap-      2002; Konidaris & Barto, 2009), methods that use the ob-
proximation setting and the matrix of transitions does not        served rewards to climb a gradient (e.g., Mankowitz et al.,
contain all possible transitions. Therefore, we analyzed, for     2016; Vezhnevets et al., 2016; Bacon et al., 2017), or to do
each game, all 1,024 discovered options.
                                                                     2
                                                                       https://youtu.be/2BVicx4CDWA
We approximate these options greedily (    = 0)                      3
                                                                       We define an informative reward to be the signal that informs
with the ALE emulator’s look-ahead.     The next                  the agent it has reached a goal. For example, when trying to es-
action a0 for
          R     an eigenpurpose e is selected as                  cape from a maze, we consider 0 to be an informative reward if
arg maxb2A s0 p(s0 |s, b) rie (s, s0 ).                           the agent observes rewards of value 1 in every time step it is in-
                                                                  side the maze. A different example is a positive reward observed
Even with such a myopic action selection mechanism we             by an agent that typically observes rewards of value 0.

## Page 8

A Laplacian Framework for Option Discovery in Reinforcement Learning

probabilistic inference (Daniel et al., 2016). However, such     (SFA) (Kompella et al., 2011) to define the intrinsic reward
approaches are not applicable in large state spaces with         function. Sprekeler (2011) has shown that, given a spe-
sparse rewards. If informative rewards are unlikely to be        cific choice of adjacency function, PVFs are equivalent to
found by an agent using only primitive actions, requiring        SFA (Wiskott & Sejnowski, 2002). SFA becomes an ap-
long or specific sequences of actions, options are equally       proximation of PVFs if the function space used in the SFA
unlikely to be discovered.                                       does not allow arbitrary mappings from the observed data
                                                                 to an embedding. Our method differs in how we define
Our algorithm can be seen as a bottom-up approach, in
                                                                 the initiation and termination sets, as well as in the objec-
which options are constructed before the agent observes
                                                                 tive being maximized. CCSA acquires skills that produce
any informative reward. These options are composed to
                                                                 a large variation in the slow-feature outputs, leading to op-
generate the desired policy. Options discovered this way
                                                                 tions that seek for bottlenecks. Our approach does not seek
tend to be independent of an agent’s intention, and are
                                                                 for bottlenecks, focusing on traversing different directions
potentially useful in many different tasks (Gregor et al.,
                                                                 of the learned representation.
2016). Such options can also be seen as being useful for
exploration by allowing agents to commit to a behavior for
an extended period of time (Machado & Bowling, 2016).            7. Conclusion
Among the approaches to discover options without using
                                                                 Being able to properly abstract MDPs into SMDPs can re-
extrinsic rewards are the use of global or local graph cen-
                                                                 duce the overall expense of learning (Sutton et al., 1999;
trality measures (Şimşek & Barto, 2004; Şimşek et al.,
                                                                 Solway et al., 2014), mainly when the learned options are
2005; Şimşek & Barto, 2008) and clustering of states (Man-
                                                                 reused in multiple tasks. On the other hand, the wrong hier-
nor et al., 2004; Bacon, 2013; Lakshminarayanan et al.,
                                                                 archy can hinder the agents’ learning process, moving the
2016). Interestingly, Şimşek et al. (2005) and Lakshmi-
                                                                 agent away from desired goal states. Current algorithms
narayanan et al. (2016) also use the graph Laplacian in their
                                                                 for option discovery often depend on an initial informative
algorithm, but to identify bottleneck states.
                                                                 reward signal, which may not be readily available in large
Baranes & Oudeyer (2013) and Moulin-Frier & Oudeyer              MDPs. In this paper, we introduced an approach that is ef-
(2013) show how one can build policies to explicitly as-         fective in different environments, for a multitude of tasks.
sist agents to explore the environment. The proposed algo-
                                                                 Our algorithm uses the graph Laplacian, being directly re-
rithms self-generate subgoals in order to maximize learning
                                                                 lated to the concept of proto-value functions. The learned
progress. The policies built can be seen as options. Re-
                                                                 representation informs the agent what are meaningful op-
cently, Solway et al. (2014) proved that “optimal hierarchy
                                                                 tions to be sought after. The discovered options can be seen
minimizes the geometric mean number of trial-and-error
                                                                 as traversing each one of the dimensions in the learned rep-
attempts necessary for the agent to discover the optimal
                                                                 resentation. We believe successful algorithms in the future
policy for any selected task (...)”. Our experiments confirm
                                                                 will be able to simultaneously discover representations and
this result, although we propose diffusion time as a different
                                                                 options. Agents will use their learned representation to dis-
metric to evaluate how options improve exploration.
                                                                 cover options, which will be used to further explore the
The idea of discovering options by learning to control parts     environment, improving the agent’s representation.
of the environment is also related to our work. Eigenpur-
                                                                 Interestingly, the options first discovered by our approach
poses encode different rates of change in the agents rep-
                                                                 do not necessarily find bottlenecks, which are commonly
resentation of the world, while the corresponding options
                                                                 sought after. In this paper we showed how bottleneck op-
aim at maximizing such change. Others have also pro-
                                                                 tions can hinder exploration strategies if naively added to
posed ways to discover options based on the idea of learn-
                                                                 the agent’s action set, and how the options we discover can
ing to control the environment. Hengst (2002), for instance,
                                                                 help an agent to explore. Also, we have shown how the
proposes an algorithm that explicitly models changes in
                                                                 discovered options can be used to accumulate reward in a
the variables that form the agent’s representation. Re-
                                                                 multitude of tasks, leveraging their exploratory properties.
cently, Gregor et al. (2016) proposed an algorithm in which
agents discover options by maximizing a notion of empow-         There are several exciting avenues for future work. As
erment (Salge et al., 2014), where the agent aims at getting     noted, SFA can be seen as an approximation to PVFs.
to states with a maximal set of available intrinsic options.     It would be interesting to compare such an approach to
                                                                 eigenoptions. It would also be interesting to see if the op-
Continual Curiosity driven Skill Acquisition (CCSA)
                                                                 tions we discover can be generated incrementally and with
(Kompella et al., In Press) is the closest approach to ours.
                                                                 incomplete graphs. Finally, one can also imagine exten-
CCSA also discovers skills that maximize an intrinsic re-
                                                                 sions to the proposed algorithm where a hierarchy of op-
ward obtained by some extracted representation. While we
                                                                 tions is built.
use PVFs, CCSA uses Incremental Slow Feature Analysis

## Page 9

A Laplacian Framework for Option Discovery in Reinforcement Learning

Acknowledgements                                               Gregor, Karol, Rezende, Danilo, and Wierstra, Daan. Vari-
                                                                 ational Intrinsic Control. CoRR, abs/1611.07507, 2016.
The authors would like to thank Will Dabney, Rémi Munos
and Csaba Szepesvári for useful discussions. This work        Hengst, Bernhard. Discovering Hierarchy in Reinforce-
was supported by grants from Alberta Innovates Technol-          ment Learning with HEXQ. In Proceedings of the In-
ogy Futures and the Alberta Machine Intelligence Institute       ternational Conference on Machine Learning (ICML),
(Amii). Computing resources were provided by Compute             2002.
Canada through CalculQuébec.
                                                               Kompella, Varun Raj, Luciw, Matthew D., and Schmidhu-
                                                                 ber, Jürgen. Incremental Slow Feature Analysis. In Pro-
References                                                       ceedings of the International Joint Conference on Artifi-
Bacon, Pierre-Luc. On the Bottleneck Concept for Options         cial Intelligence (IJCAI), pp. 1354–1359, 2011.
  Discovery: Theoretical Underpinnings and Extension in
                                                               Kompella, Varun Raj, Stollenga, Marijn, Luciw, Matthew,
  Continuous State Spaces. Master’s thesis, McGill Uni-
                                                                 and Schmidhuber, Juergen. Continual Curiosity-Driven
  versity, 2013.
                                                                 Skill Acquisition from High-Dimensional Video Inputs
Bacon, Pierre-Luc, Harb, Jean, and Precup, Doina. The            for Humanoid Robots. Artificial Intelligence, In Press.
  option-critic architecture. In Proceedings of the National     ISSN 0004-3702. Available online 12 February 2015.
  Conference on Artificial Intelligence (AAAI), 2017.
                                                               Konidaris, George and Barto, Andrew. Skill Discovery
Baranes, Adrien and Oudeyer, Pierre-Yves. Active learn-          in Continuous Reinforcement Learning Domains using
  ing of inverse models with intrinsically motivated goal        Skill Chaining. In Proceedings of Advances in Neural
  exploration in robots. Robotics and Autonomous Sys-            Information Processing Systems (NIPS), pp. 1015–1023,
  tems, 61(1):49–73, 2013.                                       2009.

Bellemare, Marc G., Naddaf, Yavar, Veness, Joel, and           Kulkarni, Tejas D., Narasimhan, Karthik R., Saeedi, Arda-
  Bowling, Michael. The Arcade Learning Environment:             van, and Tenenbaum, Joshua B. Hierarchical Deep Re-
  An Evaluation Platform for General Agents. Journal of          inforcement Learning: Integrating Temporal Abstraction
  Artificial Intelligence Research, 47:253–279, 2013.            and Intrinsic Motivation. ArXiv e-prints, 2016.

Bellman, Richard E. Dynamic Programming. Princeton             Lakshminarayanan, Aravind, Krishnamurthy, Ramnandan,
  University Press, Princeton, NJ, 1957.                         Kumar, Peeyush, and Ravindran, Balaraman. Option
                                                                 Discovery in Hierarchical Reinforcement Learning us-
Şimşek, Özgür and Barto, Andrew G. Using Relative Nov-       ing Spatio-Temporal Clustering. CoRR, abs/1605.05359,
   elty to Identify Useful Temporal Abstractions in Rein-        2016. Presented at the ICML-16 Workshop on Abstrac-
   forcement Learning. In Proceedings of the International       tion in Reinforcement Learning.
   Conference on Machine Learning (ICML), 2004.
                                                               Machado, Marlos C. and Bowling, Michael. Learning Pur-
Şimşek, Özgür and Barto, Andrew G. Skill Characteriza-      poseful Behaviour in the Absence of Rewards. CoRR,
   tion Based on Betweenness. In Proceedings of Advances        abs/1410.4604, 2016. Presented at the ICML-16 Work-
   in Neural Information Processing Systems (NIPS), 2008.       shop on Abstraction in Reinforcement Learning.
Şimşek, Özgür, Wolfe, Alicia P., and Barto, Andrew G.      Mahadevan, Sridhar. Proto-Value Functions: Developmen-
   Identifying Useful Subgoals in Reinforcement Learning        tal Reinforcement Learning. In Proceedings of the Inter-
   by Local Graph Partitioning. In Proceedings of the In-       national Conference on Machine Learning (ICML), pp.
   ternational Conference on Machine Learning (ICML),           553–560, 2005.
   2005.
                                                               Mahadevan, Sridhar and Maggioni, Mauro. Proto-value
Daniel, Christian, van Hoof, Herke, Peters, Jan, and Neu-       Functions: A Laplacian Framework for Learning Rep-
  mann, Gerhard. Probabilistic Inference for Determining        resentation and Control in Markov Decision Processes.
  Options in Reinforcement Learning. Machine Learning,          Journal of Machine Learning Research (JMLR), 8:2169–
  104(2):337–357, 2016.                                         2231, 2007.
Dietterich, Thomas G. Hierarchical Reinforcement Learn-        Mankowitz, Daniel J., Mann, Timothy Arthur, and Man-
  ing with the MAXQ Value Function Decomposition.               nor, Shie. Adaptive Skills Adaptive Partitions (ASAP).
  Journal of Artificial Intelligence Research (JAIR), 13:       In Proceedings of Advances in Neural Information Pro-
  227–303, 2000.                                                cessing Systems (NIPS), pp. 1588–1596, 2016.

## Page 10

A Laplacian Framework for Option Discovery in Reinforcement Learning

Mannor, Shie, Menache, Ishai, Hoze, Amit, and Klein,         Solway, Alec, Diuk, Carlos, Córdova, Natalia, Yee, Deb-
 Uri. Dynamic Abstraction in Reinforcement Learning            bie, Barto, Andrew G., Niv, Yael, and Botvinick,
 via Clustering. In Proceedings of the International Con-      Matthew M. Optimal Behavioral Hierarchy. PLOS Com-
 ference on Machine Learning (ICML), 2004.                     putational Biology, 10(8):1–10, 2014.
McGovern, Amy and Barto, Andrew G. Automatic Dis-            Sprekeler, Henning. On the Relation of Slow Feature Anal-
 covery of Subgoals in Reinforcement Learning using Di-        ysis and Laplacian Eigenmaps. Neural Computation, 23
 verse Density. In Proceedings of the International Con-       (12):3287–3302, 2011.
 ference on Machine Learning (ICML), 2001.
                                                             Strang, Gilbert. Linear Algebra and Its Applications.
Menache, Ishai, Mannor, Shie, and Shimkin, Nahum. Q-           Brooks Cole, 2005.
 Cut - Dynamic Discovery of Sub-goals in Reinforcement
 Learning. In Proceedings of the European Conference         Sutton, Richard S. and Barto, Andrew G. Reinforcement
 on Machine Learning (ECML), 2002.                             Learning: An Introduction. MIT Press, 1998.
Moulin-Frier, Clément and Oudeyer, Pierre-Yves. Explo-      Sutton, Richard S., Precup, Doina, and Singh, Satinder. Be-
 ration Strategies in Developmental Robotics: A Uni-           tween MDPs and semi-MDPs: A Framework for Tem-
 fied Probabilistic Framework. In Proceedings of the           poral Abstraction in Reinforcement Learning. Artificial
 Joint IEEE International Conference on Development            Intelligence, 112(12):181 – 211, 1999.
 and Learning and Epigenetic Robotics (ICDL-EpiRob),
 pp. 1–6, 2013.                                              Vezhnevets, Alexander, Mnih, Volodymyr, Osindero, Si-
                                                               mon, Graves, Alex, Vinyals, Oriol, Agapiou, John, and
Osband, Ian, Roy, Benjamin Van, and Wen, Zheng. Gener-         Kavukcuoglu, Koray. Strategic Attentive Writer for
  alization and Exploration via Randomized Value Func-         Learning Macro-Actions. In Proceedings of Advances
  tions. In Proceedings of the International Conference on     in Neural Information Processing Systems (NIPS), pp.
  Machine Learning (ICML), pp. 2377–2386, 2016.                3486–3494, 2016.
Precup, Doina. Temporal Abstraction in Reinforcement         Watkins, Christopher J. C. H. and Dayan, Peter. Techni-
  Learning. PhD thesis, University of Massachusetts           cal Note: Q-Learning. Machine Learning, 8(3-4), May
  Amherst, 2000.                                              1992.
Puterman, Martin L. Markov Decision Processes: Discrete
                                                             Wiskott, Laurenz and Sejnowski, Terrence J. Slow Feature
  Stochastic Dynamic Programming. John Wiley & Sons,
                                                              Analysis: Unsupervised Learning of Invariances. Neural
  Inc., New York, NY, USA, 1994.
                                                              Computation, 14(4):715–770, 2002.
Salge, Christoph, Glackin, Cornelius, and Polani, Daniel.
  Empowerment – An Introduction. In Guided Self-
  Organization: Inception, pp. 67–114. Springer, 2014.
