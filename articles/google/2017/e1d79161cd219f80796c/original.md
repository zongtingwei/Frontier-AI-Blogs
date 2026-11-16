# Neural Episodic Control

Source: https://arxiv.org/pdf/1703.01988

## Page 1

Neural Episodic Control


                                        Alexander Pritzel                                                                             APRITZEL @ GOOGLE . COM
                                        Benigno Uria                                                                                     BURIA @ GOOGLE . COM
                                        Sriram Srinivasan                                                                         SRSRINIVASAN @ GOOGLE . COM
                                        Adrià Puigdomènech                                                                            ADRIAP @ GOOGLE . COM
                                        Oriol Vinyals                                                                                 VINYALS @ GOOGLE . COM
                                        Demis Hassabis                                                                          DEMISHASSABIS @ GOOGLE . COM




arXiv:1703.01988v1 [cs.LG] 6 Mar 2017
                                        Daan Wierstra                                                                                WIERSTRA @ GOOGLE . COM
                                        Charles Blundell                                                                           CBLUNDELL @ GOOGLE . COM
                                        DeepMind, London UK



                                                                 Abstract                               1. Stochastic gradient descent optimisation requires the use
                                                                                                        of small learning rates. Due to the global approximation
                                             Deep reinforcement learning methods attain
                                                                                                        nature of neural networks, high learning rates cause catas-
                                             super-human performance in a wide range of en-
                                                                                                        trophic interference (McCloskey & Cohen, 1989). Low
                                             vironments. Such methods are grossly inefficient,
                                                                                                        learning rates mean that experience can only be incorpo-
                                             often taking orders of magnitudes more data than
                                                                                                        rated into a neural network slowly.
                                             humans to achieve reasonable performance. We
                                             propose Neural Episodic Control: a deep rein-              2. Environments with a sparse reward signal can be difficult
                                             forcement learning agent that is able to rapidly           for a neural network to model as there may be very few
                                             assimilate new experiences and act upon them.              instances where the reward is non-zero. This can be viewed
                                             Our agent uses a semi-tabular representation of            as a form of class imbalance where low-reward samples
                                             the value function: a buffer of past experience con-       outnumber high-reward samples by an unknown number.
                                             taining slowly changing state representations and          Consequently, the neural network disproportionately under-
                                             rapidly updated estimates of the value function.           performs at predicting larger rewards, making it difficult for
                                             We show across a wide range of environments                an agent to take the most rewarding actions.
                                             that our agent learns significantly faster than other
                                                                                                        3. Reward signal propagation by value-bootstrapping tech-
                                             state-of-the-art, general purpose deep reinforce-
                                                                                                        niques, such as Q-learning, results in reward information
                                             ment learning agents.
                                                                                                        being propagated one step at a time through the history of
                                                                                                        previous interactions with the environment. This can be
                                                                                                        fairly efficient if updates happen in reverse order in which
                                        1. Introduction                                                 the transitions occur. However, in order to train on uncorre-
                                        Deep reinforcement learning agents have achieved state-of-      lated minibatches DQN-style, algorithms train on randomly
                                        the-art results in a variety of complex environments (Mnih      selected transitions, and, in order to further stabilise training,
                                        et al., 2015; 2016), often surpassing human perfor-             require the use of a slowly updating target network further
                                        mance (Silver et al., 2016). Although the final performance     slowing down reward propagation.
                                        of these agents is impressive, these techniques usually re-     In this work we shall focus on addressing the three con-
                                        quire several orders of magnitude more interactions with        cerns listed above; we must note, however, that other recent
                                        their environment than a human in order to reach an equiv-      advances in exploration (Osband et al., 2016), hierarchical
                                        alent level of expected performance. For example, in the        reinforcement learning (Vezhnevets et al., 2016) and trans-
                                        Atari 2600 set of environments (Bellemare et al., 2013),        fer learning (Rusu et al., 2016; Fernando et al., 2017) also
                                        deep Q-networks (Mnih et al., 2016) require more than 200       make substantial contributions to improving data efficiency
                                        hours of gameplay in order to achieve scores similar to those   in deep reinforcement learning over baseline agents.
                                        a human player achieves after two hours (Lake et al., 2016).
                                                                                                        In this paper we propose Neural Episodic Control (NEC),
                                        The glacial learning speed of deep reinforcement learning       a method which tackles the limitations of deep reinforce-
                                        has several plausible explanations and in this work we focus    ment learning listed above and demonstrates dramatic im-
                                        on addressing these:

## Page 2

Neural Episodic Control

provements on the speed of learning for a wide range of          2. Deep Reinforcement Learning
environments. Critically, our agent is able to rapidly latch
onto highly successful strategies as soon as they are expe-      The action-value function of a reinforcement learning
rienced, instead of waiting for many steps of optimisation       agent
                                                                     P(Sutton   & Barto, 1998) is defined as Qπ (s, a) =
                                                                           t
(e.g., stochastic gradient descent) as is the case with DQN      Eπ [ t γ rt | s, a], where a is the initial action taken by
(Mnih et al., 2015) and A3C (Mnih et al., 2016).                 the agent in the initial state s and the expectation denotes
                                                                 that the policy π is followed thereafter. The discount fac-
Our work is in part inspired by the hypothesised role of the     tor γ ∈ (0, 1) trades off favouring short vs. long term
Hippocampus in decision making (Lengyel & Dayan, 2007;           rewards.
Blundell et al., 2016) and also by recent work on one-shot
learning (Vinyals et al., 2016) and learning to remember         Deep Q-Network agents (DQN; Mnih et al., 2015) use Q-
rare events with neural networks (Kaiser et al., 2016). Our      learning (Watkins & Dayan, 1992) to learn a value function
agent uses a semi-tabular representation of its experience       Q(st , at ) to rank which action at is best to take in each
of the environment possessing several of the features of         state st at step t. The agent then executes an -greedy policy
episodic memory such as long term memory, sequentiality,         based upon this value function to trade-off exploration and
and context-based lookups. The semi-tabular representation       exploitation: with probability  the agent picks an action
is an append-only memory that binds slow-changing keys           uniformly at random, otherwise it picks the action at =
to fast updating values and uses a context-based lookup on       arg maxa Q(st , a).
the keys to retrieve useful values during action selection       In DQN, the action-value function Q(st , at ) is parame-
by the agent. Thus the agent’s memory operates in much           terised by a convolutional neural network that takes a 2D
the same way that traditional table-based RL methods map         pixel representation of the state st as input, and outputs
from state and action to value estimates. A unique aspect        a vector containing the value of each action at that state.
of the memory in contrast to other neural memory architec-       When the agent observes a transition, DQN stores the
tures for reinforcement learning (explained in more detail in    (st , at , rt , st+1 ) tuple in a replay buffer, the contents of
Section 3) is that the values retrieved from the memory can      which are used for training. This neural network is trained
be updated much faster than the rest of the deep neural net-     by minimizing the squared error between the network’s out-
work. This helps alleviate the typically slow weight updates     put and the Q-learning target yt = rt + γ maxa Q̃(st+1 , a),
of stochastic gradient descent applied to the whole network      for a subset of transitions sampled at random from the replay
and is reminiscent of work on fast weights (Ba et al., 2016;     buffer. The target network Q̃(st+1 , a) is an older version of
Hinton & Plaut, 1987), although the architecture we present      the value network that is updated periodically. The use of
is quite different. Another unique aspect of the memory          a target network and uncorrelated samples from the replay
is that unlike other memory architectures such as LSTM           buffer are critical for stable training.
and the differentiable neural computer (DNC; Graves et al.,
2016), our architecture does not try to learn when to write to   A number of extensions have been proposed that improve
memory, as this can be slow to learn and take a significant      DQN. Double DQN (Van Hasselt et al., 2016) reduces bias
amount of time. Instead, we elect to write all experiences       on the target calculation. Prioritised Replay (Schaul et al.,
to the memory, and allow it to grow very large compared          2015b) further improves Double DQN by optimising the
to existing memory architectures (in contrast to Oh et al.       replay strategy. Several authors have proposed methods of
(2015); Graves et al. (2016) where the memory is wiped           improving reward propagation and the back up mechanism
at the end of each episode). Reading from this large mem-        of Q learning (Harutyunyan et al., 2016; Munos et al., 2016;
ory is made efficient using kd-tree based nearest neighbour      He et al., 2016) by incorporating on-policy rewards or by
(Bentley, 1975).                                                 adding constraints to the optimisation. Q∗ (λ) (Harutyunyan
                                                                 et al., 2016) and Retrace(λ) (Munos et al., 2016) change
The remainder of the paper is organised as follows: in Sec-      the form of the Q-learning target to incorporate on-policy
tion 2 we review deep reinforcement learning, in Section 3       samples and fluidly switch between on-policy learning and
the Neural Episodic Control algorithm is described, in Sec-      off-policy learning. Munos et al. (2016) show that by incor-
tion 4 we report experimental results in the Atari Learning      porating on-policy samples allows an agent to learn faster
Environment, in Section 5 we discuss other methods that use      in Atari environments, indicating that reward propagation
memory for reinforcement learning, and finally in Section 6      is indeed a bottleneck to efficiency in deep reinforcement
we outline future work and summarise the main advantages         learning.
of the NEC algorithm.
                                                                 A3C (Mnih et al., 2016) is another well known deep re-
                                                                 inforcement learning algorithm that is very different from
                                                                 DQN. It is based upon a policy gradient, and learns both a
                                                                 policy and its associated value function, which is learned

## Page 3

Neural Episodic Control

entirely on-policy (similar to the λ = 1 case of Q(λ)). Inter-      Note that a DND is a differentiable version of the memory
estingly, Mnih et al. (2016) also added an LSTM memory              module described in Blundell et al. (2016). It is also a
to the otherwise convolutional neural network architecture          generalisation to the memory and lookup schemes described
to give the agent a notion of memory, although this did not         in (Vinyals et al., 2016; Kaiser et al., 2016) for classification.
have significant impact on the performance on Atari games.
                                                                    3.2. Agent Architecture
3. Neural Episodic Control                                          Figure 2 shows a DND as part of the NEC agent for a single
Our agent consists of three components: a convolutional neu-        action, whilst Algorithm 1 describes the general outline of
ral network that processes pixel images s, a set of memory          the NEC algorithm. The pixel state s is processed by a
modules (one per action), and a final network that converts         convolutional neural network to produce a key h. The key
read-outs from the action memories into Q(s, a) values. For         h is then used to lookup a value from the DND, yielding
the convolutional neural network we use the same architec-          weights wi in the process for each element of the memory
ture as DQN (Mnih et al., 2015).                                    arrays. Finally, the output is a weighted sum of the values
                                                                    in the DND. The values in the DND, in the case of an
                                                                    NEC agent, are the Q values corresponding to the state that
3.1. Differentiable Neural Dictionary
                                                                    originally resulted in the corresponding key-value pair to
For each action a ∈ A, NEC has a simple memory module               be written to the memory. Thus this architecture produces
Ma = (Ka , Va ), where Ka and Va are dynamically sized              an estimate of Q(s, a) for a single given action a. The
arrays of vectors, each containing the same number of vec-          architecture is replicated once for each action a the agent
tors. The memory module acts as an arbitrary association            can take, with the convolutional part of the network shared
from keys to corresponding values, much like the dictionary         among each separate DND Ma . The NEC agent acts by
data type found in programs. Thus we refer to this kind of          taking the action with the highest Q-value estimate at each
memory module as a differentiable neural dictionary (DND).          time step. In practice, we use -greedy policy during training
There are two operations possible on a DND: lookup and              with a low .
write, as depicted in Figure 1. Performing a lookup on a
DND maps a key h to an output value o:                              Algorithm 1 Neural Episodic Control
                           X                                          D: replay memory.
                       o=       wi vi ,                 (1)           Ma : a DND for each action a.
                               i
                                                                      N : horizon for N -step Q estimate.
where vi is the ith element of the array Va and                       for each episode do
                                X                                       for t = 1, 2, . . . , T do
               wi = k(h, hi )/      k(h, hj ),               (2)           Receive observation st from environment with em-
                                   j
                                                                           bedding h.
where hi is the ith element of the array Ka and k(x, y) is                 Estimate Q(st , a) for each action a via (1) from Ma
a kernel between vectors x and y, e.g., Gaussian or inverse                at ← -greedy policy based on Q(st , a)
kernels. Thus the output of a lookup in a DND is a weighted                Take action at , receive reward rt+1
sum of the values in the memory, whose weights are given                   Append (h, Q(N ) (st , at )) to Mat .
by normalised kernels between the lookup key and the cor-                  Append (st , at , Q(N ) (st , at )) to D.
responding key in memory. To make queries into very large                  Train on a random minibatch from D.
memories scalable we shall make two approximations in                   end for
practice: firstly, we shall limit (1) to the top p-nearest neigh-     end for
bours (typically p = 50). Secondly, we use an approximate
nearest neighbours algorithm to perform the lookups, based
upon kd-trees (Bentley, 1975).                                      3.3. Adding (s, a) pairs to memory
After a DND is queried, a new key-value pair is written into        As an NEC agent acts, it continually adds new key-value
the memory. The key written corresponds to the key that             pairs to its memory. Keys are appended to the memory of
was looked up. The associated value is application-specific         the corresponding action, taking the value of the query key
(below we specify the update for the NEC agent). Writes to          h encoded by the convolutional neural network. We now
a DND are append-only: keys and values are written to the           turn to the question of an appropriate corresponding value.
memory by appending them onto the end of the arrays Ka              In Blundell et al. (2016), Monte Carlo returns were written
and Va respectively. If a key already exists in the memory,         to memory. We found that a mixture of Monte Carlo returns
then its corresponding value is updated, rather than being          (on-policy) and off-policy backups worked better and so for
duplicated.                                                         NEC we elect to use N -step Q-learning as in Mnih et al.

## Page 4

Neural Episodic Control




                                       Writing                                            Lookup

                                     Figure 1. Illustration of operations on a Differentiable Neural Dictionary.


(2016) (see also Watkins, 1989; Peng & Williams, 1996).                     the replay buffer, where N is the horizon of the N -step Q
This adds the following N on-policy rewards and bootstraps                  rule, and Rt = Q(N ) (st , a) plays the role of the target net-
the sum of discounted rewards for the rest of the trajectory,               work seen in DQN (our replay buffer is significantly smaller
off-policy. The N -step Q-value estimate is then                            than DQN’s). These (st , at , Rt )-tuples are then sampled
                                                                            uniformly at random to form minibatches for training. Note
                        N −1
                        X                                                   that the architecture in Figure 2 is entirely differentiable and
 Q  (N )
           (st , a) =          γ j rt+j + γ N max Q(st+N , a0 ) . (3)
                                              a0                            so we can minimize this loss by gradient descent. Backprop-
                        j=0
                                                                            agation updates the the weights and biases of the convolu-
The bootstrap term of (3), maxa0 Q(st+N , a0 ) is found by                  tional embedding network and the keys and values of each
querying all memories Ma for each action a and taking the                   action-specific memory using gradients of this loss, using
highest estimated Q-value returned. Note that the earliest                  a lower learning rate than is used for updating pairs after
such values can be added to memory is N steps after a                       queries (α).
particular (s, a) pair occurs.
When a state-action value is already present in a DND (i.e                   4. Experiments
the exact same key h is already in Ka ), the corresponding                  We investigated whether neural episodic control allows for
value present in Va , Qi , is updated in the same way as the                more data efficient learning in practice in complex domains.
classic tabular Q-learning algorithm:                                       As a problem domain we chose the Atari Learning Environ-
                                                                            ment(ALE; Bellemare et al., 2013). We tested our method
                Qi ← Qi + α(Q(N ) (s, a) − Qi ) .                   (4)
                                                                            on the 57 Atari games used by Schaul et al. (2015a), which
where α is the learning rate of the Q update. If the state is               form an interesting set of tasks as they contain diverse chal-
not already present Q(N ) (st , a) is appended to Va and h is               lenges such as sparse rewards and vastly different magni-
appended to Ka . Note that our agent learns the value func-                 tudes of scores across games. Most common algorithms
tion in much the same way that a classic tabular Q-learning                 applied in these domains, such as variants of DQN and A3C,
agent does, except that the Q-table grows with time. We                     require in the thousands of hours of in-game time, i.e. they
found that α could take on a high value, allowing repeatedly                are data inefficient.
visited states with a stable representation to rapidly update               We consider 5 variants of A3C and DQN as baselines
their value function estimate. Additionally, batching up                    as well as MFEC (Blundell et al., 2016). We compare
memory updates (e.g., at the end of the episode) helps with                 to the basic implementations of A3C (Mnih et al., 2016)
computational performance. We overwrite the item that has                   and DQN (Mnih et al., 2015). We also compare to two
least recently shown up as a neighbour when we reach the                    algorithms incorporating λ returns (Sutton, 1988) aiming
memory’s maximum capacity.                                                  at more data efficiency by faster propagation of credit as-
                                                                            signments, namely Q∗ (λ) (Harutyunyan et al., 2016) and
3.4. Learning                                                               Retrace(λ) (Munos et al., 2016). We also compare to DQN
Agent parameters are updated by minimising the L2 loss                      with Prioritised Replay, which improves data efficiency by
between the predicted Q value for a given action and the                    replaying more salient transitions more frequently. We did
Q(N ) estimate on randomly sampled mini-batches from a                      not directly compare to DRQN (Hausknecht & Stone, 2015)
replay buffer. In particular, we store tuples (st , at , Rt ) in            nor FRMQN (Oh et al., 2016) as results were not available

## Page 5

Neural Episodic Control




Figure 2. Architecture of episodic memory module for a single action a. Pixels representing the current state enter through a convolutional
neural network on the bottom left and an estimate of Q(s, a) exits top right. Gradients flow through the entire architecture.


for all Atari games. Note that in the case of DRQN, reported            common cross validation procedure described by Bellemare
performance is lower than that of Prioritised Replay.                   et al. (2013), and adhered to by Mnih et al. (2015)).
All algorithms were trained using discount rate γ = 0.99,               Data efficiency results are summarised in Table 1. In the
except MFEC that uses γ = 1. In our implementation                      small data regime (less than 20 million frames) NEC clearly
of MFEC we used random projections as an embedding                      outperforms all other algorithms. The difference is espe-
function, since in the original publication it obtained better          cially pronounced before 5 million frames have been ob-
performance on the Atari games tested.                                  served. Only at 40 million frames does DQN with Priori-
                                                                        tised Replay outperform NEC on average; note that this
In terms of hyperparameters for NEC, we chose the same
                                                                        corresponds to 185 hours of gameplay.
convolutional architecture as DQN, and store up to 5 ×
105 memories per action. We used the RMSProp algo-                      In order to provide a more detailed picture of NEC’s per-
rithm (Tieleman & Hinton, 2012) for gradient descent train-             formance, Figures 3 to 7 show learning curves on 6 games
ing. We apply the same preprocessing steps as (Mnih et al.,             (Alien, Bowling, Boxing, Frostbite, HERO, Ms. Pac-Man,
2015), including repeating each action four times. For the              Pong), where several stereotypical cases of NEC’s perfor-
N -step Q estimates we picked a horizon of N = 100. Our                 mance can be observed. All learning curves show the aver-
replay buffer stores the only last 105 states (as opposed to            age performance over 5 different initial random seeds. We
106 for DQN) observed and their N -step Q estimates. We                 evaluate MFEC and NEC every 200.000 frames, and the
do one replay update for every 16 observed frames with a                other algorithms are evaluated every million steps.
minibatch of size 32. We set the number of nearest neigh-
                                                                        Across most games, NEC is significantly faster at learning
bours p = 50 in all our experiments. For the kernel function
                                                                        in the initial phase (see also Table 1), only comparable to
we chose a function that interpolates between the mean
                                                                        MFEC, which also uses an episodic-like Q-function.
for short distances and weighted inverse distance for large
distances, more precisely:                                              NEC also outperforms MFEC on average (see Table 2).
                                                                        In contrast with MFEC, NEC uses the reward signal to
                                     1
                 k(h, hi ) =                   .               (5)      learn an embedding adequate for value interpolation. This
                               kh − hi k22 + δ                          difference is especially significant in games where a few
Intuitively, when all neighbours are far away we want to                pixels determine the value of each action. The simpler
avoid putting all weight onto one data point. A Gaussian                version of MFEC uses an approximation to L2 distances
kernel, for example, would exponentially suppress all neigh-            in pixel-space by means of random projections, and cannot
bours except for the closest one. The kernel we chose has               focus on the small but most relevant details. Another version
the advantage of having heavy tails. This makes the algo-               of MFEC calculated distances on the latent representation of
rithm more robust and we found it to be less sensitive to               a variational autoencoder (Kingma & Welling, 2013) trained
kernel hyperparameters. We set δ = 10−3 .                               to model frames. This latent representation does not depend
                                                                        on rewards and will be subject to irrelevant details like, for
In order to tune the remaining hyperparameters (SGD                     example, the display of the current score.
learning-rate, fast-update learning-rate α in Equation 4, di-
mensionality of the embeddings, Q(N ) in Equation 3, and -             A3C, DQN and related algorithms require rewards to be
greedy exploration-rate) we ran a hyperparameter sweep on               clipped to the range [−1, 1] for training stability1 (Mnih
six games: Beam Rider, Breakout, Pong, Q*Bert, Seaquest                    1
                                                                             See Pop–Art (van Hasselt et al., 2016) for a DQN-like algo-
and Space Invaders. We picked the hyperparameter values                 rithm that does not require reward-clipping. NEC also outperforms
that performed best on the median for this subset of games (a

## Page 6

Neural Episodic Control

             Frames     Nature DQN       Q∗ (λ)    Retrace(λ)      Prioritised Replay     A3C        NEC           MFEC
             1M         -0.7%            -0.8%     -0.4%           -2.4%                  0.4%       16.7%         12.8%
             2M         0.0%             0.1%      0.2%            0.0%                   0.9%       27.8%         16.7%
             4M         2.4%             1.8%      3.3%            2.7%                   1.9%       36.0%         26.6%
             10M        15.7%            13.0%     17.3%           22.4%                  3.6%       54.6%         45.4%
             20M        26.8%            26.9%     30.4%           38.6%                  7.9%       72.0%         55.9%
             40M        52.7%            59.6%     60.5%           89.0%                  18.4%      83.3%         61.9%

           Table 1. Median across games of human-normalised scores for several algorithms at different points in training

           Frames     Nature DQN      Q∗ (λ)       Retrace(λ)     Prioritised Replay     A3C         NEC            MFEC
           1M         -10.5%          -11.7%       -10.5%         -14.4%                 5.2%        45.6%          28.4%
           2M         -5.8%           -7.5%        -5.4%          -5.4%                  8.0%        58.3%          39.4%
           4M         8.8%            6.2%         6.2%           10.2%                  11.8%       73.3%          53.4%
           10M        51.3%           46.3%        52.7%          71.5%                  22.3%       99.8%          85.0%
           20M        94.5%           135.4%       273.7%         165.2%                 59.7%       121.5%         113.6%
           40M        151.2%          440.9%       386.5%         332.3%                 255.4%      144.8%         142.2%

                    Table 2. Mean human-normalised scores for several algorithms at different points in training


et al., 2015). NEC and MFEC do not require reward clip-
ping, which results in qualitative changes in behaviour and
better performance relative to other algorithms on games
requiring clipping (Bowling, Frostbite, H.E.R.O., Ms. Pac-
Man, Alien out of the seven shown).




                                                                                 Figure 4. Learning curve on Frostbite.



                                                                    outperform other algorithms, since NEC is maximising the
                                                                    non-clipped score (the true score). This can also be seen
                                                                    when observing the agents play: parametric methods will
            Figure 3. Learning curve on Bowling.                    tend to collect small rewards, while NEC will try to actively
                                                                    make the enemies vulnerable and attack them to get large
Alien and Ms. Pac-Man both involve controlling a char-
                                                                    rewards.
acter, where there is an easy way to collect small rewards
by collecting items of which there are plenty, while avoid-         NEC also outperforms the other algorithms on Pong and
ing enemies, which are invulnerable to the agent. On the            Boxing where reward clipping does not affect any of the
other hand the agent can pick up a special item making ene-         algorithms as all original rewards are in the range [−1, 1];
mies vulnerable, allowing the agent to attack them and get          as can be expected, NEC does not outperform others in
significantly larger rewards than from collecting the small         terms of maximally achieved score, but it is vastly more
rewards. Agents trained using existing parametric methods           data efficient.
tend to show little interest in this as clipping implies there
                                                                    In Figure 10 we show a chart of human-normalised scores
is no difference between large and small rewards. There-
                                                                    across all 57 Atari games at 10 million frames comparing to
fore, as NEC does not need reward clipping, it can strongly
                                                                    Prioritised Replay and MFEC. We rank the games indepen-
Pop–Art.                                                            dently for each algorithm, and on the y-axis the deciles are

## Page 7

Neural Episodic Control




             Figure 5. Learning curve on H.E.R.O.                               Figure 7. Learning curve on Alien.




          Figure 6. Learning curve on Ms. Pac-Man.                              Figure 8. Learning curve on Pong.


                                                                  propriate when the goal of the memory is tracking previous
shown.
                                                                  observations in order to maximise rewards in partially ob-
We can see that NEC gets to a human level performance in          servable or non-Markovian environments. Therefore, these
about 25% of the games within 10 million frames. As we            implementations can be thought of as a type of working
can see NEC outperforms MFEC and Prioritised Replay.              memory, and solve a different problem than the one ad-
                                                                  dressed in this work.
5. Related work                                                   RNNs can learn to quickly write highly rewarding states into
                                                                  memory and may even be able to learn entire reinforcement
There has been much recent work on memory architec-
                                                                  learning algorithms (Wang et al., 2016; Duan et al., 2016).
tures for neural networks (LSTM; Hochreiter & Schmidhu-
                                                                  However, doing so can take an arbitrarily long time and the
ber, 1997), DNC (Graves et al., 2016), memory networks
                                                                  learning time likely scales strongly with the complexity of
(Sukhbaatar et al., 2015; Miller et al., 2016)). Recurrent neu-
                                                                  the task.
ral network representations of memory (LSTMs and DNCs)
are trained by truncated backpropagation through time, and        The work of Oh et al. (2016) is also reminiscent of the ideas
are subject to the same slow learning of non-recurrent neural     presented here. They introduced (FR)MQN, an adaptation
networks.                                                         of memory networks used in the top layers of a Q-network.
Some of these models have been adapted to their use in RL         Kaiser et al. (2016) introduced a differentiable layer of key-
agents (LSTMs; Bakker et al., 2003; Hausknecht & Stone,           value pairs that can be plugged into a neural network. This
2015), DNCs (Graves et al., 2016), memory networks (Oh            layer uses cosine similarity to calculate a weighted average
et al., 2016). However, the contents of these memories is         of the values associated with the k most similar memories.
typically reset at the beginning of every episode. This is ap-    Their use of a moving average update rule is reminiscent of

## Page 8

Neural Episodic Control




             Figure 9. Learning curve on Boxing.



the one presented in Section 3. The authors reported results
on a set of supervised tasks, however they did not consider
applications to reinforcement learning. Other deep RL meth-
ods keep a history of previous experience. Indeed, DQN
itself has an elementary form of memory: the replay buffer
central to its stable training can be viewed as a memory
that is frequently replayed to distil the contents into DQN’s
value network. Kumaran et al. (2016) suggest that training
on replayed experiences from the replay buffer in DQN is
similar to the replay of experiences from episodic mem-
ory during sleep in animals. DQN’s replay buffer differs
from most other work on memory for deep reinforcement
learning in its sheer scale: it is common for DQN’s replay
buffer to hold millions of (s, a, r, s0 ) tuples. The use of lo-
cal regression techniques for Q-function approximation has
been suggested before: Santamarı́a et al. (1997) proposed
the use of k-nearest-neighbours regression with a heuris-
tic for adding memories based on the distance to previous          Figure 10. Human-normalised scores of games, independently
                                                                   ranked per algorithm; labels on y-axis denote quantiles.
memories. Munos & Moore (1998) proposed barycentric
interpolators to model the value function and proved their
convergence to the optimal value function under mild con-
                                                                   showed in the experimental comparison to MFEC.
ditions, but no empirical results were presented. Gabel &
Riedmiller (2005) also suggested the use of local regression,
under the paradigm of case-based-reasoning that included           6. Discussion
heuristics for the deletion of stored cases. Blundell et al.
                                                                   We have proposed Neural Episodic Control (NEC): a deep
(2016, MFEC) recently used local regression for Q-function
                                                                   reinforcement learning agent that learns significantly faster
estimation using the mean of the k-nearest neighbours, ex-
                                                                   than other baseline agents on a wide range of Atari 2600
cept in the case of an exact match of the query point, in
                                                                   games. At the core of NEC is a memory structure: a Differ-
which case the stored value was returned. They also pro-
                                                                   entiable Neural Dictionary (DND), one for each potential
pose the use of the latent variable obtained from a variational
                                                                   action. NEC inserts recent state representations paired with
autoencoder (Rezende et al., 2014) as an embedding space,
                                                                   corresponding value functions into the appropriate DND.
but showed random projections often obtained better results.
In contrast with the ideas presented here, none of the local-      Our experiments show that NEC requires an order of mag-
regression work aforementioned uses the reward signal to           nitude fewer interactions with the environment than agents
learn an embedding space of covariates in which to perform         previously proposed for data efficiency, such as Prioritised
the local-regression. We learn this embedding space using          Replay (Schaul et al., 2015b) and Retrace(λ) (Munos et al.,
temporal-difference learning; a crucial difference, as we          2016). We speculate that NEC learns faster through a com-

## Page 9

Neural Episodic Control

bination of three features of the agent: the memory archi-         In Intelligent Robots and Systems, 2003.(IROS 2003).
tecture (DND), the use of N -step Q estimates, and a state         Proceedings. 2003 IEEE/RSJ International Conference
representation provided by a convolutional neural network.         on, volume 1, pp. 430–435. IEEE, 2003.
The memory architecture, DND, rapidly integrates recent          Bellemare, M. G., Naddaf, Y., Veness, J., and Bowling, M.
experience—state representations and corresponding value           The arcade learning environment: An evaluation plat-
estimates—allowing this information to be rapidly inte-            form for general agents. Journal of Artificial Intelligence
grated into future behaviour. Such memories persist across         Research, 47:253–279, 06 2013.
many episodes, and we use a fast approximate nearest neigh-
bour algorithm (kd-trees) to ensure that such memories can       Bellemare, Marc G, Naddaf, Yavar, Veness, Joel, and Bowl-
be efficiently accessed. Estimating Q-values by using the          ing, Michael. The arcade learning environment: An
N -step Q value function interpolates between Monte Carlo          evaluation platform for general agents. J. Artif. Intell.
value estimates and backed up off-policy estimates. Monte          Res.(JAIR), 47:253–279, 2013.
Carlo value estimates reflect the rewards an agent is actu-      Bentley, Jon Louis. Multidimensional binary search trees
ally receiving, whilst backed up off-policy estimates should       used for associative searching. Commun. ACM, 18(9):
be more representative of the value function at the optimal        509–517, September 1975.
policy, but evolve much slower. By using both estimates,
NEC can trade-off between these two estimation procedures        Blundell, Charles, Uria, Benigno, Pritzel, Alexander, Li,
and their relative strengths and weaknesses (speed of reward       Yazhe, Ruderman, Avraham, Leibo, Joel Z, Rae, Jack,
propagation vs optimality). Finally, by having a slow chang-       Wierstra, Daan, and Hassabis, Demis. Model-free
ing, stable representation provided by a convolutional neural      episodic control. arXiv preprint arXiv:1606.04460, 2016.
network, keys stored in the DND remain relative stable.          Duan, Yan, Schulman, John, Chen, Xi, Bartlett, Peter L,
Our work suggests that non-parametric methods are a                Sutskever, Ilya, and Abbeel, Pieter. Rl2 : Fast reinforce-
promising addition to the deep reinforcement learning tool-        ment learning via slow reinforcement learning. arXiv
box, especially where data efficiency is paramount. In our         preprint arXiv:1611.02779, 2016.
experiments we saw that at the beginning of learning NEC
                                                                 Fernando, Chrisantha, Banarse, Dylan, Blundell, Charles,
outperforms other agents in terms of learning speed. We
                                                                   Zwols, Yori, Ha, David, Rusu, Andrei A, Pritzel, Alexan-
saw that later in learning Prioritised Replay has higher per-
                                                                   der, and Wierstra, Daan. Pathnet: Evolution channels
formance than NEC. We leave it to future work to further
                                                                   gradient descent in super neural networks. arXiv preprint
improve NEC so that its long term final performance is sig-
                                                                   arXiv:1701.08734, 2017.
nificantly superior to parametric agents. Another avenue of
further research would be to apply the method discussed in       Gabel, Thomas and Riedmiller, Martin. Cbr for state value
this paper to a wider range of tasks such as visually more         function approximation in reinforcement learning. In
complex 3D worlds or real world tasks where data efficiency        International Conference on Case-Based Reasoning, pp.
is of great importance due to the high cost of acquiring data.     206–221. Springer, 2005.
                                                                 Graves, Alex, Wayne, Greg, Reynolds, Malcolm, Harley,
Acknowledgements The authors would like to thank                   Tim, Danihelka, Ivo, Grabska-Barwińska, Agnieszka,
Daniel Zoran, Dharshan Kumaran, Jane Wang, Dan Belov,              Colmenarejo, Sergio Gómez, Grefenstette, Edward, Ra-
Ruiqi Guo, Yori Zwols, Jack Rae, Andreas Kirsch, Peter             malho, Tiago, Agapiou, John, et al. Hybrid computing
Dayan, David Silver and many others at DeepMind for in-            using a neural network with dynamic external memory.
sightful discussions and feedback. We also thank Georg             Nature, 538(7626):471–476, 2016.
Ostrovski, Tom Schaul, and Hubert Soyer for providing
baseline learning curves.                                        Harutyunyan, Anna, Bellemare, Marc G, Stepleton, Tom,
                                                                   and Munos, Rémi. Q (\ lambda) with off-policy cor-
                                                                   rections. In International Conference on Algorithmic
References                                                         Learning Theory, pp. 305–320. Springer, 2016.
Ba, Jimmy, Hinton, Geoffrey E, Mnih, Volodymyr, Leibo,
                                                                 Hausknecht, Matthew and Stone, Peter. Deep recurrent q-
  Joel Z, and Ionescu, Catalin. Using fast weights to attend
                                                                   learning for partially observable mdps. arXiv preprint
  to the recent past. In Advances In Neural Information
                                                                   arXiv:1507.06527, 2015.
  Processing Systems, pp. 4331–4339, 2016.
                                                                 He, Frank S, Liu, Yang, Schwing, Alexander G, and Peng,
Bakker, Bram, Zhumatiy, Viktor, Gruener, Gabriel, and              Jian. Learning to play in a day: Faster deep reinforce-
  Schmidhuber, Jürgen. A robot that reinforcement-learns          ment learning by optimality tightening. arXiv preprint
  to identify and memorize important previous observations.        arXiv:1611.01606, 2016.

## Page 10

Neural Episodic Control

Hinton, Geoffrey E and Plaut, David C. Using fast weights     Oh, Junhyuk, Guo, Xiaoxiao, Lee, Honglak, Lewis,
  to deblur old memories. In Proceedings of the ninth           Richard L, and Singh, Satinder. Action-conditional video
  annual conference of the Cognitive Science Society, pp.       prediction using deep networks in atari games. In Ad-
  177–186, 1987.                                                vances in Neural Information Processing Systems, pp.
                                                                2845–2853, 2015.
Hochreiter, Sepp and Schmidhuber, Jürgen. Long short-term
  memory. Neural Comput., 9(8):1735–1780, November            Oh, Junhyuk, Chockalingam, Valliappa, Lee, Honglak, et al.
 1997. ISSN 0899-7667. doi: 10.1162/neco.1997.9.8.              Control of memory, active perception, and action in
 1735.                                                          minecraft. In Proceedings of The 33rd International
                                                                Conference on Machine Learning, pp. 2790–2799, 2016.
Kaiser, Lukasz, Nachum, Ofir, Roy, Aurko, and Bengio,
  Samy. Learning to remember rare events. 2016.               Osband, Ian, Blundell, Charles, Pritzel, Alexander, and
Kingma, Diederik P and Welling, Max. Auto-encoding              Van Roy, Benjamin. Deep exploration via bootstrapped
  variational bayes. arXiv preprint arXiv:1312.6114, 2013.      dqn. In Advances In Neural Information Processing Sys-
                                                                tems, pp. 4026–4034, 2016.
Kumaran, Dharshan, Hassabis, Demis, and McClelland,
  James L. What learning systems do intelligent agents        Peng, Jing and Williams, Ronald J. Incremental multi-step
  need? complementary learning systems theory updated.          q-learning. Machine learning, 22(1-3):283–290, 1996.
 Trends in Cognitive Sciences, 20(7):512–534, 2016.           Rezende, Danilo Jimenez, Mohamed, Shakir, and Wierstra,
Lake, Brenden M, Ullman, Tomer D, Tenenbaum, Joshua B,          Daan. Stochastic backpropagation and approximate infer-
  and Gershman, Samuel J. Building machines that learn          ence in deep generative models. In Proceedings of The
  and think like people. arXiv preprint arXiv:1604.00289,       31st International Conference on Machine Learning, pp.
  2016.                                                         1278–1286, 2014.

Lengyel, M. and Dayan, P. Hippocampal contributions to        Rusu, Andrei A, Rabinowitz, Neil C, Desjardins, Guillaume,
  control: The third way. In NIPS, volume 20, pp. 889–896,      Soyer, Hubert, Kirkpatrick, James, Kavukcuoglu, Koray,
  2007.                                                         Pascanu, Razvan, and Hadsell, Raia. Progressive neural
                                                                networks. arXiv preprint arXiv:1606.04671, 2016.
McCloskey, Michael and Cohen, Neal J. Catastrophic inter-
 ference in connectionist networks: The sequential learn-     Santamarı́a, Juan C, Sutton, Richard S, and Ram, Ashwin.
 ing problem. Psychology of learning and motivation, 24:        Experiments with reinforcement learning in problems
 109–165, 1989.                                                 with continuous state and action spaces. Adaptive behav-
                                                                ior, 6(2):163–217, 1997.
Miller, Alexander, Fisch, Adam, Dodge, Jesse, Karimi,
 Amir-Hossein, Bordes, Antoine, and Weston, Jason. Key-       Schaul, Tom, Quan, John, Antonoglou, Ioannis, and Sil-
 value memory networks for directly reading documents.          ver, David. Prioritized experience replay. CoRR,
 arXiv preprint arXiv:1606.03126, 2016.                         abs/1511.05952, 2015a.
Mnih, Volodymyr, Kavukcuoglu, Koray, Silver, David,           Schaul, Tom, Quan, John, Antonoglou, Ioannis, and Silver,
 Rusu, Andrei A, Veness, Joel, Bellemare, Marc G, Graves,       David. Prioritized experience replay. arXiv preprint
 Alex, Riedmiller, Martin, Fidjeland, Andreas K, Ostro-         arXiv:1511.05952, 2015b.
 vski, Georg, et al. Human-level control through deep re-
 inforcement learning. Nature, 518(7540):529–533, 2015.       Silver, David, Huang, Aja, Maddison, Chris J, Guez, Arthur,
                                                                 Sifre, Laurent, Van Den Driessche, George, Schrittwieser,
Mnih, Volodymyr, Badia, Adria Puigdomenech, Mirza,               Julian, Antonoglou, Ioannis, Panneershelvam, Veda,
 Mehdi, Graves, Alex, Lillicrap, Timothy P, Harley, Tim,         Lanctot, Marc, et al. Mastering the game of go with
 Silver, David, and Kavukcuoglu, Koray. Asynchronous             deep neural networks and tree search. Nature, 529(7587):
 methods for deep reinforcement learning. In International       484–489, 2016.
 Conference on Machine Learning, 2016.
                                                              Sukhbaatar, Sainbayar, Weston, Jason, Fergus, Rob, et al.
Munos, Remi and Moore, Andrew W. Barycentric interpola-         End-to-end memory networks. In Advances in neural
 tors for continuous space and time reinforcement learning.     information processing systems, pp. 2440–2448, 2015.
 In NIPS, pp. 1024–1030, 1998.
                                                              Sutton, Richard S. Learning to predict by the methods of
Munos, Rémi, Stepleton, Tom, Harutyunyan, Anna, and            temporal differences. Machine learning, 3(1):9–44, 1988.
 Bellemare, Marc. Safe and efficient off-policy reinforce-
 ment learning. In Advances in Neural Information Pro-        Sutton, Richard S and Barto, Andrew G. Reinforcement
 cessing Systems, pp. 1046–1054, 2016.                          learning: An introduction. MIT press, 1998.

## Page 11

Neural Episodic Control

Tieleman, Tijmen and Hinton, Geoffrey. Lecture 6.5-
  rmsprop: Divide the gradient by a running average of
  its recent magnitude. COURSERA: Neural Networks for
  Machine Learning, 4:2, 2012.
van Hasselt, H., Guez, A., Hessel, M., and Silver, D. Learn-
  ing functions across many orders of magnitudes. ArXiv
  e-prints, February 2016.

Van Hasselt, Hado, Guez, Arthur, and Silver, David. Deep
  reinforcement learning with double q-learning. In AAAI,
  pp. 2094–2100, 2016.
Vezhnevets, Alexander, Mnih, Volodymyr, Osindero, Si-
  mon, Graves, Alex, Vinyals, Oriol, Agapiou, John, et al.
  Strategic attentive writer for learning macro-actions. In
  Advances in Neural Information Processing Systems, pp.
  3486–3494, 2016.
Vinyals, Oriol, Blundell, Charles, Lillicrap, Tim, Wierstra,
  Daan, et al. Matching networks for one shot learning. In
  Advances in Neural Information Processing Systems, pp.
  3630–3638, 2016.
Wang, Jane X, Kurth-Nelson, Zeb, Tirumala, Dhruva, Soyer,
 Hubert, Leibo, Joel Z, Munos, Remi, Blundell, Charles,
 Kumaran, Dharshan, and Botvinick, Matt. Learning to
 reinforcement learn. arXiv preprint arXiv:1611.05763,
 2016.
Watkins, Christopher JCH and Dayan, Peter. Q-learning.
 Machine learning, 8(3-4):279–292, 1992.

Watkins, Christopher John Cornish Hellaby. Learning from
 delayed rewards. PhD thesis, University of Cambridge
 England, 1989.


A. Scores on Atari Games

## Page 12

Neural Episodic Control



                              A3C      Nature DQN       MFEC        NEC        Prioritised     Q∗ (λ)   Retrace(λ)
                                                                                  Replay
                 Alien       415.5           634.8      1717.7     3460.6           800.5       476.8       541.2
              Amidar           96.3          126.8       370.9      811.3             99.1      134.5       162.9
               Assault       720.8          1489.5       510.2      599.9          1339.9      1026.6      1331.1
               Asterix       301.6          2989.1      1776.6     2480.4          2599.7      2588.6      2520.3
            Asteroids       1360.1           395.3      4706.8     2496.1           854.0       569.8       579.2
              Atlantis       36383         14210.5     95499.4    51208.0        12579.1      28818.8     44771.1
          Bank Heist           15.8           29.3       163.7      343.3             70.1       32.8        26.3
           Battlezone       2354.2          6961.0     19053.6    13345.5        13500.0       8227.2      6762.2
           Beamrider         450.2          3741.7       858.8      749.6          3249.6       656.2       725.4
              Berzerk        593.6           484.2       924.2      852.8           575.6       647.9       701.5
             Bowling              25          35.0        51.8       71.8             30.0       28.4        39.9
               Boxing            2.5          31.3        10.7       72.8             64.7       22.3        30.7
             Breakout            1.5          36.8        86.2       13.6            17.7         6.3        10.2
            Centipede         3228          4401.4     20608.8    12314.5         4694.1       4097.5      4792.9
  Chopper Command           1036.7           827.2      3075.6     5070.3          1426.5       760.6       801.6
      Crazy Climber        70103.5         66061.6      9892.2    34344.0        76574.1      64980.6     54177.6
             Defender         4596          2877.9     10052.8     6126.1         3486.4       3260.8      3275.6
      Demon Attack           346.8          5541.9      1081.8      641.4          6503.6      4914.8      4836.6
        Double Dunk           -17.2          -19.0       -13.2        1.8           -15.9       -18.2       -18.3
               Enduro              0         364.9         0.0        1.4          1125.8       396.0       440.6
       Fishing Derby          -89.5          -81.6       -90.3      -72.2           -48.2       -84.2       -79.8
             Freeway               0          21.5         0.6       13.5             18.6       22.2        17.1
             Frostbite       218.9           339.1       925.1     2747.4           711.3       407.2       325.0
               Gopher        854.1          1111.2      4412.6     2432.3         1235.3       2292.4      3050.4
              Gravitar       215.8           154.7      1011.3     1257.0           218.9       121.9       108.9
            H.E.R.O.        4598.2          1050.7     14767.7    16265.3          5164.5      2223.3      3298.2
          Ice Hockey           -8.1           -4.5        -6.5       -1.6           -10.2       -11.1        -9.1
         James Bond            31.5          165.9       244.7      376.8           203.8        64.5        67.2
            Kangaroo           55.2          519.6      2465.7     2489.1           616.7       520.7       554.6
                 Krull      3627.6          6015.1      4555.2     5179.2         6700.7       8169.8      7399.3
     Kung Fu Master         6634.6         17166.1     12906.5    30568.1        21456.2      13874.7     18065.8
Montezuma’s Revenge              0.1           0.0        76.4       42.1              0.0        0.4         2.6
        Ms. Pac-Man             770         1657.0      3802.7     4142.8          1558.3      1289.9      1401.6
    Name This Game          2745.1          6380.2      4845.1     5532.0          7525.0      5378.5      5227.8
              Phoenix       2542.5          5357.0      5334.5     5756.5        11813.3       5771.2      6046.7
               Pitfall!       -43.9            0.0       -79.0        0.0              0.0       -4.4        -1.5
                 Pong         -20.3           -3.2       -20.0       20.4              6.6      -18.9       -13.3
          Private Eye          86.3          100.0      3963.8      162.2           100.0      1230.4        80.2
               Q*bert        438.9          2372.5     12500.4     7419.2           839.0      1812.4      2582.1
           River Raid       2312.6          3144.9      4195.0     5498.1          4871.8      2787.1      2671.0
        Road Runner          759.9          7285.4      5432.1    12661.4        24746.6       3133.1      6285.0
          Robot Tank             2.4          14.6         7.3       11.1              8.5       10.1         9.1
             Seaquest        514.1           618.7       711.6     1015.3          1192.2       611.7       574.3
                Skiing    -20002.7        -19818.0    -15278.9   -26340.7       -12762.4     -17055.7    -13880.4
               Solaris      2932.7          1343.0      8717.5     7201.0         1397.1       2460.0      3211.8
      Space Invaders            201          642.2      2027.8     1016.0           673.0       545.6       527.9
           Stargunner        613.6           604.8     14843.9     1171.4         1131.4        877.0       886.7
            Surround           -9.9           -9.7        -9.9       -7.9             -8.5       -9.8        -9.9
               Tennis         -23.8            0.0       -23.7       -1.8              0.0       -4.3         0.0
           Time Pilot       3683.5          1952.0     10751.3    10282.7         2430.2       2323.7      2576.0
          Tutankham          108.3           148.7        86.3      121.6           194.0       108.3       122.4
         Up’n Down          3322.3         18964.9     22320.8    39823.3        11856.2      11961.2     13308.4
              Venture              0           3.8         0.0        0.0              0.0       21.5        75.6
        Video Pinball      30548.5         14316.0     90507.7    22842.6        24254.5      11507.3     14178.9
      Wizard of Wor             876          401.4     12803.1     8480.7         1146.6        526.8       420.4
       Yars’ Revenge          9953          7614.1      5956.7    21490.5          9228.5      8884.4      8532.7
              Zaxxon           39.7          200.3      6288.1    10082.4          3123.5       278.3       168.3

                                              Table 3. Scores at 10 Million Frames
