# Quantifying Generalization in Reinforcement Learning

Source: https://arxiv.org/pdf/1812.02341

## Page 1

Quantifying Generalization in Reinforcement Learning


                                                             Karl Cobbe 1 Oleg Klimov 1 Chris Hesse 1 Taehoon Kim 1 John Schulman 1


                                                                  Abstract                               (Nichol et al., 2018), we seek to better quantify an agent’s
                                              In this paper, we investigate the problem of over-         ability to generalize.
                                              fitting in deep reinforcement learning. Among              To begin, we train agents on CoinRun, a procedurally gen-




arXiv:1812.02341v3 [cs.LG] 14 Jul 2019
                                              the most common benchmarks in RL, it is cus-               erated environment of our own design, and we report the
                                              tomary to use the same environments for both               surprising extent to which overfitting occurs. Using this
                                              training and testing. This practice offers rela-           environment, we investigate how several key algorithmic
                                              tively little insight into an agent’s ability to gen-      and architectural decisions impact the generalization per-
                                              eralize. We address this issue by using proce-             formance of trained agents.
                                              durally generated environments to construct dis-
                                              tinct training and test sets. Most notably, we in-         The main contributions of this work are as follows:
                                              troduce a new environment called CoinRun, de-
                                              signed as a benchmark for generalization in RL.             1. We show that the number of training environments re-
                                              Using CoinRun, we find that agents overfit to sur-             quired for good generalization is much larger than the
                                              prisingly large training sets. We then show that               number used by prior work on transfer in RL.
                                              deeper convolutional architectures improve gen-             2. We propose a generalization metric using the CoinRun
                                              eralization, as do methods traditionally found in              environment, and we show how this metric provides a
                                              supervised learning, including L2 regularization,              useful signal upon which to iterate.
                                              dropout, data augmentation and batch normaliza-
                                              tion.                                                       3. We evaluate the impact of different convolutional ar-
                                                                                                             chitectures and forms of regularization, finding that
                                                                                                             these choices can significantly improve generalization
                                         1. Introduction                                                     performance.

                                         Generalizing between tasks remains difficult for state of the
                                         art deep reinforcement learning (RL) algorithms. Although       2. Related Work
                                         trained agents can solve complex tasks, they struggle to        Our work is most directly inspired by the Sonic Benchmark
                                         transfer their experience to new environments. Agents that      (Nichol et al., 2018), which proposes to measure general-
                                         have mastered ten levels in a video game often fail catas-      ization performance by training and testing RL agents on
                                         trophically when first encountering the eleventh. Humans        distinct sets of levels in the Sonic the HedgehogTM video
                                         can seamlessly generalize across such similar tasks, but this   game franchise. Agents may train arbitrarily long on the
                                         ability is largely absent in RL agents. In short, agents be-    training set, but are permitted only 1 million timesteps at
                                         come overly specialized to the environments encountered         test time to perform fine-tuning. This benchmark was de-
                                         during training.                                                signed to address the problems inherent to “training on the
                                         That RL agents are prone to overfitting is widely appreci-      test set.”
                                         ated, yet the most common RL benchmarks still encourage         (Farebrother et al., 2018) also address this problem, ac-
                                         training and evaluating on the same set of environments.        curately recognizing that conflating train and test environ-
                                         We believe there is a need for more metrics that evalu-         ments has contributed to the lack of regularization in deep
                                         ate generalization by explicitly separating training and test   RL. They propose using different game modes of Atari
                                         environments. In the same spirit as the Sonic Benchmark         2600 games to measure generalization. They turn to su-
                                           1
                                             OpenAI, San Francisco, CA, USA. Correspondence to: Karl     pervised learning for inspiration, finding that both L2 reg-
                                         Cobbe <karl@openai.com>.                                        ularization and dropout can help agents learn more gener-
                                                                                                         alizable features.
                                         Proceedings of the 36 th International Conference on Machine
                                         Learning, Long Beach, California, PMLR 97, 2019. Copyright      (Packer et al., 2018) propose a different benchmark to mea-
                                         2019 by the author(s).                                          sure generalization using six classic environments, each of

## Page 2

Quantifying Generalization in Reinforcement Learning




                  Figure 1. Two levels in CoinRun. The level on the left is much easier than the level on the right.


which has been modified to expose several internal param-            3. Quantifying Generalization
eters. By training and testing on environments with differ-
ent parameter ranges, their benchmark quantifies agents’             3.1. The CoinRun Environment
ability to interpolate and extrapolate. (Zhang et al., 2018a)        We propose the CoinRun environment to evaluate the gen-
measure overfitting in continuous domains, finding that              eralization performance of trained agents. The goal of each
generalization improves as the number of training seeds in-          CoinRun level is simple: collect the single coin that lies
creases. They also use randomized rewards to determine               at the end of the level. The agent controls a character that
the extent of undesirable memorization.                              spawns on the far left, and the coin spawns on the far right.
Other works create distinct train and test environments us-          Several obstacles, both stationary and non-stationary, lie
ing procedural generation. (Justesen et al., 2018) use the           between the agent and the coin. A collision with an ob-
General Video Game AI (GVG-AI) framework to gener-                   stacle results in the agent’s immediate death. The only re-
ate levels from several unique games. By varying diffi-              ward in the environment is obtained by collecting the coin,
culty settings between train and test levels, they find that         and this reward is a fixed positive constant. The level ter-
RL agents regularly overfit to a particular training distri-         minates when the agent dies, the coin is collected, or after
bution. They further show that the ability to generalize to          1000 time steps.
human-designed levels strongly depends on the level gen-             We designed the game CoinRun to be tractable for existing
erators used during training.                                        algorithms. That is, given a sufficient number of training
(Zhang et al., 2018b) conduct experiments on procedurally            levels and sufficient training time, our algorithms learn a
generated gridworld mazes, reporting many insightful con-            near optimal policy for all CoinRun levels. Each level is
clusions on the nature of overfitting in RL agents. They find        generated deterministically from a given seed, providing
that agents have a high capacity to memorize specific levels         agents access to an arbitrarily large and easily quantifiable
in a given training set, and that techniques intended to miti-       supply of training data. CoinRun mimics the style of plat-
gate overfitting in RL, including sticky actions (Machado            former games like Sonic, but it is much simpler. For the
et al., 2018) and random starts (Hausknecht and Stone,               purpose of evaluating generalization, this simplicity can be
2015), often fail to do so.                                          highly advantageous.

In Section 5.4, we similarly investigate how injecting               Levels vary widely in difficulty, so the distribution of levels
stochasticity impacts generalization. Our work mirrors               naturally forms a curriculum for the agent. Two different
(Zhang et al., 2018b) in quantifying the relationship be-            levels are shown in Figure 1. See Appendix A for more de-
tween overfitting and the number of training environments,           tails about the environment and Appendix B for additional
though we additionally show how several methods, includ-             screenshots. Videos of a trained agent playing can be found
ing some more prevalent in supervised learning, can reduce           here, and environment code can be found here.
overfitting in our benchmark.
                                                                     3.2. CoinRun Generalization Curves
These works, as well as our own, highlight the growing
need for experimental protocols that directly address gen-           Using the CoinRun environment, we can measure how suc-
eralization in RL.                                                   cessfully agents generalize from a given set of training lev-

## Page 3

Quantifying Generalization in Reinforcement Learning



                  100           Nature-CNN                                              100           IMPALA-CNN
                   95                                                                    95
                   90                                                                    90


% Levels Solved                                                       % Levels Solved
                   85                                                                    85
                   80                                                                    80
                   75                                                                    75
                   70                                                                    70
                   65                                Train                               65                                Train
                                                     Test                                                                  Test
                   60                           104                                      60                           104
                        102        103                                                        102        103
                              # Training Levels                                                     # Training Levels
 (a) Final train and test performance of Nature-CNN agents after       (b) Final train and test performance of IMPALA-CNN agents af-
 256M timesteps, as a function of the number of training levels.       ter 256M timesteps, as a function of number of training levels.

 Figure 2. Dotted lines denote final mean test performance of the agents trained with an unbounded set of levels. The solid line and
 shaded regions represent the mean and standard deviation respectively across 5 seeds. Training sets are generated separately for each
 seed.


 els to an unseen set of test levels. Train and test levels are      independent of the number of levels in the training set. We
 drawn from the same distribution, so the gap between train          average gradients across all 8 workers on each mini-batch.
 and test performance determines the extent of overfitting.          We use γ = .999, as an optimal agent takes between 50 and
 As the number of available training levels grows, we ex-            500 timesteps to solve a level, depending on level difficulty.
 pect the performance on the test set to improve, even when          See Appendix D for a full list of hyperparameters.
 agents are trained for a fixed number of timesteps. At test
                                                                     Results are shown in Figure 2a. We collect each data point
 time, we measure the zero-shot performance of each agent
                                                                     by averaging the final agent’s performance across 10,000
 on the test set, applying no fine-tuning to the agent’s pa-
                                                                     episodes, where each episode samples a level from the ap-
 rameters.
                                                                     propriate set. We can see that substantial overfitting occurs
 We train 9 agents to play CoinRun, each on a training set           when there are less than 4,000 training levels. Even with
 with a different number of levels. During training, each            16,000 training levels, overfitting is still noticeable. Agents
 new episode uniformly samples a level from the appropri-            perform best when trained on an unbounded set of levels,
 ate set. The first 8 agents are trained on sets ranging from        when a new level is encountered in every episode. See Ap-
 of 100 to 16,000 levels. We train the final agent on an un-         pendix E for performance details.
 bounded set of levels, where each level is seeded randomly.
                                                                     Now that we have generalization curves for the baseline
 With 232 level seeds, collisions are unlikely. Although this
                                                                     architecture, we can evaluate the impact of various algo-
 agent encounters approximately 2M unique levels during
                                                                     rithmic and architectural decisions.
 training, it still does not encounter any test levels until test
 time. We repeat this whole experiment 5 times, regenerat-
 ing the training sets each time.                                    4. Evaluating Architectures
 We first train agents with policies using the same 3-layer          We choose to compare the convolutional architecture used
 convolutional architecture proposed by (Mnih et al., 2015),         in IMPALA (Espeholt et al., 2018) against our Nature-CNN
 which we henceforth call Nature-CNN. Agents are trained             baseline. With the IMPALA-CNN, we perform the same
 with Proximal Policy Optimization (Schulman et al., 2017;           experiments described in Section 3.2, with results shown
 Dhariwal et al., 2017) for a total of 256M timesteps across 8       in Figure 2b. We can see that across all training sets,
 workers. We train agents for the same number of timesteps           the IMPALA-CNN agents perform better at test time than

## Page 4

Quantifying Generalization in Reinforcement Learning

                  100                                                                                100

                   90                                                                                 90




% Levels Solved                                                                    % Levels Solved
                   80                                                                                 80

                   70                                                                                 70

                   60                                Nature                                           60                             Nature
                                                     IMPALA                                                            Train         IMPALA
                                                     IMPALA-Large                                                      Test          IMPALA-Large
                   50                                                                                 50
                        0.0    0.5     1.0     1.5      2.0     2.5                                        0.0   0.5    1.0    1.5     2.0   2.5
                                      Timesteps                 1e8                                                     Timesteps             1e8
(a) Performance of Nature-CNN and IMPALA-CNN agents dur-                           (b) Performance of Nature-CNN and IMPALA-CNN agents dur-
ing training, on an unbounded set of training levels.                              ing training, on a set of 500 training levels.

                          Figure 3. The lines and shaded regions represent the mean and standard deviation respectively across 3 runs.


Nature-CNN agents.                                                                layer. Results with this architecture are shown in Figure 3.
To evaluate generalization performance, one could train                           It is likely that further architectural tuning could yield even
agents on the unbounded level set and directly compare                            greater generalization performance. As is common in su-
learning curves. In this setting, it is impossible for an agent                   pervised learning, we expect much larger networks to have
to overfit to any subset of levels. Since every level is new,                     a higher capacity for generalization. In our experiments,
the agent is evaluated on its ability to continually general-                     however, we noticed diminishing returns increasing the
ize. For this reason, performance with an unbounded train-                        network size beyond IMPALA-Large, particularly as wall
ing set can serve as a reasonable proxy for the more explicit                     clock training time can dramatically increase. In any case,
train-to-test generalization performance. Figure 3a shows                         we leave further architectural investigation to future work.
a comparison between training curves for IMPALA-CNN
and Nature-CNN, with an unbounded set of training levels.                         5. Evaluating Regularization
As we can see, the IMPALA-CNN architecture is substan-
tially more sample efficient.                                                     Regularization has long played an significant role in su-
                                                                                  pervised learning, where generalization is a more immedi-
However, it is important to note that learning faster with
                                                                                  ate concern. Datasets always include separate training and
an unbounded training set will not always correlate posi-
                                                                                  test sets, and there are several well established regulariza-
tively with better generalization performance. In particu-
                                                                                  tion techniques for reducing the generalization gap. These
lar, well chosen hyperparameters might lead to improved
                                                                                  regularization techniques are less often employed in deep
training speed, but they are less likely to lead to improved
                                                                                  RL, presumably because they offer no perceivable benefits
generalization. We believe that directly evaluating gener-
                                                                                  in the absence of a generalization gap – that is, when the
alization, by training on a fixed set of levels, produces the
                                                                                  training and test sets are one and the same.
most useful metric. Figure 3b shows the performance of
different architectures when training on a fixed set of 500                       Now that we are directly measuring generalization in RL,
levels. The same training set is used across seeds.                               we have reason to believe that regularization will once
                                                                                  again prove effective. Taking inspiration from supervised
In both settings, it is clear that the IMPALA-CNN archi-
                                                                                  learning, we choose to investigate the impact of L2 regular-
tecture is better at generalizing across levels of CoinRun.
                                                                                  ization, dropout, data augmentation, and batch normaliza-
Given the success of the IMPALA-CNN, we experimented
                                                                                  tion in the CoinRun environment.
with several larger architectures, finding a deeper and wider
variant of the IMPALA architecture (IMPALA-Large) that                            Throughout this section we train agents on a fixed set of
performs even better. This architecture uses 5 residual                           500 CoinRun levels, following the same experimental pro-
blocks instead of 3, with twice as many channels at each                          cedure shown in Figure 3b. We have already seen that sub-

## Page 5

Quantifying Generalization in Reinforcement Learning

                  100                                                        100                                                       100

                   95                                                         95                                                        90




% Levels Solved                                            % Levels Solved                                           % Levels Solved
                   90                                                         90                                                        80

                   85                                                         85                                                        70
                                                                                                                                                                       Baseline
                                                                                                                                                                       Data Aug.
                   80                                                         80                                                        60                             Batch Norm.
                                            Train                                                         Train                                          Train         L2 (w = 10 4)
                                            Test                                                          Test                                           Test          All
                   75                                                         75                                                        50
                        0.0 0.5 1.0 1.5 2.0 2.5                                    0.00 0.05 0.10 0.15 0.20 0.25                             0.0   0.5    1.0    1.5     2.0    2.5
                               L2 Weight (w) 1e 4                                      Dropout Probability (p)                                            Timesteps              1e8

 (a) Final train and test performance after                 (b) Final train and test performance af-                 (c) The effect of using data augmentation,
 256M timesteps as a function of the L2                     ter 512M timesteps as a function of the                  batch normalization and L2 regularization
 weight penalty. Mean and standard devia-                   dropout probability. Mean and standard                   when training on 500 levels. Mean and
 tion is shown across 5 runs.                               deviation is shown across 5 runs.                        standard deviation is shown across 3 runs.

                                                    Figure 4. The impact of different forms of regularization.


 stantial overfitting occurs, so we expect this setting to pro-                                 slightly modified form of Cutout (Devries and Taylor,
 vide a useful signal for evaluating generalization. In all                                     2017). For each observation, multiple rectangular regions
 subsequent experiments, figures show the mean and stan-                                        of varying sizes are masked, and these masked regions are
 dard deviation across 3-5 runs. In these experiments, we                                       assigned a random color. See Appendix C for screenshots.
 use the original IMPALA-CNN architecture with 3 resid-                                         This method closely resembles domain randomization (To-
 ual blocks, but we notice qualitatively similar results with                                   bin et al., 2017), used in robotics to transfer from simula-
 other architectures.                                                                           tions to the real world. Figure 4c shows the boost this data
                                                                                                augmentation scheme provides in CoinRun. We expect that
 5.1. Dropout and L2 Regularization                                                             other methods of data augmentation would prove similarly
                                                                                                effective and that the effectiveness of any given augmenta-
 We first train agents with either dropout probability p ∈                                      tion will vary across environments.
 [0, 0.25] or with L2 penalty w ∈ [0, 2.5 × 10−4 ]. We train
 agents with L2 regularization for 256M timesteps, and we
                                                                                                5.3. Batch Normalization
 train agents with dropout for 512M timesteps. We do this
 since agents trained with dropout take longer to converge.                                     Batch normalization (Ioffe and Szegedy, 2015) is known to
 We report both the final train and test performance. The                                       have a substantial regularizing effect in supervised learning
 results of these experiments are shown in Figure 4. Both                                       (Luo et al., 2018). We investigate the impact of batch nor-
 L2 regularization and dropout noticeably reduce the gener-                                     malization on generalization, by augmenting the IMPALA-
 alization gap, though dropout has a smaller impact. Empir-                                     CNN architecture with batch normalization after every con-
 ically, the most effective dropout probability is p = 0.1 and                                  volutional layer. Training workers normalize with the
 the most effective L2 weight is w = 10−4 .                                                     statistics of the current batch, and test workers normalize
                                                                                                with a moving average of these statistics. We show the
 5.2. Data Augmentation                                                                         comparison to baseline generalization in Figure 4c. As
                                                                                                we can see, batch normalization offers a significant per-
 Data augmentation is often effective at reducing overfit-                                      formance boost.
 ting on supervised learning benchmarks. There have been a
 wide variety of augmentation transformations proposed for
                                                                                                5.4. Stochasticity
 images, including translations, rotations, and adjustments
 to brightness, contrast, or sharpness. (Cubuk et al., 2018)                                    We now evaluate the impact of stochasticity on generaliza-
 search over a diverse space of augmentations and train a                                       tion in CoinRun. We consider two methods, one varying
 policy to output effective data augmentations for a target                                     the environment’s stochasticity and one varying the pol-
 dataset, finding that different datasets often benefit from                                    icy’s stochasticity. First, we inject environmental stochas-
 different sets of augmentations.                                                               ticity by following -greedy action selection: with proba-
                                                                                                bility  at each timestep, we override the agent’s preferred
 We take a simple approach in our experiments, using a
                                                                                                action with a random action. In previous work, -greedy ac-

## Page 6

Quantifying Generalization in Reinforcement Learning

                  100                                                             100                                                       100
                                                                                   95                                                        95
                   90
                                                                                   90                                                        90


% Levels Solved                                                 % Levels Solved                                           % Levels Solved
                   80                                                              85                                                        85
                   70                                Train
                                                                                   80                                                        80
                                                     Test                          75                                                        75
                   60               kH = . 01       =0
                                    kH = . 01       = .075                         70        Train                                           70       Train
                                    kH = . 03       =0                                       Test                                                     Test
                   50                                                              65                                                        65
                        0   1   2      3        4      5                                0.00 0.02 0.04 0.06 0.08 0.10                             0.00 0.05 0.10 0.15 0.20
                                Timesteps              1e8                                    Entropy Bonus (kH)                                           Epsilon
(a) Comparison of -greedy and high en-                          (b) Final train and test performance                      (c) Final train and test performance for -
tropy bonus agents to baseline during                            for agents trained with different entropy                 greedy agents trained with different values
training.                                                        bonuses.                                                  of .

Figure 5. The impact of introducing stochasticity into the environment, via epsilon-greedy action selection and an entropy bonus. Train-
ing occurs over 512M timesteps. Mean and standard deviation is shown across 3 runs.


tion selection has been used both as a means to encourage                                            6. Additional Environments
exploration and as a theoretical safeguard against overfit-
ting (Bellemare et al., 2012; Mnih et al., 2013). Second, we                                         The preceding sections have revealed the high degree over-
control policy stochasticity by changing the entropy bonus                                           fitting present in one particular environment. We corrob-
in PPO. Note that our baseline agent already uses an en-                                             orate these results by quantifying overfitting on two addi-
tropy bonus of kH = .01.                                                                             tional environments: a CoinRun variant called CoinRun-
                                                                                                     Platforms and a simple maze navigation environment called
We increase training time to 512M timesteps as training                                              RandomMazes.
now proceeds more slowly. Results are shown in Figure 5.
It is clear that an increase in either the environment’s or the                                      We apply the same experimental procedure described in
policy’s stochasticity can improve generalization. Further-                                          Section 3.2 to both CoinRun-Platforms and RandomMazes,
more, each method in isolation offers a similar generaliza-                                          to determine the extent of overfitting. We use the orig-
tion boost. It is notable that training with increased stochas-                                      inal IMPALA-CNN architecture followed by an LSTM
ticity improves generalization to a greater extent than any                                          (Hochreiter and Schmidhuber, 1997), as memory is neces-
of the previously mentioned regularization methods. In                                               sary for the agent to explore optimally. These experiments
general, we expect the impact of these stochastic methods                                            further reveal how susceptible our algorithms are to over-
to vary substantially between environments; we would ex-                                             fitting.
pect less of a boost in environments whose dynamics are
already highly stochastic.

5.5. Combining Regularization Methods
We briefly investigate the effects of combining several of
the aforementioned techniques. Results are shown in Fig-
ure 4c. We find that combining data augmentation, batch
normalization, and L2 regularization yields slightly better
test time performance than using any one of them individ-
ually. However, the small magnitude of the effect suggests
                                                                                                     Figure 6. Levels from CoinRun-Platforms (left) and Random-
that these regularization methods are perhaps addressing                                             Mazes (right). In RandomMazes, the agent’s observation space
similar underlying causes of poor generalization. Further-                                           is shaded in green.
more, for unknown reasons, we had little success com-
bining -greedy action selection and high entropy bonuses
with other forms of regularization.                                                                  6.1. CoinRun-Platforms
                                                                                                     In CoinRun-Platforms, there are several coins that the agent
                                                                                                     attempts to collect within the 1000 step time-limit. Coins

## Page 7

Quantifying Generalization in Reinforcement Learning


                      16                                                                        100
                      14                                                                         95
                      12                                                                         90


                                                                              % Levels Solved
                                                                                                 85
        Level Score
                      10
                       8                                                                         80
                       6                                                                         75
                       4                                                                         70
                       2                          Train
                                                  Test
                                                                                                 65                          Train
                                                                                                                             Test
                       0                                                                         60
                           102   103 104 105                                                          103       104        105
                                 # Training Levels                                                          # Training Levels

Figure 7. Final train and test performance in CoinRun-Platforms       Figure 8. Final train and test performance in RandomMazes after
after 2B timesteps, as a function of the number of training levels.   256M timesteps, as a function of the number of training levels.


are randomly scattered across platforms in the level. Lev-            a constant reward is received. Figure 8 reveals particularly
els are a larger than in CoinRun, so the agent must actively          strong overfitting, with a sizeable generalization gap even
explore, sometimes retracing its steps. Collecting any coin           when training on 20,000 levels.
gives a reward of 1, and collecting all coins in a level gives
an additional reward of 9. Each level contains several mov-           6.3. Discussion
ing monsters that the agent must avoid. The episode ends
only when all coins are collected, when time runs out, or             In both CoinRun-Platforms and RandomMazes, agents
when the agent dies. See Appendix B for environment                   must learn to leverage recurrence and memory to optimally
screenshots.                                                          navigate the environment. The need to memorize and re-
                                                                      call past experience presents challenges to generalization
As CoinRun-Platforms is a much harder game, we train                  unlike those seen in CoinRun. It is unclear how well suited
each agent for a total of 2B timesteps. Figure 7 shows                LSTMs are to this task. We empirically observe that given
that overfitting occurs up to around 4000 training levels.            sufficient data and training time, agents using LSTMs even-
Beyond the extent of overfitting, it is also surprising that          tually converge to a near optimal policy. However, the rel-
agents’ training performance increases as a function of the           atively poor generalization performance raises the question
number of training levels, past a certain threshold. This             of whether different recurrent architectures might be better
is notably different from supervised learning, where train-           suited for generalization in these environments. This inves-
ing performance generally decreases as the training set be-           tigation is left for future work.
comes larger. We attribute this trend to the implicit cur-
riculum in the distribution of generated levels. With ad-
ditional training data, agents are more likely to learn skills
                                                                      7. Conclusion
that generalize even across training levels, thereby boosting         Our results provide insight into the challenges underlying
the overall training performance.                                     generalization in RL. We have observed the surprising ex-
                                                                      tent to which agents can overfit to a fixed training set. Us-
6.2. RandomMazes                                                      ing the procedurally generated CoinRun environment, we
                                                                      can precisely quantify such overfitting. With this metric,
In RandomMazes, each level consists of a randomly gener-
                                                                      we can better evaluate key architectural and algorithmic de-
ated square maze with dimension uniformly sampled from
                                                                      cisions. We believe that the lessons learned from this envi-
3 to 25. Mazes are generated using Kruskal’s algorithm
                                                                      ronment will apply in more complex settings, and we hope
(Kruskal, 1956). The environment is partially observed,
                                                                      to use this benchmark, and others like it, to iterate towards
with the agent observing the 9 × 9 patch of cells directly
                                                                      more generalizable agents.
surrounding its current location. At every cell is either a
wall, an empty space, the goal, or the agent. The episode
ends when the agent reaches the goal or when time expires
after 500 timesteps. The agent’s only actions are to move
to an empty adjacent square. If the agent reaches the goal,

## Page 8

Quantifying Generalization in Reinforcement Learning

References                                                     M. C. Machado, M. G. Bellemare, E. Talvitie, J. Ve-
                                                                ness, M. J. Hausknecht, and M. Bowling. Revisiting
M. G. Bellemare, Y. Naddaf, J. Veness, and M. Bowling.
                                                                the arcade learning environment: Evaluation protocols
 The arcade learning environment: An evaluation plat-
                                                                and open problems for general agents. J. Artif. Intell.
 form for general agents. CoRR, abs/1207.4708, 2012.
                                                                Res., 61:523–562, 2018. doi: 10.1613/jair.5699. URL
E. D. Cubuk, B. Zoph, D. Mané, V. Vasudevan, and Q. V.         https://doi.org/10.1613/jair.5699.
  Le. Autoaugment: Learning augmentation policies from
  data. CoRR, abs/1805.09501, 2018. URL http://                V. Mnih, K. Kavukcuoglu, D. Silver, A. Graves,
  arxiv.org/abs/1805.09501.                                      I. Antonoglou, D. Wierstra, and M. A. Riedmiller. Play-
                                                                 ing atari with deep reinforcement learning. CoRR,
T. Devries and G. W. Taylor. Improved regularization             abs/1312.5602, 2013.
  of convolutional neural networks with cutout. CoRR,
  abs/1708.04552, 2017. URL http://arxiv.org/                  V. Mnih, K. Kavukcuoglu, D. Silver, A. A. Rusu, J. Veness,
  abs/1708.04552.                                                 M. G. Bellemare, A. Graves, M. A. Riedmiller, A. Fid-
                                                                  jeland, G. Ostrovski, S. Petersen, C. Beattie, A. Sadik,
P. Dhariwal, C. Hesse, O. Klimov, A. Nichol, M. Plap-             I. Antonoglou, H. King, D. Kumaran, D. Wierstra,
   pert, A. Radford, J. Schulman, S. Sidor, Y. Wu, and            S. Legg, and D. Hassabis. Human-level control through
   P. Zhokhov. Openai baselines. https://github.                  deep reinforcement learning. Nature, 518(7540):529–
   com/openai/baselines, 2017.                                    533, 2015.
L. Espeholt, H. Soyer, R. Munos, K. Simonyan, V. Mnih,         A. Nichol, V. Pfau, C. Hesse, O. Klimov, and J. Schulman.
  T. Ward, Y. Doron, V. Firoiu, T. Harley, I. Dunning,           Gotta learn fast: A new benchmark for generalization
  S. Legg, and K. Kavukcuoglu. IMPALA: scalable dis-             in RL. CoRR, abs/1804.03720, 2018. URL http://
  tributed deep-rl with importance weighted actor-learner        arxiv.org/abs/1804.03720.
  architectures. CoRR, abs/1802.01561, 2018.
                                                               C. Packer, K. Gao, J. Kos, P. Krähenbühl, V. Koltun, and
J. Farebrother, M. C. Machado, and M. Bowling.
                                                                 D. Song. Assessing generalization in deep reinforcement
  Generalization and regularization in DQN. CoRR,
                                                                 learning. CoRR, abs/1810.12282, 2018.
  abs/1810.00123, 2018. URL http://arxiv.org/
  abs/1810.00123.                                              J. Schulman, F. Wolski, P. Dhariwal, A. Radford, and
M. J. Hausknecht and P. Stone. The impact of deter-               O. Klimov. Proximal policy optimization algorithms.
 minism on learning atari 2600 games. In Learning                 CoRR, abs/1707.06347, 2017.
 for General Competency in Video Games, Papers from            J. Tobin, R. Fong, A. Ray, J. Schneider, W. Zaremba,
 the 2015 AAAI Workshop, Austin, Texas, USA, January              and P. Abbeel. Domain randomization for transferring
 26, 2015., 2015. URL http://aaai.org/ocs/                        deep neural networks from simulation to the real world.
 index.php/WS/AAAIW15/paper/view/9564.                            CoRR, abs/1703.06907, 2017. URL http://arxiv.
S. Hochreiter and J. Schmidhuber. Long short-term mem-            org/abs/1703.06907.
   ory. Neural Computation, 9(8):1735–1780, 1997.
                                                               A. Zhang, N. Ballas, and J. Pineau. A dissection of over-
S. Ioffe and C. Szegedy. Batch normalization: Accelerat-         fitting and generalization in continuous reinforcement
   ing deep network training by reducing internal covariate      learning. CoRR, abs/1806.07937, 2018a.
   shift. CoRR, abs/1502.03167, 2015.
                                                               C. Zhang, O. Vinyals, R. Munos, and S. Bengio. A study
N. Justesen, R. R. Torrado, P. Bontrager, A. Khalifa, J. To-     on overfitting in deep reinforcement learning. CoRR,
  gelius, and S. Risi. Illuminating generalization in deep       abs/1804.06893, 2018b. URL http://arxiv.org/
  reinforcement learning through procedural level genera-        abs/1804.06893.
  tion. CoRR, abs/1806.10729, 2018.
J. B. Kruskal. On the shortest spanning subtree of a graph
   and the traveling salesman problem. In Proceedings
   of the American Mathematical Society, 7, pages 48–50,
   1956.
P. Luo, X. Wang, W. Shao, and Z. Peng. Towards under-
   standing regularization in batch normalization. CoRR,
   abs/1809.00846, 2018. URL http://arxiv.org/
   abs/1809.00846.

## Page 9

Quantifying Generalization in Reinforcement Learning

A. Level Generation and Environment Details                     A.3. RandomMazes
A.1. CoinRun                                                    As with the previous environments, agents receive a 64 ×
                                                                64×3 RGB observation at each timestep in RandomMazes.
Each CoinRun level has a difficulty setting from 1 to 3.        Given the visual simplicity of the environment, using such
To generate a new level, we first uniformly sample over         a larger observation space is clearly not necessary. How-
difficulties. Several choices throughout the level generation   ever, we chose to do so for the sake of consistency. We did
process are conditioned on this difficulty setting, including   conduct experiments with smaller observation spaces, but
the number of sections in the level, the length and height of   we noticed similar levels of overfitting.
each section, and the frequency of obstacles. We find that
conditioning on difficulty in this way creates a distribution
of levels that forms a useful curriculum for the agent. For
more efficient training, one could adjust the difficulty of
sampled levels based on the agent’s current skill, as done
in (Justesen et al., 2018). However, we chose not to do so
in our experiments, for the sake of simplicity.
At each timestep, the agent receives a 64 × 64 × 3 RGB
observation, centered on the agent. Given the game me-
chanics, an agent must know it’s current velocity in order
to act optimally. This requirement can be satisfied by us-
ing frame stacking or by using a recurrent model. Alterna-
tively, we can include velocity information in each observa-
tion by painting two small squares in the upper left corner,
corresponding to x and y velocity. In practice, agents can
adequately learn under any of these conditions. Directly
painting velocity information leads to the fastest learning,
and we report results on CoinRun using this method. We
noticed similar qualitative results using frame stacking or
recurrent models, though with unsurprisingly diminished
generalization performance.

A.2. CoinRun-Platforms
As with CoinRun, agents receive a 64 × 64 × 3 RGB ob-
servation at each timestep in CoinRun-Platforms. We don’t
paint any velocity information into observations in exper-
iments with CoinRun-Platforms; this information can be
encoded by the LSTM used in these experiments. Unlike
CoinRun, levels in CoinRun-Platforms have no explicit dif-
ficulty setting, so all levels are drawn from the same dis-
tribution. In practice, of course, some levels will still be
drastically easier than others.
It is worth emphasizing that CoinRun platforms is a much
more difficult game than CoinRun. We trained for 2B
timesteps in Figure 7, but even this was not enough time for
training to fully converge. We found that with unrestricted
training levels, training converged after approximately 6B
timesteps at a mean score of 20 per level. Although this
agent occasionally makes mistakes, it appears to be rea-
sonably near optimal performance. In particular, it demon-
strates a robust ability to explore the level.

## Page 10

Quantifying Generalization in Reinforcement Learning

B. Environment Screenshots
    CoinRun Difficulty 1 Levels:




    CoinRun Difficulty 2 Levels:




    Note: Images scaled to fit.

## Page 11

Quantifying Generalization in Reinforcement Learning

CoinRun Difficulty 3 Levels:




Note: Images scaled to fit.

## Page 12

Quantifying Generalization in Reinforcement Learning

CoinRun-Platforms Levels:




Note: Images scaled to fit.

## Page 13

Quantifying Generalization in Reinforcement Learning

C. Data Augmentation Screenshots
Example observations augmented with our modified version of Cutout (Devries and Taylor, 2017):




D. Hyperparameters and Settings
We used the following hyperparameters and settings in our baseline experiments with the 3 environments. Notably, we
forgo the LSTM in CoinRun, and we use more environments per worker in CoinRun-Platforms.

                                                CoinRun     CoinRun-Platforms     RandomMazes
                                γ                 .999             .999                  .999
                                λ                  .95              .95                   .95
                      # timesteps per rollout      256              256                   256
                        Epochs per rollout          3                3                      3
                     # minibatches per epoch        8                8                      8
                       Entropy bonus (kH )         .01              .01                   .01
                        Adam learning rate      5 × 10−4         5 × 10−4              5 × 10−4
                    # environments per worker       32               96                    32
                            # workers               8                8                     8
                             LSTM?                 No               Yes                   Yes

## Page 14

Quantifying Generalization in Reinforcement Learning

E. Performance
                 # Levels     Nature Train    Nature Test     IMPALA Train   IMPALA Test
                   100       99.45 ± 0.09     66.79 ± 1.09    99.39 ± 0.08    66.58 ± 1.91
                   500       97.85 ± 0.46     70.54 ± 0.62    99.16 ± 0.19    80.25 ± 1.07
                   1000       95.7 ± 0.65     72.51 ± 0.68    97.71 ± 1.04    84.84 ± 2.24
                   2000      92.65 ± 0.71      75.6 ± 0.28    97.82 ± 0.32    90.92 ± 0.45
                   4000      90.18 ± 1.04     78.35 ± 1.47     97.7 ± 0.19    95.87 ± 0.62
                   8000      88.94 ± 1.08     84.02 ± 0.96    98.13 ± 0.21    97.29 ± 1.04
                  12000      89.11 ± 0.58     86.41 ± 0.46    98.14 ± 0.56    97.51 ± 0.46
                  16000      89.24 ± 0.77     87.58 ± 0.79    98.04 ± 0.17    97.77 ± 0.68
                    ∞        90.87 ± 0.53      90.04 ± 0.9    98.11 ± 0.26    98.29 ± 0.16

                                       Table 1. CoinRun (across 5 seeds)


                                   # Levels       Train            Test
                                     100       14.04 ± 0.86    2.22 ± 0.2
                                     400       12.16 ± 0.11    5.74 ± 0.22
                                    1600       10.36 ± 0.35    8.91 ± 0.28
                                    6400       11.71 ± 0.73   11.38 ± 0.55
                                   25600       12.23 ± 0.49   12.21 ± 0.64
                                   102400      13.84 ± 0.82   13.75 ± 0.91
                                   409600      15.15 ± 1.01   15.18 ± 0.98
                                     ∞         15.96 ± 0.37   15.89 ± 0.47

                             Table 2. CoinRun-Platforms IMPALA (across 3 seeds)


                                   # Levels       Train            Test
                                    1000       92.09 ± 0.35    68.13 ± 1.3
                                    2000       93.57 ± 2.06   74.08 ± 1.25
                                    4000       92.94 ± 1.47   77.79 ± 1.87
                                    8000        98.47 ± 0.4   83.33 ± 0.66
                                   16000       99.19 ± 0.19   87.49 ± 1.45
                                   32000       98.62 ± 0.37    93.07 ± 1.0
                                   64000       98.64 ± 0.14   97.71 ± 0.24
                                   128000      99.06 ± 0.21    99.1 ± 0.34
                                   256000      98.97 ± 0.18   99.21 ± 0.11
                                     ∞         98.83 ± 0.71   99.36 ± 0.16

                               Table 3. RandomMazes IMPALA (across 3 seeds)
