# Leveraging Procedural Generation to Benchmark Reinforcement Learning

Source: https://arxiv.org/pdf/1912.01588

## Page 1

Leveraging Procedural Generation to Benchmark Reinforcement Learning


                                                                  Karl Cobbe 1 Christopher Hesse 1 Jacob Hilton 1 John Schulman 1


                                                                  Abstract                                or are they approximately memorizing specific trajectories?
                                              We introduce Procgen Benchmark, a suite of 16               There have been several investigations of generalization in
                                              procedurally generated game-like environments               RL (Farebrother et al., 2018; Packer et al., 2018; Zhang




arXiv:1912.01588v2 [cs.LG] 26 Jul 2020
                                              designed to benchmark both sample efficiency                et al., 2018a; Lee et al., 2019), but progress has largely
                                              and generalization in reinforcement learning. We            proved elusive. Arguably one of the principal setbacks has
                                              believe that the community will benefit from in-            been the lack of environments well-suited to measure gen-
                                              creased access to high quality training environ-            eralization. While previously mentioned studies (Zhang
                                              ments, and we provide detailed experimental pro-            et al., 2018c; Cobbe et al., 2019; Justesen et al., 2018; Ju-
                                              tocols for using this benchmark. We empirically             liani et al., 2019) reveal intriguing trends, it is hard to draw
                                              demonstrate that diverse environment distribu-              general conclusions from so few environments.
                                              tions are essential to adequately train and eval-           We seek the best of both worlds: a benchmark with over-
                                              uate RL agents, thereby motivating the exten-               all diversity comparable to the ALE, comprised of environ-
                                              sive use of procedural content generation. We               ments that fundamentally require generalization. We have
                                              then use this benchmark to investigate the effects          created Procgen Benchmark to fulfill this need. This bench-
                                              of scaling model size, finding that larger models           mark is ideal for evaluating generalization, as distinct train-
                                              significantly improve both sample efficiency and            ing and test sets can be generated for each environment.
                                              generalization.                                             This benchmark is also well-suited to evaluate sample ef-
                                                                                                          ficiency, as all environments pose diverse and compelling
                                                                                                          challenges for RL agents. The environments’ intrinsic di-
                                         1. Introduction                                                  versity demands that agents learn robust policies; overfit-
                                                                                                          ting to narrow regions in state space will not suffice. Put
                                         Generalization remains one of the most fundamental chal-
                                                                                                          differently, the ability to generalize becomes an integral
                                         lenges in deep reinforcement learning. In several recent
                                                                                                          component of success when agents are faced with ever-
                                         studies (Zhang et al., 2018c; Cobbe et al., 2019; Justesen
                                                                                                          changing levels. All environments are open-source and can
                                         et al., 2018; Juliani et al., 2019), agents exhibit the capac-
                                                                                                          be found at https://github.com/openai/procgen.
                                         ity to overfit to remarkably large training sets. This evi-
                                         dence raises the possibility that overfitting pervades classic
                                         benchmarks like the Arcade Learning Environment (ALE)            2. Procgen Benchmark
                                         (Bellemare et al., 2013), which has long served as a gold
                                                                                                          Procgen Benchmark consists of 16 unique environments
                                         standard in RL. While the diversity between games in the
                                                                                                          designed to measure both sample efficiency and generaliza-
                                         ALE is one of the benchmark’s greatest strengths, the low
                                                                                                          tion in reinforcement learning. These environments greatly
                                         emphasis on generalization presents a significant draw-
                                                                                                          benefit from the use of procedural content generation, the
                                         back. Previous work has sought to alleviate overfitting in
                                                                                                          algorithmic creation of a near-infinite supply of highly ran-
                                         the ALE by introducing sticky actions (Machado et al.,
                                                                                                          domized content. In these environments, employing proce-
                                         2018) or by embedding natural videos as backgrounds
                                                                                                          dural generation is far more effective than relying on fixed,
                                         (Zhang et al., 2018b), but these methods only superficially
                                                                                                          human-designed content.
                                         address the underlying problem — that agents perpetually
                                         encounter near-identical states. For each game the question      Procedural generation logic governs the level layout (John-
                                         must be asked: are agents robustly learning a relevant skill,    son et al., 2010), the selection of game assets, the loca-
                                           1
                                                                                                          tion and spawn times of entities, and other game-specific
                                             OpenAI, San Francisco, CA, USA. Correspondence to: Karl      details. To master any one of these environments, agents
                                         Cobbe <karl@openai.com>.
                                                                                                          must learn a policy that is robust across all axes of varia-
                                         Proceedings of the 37 th International Conference on Machine     tion. Learning such a policy is both more challenging and
                                         Learning, Vienna, Austria, PMLR 119, 2020. Copyright 2020 by     more relevant than overfitting to a handful of fixed levels.
                                         the author(s).

## Page 2

Leveraging Procedural Generation to Benchmark Reinforcement Learning

                                                                  difficulty setting available for those with limited access
                                                                  to compute power, as it reduces the resources required to
                                                                  train agents by roughly a factor of 8.


                                                                  Level Solvability: The procedural generation in each
                                                                  environment strives to make all levels solvable, but this is
                                                                  not strictly guaranteed. For each environment, greater than
                                                                  99% of levels are believed to be solvable.


                                                                  Emphasis on Visual Recognition and Motor Control:
                                                                  In keeping with precedent, environments mimic the style
                                                                  of many Atari and Gym Retro (Pfau et al., 2018) games.
                                                                  Performing well primarily depends on identifying critical
                                                                  assets in the observation space and enacting appropriate
                                                                  low level motor responses.


                                                                  Shared Action and Observation Space: To support a
                                                                  unified training pipeline, all environments use a discrete 15
                                                                  dimensional action space and produce 64 × 64 × 3 RGB
Figure 1. Screenshots from each game in Procgen Benchmark.
                                                                  observations. Some environments include no-op actions to
                                                                  accommodate the shared action space.
Screenshots from each environment are shown in Figure 1.
We note that the state transition function is deterministic in    Tunable Dependence on Exploration: These environ-
all environments.1                                                ments were designed to be tractable for baseline RL agents
                                                                  without the need for custom exploratory rewards. How-
2.1. Environment Desiderata                                       ever, many of these environments can be made into more
                                                                  challenging exploration tasks if desired. See Appendix B.1
We designed all environments to satisfy the following             for a discussion on evaluating exploration capability.
criteria.

                                                                  Tunable Dependence on Memory: These environments
High Diversity: Procedural generation logic is given              were designed to require minimal use of memory, in
maximal freedom, subject to basic design constraints. The         order to isolate the challenges in RL. However, several
diversity in the resulting level distributions presents agents    environments include variants that do test the use of
with meaningful generalization challenges.                        memory, as we discuss in Appendix B.2.

Fast Evaluation: Environment difficulty is calibrated such        By satisfying these requirements, we believe Procgen
that baseline agents make significant progress training           Benchmark will be a valuable tool in RL research. De-
over 200M timesteps. Moreover, the environments are               scriptions of each specific environment can be found in Ap-
optimized to perform thousands of steps per second on             pendix A.
a single CPU core, including the time required to ren-
der observations. This enables a fast experimental pipeline.
                                                                  2.2. Experimental Protocols
                                                                  By default, we train agents using Proximal Policy Op-
Tunable Difficulty: All environments support two well-
                                                                  timization (Schulman et al., 2017) for 200M timesteps.
calibrated difficulty settings: easy and hard. This difficulty
                                                                  While this timestep choice is arbitrary, it follows the prece-
refers to the level distribution and not to individual levels;
                                                                  dent set by the ALE. It is also experimentally convenient:
in both settings, the difficulty of individual levels has
                                                                  training for 200M timesteps with PPO on a single Proc-
high variance. Unless otherwise specified, we report
                                                                  gen environment requires approximately 24 GPU-hrs and
results using the hard difficulty setting. We make the easy
                                                                  60 CPU-hrs. We consider this a reasonable and practical
   1
    Although the Chaser environment is deterministic, the enemy   computational cost. To further reduce training time at the
AI will make pseudorandom decisions conditioned on the level      cost of experimental complexity, environments can be set to
seed.

## Page 3

Leveraging Procedural Generation to Benchmark Reinforcement Learning

                                           CoinRun                  StarPilot               CaveFlyer                Dodgeball
                                                                                   10.0                      10
                                   8                       20                       7.5
                                                           10                       5.0                       5
                                   6
                                                                                    2.5
                  FruitBot                 Chaser                    Miner                   Jumper                   Leaper                    Maze
                                                           20                         8                     10.0                     10.0
          20                       8
                                                                                                             7.5
  Score
                                                                                      6                                               7.5
                                                           15
          10                       6                                                  4                      5.0                      5.0
                                                           10                                                2.5
           0                       4                                                  2                                               2.5
                  BigFish        10.0
                                            Heist                   Climber                  Plunder                   Ninja                  BossFight
                                                          10.0                       20
          20                      7.5                                                                         8                       11
                                  5.0                      7.5                                                                        10
          10                                                                         10                       6
                                  2.5                      5.0                                                                         9
           0                                                                                                  4
               102 103 104 105          102 103 104 105          102 103 104 105          102 103 104 105          102 103 104 105          102 103 104 105

                                                                     Number of Levels                                                                Train
                                                                                                                                                     Test

Figure 2. Generalization performance in each environment as a function of training set size. We report the mean raw episodic return,
where each episode includes a single level. The mean and standard deviation is shown across 4 seeds.


the easy difficulty. We recommend training easy difficulty                         2.3. Hyperparameter Selection
environments for 25M timesteps, which requires approxi-
                                                                                   In deep RL, hyperparameter tuning is often the difference
mately 3 GPU-hrs with our implementation of PPO.
                                                                                   between great and mediocre results. Unfortunately, this
When evaluating sample efficiency, we train and test agents                        process can be costly in both time and computation. For
on the full distribution of levels in each environment. When                       those who are more comfortable with the existing ALE
evaluating generalization, we train on a finite set of levels                      benchmark, minimal hyperparameter tuning should be re-
and we test on the full distribution of levels. Unless other-                      quired to train on Procgen environments. This is partially
wise specified, we use a training set of 500 levels to evalu-                      by design, as Procgen Benchmark heavily draws inspira-
ate generalization in each environment. For easy difficulty                        tion from the ALE and Gym Retro. To provide a point of
environments, we recommend using training sets of 200                              comparison, we evaluate our Procgen-tuned implementa-
levels. We report results on easy difficulty environments in                       tion of PPO on the ALE, and we achieve competitive per-
Appendix I.                                                                        formance. Detailed results are shown in Appendix F.
When it is necessary to report a single score across Proc-                         As a convenience, we choose not to use any frame stacking
gen Benchmark, we calculate the mean normalized return.                            in Procgen experiments, as we find this only minimally im-
For each environment, we define the normalized return to                           pacts performance. See Appendix H for further discussion.
be Rnorm = (R − Rmin )/(Rmax − Rmin ), where R is                                  By default, we train agents with the convolutional architec-
the raw expected return and Rmin and Rmax are constants                            ture found in IMPALA (Espeholt et al., 2018), as we find
chosen to approximately bound R. Under this definition,                            this architecture strikes a reasonable balance between per-
the normalized return will almost always fall between 0                            formance and compute requirements. We note that smaller
and 1. We use the mean normalized return as it provides                            architectures often struggle to train when faced with the
a better signal than the median, and since there is no need                        high diversity of Procgen environments, a trend we explore
to be robust to outliers. We designed all environments to                          further in Section 4.
have similar difficulties in order to prevent a small subset
from dominating this signal. See Appendix C for a list of
normalization constants and a discussion on their selection.

## Page 4

Leveraging Procedural Generation to Benchmark Reinforcement Learning

                                                  CoinRun                   StarPilot                   CaveFlyer                  Dodgeball
                                       1200                                                   600                        240
                                                                  450
                                        900                                                   450                        180
                                        600                       300
                                                                                              300                        120
                                        300                       150                         150                         60
                                          0                         0                           0                          0
                      FruitBot                    Chaser                     Miner                       Jumper                     Leaper                     Maze
            750                         160                       240
                                                                                              240                         75                       180
                                        120
    Score
            500                                                   160
                                                                                              160                         50                       120
            250                          80                        80
                                                                                               80                         25                        60
              0                          40                         0                                                      0                         0
            250                           0                                                     0
                      BigFish                      Heist                    Climber                      Plunder                     Ninja                   BossFight
                                         32                       240                         240                        100                       100
            450
                                         24                       180                         180                         75                        75
            300                          16                                                                               50                        50
                                                                  120                         120
            150                           8                        60                          60                         25                        25
              0                           0                         0                           0                          0                         0
                  0              200          0             200         0               200         0              200         0             200         0            200

                                                                               Timesteps (M)                                                                       Train
                                                                                                                                                                   Test

Figure 3. Train and test performance when training with a deterministic sequence of levels. We report the mean raw episodic return,
where each episode may include many sequential levels. The mean and standard deviation is shown across 4 seeds.


3. Generalization Experiments                                                            3.2. An Ablation with Deterministic Levels
3.1. Level Requirements                                                                  To fully emphasize the significance of procedural genera-
                                                                                         tion, we conduct a simple ablation study. Instead of re-
We first evaluate the impact of training set size on general-                            sampling a new level at the start of every episode, we train
ization. For each environment, we construct several train-                               agents on a fixed sequence of levels. In each episode, the
ing sets ranging in size from 100 to 100,000 levels. We                                  agent begins on the first level. When the agent successfully
train agents for 200M timesteps on each training set using                               completes a level, it progresses to the next level. If the
PPO, and we measure performance on held out levels. Re-                                  agent fails at any point, the episode terminates. With this
sults are shown in Figure 2. See Appendix D for a list of                                setup, the agent can reach arbitrarily many levels, though
hyperparameters and Appendix E for test curves from each                                 in practice it rarely progresses beyond the 20th level in any
training set.                                                                            environment. This approximately mimics the training setup
We find that agents strongly overfit to small training sets                              of the ALE. To make training more tractable in this setting,
in almost all cases. To close the generalization gap, agents                             we use the easy environment difficulty.
need access to as many as 10,000 levels. A peculiar trend                                At test time, we simply remove the determinism in the level
emerges in many environments: past a certain threshold,                                  sequence, instead choosing level sequences at random. Re-
training performance improves as the training set grows.                                 sults are shown in Figure 3. We find that agents become
This runs counter to trends found in supervised learning,                                competent over the first several training levels in most envi-
where training performance commonly decreases with the                                   ronments, giving an illusion of meaningful progress. How-
size of the training set. We attribute this trend to the im-                             ever, test performance demonstrates that the agents have in
plicit curriculum provided by the distribution of levels. A                              fact learned almost nothing about the underlying level dis-
larger training set can improve training performance if the                              tribution. We believe this vast gap between train and test
agent learns to generalize even across levels in the training                            performance is worth highlighting. It reveals a crucial hid-
set. This effect was previously reported by (Cobbe et al.,                               den flaw in training on environments that follow a fixed se-
2019), and we now corroborate those results with a larger                                quence of levels. These results emphasize the importance
number of environments.                                                                  of both training and evaluating with diverse environment
                                                                                         distributions.

## Page 5

Leveraging Procedural Generation to Benchmark Reinforcement Learning

          8
                  CoinRun          15
                                            StarPilot                  CaveFlyer                Dodgeball
                                                                                        8
          7                        12                          4
                                    9                                                   6                                               0.5
          6                                                    3
                                    6                                                   4
          5                                                    2
                                    3                                                   2
          4                                                    1
                  FruitBot                  Chaser                      Miner                    Jumper                                 0.4




                                                                                                                Mean Normalized Score
                                    8
         15                         6                         16                        6
         10                                                   12                        4
                                    4                          8
          5
                                    2                          4                        2                                               0.3
          0

 Score            Leaper                     Maze
                                                              12
                                                                        BigFish         5
                                                                                                  Heist
          8                                                    9                        4                                               0.2
          6                         6
                                                               6                        3
          4                         4                                                   2
                                                               3
          2                                                                             1
                                                               0
                                                                                                                                        0.1
                  Climber                   Plunder                      Ninja                  BossFight
                                    7                          8
          8                                                                             9
                                    6                          6
          6
          4
                                    5
                                                               4
                                                                                        6
                                                                                        3                                               0.0                                           Train
          2
                                    4
                                    3                          2                        0                                                                                             Test
              0              200        0               200        0              200       0             200
                                                                                                                                              0   25   50    75   100   125   150   175   200
                                              Timesteps (M)                                           Train
                                                                                                      Test                                                  Timesteps (M)
Figure 4. Generalization performance from 500 levels in each environment. The mean and standard deviation is shown across 3 seeds.


3.3. 500 Level Generalization                                                                                   The first 3 models use the convolutional architecture found
                                                                                                                in IMPALA (Espeholt et al., 2018) with the number of con-
Due to the high computational cost, it is impractical to reg-
                                                                                                                volutional channels at each layer scaled by 1, 2 or 4. Note
ularly run the experiments described in Section 3.1. To
                                                                                                                that scaling the number of channels by k results in scaling
benchmark generalization, we recommend training on 500
                                                                                                                the total parameter count by approximately k 2 . The final
levels from each environment and testing on held out lev-
                                                                                                                model uses the smaller and more basic convolutional archi-
els, as in (Cobbe et al., 2019). We choose this training set
                                                                                                                tecture found in (Mnih et al., 2015), which we call Nature-
size to be near the region where generalization begins to
                                                                                                                CNN. We include this architecture as it is often used to train
take effect, as seen in Figure 2. At test time, we measure
                                                                                                                agents in the ALE.
agents’ zero-shot performance averaged over unseen lev-
els. When evaluating generalization, we do not explicitly                                                       We train the Nature-CNN model with the same learning
restrict the duration of training, though in practice we still                                                  rate as the smallest IMPALA model. When we scale the
train for 200M timesteps.                                                                                       number of IMPALA channels by k, we also scale the learn-
                                                                                                                ing rate by √1k to match the scaling of the weights, ini-
Baseline results are shown in Figure 4. We see a high
                                                                                                                tialized with the method from (Glorot and Bengio, 2010).
amount of overfitting in most environments. In some en-
                                                                                                                The learning rate is the only hyperparameter we vary be-
vironments, the generalization gap is relatively small only
                                                                                                                tween architectures. We performed sweeps over other hy-
because both training and test performance are poor, as dis-
                                                                                                                perparameters, including the batch size and the number of
cussed in Section 3.1. In any case, we expect to see sig-
                                                                                                                epochs per rollout, and we found no other obvious gains.
nificant improvement on test performance as we develop
agents more capable of generalization.                                                                          Results are shown in Figure 5. We find that larger architec-
                                                                                                                tures significantly improve both sample efficiency and gen-
4. Scaling Model Size                                                                                           eralization. It is notable that the small Nature-CNN model
                                                                                                                almost completely fails to train. These results align with
We now investigate how scaling model size impacts both                                                          the results from (Cobbe et al., 2019), and we now establish
sample efficiency and generalization in RL. We conduct                                                          that this trend holds across many diverse environments. Al-
these experiments to demonstrate the usefulness of Proc-                                                        though larger models offer fairly consistent improvements,
gen Benchmark metrics, and because this is a compelling                                                         we note that some environments benefit from the larger
topic in its own right. We follow the experimental proto-                                                       models to a greater extent. See Appendix G for detailed
cols described in Section 2.2, evaluating the performance                                                       training curves from each environment.
of 4 different models on both sample efficiency and gener-
alization.

## Page 6

Leveraging Procedural Generation to Benchmark Reinforcement Learning

                        1.0                                                                               1.0
                                  IMPALA-CNN × 1                                                                    IMPALA-CNN × 1         Train
                                  IMPALA-CNN × 2                                                                    IMPALA-CNN × 2         Test
                                  IMPALA-CNN × 4                                                                    IMPALA-CNN × 4
                        0.8       Nature-CNN                                                              0.8       Nature-CNN




Mean Normalized Score                                                             Mean Normalized Score
                        0.6                                                                               0.6



                        0.4                                                                               0.4



                        0.2                                                                               0.2



                        0.0                                                                               0.0
                              0    25    50    75   100   125   150   175   200                                 0    25   50    75   100      125   150   175   200
                                              Timesteps (M)                                                                    Timesteps (M)
   Figure 5. Performance of different model sizes, measuring both sample efficiency (left) and generalization (right). The mean and stan-
   dard deviation is shown across 3 seeds.


   5. Comparing Algorithms                                                        Rainbow’s low performance in some environments, though
                                                                                  we consider this an interesting avenue for further research.
   We next compare our implementation of PPO to our im-
   plementation of Rainbow (Hessel et al., 2018) on Procgen
   Benchmark. We evaluate sample efficiency, training and                         6. Related Work
   testing on the full distribution of levels in each environ-                    Many recent RL benchmarks grapple with generalization in
   ment. As with PPO, we train Rainbow agents using the                           different ways. The Sonic benchmark (Nichol et al., 2018)
   IMPALA convolutional architecture, collecting experience                       was designed to measure generalization in RL by separat-
   from 64 parallel environment copies into a single replay                       ing levels of the Sonic the HedgehogTM video game into
   buffer. We first experimented with the default Rainbow                         training and test sets. However, RL agents struggled to gen-
   hyperparameters (with an appropriate choice for distribu-                      eralize from the few available training levels, and progress
   tional min/max values), but we found that agents struggled                     was hard to measure. The CoinRun environment (Cobbe
   to learn any non-trivial behaviour. We hypothesize that the                    et al., 2019) addressed this concern by procedurally gener-
   diversity of our environments can lead to high variance gra-                   ating large training and test sets to better measure gener-
   dients that promote instability. We therefore reduced gradi-                   alization. CoinRun serves as the inaugural environment in
   ent variance by running the algorithm on 8 parallel workers,                   Procgen Benchmark.
   using shared model parameters and averaging gradients be-
   tween workers. This greatly improved performance.                              The General Video Game AI (GVG-AI) framework (Perez-
                                                                                  Liebana et al., 2018) has also encouraged the use of proce-
   To improve wall-clock time for Rainbow, we also increased                      dural generation in deep RL. Using 4 procedurally gener-
   the batch size and decreased the update frequency each by                      ated environments based on classic video games, (Justesen
   a factor of 16, while increasing the learning rate by a factor                 et al., 2018) measured generalization across different level
   of 4. While this change significantly reduced wall-clock                       distributions, finding that agents strongly overfit to their
   training time, it did not adversely impact performance. We                     particular training set. Environments in Procgen Bench-
   confirmed that the new learning rate was roughly optimal                       mark are designed in a similar spirit, with two of the en-
   by sweeping over nearby learning rates. See Appendix D                         vironments (Miner and Leaper) drawing direct inspiration
   for a full list of Rainbow hyperparameters.                                    from this work.
   Results are shown in Figure 6. PPO performs much more                          The Obstacle Tower environment (Juliani et al., 2019) at-
   consistently across the benchmark, though Rainbow offers                       tempts to measure generalization in vision, control, and
   a significant improvement in several environments. We’re                       planning using a 3D, 3rd person, procedurally generated
   not presently able to diagnose the instability that leads to                   environment. Success requires agents to solve both low-

## Page 7

Leveraging Procedural Generation to Benchmark Reinforcement Learning

                                                  CoinRun                  StarPilot                  CaveFlyer                  Dodgeball
                                                                  32                                                    12
                                          8                                                   9                          9
                                                                  24
                                          6                       16                          6                          6
                                          4                        8                                                     3
                                                                                              3
                                          2                        0                                                     0
                         FruitBot                 Chaser                    Miner                      Jumper                     Leaper                      Maze
                24                        8                                                   8                          9
                                                                  16                                                                                9
                18                                                                            6

        Score
                                          6                       12                                                     6                          6
                12                                                 8                          4
                                          4                                                                              3
                 6                                                                            2                                                     3
                                          2                        4
                 0                                                                                                       0
                                                                   0                          0
                         BigFish                   Heist                   Climber                     Plunder                     Ninja           12
                                                                                                                                                            BossFight
                32                        9                        9                         20                          9
                24                                                                                                                                  9
                                          6                        6                         15                          6
                16                                                                           10                                                     6
                                          3                        3                                                     3                          3
                 8                                                                            5
                 0                                                 0                                                                                0
                                          0                                                   0                          0
                     0     100      200       0     100     200        0      100      200        0      100      200        0      100      200        0      100      200

                                                                              Timesteps (M)                                                                     PPO
                                                                                                                                                                Rainbow

Figure 6. A comparison between Rainbow and PPO. In both cases, we train and test on the full distribution of levels from each environ-
ment. The mean and standard deviation is shown across 3 seeds.


level control and high-level planning problems. While                                    Animal-AI Environment, the shared physics and mechanics
studying generalization in a single complex environment                                  between train and test environments gives rise to the plau-
offers certain advantages, we opted to design many hetero-                               sible expectation of generalization, even when the details
geneous environments for Procgen Benchmark.                                              of the test task are novel.
bsuite (Osband et al., 2019) is a set of simple environments
designed to serve as “an MNIST for reinforcement learn-                                  7. Conclusion
ing.” Each environment targets a small number of core
                                                                                         Training agents capable of generalizing across environ-
RL capabilities, including the core capability of general-
                                                                                         ments remains one of the greatest challenges in reinforce-
ization. bsuite includes a single environment that requires
                                                                                         ment learning. We’ve designed Procgen Benchmark to help
visual generalization in the form of an MNIST contextual
                                                                                         the community to contend with this challenge. The intrin-
bandit, whereas visual generalization is a primary source of
                                                                                         sic diversity within level distributions makes this bench-
difficulty across all Procgen environments.
                                                                                         mark ideal for evaluating both generalization and sample
Safety Gym (Achiam et al., 2019) provides a suite of                                     efficiency in RL. We expect many insights gleaned from
benchmark environments designed for studying safe explo-                                 this benchmark to apply in more complex settings, and we
ration and constrained RL. While generalization is not an                                look forward to leveraging these environments to design
explicit focus of this benchmark, all Safety Gym environ-                                more capable and efficient algorithms.
ments perform extensive randomization to prevent agents
from overfitting to specific environment layouts. In doing                               References
so, these environments enforce a need for generalization.
                                                                                         J. Achiam, A. Ray, and D. Amodei. Safety gym. https:
The Animal-AI Environment (Beyret et al., 2019) uses                                        //openai.com/blog/safety-gym/, 2019.
tasks inspired by the animal cognition literature to evalu-
ate agent intelligence. Since these tests are not encountered                            M. G. Bellemare, Y. Naddaf, J. Veness, and M. Bowling.
during training, high performance depends on generalizing                                 The arcade learning environment: An evaluation plat-
well from the specific training configurations. The use of a                              form for general agents. Journal of Artificial Intelligence
single unified environment makes the prospect of general-                                 Research, 47:253–279, jun 2013.
ization significantly more plausible.
Meta-World (Yu et al., 2019) proposes several meta-                                      B. Beyret, J. Hern’andez-Orallo, L. Cheke, M. Halina,
learning benchmarks, using up to 50 unique continuous                                      M. Shanahan, and M. Crosby. The animal-ai environ-
control environments for training and testing. As with the                                 ment: Training and testing animal-like artificial cogni-
                                                                                           tion. 2019.

## Page 8

Leveraging Procedural Generation to Benchmark Reinforcement Learning

K. Cobbe, O. Klimov, C. Hesse, T. Kim, and J. Schul-             M. C. Machado, M. G. Bellemare, E. Talvitie, J. Veness,
  man. Quantifying generalization in reinforcement learn-         M. J. Hausknecht, and M. Bowling. Revisiting the ar-
  ing. In Proceedings of the 36th International Con-              cade learning environment: Evaluation protocols and
  ference on Machine Learning, ICML 2019, 9-15 June               open problems for general agents. Journal of Artificial
  2019, Long Beach, California, USA, pages 1282–1289,             Intelligence Research, 61:523–562, 2018.
  2019. URL http://proceedings.mlr.press/
  v97/cobbe19a.html.                                             V. Mnih, K. Kavukcuoglu, D. Silver, A. A. Rusu, J. Veness,
                                                                    M. G. Bellemare, A. Graves, M. A. Riedmiller, A. Fid-
L. Espeholt, H. Soyer, R. Munos, K. Simonyan, V. Mnih,              jeland, G. Ostrovski, S. Petersen, C. Beattie, A. Sadik,
  T. Ward, Y. Doron, V. Firoiu, T. Harley, I. Dunning,              I. Antonoglou, H. King, D. Kumaran, D. Wierstra,
  S. Legg, and K. Kavukcuoglu. IMPALA: scalable dis-                S. Legg, and D. Hassabis. Human-level control through
  tributed deep-rl with importance weighted actor-learner           deep reinforcement learning. Nature, 518(7540):529–
  architectures. CoRR, abs/1802.01561, 2018.                        533, 2015.
J. Farebrother, M. C. Machado, and M. Bowling.
                                                                 A. Nichol, V. Pfau, C. Hesse, O. Klimov, and J. Schulman.
  Generalization and regularization in DQN. CoRR,
                                                                   Gotta learn fast: A new benchmark for generalization
  abs/1810.00123, 2018. URL http://arxiv.org/
                                                                   in RL. CoRR, abs/1804.03720, 2018. URL http://
  abs/1810.00123.
                                                                   arxiv.org/abs/1804.03720.
X. Glorot and Y. Bengio. Understanding the difficulty of
  training deep feedforward neural networks. In Proceed-         I. Osband, Y. Doron, M. Hessel, J. Aslanides, E. Sezener,
  ings of the thirteenth international conference on artifi-        A. Saraiva, K. McKinney, T. Lattimore, C. Szepesvári,
  cial intelligence and statistics, pages 249–256, 2010.            S. Singh, B. Van Roy, R. Sutton, D. Silver, and H. van
                                                                    Hasselt. Behaviour suite for reinforcement learning.
M. Hessel, J. Modayil, H. Van Hasselt, T. Schaul, G. Os-            2019.
 trovski, W. Dabney, D. Horgan, B. Piot, M. Azar, and
 D. Silver. Rainbow: Combining improvements in deep              C. Packer, K. Gao, J. Kos, P. Krähenbühl, V. Koltun, and
 reinforcement learning. In Thirty-Second AAAI Confer-             D. Song. Assessing generalization in deep reinforcement
 ence on Artificial Intelligence, 2018.                            learning. CoRR, abs/1810.12282, 2018.
S. Hochreiter and J. Schmidhuber. Long short-term mem-           D. Perez-Liebana, J. Liu, A. Khalifa, R. D. Gaina, J. To-
   ory. Neural Computation, 9(8):1735–1780, 1997.                  gelius, and S. M. Lucas. General video game ai:
L. Johnson, G. N. Yannakakis, and J. Togelius. Cellular au-        a multi-track framework for evaluating agents, games
   tomata for real-time generation of infinite cave levels. In     and content generation algorithms. arXiv preprint
   Proceedings of the 2010 Workshop on Procedural Con-             arXiv:1802.10363, 2018.
   tent Generation in Games, page 10. ACM, 2010.
                                                                 V. Pfau, A. Nichol, C. Hesse, L. Schiavo, J. Schulman,
A. Juliani, A. Khalifa, V.-P. Berges, J. Harper, H. Henry,         and O. Klimov. Gym retro. https://openai.com/
  A. Crespi, J. Togelius, and D. Lange. Obstacle tower: A          blog/gym-retro/, 2018.
  generalization challenge in vision, control, and planning.
  arXiv preprint arXiv:1902.01378, 2019.                         J. Schulman, F. Wolski, P. Dhariwal, A. Radford, and
                                                                    O. Klimov. Proximal policy optimization algorithms.
N. Justesen, R. R. Torrado, P. Bontrager, A. Khalifa, J. To-        CoRR, abs/1707.06347, 2017.
  gelius, and S. Risi. Illuminating generalization in deep
  reinforcement learning through procedural level genera-        T. Yu, D. Quillen, Z. He, R. Julian, K. Hausman,
  tion. CoRR, abs/1806.10729, 2018.                                C. Finn, and S. Levine. Meta-world: A benchmark
                                                                   and evaluation for multi-task and meta-reinforcement
D. P. Kingma and J. Ba. Adam: A method for stochastic
                                                                   learning, 2019.    URL https://github.com/
  optimization. arXiv preprint arXiv:1412.6980, 2014.
                                                                   rlworkgroup/metaworld.
J. B. Kruskal. On the shortest spanning subtree of a graph
   and the traveling salesman problem. In Proceedings            A. Zhang, N. Ballas, and J. Pineau. A dissection of over-
   of the American Mathematical Society, 7, pages 48–50,           fitting and generalization in continuous reinforcement
   1956.                                                           learning. CoRR, abs/1806.07937, 2018a.

K. Lee, K. Lee, J. Shin, and H. Lee. A simple randomiza-         A. Zhang, Y. Wu, and J. Pineau. Natural environment
  tion technique for generalization in deep reinforcement          benchmarks for reinforcement learning. arXiv preprint
  learning. arXiv preprint arXiv:1910.05396, 2019.                 arXiv:1811.06032, 2018b.

## Page 9

Leveraging Procedural Generation to Benchmark Reinforcement Learning

C. Zhang, O. Vinyals, R. Munos, and S. Bengio. A study
  on overfitting in deep reinforcement learning. CoRR,
  abs/1804.06893, 2018c. URL http://arxiv.org/
  abs/1804.06893.

## Page 10

Leveraging Procedural Generation to Benchmark Reinforcement Learning

A. Environment Descriptions                                      A.4. Dodgeball
In all environments, procedural generation controls the se-      Loosely inspired by the Atari game “Berzerk”. The player
lection of game assets and backgrounds, though some en-          spawns in a room with walls and enemies. Touching a wall
vironments include a more diverse pool of assets and back-       loses the game and ends the episode. The player moves rel-
grounds than others. When procedural generation must             atively slowly and can navigate throughout the room. There
place entities, it generally samples from the uniform distri-    are enemies which also move slowly and which will occa-
bution over valid locations, occasionally subject to game-       sionally throw balls at the player. The player can also throw
specific constraints. Several environments use cellular au-      balls, but only in the direction they are facing. If all ene-
tomata (Johnson et al., 2010) to generate diverse level lay-     mies are hit, the player can move to the unlocked platform
outs.                                                            and earn a significant level completion bonus.
                                                                 Procedural generation controls the level layout by recur-
A.1. CoinRun                                                     sively generating room-like structures. It also controls the
A simple platformer. The goal is to collect the coin at the      quantity and configuration of enemies.
far right of the level, and the player spawns on the far left.
The player must dodge stationary saw obstacles, enemies          A.5. FruitBot
that pace back and forth, and chasms that lead to death.
                                                                 A scrolling game where the player controls a robot that
Note that while the previously released version of CoinRun
                                                                 must navigate between gaps in walls and collect fruit along
painted velocity information directly onto observations, the
                                                                 the way. The player receives a positive reward for collect-
current version does not. This makes the environment sig-
                                                                 ing a piece of fruit, and a larger negative reward for mis-
nificantly more difficult.
                                                                 takenly collecting a non-fruit object. On expectation, half
Procedural generation controls the number of platform sec-       of the spawned objects are fruit (positive reward) and half
tions, their corresponding types, the location of crates, and    are non-fruit (negative reward). The player receives a large
the location and types of obstacles.                             reward if they reach the end of the level. Occasionally the
                                                                 player must use a key to unlock gates which block the way.
A.2. StarPilot                                                   Procedural generation controls the level layout by sequen-
A simple side scrolling shooter game. All enemies fire           tially generating barriers with randomly-sized gaps. It also
projectiles that directly target the player, so an inability     controls the quantity and configuration of fruit and non-
to dodge quickly leads to the player’s demise. There are         fruit objects, as well as the placement of gates.
fast and slow enemies, stationary turrets with high health,
clouds which obscure player vision, and impassable mete-         A.6. Chaser
ors.
                                                                 Inspired by the Atari game “MsPacman”. The player must
Procedural generation controls the spawn timing of all en-       collect all the green orbs in the level. 3 large stars spawn
emies and obstacles, along with their corresponding types.       that will make enemies vulnerable for a short time when
                                                                 collected. A collision with an enemy that isn’t vulnerable
A.3. CaveFlyer                                                   results in the player’s death. When a vulnerable enemy is
                                                                 eaten, an egg spawns somewhere on the map that will hatch
The player controlling a starship must navigate a network        into a new enemy after a short time, keeping the total num-
of caves to reach the goal (a friendly starship). Player         ber of enemies constant. The player receives a small reward
movement mimics the Atari game “Asteroids”: the ship             for collecting each orb and a large reward for completing
can rotate and travel forward or backward along the cur-         the level.
rent axis. The majority of the reward comes from success-
fully reaching the goal, though additional reward can be         Procedural generation controls the level layout by generat-
collected by destroying target objects along the way with        ing mazes using Kruskal’s algorithm (Kruskal, 1956), and
the ship’s lasers. There are stationary and moving lethal        then removing walls until no dead-ends remain. The large
obstacles throughout the level.                                  stars are constrained to spawn in different quadrants. Initial
                                                                 enemy spawn locations are randomly selected.
Procedural generation controls the level layout via cellular
automata, as well as the configuration of all enemies, tar-      A.7. Miner
gets, obstacles, and the goal.
                                                                 Inspired by the classic game “BoulderDash”. The player, a
                                                                 robot, can dig through dirt to move throughout the world.
                                                                 The world has gravity, and dirt supports boulders and dia-

## Page 11

Leveraging Procedural Generation to Benchmark Reinforcement Learning

monds. Boulders and diamonds will fall through free space          A.11. BigFish
and roll off each other. If a boulder or a diamond falls on
                                                                   The player starts as a small fish and becomes bigger by
the player, the game is over. The goal is to collect all the di-
                                                                   eating other fish. The player may only eat fish smaller than
amonds in the level and then proceed through the exit. The
                                                                   itself, as determined solely by width. If the player comes
player receives a small reward for collecting a diamond and
                                                                   in contact with a larger fish, the player is eaten and the
a larger reward for completing the level.
                                                                   episode ends. The player receives a small reward for eating
Procedural generation controls the position of all boulders,       a smaller fish and a large reward for becoming bigger than
diamonds, and the exit. No objects may spawn adjacent              all other fish, at which point the episode ends.
to the player. An approximately fixed quantity of boulders
                                                                   Procedural generation controls the spawn timing and posi-
and diamonds spawn in each level.
                                                                   tion of all fish.
A.8. Jumper
                                                                   A.12. Heist
A platformer with an open world layout. The player, a
                                                                   The player must steal the gem hidden behind a network of
bunny, must navigate through the world to find the carrot.
                                                                   locks. Each lock comes in one of three colors, and the nec-
It might be necessary to ascend or descend the level to do
                                                                   essary keys to open these locks are scattered throughout the
so. The player is capable of “double jumping”, allowing it
                                                                   level. The level layout takes the form of a maze. Once the
to navigate tricky layouts and reach high platforms. There
                                                                   player collects a key of a certain color, the player may open
are spike obstacles which will destroy the player on con-
                                                                   the lock of that color. All keys in the player’s possession
tact. The screen includes a compass which displays direc-
                                                                   are shown in the top right corner of the screen.
tion and distance to the carrot. The only reward in the game
comes from collect the carrot, at which point the episode          Procedural generation controls the level layout by gener-
ends.                                                              ating mazes using Kruskal’s algorithm (Kruskal, 1956).
                                                                   Locks and keys are randomly placed, subject to solvabil-
Procedural generation controls the level layout via cellu-
                                                                   ity constraints.
lar automata, which is seeded with a maze-like structure.
Long flat vertical edges are intentionally perturbed to avoid
unsolvable levels, as the player can take advantage of ir-         A.13. Climber
regular ledges on vertical walls. Obstacles cannot spawn           A simple platformer. The player must climb a sequence of
adjacent to each other, as this could create impassable con-       platforms, collecting stars along the way. A small reward
figurations.                                                       is given for collecting a star, and a larger reward is given
                                                                   for collecting all stars in a level. If all stars are collected,
A.9. Leaper                                                        the episode ends. There are lethal flying monsters scattered
                                                                   throughout the level.
Inspired by the classic game “Frogger”. The player must
cross several lanes to reach the finish line and earn a re-        Procedural generation controls the level layout by sequen-
ward. The first group of lanes contains cars which must            tially generating reachable platforms. Enemies and stars
be avoided. The second group of lanes contains logs on a           spawn near each platform with fixed probabilities, except
river. The player must hop from log to log to cross the river.     when spawning an enemy would lead to an unsolvable con-
If the player falls in the river, the episode ends.                figuration. The final platform always contains a star.
Procedural generation controls the number of lanes of both
roads and water, with these choices being positively cor-          A.14. Plunder
related. It also controls the spawn timing of all logs and         The player must destroy enemy pirate ships by firing can-
cars.                                                              nonballs from its own ship at the bottom of the screen. An
                                                                   on-screen timer slowly counts down. If this timer runs out,
A.10. Maze                                                         the episode ends. Whenever the player fires, the timer skips
                                                                   forward a few steps, encouraging the player to conserve
The player, a mouse, must navigate a maze to find the sole
                                                                   ammunition. The player should also avoid hitting friendly
piece of cheese and earn a reward. The player may move
                                                                   ships. The player receives a positive reward for hitting an
up, down, left or right to navigate the maze.
                                                                   enemy ship and a large timer penalty for hitting a friendly
Procedural generation controls the level layout by generat-        ship. A target in the bottom left corner identifies the color
ing mazes using Kruskal’s algorithm (Kruskal, 1956), uni-          of the enemy ships to target. Wooden obstacles capable of
formly ranging in size from 3x3 to 25x25.                          blocking the player’s line of sight may exist.

## Page 12

Leveraging Procedural Generation to Benchmark Reinforcement Learning

Procedural generation controls the selection of friendly and     B. Core Capabilities in RL
enemy ship types, as well as the spawn times and positions
of all non-player ships. It also controls the placement of       To better understand the strengths and limitations of current
wooden obstacles.                                                RL algorithms, it is valuable to have environments which
                                                                 isolate critical axes of performance. (Osband et al., 2019)
                                                                 recently proposed seven core RL capabilities to profile with
A.15. Ninja
                                                                 environments in bsuite. We focus our attention on three
A simple platformer. The player, a ninja, must jump across       of these core capabilities: generalization, exploration, and
narrow ledges while avoiding bomb obstacles. The player          memory. Among these, Procgen Benchmark contributes
can toss throwing stars at several angles in order to clear      most directly to the evaluation of generalization, as we have
bombs, if necessary. The player’s jump can be charged over       already discussed at length. In this section, we describe
several timesteps to increase its effect. The player receives    how Procgen environments can also shed light on the core
a reward for collecting the mushroom at the end of the level,    capabilities of exploration and memory.
at which point the episode terminates.
                                                                 B.1. Evaluating Exploration
Procedural generation controls the level layout by sequen-
tially generating reachable platforms, with the possibility      The trade off between exploration and exploitation has long
of superfluous platform generation. Bombs are occasion-          been recognized as one of the principal challenges in rein-
ally randomly placed near platforms.                             forcement learning. Although exploration plays some role
                                                                 in every environment, the difficulty of the exploration prob-
A.16. Bossfight                                                  lem can vary drastically. In many environments, the abil-
                                                                 ity to adequately explore becomes an overwhelming bottle-
The player controls a small starship and must destroy a
                                                                 neck in agents’ training. With Procgen environments, we
much bigger boss starship. The boss randomly selects from
                                                                 strive to be deliberate in our consideration of exploration.
a set of possible attacks when engaging the player. The
player must dodge the incoming projectiles or be destroyed.      The generalization curves in Figure 2 show that training
The player can also use randomly scattered meteors for           performance often increases with the size of the training
cover. After a set timeout, the boss becomes vulnerable          set. This reveals an interesting phenomenon: exploration
and its shields go down. At this point, the players projec-      can become less of a bottleneck in the presence of greater
tile attacks will damage the boss. Once the boss receives        diversity. On the other hand, when the training set is re-
a certain amount of damage, the player receives a reward,        stricted and diversity is removed, an otherwise tractable en-
and the boss re-raises its shields. If the player damages the    vironment can become intractable due to exploration. By
boss several times in this way, the boss is destroyed, the       taking this to the extreme and restricting training to a single
player receives a large reward, and the episode ends.            high difficulty level, 8 of the Procgen environments can be
                                                                 made into highly challenging exploration tasks. In doing
Procedural generation controls certain game constants, in-
                                                                 so, these environments come to resemble traditional hard
cluding the boss health and the number of rounds in a level.
                                                                 exploration environments, like the infamous Atari game
It also selects the configuration of meteors in the level, and
                                                                 Montezuma’s Revenge. We note that generalization is not
the attack pattern sequence the boss will follow.
                                                                 measured in this setting; the focus is solely on the agent’s
                                                                 ability to explore.
                                                                 The 8 environments that specifically support the evaluation
                                                                 of exploration are CoinRun, CaveFlyer, Leaper, Jumper,
                                                                 Maze, Heist, Climber, and Ninja. For each environment,
                                                                 we handpick a level seed that presents a significant ex-
                                                                 ploration challenge. Instruction for training on these spe-
                                                                 cific seeds can be found at https://github.com/openai/train-
                                                                 procgen. On these levels, a random agent is extraordinarily
                                                                 unlikely to encounter any reward. For this reason, our base-
                                                                 line PPO implementation completely fails to train, achiev-
                                                                 ing a mean return of 0 in all environments after 200M
                                                                 timesteps of training.

## Page 13

Leveraging Procedural Generation to Benchmark Reinforcement Learning

B.2. Evaluating Memory                                         C. Normalization Constants
The extent to which agents must attend to the past varies      Rmin is computed by training a policy with masked out
greatly by environment. In environments in the ALE, mem-       observations. This demonstrates what score is trivially
ory beyond a small frame stack is not generally required to    achievable in each environment. Rmax is computed in sev-
achieve optimal performance. In more general settings and      eral different ways.
in more complex environments, we expect memory to be-
                                                               For CoinRun, Dodgeball, Miner, Jumper, Leaper, Maze,
come increasingly relevant.
                                                               BigFish, Heist, Plunder, Ninja, and Bossfight, the maximal
By default, Procgen environments require little to no use of   theoretical and practical reward is trivial to compute.
memory, and non-recurrent policies achieve approximately
                                                               For CaveFlyer, Chaser, and Climber, we empirically deter-
the same level of performance as recurrent policies. We de-
                                                               mine Rmax by generating many levels and computing the
signed environments in this way to better isolate the chal-
                                                               average max achievable reward.
lenges in RL. However, 6 of the 16 Procgen environments
support variants that do require memory. These variants        For StarPilot and FruitBot, the max practical reward is not
remove linearity constraints from level generation and in-     obvious, even though it is easy to establish a theoretical
crease the impact of partial observability. By introducing     bound. We choose to define Rmax in these environments
a dependence on memory, these environments become dra-         as the score PPO achieves after 8 billion timesteps when
matically more difficult.                                      trained at an 8x larger batch size than our default hyperpa-
                                                               rameters. On observing these policies, we find them very
The 6 environments that specifically support the evaluation
                                                               close to optimal.
of memory are CoinRun, CaveFlyer, Dodgeball, Miner,
Jumper, Maze, and Heist. In this setting, we modify the
                                                                                         Hard              Easy
environments as follows. In all environments we increase
                                                                    Environment     Rmin Rmax         Rmin Rmax
the world size. In Caveflyer and Jumper, we remove logic
in level generation that prunes away paths which do not              CoinRun          5       10        5       10
lead to the goal. In Dodgeball, Miner, Maze, and Heist,              StarPilot       1.5      35       2.5      64
we make the environments partially observable by restrict-           CaveFlyer        2      13.4      3.5      12
ing observations to a small patch of space surrounding the           Dodgeball       1.5      19       1.5      19
agent. We note that Caveflyer and Jumper were already                 FruitBot       -.5     27.2     -1.5     32.4
partially observable. With these changes, agents can re-               Chaser         .5     14.2       .5      13
liably solve levels only by utilizing memory. Instructions             Miner         1.5      20       1.5      13
for training environments in memory mode can be found at              Jumper          1       10        3       10
https://github.com/openai/train-procgen.                               Leaper        1.5      10        3       10
                                                                       Maze           4       10        5       10
                                                                      BigFish         0       40        1       40
                                                                        Heist         2       10       3.5      10
                                                                      Climber         1      12.6       2      12.6
                                                                      Plunder         3       30       4.5      30
                                                                       Ninja          2       10       3.5      10
                                                                     BossFight        .5      13        .5      13

## Page 14

Leveraging Procedural Generation to Benchmark Reinforcement Learning

D. Hyperparameters
We use the Adam optimizer (Kingma and Ba, 2014) in all experiments.


                                                      Table 1. PPO Hyperparameters

                                       E NV. D ISTRIBUTION M ODE           H ARD         E ASY
                                       γ                                     .999         .999
                                       λ                                      .95          .95
                                       # TIMESTEPS PER ROLLOUT                256          256
                                       E POCHS PER ROLLOUT                      3            3
                                       # MINIBATCHES PER EPOCH                  8            8
                                       E NTROPY BONUS (kH )                   .01          .01
                                       PPO CLIP RANGE                          .2           .2
                                       R EWARD N ORMALIZATION ?              Y ES         Y ES
                                       L EARNING RATE                     5 × 10−4      5 × 10−4
                                       # WORKERS                                4            1
                                       # ENVIRONMENTS PER WORKER               64           64
                                       T OTAL TIMESTEPS                     200M          25M
                                       LSTM?                                  NO           NO
                                       F RAME S TACK ?                        NO           NO



                                                    Table 2. Rainbow Hyperparameters

                                        E NV. D ISTRIBUTION M ODE :                    H ARD
                                        γ                                                .99
                                        L EARNING RATE                               2.5 × 10−4
                                        # WORKERS                                          8
                                        # ENVIRONMENTS PER WORKER                         64
                                        # ENV. STEPS PER UPDATE PER WORKER                64
                                        BATCH SIZE PER WORKER                            512
                                        R EWARD C LIPPING ?                              NO
                                        D ISTRIBUTIONAL MIN / MAX VALUES             [0, Rmax ]2
                                        T OTAL TIMESTEPS                                200M
                                        LSTM?                                            NO
                                        F RAME S TACK ?                                  NO




  2
      In FruitBot, we change the distributional min value to -5.

## Page 15

Leveraging Procedural Generation to Benchmark Reinforcement Learning

E. Test Performance for All Training Sets

            100 levels
            300 levels
                                                  CoinRun                  StarPilot                  CaveFlyer                  Dodgeball
                                                                  20                         10
            1000 levels                                                                                                  9
            3000 levels                   8                       15                          8
            10000 levels                                          10                          6                          6
            30000 levels                  6                                                   4
                                                                   5                                                     3
            100000 levels                 4                                                   2
                                                                   0
                         FruitBot                 Chaser                    Miner                      Jumper                     Leaper                      Maze
                24                                                                                                                                 10
                                          8                       16                          6                          9
                                                                                                                                                    8

        Score
                16                        6                       12                                                     6
                                                                                              4                                                     6
                 8                        4                        8
                                                                   4                          2                          3                          4
                 0                        2
                                                                                                                                                    2
                         BigFish                   Heist                   Climber                     Plunder          10
                                                                                                                                   Ninja           12
                                                                                                                                                            BossFight
                24                        8                        9                         20                          8                          9
                18                        6                                                  15                          6
                12                                                 6                                                                                6
                                          4                                                  10                          4
                 6                        2                        3                                                                                3
                                                                                              5                          2
                 0                        0                                                                                                         0
                     0      100     200       0     100     200        0     100       200        0      100      200        0      100      200        0      100      200

                                                                              Timesteps (M)

Figure 7. Test performance of agents trained on different sets of levels. All agents are evaluated on the full distribution of levels from
each environment.

## Page 16

Leveraging Procedural Generation to Benchmark Reinforcement Learning

F. Arcade Learning Environment Performance

                                                                1e4        airraid         1e4         alien           1e3         amidar            1e4        assault
                                                                                           1.6                         3.2                           6.0
                                                                2.4                                                                                  4.5
                                                                                           1.2                         2.4
                                                                1.6                        0.8                         1.6                           3.0
                                                                0.8                        0.4                         0.8                           1.5
                                                                0.0                        0.0                         0.0                           0.0
       1e5         asterix          1e5       asteroids         1e6       atlantis         1e3       bankheist         1e5        battlezone         1e4       beamrider          1e5         berzerk                      bowling
       6.0                          6.0                         3.2                        1.6                         2.4                                                        1.2                           75
       4.5                          4.5                         2.4                        1.2                                                       4.5
                                                                                                                       1.8                                                        0.9                           60
       3.0                          3.0                         1.6                        0.8                         1.2                           3.0                          0.6                           45
       1.5                          1.5                         0.8                        0.4                         0.6                           1.5                          0.3                           30
       0.0                          0.0                         0.0                        0.0                         0.0                           0.0                          0.0
        1e2        boxing           1e2       breakout          1e3       carnival         1e6       centipede         1e6 chopper comm.             1e5 crazyclimber             1e5 demonattack                         doubledunk
       1.00                                                                                1.2                                                                                    4.5                           30
                                    6.0                         6.0                                                    0.75                          1.2
       0.75                                                                                0.9                                                                                                                  15
                                    4.5                         4.5                                                    0.50                                                        3.0
       0.50                         3.0                                                    0.6                                                       0.8
                                                                3.0                                                    0.25                                                        1.5                           0
       0.25                         1.5                                                    0.3                                                       0.4
                                                                1.5                                                    0.00                                                                                     15
       0.00                         0.0                                                    0.0                                                       0.0                           0.0
       1e5 elevatoraction           1e3        enduro           1e2 fishingderby                     freeway            1e4        frostbite         1e5        gopher            1e3         gravitar          1e4          hero
       3.2                                                      0.4                                                                                                                                               4
                                     6                                                     30                          0.75                            3                          4.5
       2.4                                                                                                                                                                                                        3
                                     4                          0.0                        20                          0.50                            2                          3.0                             2
       1.6                                                                                                             0.25
                                     2                          0.4                        10                                                          1                          1.5                             1
       0.8                                                                                                             0.00
                                                                0.8                         0                                                          0                                                          0
       0.0                           0                                                                                 0.25                                                       0.0
                  icehockey         1e5       jamesbond         1e4 journeyescape          1e4       kangaroo          1e4           krull           1e5 kungfumaster             1e3 mont. revenge             1e3       mspacman
                                    0.8                         0.0                        1.6                                                       0.8
        12                                                                                                             0.8                                                        0.75                          6.0
                                    0.6                         0.5                        1.2                                                       0.6
         6                                                                                                             0.6                                                        0.50                          4.5
                                    0.4                         1.0                        0.8                                                       0.4
         0                                                                                                             0.4                                                        0.25                          3.0
                                    0.2                         1.5                        0.4                                                       0.2
         6                                                                                                             0.2                                                        0.00                          1.5
                                    0.0                         2.0                        0.0                                                       0.0                                                        0.0
       1e4 namethisgame             1e5        phoenix                     pitfall                     pong            1e5         pooyan            1e2       privateeye         1e4          qbert            1e4        riverraid
       2.4                          1.6                                                    20                          2.0                           3.0                                                          4
       1.8                          1.2                          0                         10                          1.5                           1.5                           2.4                            3
       1.2                          0.8                         20                          0                          1.0                           0.0                           1.6                            2
       0.6                          0.4                         40                         10                          0.5                           1.5                           0.8                            1
       0.0                          0.0                         60                         20                          0.0                           3.0                           0.0                            0
       1e5 roadrunner                         robotank          1e4       seaquest         1e4        skiing           1e3          solaris          1e4 spaceinvaders            1e5        stargunner                     tennis
                                                                                           1.2                                                       6.0
        6.0                         60                          1.5                                                    2.4                                                        2.4                            5
                                                                                           1.8                                                       4.5
        4.5                                                                                                            2.0                                                        1.8                           10
        3.0                         40                          1.0                        2.4                                                       3.0                          1.2
                                                                                                                       1.6                                                                                      15
        1.5                         20                          0.5                        3.0                                                       1.5                          0.6                           20
                                                                                                                       1.2
        0.0                          0                          0.0                        3.6                                                       0.0                          0.0                           25
       1e5        timepilot         1e2       tutankham         1e6       upndown          1e3       venture           1e5 videopinball              1e4 wizardofwor              1e5 yarsrevenge               1e4        zaxxon
       0.8                                                                                 1.6                         6.0                                                        4.5
                                    2.0                         0.9                                                                                  3.2                                                        4.5
       0.6                          1.5                                                    1.2                         4.5                           2.4
                                                                0.6                                                                                                               3.0                           3.0
       0.4                          1.0                                                    0.8                         3.0                           1.6
                                                                0.3                                                                                                               1.5                           1.5
       0.2                          0.5                                                    0.4                         1.5                           0.8
                                                                0.0                        0.0                                                                                    0.0
       0.0                          0.0                                                                                0.0                           0.0                                                        0.0
              0      100      200         0      100      200         0     100      200         0      100      200          0      100       200         0      100       200          0      100       200         0      100       200



                                                                                                       Timesteps (M)

                                                          Figure 8. Performance of our implementation of PPO on the ALE.

In these ALE experiments, we use a frame stack of 4 and we do not use sticky actions (Machado et al., 2018). Note that
although we render Procgen environments at 64x64 pixels, they can easily be rendered at 84x84 pixels to match the ALE
standard, if desired.

## Page 17

Leveraging Procedural Generation to Benchmark Reinforcement Learning

G. Training Curves by Architecture

                   IMPALA-CNN × 1                         CoinRun                  StarPilot         12
                                                                                                              CaveFlyer                  Dodgeball
                   IMPALA-CNN × 2                                                                                               16
                                                  8                       24                          9
                   IMPALA-CNN × 4                                                                                               12
                                                                          16
                   Nature-CNN                     6                                                   6                          8
                                                                           8                          3                          4
                                                  4                        0
                                FruitBot                  Chaser                    Miner             8
                                                                                                               Jumper                     Leaper                      Maze
                       24                                                 20                                                    10                         10
                                                  9
                                                                                                      6                          8

               Score
                       18                                                 15                                                                                8
                                                  6                                                                              6
                       12                                                 10                          4                                                     6
                        6                         3                                                                              4
                                                                           5                          2                                                     4
                        0                                                                                                        2
                                                  0                        0
                                BigFish                    Heist          12
                                                                                   Climber                     Plunder                     Ninja                    BossFight
                                                 10                                                                             10                         12
                       24                         8                        9                         20                          8                          9
                       16                         6                        6                         15                          6                          6
                        8                         4                        3                         10                          4                          3
                                                  2                        0                          5                          2
                        0                                                                                                                                   0
                            0     100      200        0     100     200        0      100      200        0      100      200        0      100      200        0      100      200

                                                                                      Timesteps (M)

Figure 9. Performance of agents using each different architecture in each environment, trained and evaluated on the full distribution of
levels.


                   IMPALA-CNN × 1                         CoinRun                  StarPilot                  CaveFlyer                  Dodgeball
                                                                          24                         12
                   IMPALA-CNN × 2                 8
                                                                                                                                12
                   IMPALA-CNN × 4                                         18                          9                          9
                   Nature-CNN                     6                       12                          6                          6
                                                                           6                          3                          3
                                                  4
                                                                           0                                                     0
                                FruitBot                  Chaser                    Miner                      Jumper                     Leaper                      Maze
                       24                                                 20                          8                         10
                                                  9                                                                              8                          8
                                                                                                      6
               Score
                       16                                                 15
                                                  6                                                   4                          6                          6
                        8                                                 10                                                     4
                                                  3                        5                          2                                                     4
                        0                                                                                                        2
                                                  0                        0                                                                                2
                                BigFish                    Heist                   Climber                     Plunder          10
                                                                                                                                           Ninja                    BossFight
                       24                                                 12                         12                                                    12
                       18                         6                                                                              8                          9
                                                                           9                          9
                       12                         4                        6                                                     6                          6
                                                                                                      6                          4
                        6                         2                        3                                                                                3
                        0                                                                             3                          2                          0
                            0     100      200        0     100     200        0      100      200        0      100      200        0      100      200        0      100      200

                                                                                      Timesteps (M)

Figure 10. Performance of agents using each different architecture in each environment, trained on 500 levels and evaluated on held out
levels. Light dashed lines denote training curves and dark solid lines denote test curves.

## Page 18

Leveraging Procedural Generation to Benchmark Reinforcement Learning

H. Frame Stack vs. LSTM

      no frame stack, CNN                   CoinRun                  StarPilot         12
                                                                                                CaveFlyer                  Dodgeball
      frame stack 4, CNN                                    24                                                    12
      no frame stack, LSTM 8                                18                          9                          9
                                                            12                          6                          6
                                    6                        6                          3                          3
                                                             0
                  FruitBot                  Chaser                    Miner                      Jumper                     Leaper                      Maze
         24                                                                                                        9                         10
                                    9                       16                          8
         18                                                                                                                                   8
 Score
                                    6                       12                          6                          6
         12                                                  8                          4                                                     6
          6                         3                                                                              3
                                                             4                          2                                                     4
          0                                                                                                        0
                  BigFish                    Heist          12
                                                                     Climber                     Plunder          10
                                                                                                                             Ninja                    BossFight
                                   10                                                                                                        12
         24                         8                        9                         20                          8                          9
         16                         6                        6                         15                          6                          6
          8                         4                        3                         10                          4                          3
                                    2                        0                          5                          2
          0                                                                                                                                   0
              0     100      200        0     100     200        0      100      200        0      100      200        0      100      200        0      100      200

                                                                        Timesteps (M)

                  Figure 11. Comparison of our baseline to agents that use either frame stack or a recurrent architecture.

For simplicity, our baseline experiments forgo the use of frame stack by default. This limits agents to processing informa-
tion from only the single current frame. We compare this baseline to agents that use a frame stack of 4. We also compare
both methods to agents using an LSTM (Hochreiter and Schmidhuber, 1997) on top of the convolutional network.
In general, we find these methods to be fairly comparable. In the Jumper environment, the LSTM agents outperform others,
perhaps as the ability to perform non-trivial temporally extended navigation is helpful. In other environments like Leaper
and Ninja, our LSTM baseline is notably unstable. In most environments, frame stack agents perform similarly to baseline
agents, though in a few environments the difference is noticeable.

## Page 19

Leveraging Procedural Generation to Benchmark Reinforcement Learning

I. Easy Difficulty Baseline Results

                                                     CoinRun                StarPilot              CaveFlyer           Dodgeball
                                                                                           8                   8
                                             8                     32
                                                                   24                      6                   6
                                                                   16                                          4
                                             6                                             4
                                                                    8                                          2

                                FruitBot             Chaser                  Miner                  Jumper              Leaper                   Maze
                                             8                     12                      8                   8                      10
                       24                    6                      9
               Score
                       16                                                                  6                   6                       8
                                             4                      6
                        8                                                                                      4                       6
                                             2                      3                      4
                        0
                                                                                                                                       4
                                BigFish               Heist                 Climber                 Plunder              Ninja                 BossFight
                       24                    8                     10                                                                  9
                       18                                                                 16                   8
                                             6                      8                                                                  6
                       12                                                                 12                   6
                                                                    6
                        6                    4                      4                      8                                           3
                                                                                                               4
                        0                    2                      2                      4                                           0
                            0    10    20        0    10      20        0     10     20        0     10   20       0     10      20        0     10     20

                                                                               Timesteps (M)

       Figure 12. Performance of agents on easy difficulty environments, trained and evaluated on the full distribution of levels.


                                            10
                                                     CoinRun                StarPilot              CaveFlyer           Dodgeball
                                                                   32                      8                   6
                                             8                     24                      6                   4
                                             6                     16
                                                                                           4                   2
                                                                    8
                                             4                                             2
                       32
                                FruitBot             Chaser                  Miner                  Jumper              Leaper        10
                                                                                                                                                 Maze
                                                                   12                                          5
                       24                    6                                             8

               Score
                                                                    9                                          4                       8
                       16                    4                                             6
                                                                    6                                          3                       6
                        8                                                                  4
                                             2                      3
                        0                                                                                      2                       4
                                BigFish               Heist                 Climber                 Plunder              Ninja                 BossFight
                                                                                           7                   8                       9
                        9                    6                      8
                                                                    6                      6                   6                       6
                        6                    4
                                                                    4                      5                                           3
                        3                                                                                      4
                                             2                      2                      4
                        0                                                                                                              0
                            0    10    20        0    10      20        0     10     20        0     10   20       0     10      20        0     10     20

                                                                               Timesteps (M)                                                          Train
                                                                                                                                                      Test

Figure 13. Performance of agents on easy difficulty environments, trained on 200 levels and evaluated on the full distribution of levels.
