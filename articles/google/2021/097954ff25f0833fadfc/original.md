# Is Curiosity All You Need? On the Utility of Emergent Behaviours from Curious Exploration

Source: https://arxiv.org/pdf/2109.08603

## Page 1

2021-09-17




                                         Is Curiosity All You Need? On the Utility of
                                         Emergent Behaviours from Curious Exploration
                                         Oliver Groth1,2 , Markus Wulfmeier1 , Giulia Vezzani1 , Vibhavari Dasagi1,3 , Tim Hertweck1 , Roland Hafner1 ,
                                         Nicolas Heess1 and Martin Riedmiller1
                                         1
                                             DeepMind, 2 University of Oxford, 3 Queensland University of Technology


                                         Curiosity-based reward schemes can present powerful exploration mechanisms which facilitate the discov-
                                         ery of solutions for complex, sparse or long-horizon tasks. However, as the agent learns to reach previously
                                         unexplored spaces and the objective adapts to reward new areas, many behaviours emerge only to disap-
                                         pear due to being overwritten by the constantly shifting objective. We argue that merely using curiosity for
                                         fast environment exploration or as a bonus reward for a specific task does not harness the full potential




arXiv:2109.08603v1 [cs.LG] 17 Sep 2021
                                         of this technique and misses useful skills. Instead, we propose to shift the focus towards retaining the
                                         behaviours which emerge during curiosity-based learning. We posit that these self-discovered behaviours
                                         serve as valuable skills in an agent’s repertoire to solve related tasks. Our experiments demonstrate the
                                         continuous shift in behaviour throughout training and the benefits of a simple policy snapshot method to
                                         reuse discovered behaviour for transfer tasks.

                                         Keywords: Curiosity, Emergent Behaviour, Exploration, Reinforcement Learning


                                         1. Introduction                                                          objects could be interacted with or re-arranged in
                                                                                                                  different ways – not only the final behaviour of a
                                         Intrinsic motivation (Baranes and Oudeyer, 2009;                         curious exploration run might be of interest, but in-
                                         Oudeyer and Kaplan, 2009; Oudeyer et al., 2007;                          termediate behaviours can correlate with solutions
                                         Schmidhuber, 1991, 2010) can be a powerful con-                          to different tasks. Naturally, the constantly chang-
                                         cept to endow an agent with an automated mech-                           ing curiosity objective leads to the emergence of
                                         anism to continuously explore its environment in                         diverse behaviours during training – much akin to
                                         the absence of task information. One common                              the learning process of infants which develop use-
                                         way to implement intrinsic motivation is to train a                      ful skills by playing (Haber et al., 2018). Yet, only
                                         predictive model alongside the agent’s policy and                        a fraction of this diversity is ultimately retained in
                                         use the model’s prediction error as a reward sig-                        a downstream, task-specific policy – which might
                                         nal for the agent encouraging the exploration of                         also be biased towards exploration as a side-effect
                                         previously unfamiliar transitions in the environ-                        – or it is even completely overwritten after fine-
                                         ment - a method also known as curiosity learn-                           tuning. This problem of catastrophic forgetting (Mc-
                                         ing (Pathak et al., 2017). Curiosity-esque reward                        Closkey and Cohen, 1989) is well-known for any
                                         schemes have been used in different ways to fa-                          neural network which operates under a shifting
                                         cilitate exploration in sparse tasks (Burda et al.,                      data distribution. However, the intermediate be-
                                         2018b; Houthooft et al., 2016) or pre-train pol-                         haviours which emerge and disappear during learn-
                                         icy networks before fine-tuning them on difficult                        ing based on curiosity can be of relevance for differ-
                                         downstream tasks (Sekar et al., 2020). In environ-                       ent tasks of interest. If we were able to extract and
                                         ments where the main task objective is highly cor-                       leverage emergent behaviour, we could turn the
                                         related with thorough exploration, curiosity-based                       process of exploration from a service for task-driven
                                         approaches have also been shown to solve the main                        reinforcement learning into a rich continual learn-
                                         task without any additional reward signal (Burda                         ing setup in its own right (Hadsell et al., 2020).
                                         et al., 2018a).
                                                                                                                    Despite technical challenges, the discovery of
                                           However, in environments with multiple possi-                          self-induced curricula of skills holds a tantalising
                                         ble tasks – e.g. in manipulation scenarios where                         prospect for an agent’s ability to solve broad sets

                                         Corresponding author(s): ogroth@robots.ox.ac.uk

## Page 2

Is Curiosity All You Need? On the Utility of Emergent Behaviours from Curious Exploration


      Pushing objects          Reliable lifting          Moving cube               Balancing cube             Picking two
      up slanted walls.        discovered.               longer distances.         on its edges.              cubes in one go.




  0        10             20           30           40           50           60           70            80         90            100
  Episodes                                                                                                                      x 1e3

      Raising arms             Safe balancing            Safe sit-down             Backward leaps             Stretching with
      to go further.           on a single foot.         motion learned.           with catching.             bent knees.




  0        10             20           30           40           50           60           70            80         90            100
  Episodes                                                                                                                      x 1e3

Figure 1 | Two example timelines depicting the emergence of behaviour while pursuing a curiosity objec-
tive on a 9-DoF JACO arm (top) and on a 20-DoF OP3 humanoid robot (bottom). Each timeline represents
the evolution of behaviour from a single random seed on a single simulated actor. At each point in time,
the agent exhibits a single behaviour which slowly evolves over time as the curiosity objective changes.
A detailed description of the emergent behaviour in this experiment is provided in section 4.1 and corre-
sponding quantitative results are shown in figs. 3 and 4. The corresponding videos can be found at: https://
deepmind.com/research/publications/2021/Is-Curiosity-All-You-Need-On-the-Utility-of-Emergent-Behaviours-from-Curious-Exploration.




of long-horizon tasks when it is able to draw upon                    based on a curiosity objective in two continuous
potentially useful skills. For instance, a robotic                    control settings: manipulation and locomotion. In
arm which has already discovered how to reach,                        contrast to prior work in this domain, we imple-
grasp and lift objects in its workspace has a much                    ment curiosity-based exploration in an off-policy
easier time exploring and learning a policy to stack                  learning setting which improves upon on-policy
objects later on, if it recombined its previously ac-                 implementations in terms of data-efficiency and
quired skills. Recent works (Hertweck et al., 2020;                   presumably increases the diversity of emerging be-
Riedmiller et al., 2018; Wulfmeier et al., 2020b)                     haviours. Furthermore, we look at the utilisation
have studied the influence of specific tasks across                   of the self-discovered behaviour for learning new
a spectrum of manual engineering effort like in                       downstream tasks. In particular, we find that even
the stacking example on the learning success of                       a naïve baseline which treats snapshots of a curios-
complex manipulation policies. A curiosity-based                      ity policy as fixed exploration skills in a hierarchi-
approach could further reduce the effort of design-                   cal learning setup can perform commensurately
ing a curriculum of tasks and reward functions with                   with a hand-designed curriculum learning setup.
a set of self-discovered skills.                                      Our findings suggest that the identification and
                                                                      exploitation of self-discovered behaviours can be a
   In this paper, we study behaviour which emerges

                                                                                                                                    2

## Page 3

Is Curiosity All You Need? On the Utility of Emergent Behaviours from Curious Exploration



fruitful avenue for future work in the learning of               used for targeted exploration. Lowrey et al. (2018)
complex robotics tasks.                                          and Sekar et al. (2020) employ world models to
                                                                 deliberately explore in regions where the expected
   In summary, we make the following two contribu-
                                                                 prediction error is high a priori - as opposed to real-
tions: First, we introduce SelMo, an off-policy real-
                                                                 ising that something surprising has been observed
isation of a self-motivated, curiosity-based method
                                                                 a posteriori like in standard curiosity approaches.
for exploration which is applied to two robotic ma-
nipulation and locomotion domains in simulation.                    Besides curiosity learning, the literature features
We show that even in those complex, 3D environ-                  an extensive body of work on structured explo-
ments, meaningful and diverse behaviour emerges                  ration methods in reinforcement learning. Classi-
solely based on the optimisation of the curiosity                cal methods like count-based exploration schemes
objective. Second, we propose to extend the focus                have been revisited in continuous settings, e.g.
in the application of curiosity learning towards the             in Bellemare et al. (2016) changes in state density
identification and retention of emerging interme-                estimations are used as exploration bonus rewards.
diate behaviours and support this conjecture with                Another line of work revolves around the central no-
a baseline experiment which uses self-discovered                 tion of empowerment (Klyubin et al., 2005) which
behaviours as auxiliary skills in a hierarchical rein-           aims to find new behaviours which are increas-
forcement learning setup.                                        ingly controllable by the agent (Gregor et al., 2016;
                                                                 Mohamed and Rezende, 2015). The estimation of
                                                                 model learning progress has also been discussed as
                                                                 a reward signal for exploration but this approach is
2. Related Work
                                                                 much harder to implement as it relies on a measure
The utilisation of forward modelling error as re-                of model improvement (Lopes et al., 2012). Closely
ward signal has been implemented in determinis-                  related to model-improvement-based exploration is
tic and probabilistic settings (Achiam and Sastry,               the idea of PowerPlay (Schmidhuber, 2013) which
2017; Shelhamer et al., 2016) and is commonly                    describes an inductive task proposal scheme equip-
known as curiosity learning. The error reward sig-               ping the agent with a mechanism which infers the
nal encourages the exploration of unfamiliar parts               current frontier of soluble tasks and inductively
of the state-action space which are not yet well-                creates a novel task which can be solved by em-
predictable. Pathak et al. (2017) derive the cu-                 ploying the agent’s current knowledge. However,
riosity reward from an inverse dynamics model                    this exploration scheme has mostly remained con-
which is simultaneously less prone to be confused                ceptual so far with experiments limited to simple
by unpredictable elements of the environment (cf.                pattern recognition tasks (Srivastava et al., 2013).
white-noise problem (Schmidhuber, 2010)). Burda                  Related to PowerPlay’s idea of task proposition but
et al. (2018b) use a randomly initialised projection             supposedly more tractable is the concept of self-
from observation into latent space and the pre-                  play (Sukhbaatar et al., 2017). In this paradigm,
dictor driving the learning process is tasked with               two agents play a competitive game where one
learning this projection. Huang et al. (2019) use                player is rewarded for inventing a behaviour which
the error of a predictive model of penalties in dex-             the other agent cannot imitate. This approach has
terous manipulation and find that the additional                 recently led to the emergence of highly complex ob-
intrinsically motivated exploration helps in the de-             ject manipulation behaviour on a simulated robotic
velopment of gentle grasping policies. Curiosity                 arm (OpenAI et al., 2021).
learning can also be seen through an information                    The importance of diverse interactions with the
theoretic lens using an information gain objective               environment – similar to the playful behaviour ex-
like in Still and Precup (2012) or Houthooft et al.              hibited by children – has been stressed in recent
(2016). Lastly, the disagreement between an ensem-               works in reinforcement learning, e.g. in Haber
ble of forward models (Pathak et al., 2019) can also             et al. (2018) or Lynch et al. (2020). Such intrin-
be treated as a proxy for model uncertainty and                  sically motivated exploration has been shown to
exploited as a reward signal. In addition to serving             lead to the discovery of diverse behaviour and re-
as a reward generator, the predictors can also be

                                                                                                                      3

## Page 4

Is Curiosity All You Need? On the Utility of Emergent Behaviours from Curious Exploration



              raw trajectories
                                              environ-                         actor
                                               ment                             𝜋#
           𝜏$        𝜏 $%&       &&&
                                                                                                                      𝜋 #$%

          model improvement                                                                      policy improvement


                ~𝑈(𝐷ℳ )                             𝜏& , 𝑟&    𝜏 &$% , 𝑟 &$%    &&&                     ~𝑈(𝐷" )
     replay                  𝑓!"#                                                           replay                𝑄, 𝜋
      𝐷ℳ                                                                                      𝐷"
                                                    labeled trajectories
                                                   with curiosity reward
         𝑟𝑚: 𝑈(𝐷ℳ )                                                                              𝑟𝑚: 𝐹𝐼𝐹𝑂(𝐷" )


Figure 2 | An overview over the SelMo system architecture. The agent collects trajectories 𝜏 𝑘 , 𝜏 𝑘+1, . . .
in the environment using its current policy 𝜋 𝑖 and stores it in a model replay buffer 𝐷 M . When 𝐷 M
is full, trajectories are replaced with a uniform removal strategy. The dynamics model 𝑓𝑑 𝑦𝑛 samples
uniformly from this buffer and updates its parameters for forward prediction using stochastic gradient
descent (SGD). The sampled trajectories 𝜏 𝑗 , 𝜏 𝑗+1, . . . are then assigned a curiosity reward 𝑟 𝑗 , 𝑟 𝑗+1, . . .
                                                                    ( 𝑗)
scaled by their respective prediction error under the current 𝑓𝑑 𝑦𝑛 . The labeled trajectories are passed
on to the policy replay buffer 𝐷 𝜋 which runs a 𝐹 𝐼 𝐹𝑂 removal strategy. Maximum a posteriori policy
optimisation (MPO) is used to fit 𝑄 -function and policy 𝜋 based on uniformly drawn samples from the
policy replay. The resulting policy 𝜋 𝑖+1 is then synced back into the actor. Note that both model and
policy learning is executed in independent loops.


usable skills as a natural ‘by-product’ of interacting             3. Method
with the environment (Singh et al., 2005). Sev-
eral recent works have identified the diversity of                 In this section, we present SelMo – a self-motivated
behaviour as a central objective to optimise for dur-              exploration method which optimises a curiosity
ing unsupervised exploration (Eysenbach et al.,                    objective in an off-policy fashion. Our system is
2018; Sharma et al., 2019). Sharma et al. (2020)                   designed around two key components: A forward
have extended this line of work and also showed                    dynamics model 𝑓𝑑 𝑦𝑛 : 𝑆 × 𝐴 ↦→ 𝑆 which aims to
that the acquired latent ‘skill space’ can be lever-               approximate the state transition function of the
aged in model-predictive control fashion for goal-                 environment and a policy 𝜋 (𝑎𝑡 |𝑠𝑡 ) which aims to
conditioned navigation on a real-world quadruped.                  take transitions in the environment for which the
                                                                   prediction error of 𝑓𝑑 𝑦𝑛 is high.
   Our work builds upon the curiosity learning ap-
proach utilising the forward prediction error of a                    Given potentially different requirements for the
dynamics model as a reward signal. However, in                     dynamics model and the exploration policy, the
contrast to typical curiosity setups (Burda et al.,                implementation builds on two separate learning
2018a) which are optimised on-policy we employ                     processes. We have decided to implement the sys-
an off-policy method to train the agent. Our method                tem in this distributed way to more easily realise
is also set apart from prior art with regards to the               the data labeling process and have convenient con-
utilisation of self-discovered behaviour. Instead                  trol over learning rate and data flow parameters.
of using model-predictive control (Sharma et al.,                  However, other implementations which fuse both
2020), we leverage emergent behaviour directly by                  learning processes and data buffers are also con-
employing policy snapshots as modular skills in a                  ceivable. Crucially, our setup deviates from recent
mixture policy (Wulfmeier et al., 2020a, 2021).                    on-policy approaches for curiosity-based rewards
                                                                   in two important aspects: First, we optimise in an
                                                                   off-policy fashion based on a diverse set of experi-

                                                                                                                              4

## Page 5

Is Curiosity All You Need? On the Utility of Emergent Behaviours from Curious Exploration



enced transitions in the environment. In this way,                        The ‘state’ of the world model is indicated by the
the policy is encouraged to to cover a broader spec-                      number of gradient updates 𝑗 which have been
trum of exploration avenues as the learning evolves.                      performed on it so far. We scale the reward via a
Second, we employ an approximate but efficient                            hyper-parameter 𝜂𝑟 and pass it through a tanh to
data labelling strategy which only assigns curios-                        keep it bounded for the downstream policy learn-
ity rewards to trajectories when they are used to                         ing procedure. When a new batch of data B is
update the dynamics model, but refrain from re-                           sampled from the model replay, the world model
labeling all trajectories in the policy replay after                      performs two operations. First, it labels each 𝜏 ∈ B
every model update. We provide a general overview                         by assigning curiosity rewards 𝑟 𝐶 according to
over the whole system in fig. 2 and explain each                          eq. (2). Second, it performs one gradient update
component in detail in the paragraphs below.                              𝜃 ( 𝑗+1) ← 𝜃 ( 𝑗) +𝜂 M 𝜕L𝑑( 𝑗)
                                                                                                      𝑦𝑛
                                                                                                         (B)/𝜕𝜃 ( 𝑗) by minimising
                                                                          its prediction loss:
Model          Replay The                      fixed-size        model                     ∑︁         ∑︁
replay       buffer  𝐷M                      stores  trajectories
                                                                           L𝑑( 𝑗)
                                                                               𝑦𝑛
                                                                                  (B) =                              (𝑓𝑑(𝑦𝑛
                                                                                                                         𝑗)
                                                                                                                            (𝑠𝑡 , 𝑎𝑡 ) − 𝑠𝑡 +1 ) 2
                                                                                          𝜏 ∈B (𝑠𝑡 ,𝑎𝑡 ,𝑠𝑡 +1 ) ∈𝜏
𝜏 𝑘 = (𝑠 0𝑘 , 𝑎𝑘0 , 𝑠 1𝑘 ), . . . , (𝑠𝑇𝑘 −1, 𝑎𝑇𝑘 −1, 𝑠𝑇𝑘 ) collected by
                                                                                                                              (3)
the actor in the environment. The values of all en-
                                                                          After one world model update, the relabeled batch
vironment transitions (𝑠𝑡 , 𝑎𝑡 , 𝑠𝑡 +1 ) are normalised
                                                                          of trajectories B̃ is stored in the policy replay buffer
in the range [−1, 1] . Batches of training data for
                                                                          𝐷𝜋 .
the world model are sampled uniformly from this
buffer as B M := {𝜏 1, . . . , 𝜏 𝐵 } ∼ U (𝐷 M ) . In order
to preserve a diverse sampling of environment                             Policy Replay The fixed-size policy replay 𝐷 𝜋
transitions during the whole learning process,                            stores tuples (𝜏 𝑗 , 𝑟 𝑗 ) representing trajectories
each trajectory in 𝐷 M can be sampled at most                             which have been labeled with curiosity rewards
𝑛𝑚𝑎𝑥 times. Additionally, old trajectories in the                         by the world model. This off-policy setup pro-
buffer are replaced by new ones at random when                            vides the policy learner with a diverse training
the buffer size limit is exceeded.                                        set to optimise for useful exploration actions glob-
                                                                          ally and not only in the vicinity of the most re-
                                                                          cent experience. During policy learning, data
World Model We describe the environment in
                                                                          batches are sampled uniformly from this buffer
which the agent operates as E = (𝑆, 𝐴, 𝑃) with
                                                                          as B𝜋 := {(𝜏 1, 𝑟 1 ), . . . , (𝜏 𝐵 , 𝑟 𝐵 )} ∼ U (𝐷 𝜋 ) . Simi-
state and action spaces 𝑆 and 𝐴 as well as a state
                                                                          lar to the model replay, each tuple can be sampled
transition function 𝑠𝑡 +1 = 𝑃 (𝑠𝑡 , 𝑎𝑡 ) over discrete
                                                                          up to 𝑚𝑚𝑎𝑥 times to increase the utilisation of each
time steps which describes the environment’s tran-
                                                                          data point during policy learning. However, the
sition dynamics. The world model is a forward-
                                                                          removal strategy of the policy replay is 𝐹 𝐼 𝐹𝑂 to
predictive model 𝑓𝑑 𝑦𝑛 : 𝑆 × 𝐴 ↦→ 𝑆 which approxi-
                                                                          ensure that trajectories with the most outdated
mates the environment’s transition dynamics as:
                                                                          curiosity rewards get replaced first to reflect the
                     𝑠ˆ𝑡 +1 = 𝑓𝑑 𝑦𝑛 (𝑠𝑡 , 𝑎𝑡 ; 𝜃 )               (1)      change in the world model, albeit with a certain
                                                                          delay.
In our case, eq. (1) is implemented as a two-layer
MLP with parameters 𝜃 . Besides estimating the
transition dynamics from observed data, the world                         Policy The Markov Decision Process (MDP) which
model plays a crucial role in assigning the reward                        is induced by this setup can be written as: M ( 𝑗) =
for each observed transition (𝑠𝑡 , 𝑎𝑡 , 𝑠𝑡 +1 ) . When                    (𝑆, 𝐴, 𝑃, 𝑟 ( 𝑗) ) . Since the world model 𝑓𝑑(𝑦𝑛
                                                                                                                        𝑗)
                                                                                                                           changes
a transition is evaluated by the world model, the                         with every gradient update, the reward function
assigned reward is scaled by the model’s current                          𝑟 ( 𝑗) changes continuously. Consequently, the re-
prediction error.                                                         ward varies with the model training timesteps 𝑗
                                                                          and the policy 𝜋 is required to keep adapting. The
𝑟 ( 𝑗) (𝑠𝑡 , 𝑎𝑡 , 𝑠𝑡 +1 ) = tanh (𝜂𝑟 ∗ (𝑓𝑑(𝑦𝑛
                                           𝑗)
                                              (𝑠𝑡 , 𝑎𝑡 ) − 𝑠𝑡 +1 ) 2 )    policy replay 𝐷 𝜋 is filled by the world model’s
                                                                 (2)      training loop. It contains data of the most recent

                                                                                                                                                     5

## Page 6

Is Curiosity All You Need? On the Utility of Emergent Behaviours from Curious Exploration



𝜅 = |𝐷 𝜋 |/|B| versions of the MDP. Hence, the re-                  thereafter, it discovers that pushing them up the
sulting policy is optimising for a mixture of MDPs                  slanted walls of the bin facilitates picking them
{(𝑆, 𝐴, 𝑃, 𝑟 (𝜄) | 𝜄 ∈ [ 𝑗 − 𝜅, . . . , 𝑗]}. Policy and critic      up before it stably latches onto a mode in which
network are implemented as two separate MLPs.                       it prefers manipulating the red cube over the blue
The policy is optimised off-policy using MPO (Ab-                   one after approximately 15K episodes. This also
dolmaleki et al., 2018) and a separate learning rate                coincides with a first period of sustained lifting of
𝜂𝜋 .                                                                the red cube. We hypothesise that the discovery of
                                                                    lifting said cube reinforces the interaction with it
                                                                    as it opens up a new dimension along which model
4. Experiments                                                      prediction error can be rewarded: the height of the
                                                                    object. After about 25K episodes, it has learned to
This section is split in two parts. First, we report                pick up an object reliably even without the help of
our analysis of the emergence of behaviours when                    the slopes.
optimising only for a curiosity reward in section 4.1.
Second, we present an empirical utilisation of self-                   After approximately 40K episodes, the curios-
discovered behaviour for accelerated learning of                    ity objective pushes the agent to deliberately take
new downstream tasks in section 4.2. For details                    objects outside of the workspace and perform pick-
regarding the simulation domains and model hyper-                   and-place operations which move a cube over a
parameters, we refer the reader to appendix A and                   long distance but at a lower height. Interestingly,
appendix B respectively.                                            the policy does not degenerate into extreme be-
                                                                    haviours like spinning motions which have been
                                                                    observed in related work (Sekar et al., 2020) but
4.1. Emergence of Behaviour                                         stays focused on the objects and keeps exploring
We start our investigation with an analysis of the                  their physical properties. For instance, at around
behaviour which emerges in our two simulated do-                    70K episodes, the policy investigates the stability
mains as depicted in fig. 1. The JACO domain fea-                   of cube poses in a targeted way by balancing them
tures a 9 DoF robotic arm and two cubes; the OP3                    on their edges and corners. Finally, after about
domain features a 20 DoF humanoid robot. For                        80K episodes, it starts exploring the possibilities of
this experiment, we run the SelMo learning loop                     moving both cubes simultaneously.
(cf. fig. 2) with a single actor for 100K episodes
on each of the environments. During training, the
agent solely optimises its curiosity objective which                Emergent Locomotion Behaviour on OP3
is defined by eq. (2). The visual inspection of the
experiments reveal that in both cases, diverse sets                 Similar to the JACO arm, we present a timeline of
of human-interpretable behaviour emerge consis-                     emerging behaviour on the OP3 in fig. 1 (bottom)
tently and are exhibited by the agent for extended                  and a corresponding evaluation of locomotion be-
periods of time before the ever-changing curios-                    haviour in fig. 4. Unsurprisingly, the agent spends
ity reward function shifts the learning towards a                   roughly the first 2K episodes – indicated by the
new behaviour. Below, we describe the observed                      steep rise in walking rewards – just on learning a
behaviours in each domain in greater detail.                        sense of balance because an episode is terminated
                                                                    early when the torso constraint (cf. appendix A) is
Emergent Manipulation Behaviour on JACO                             violated and the agent is about to fall. This also cor-
                                                                    responds to maximising the experienced episode
A qualitative example timeline of emerging be-                      length because this increases the chances of further
haviours on the JACO arm is depicted in fig. 1 (top)                increasing the accumulated reward. This finding is
and supplemented by a plot evaluating reaching                      in line with earlier work (Pathak et al., 2017) which
and lifting behaviour during the run in fig. 3. We                  has shown that the avoidance of a ‘death’ event is
find that the agent is very quickly driven towards                  a natural by-product of curiosity-driven learning
both cubes with equal attention and starts inter-                   with a positive reward and favourably shapes the
acting with them by pushing them around. Soon                       emerging policy.

                                                                                                                         6

## Page 7

Is Curiosity All You Need? On the Utility of Emergent Behaviours from Curious Exploration




Figure 3 | Manipulation task evaluation in the JACO environment over the lifetime of one experiment
while the agent is only trained on the curiosity objective (cf. eq. (2)). A snapshot of the curiosity policy
is saved every 100 episodes and evaluated on reaching and lifting the red and blue cubes respectively.
Mean and standard deviation are plotted over 20 evaluation runs per policy snapshot and the plot is
smoothed with an exponential filter of 𝜎 = 1.5.


   Once the agent has learned to stay upright, it                about 70K episodes the agent starts revisiting ear-
slowly starts to develop basic locomotion in the                 lier behaviour, e.g. the balancing skill, but keeps
form of stumbling forwards and backwards with                    adding variations to it like knee-bending or stretch-
only small foot lifting heights which is also re-                ing.
flected in minor oscillations during the evaluation
of the walking rewards in fig. 4. Interestingly, after
                                                                 4.2. Utilisation of Emergent Behaviour
around 30K episodes, the agent has discovered to
swing its arms to take bigger steps. This is most                As we have discussed in the previous section, the
impressively first demonstrated after nearly 40K                 constantly evolving curiosity policy develops be-
episodes when the agent balances on one foot while               haviours which correspond to the solution of con-
stretching out the other leg using its arms for coun-            crete tasks (cf. fig. 3, fig. 4). In order to retain
terbalancing moves. Using the arms also opens                    those diverse behaviours to accelerate the learning
new avenues for exploration. Approximately 40K                   of new tasks, we have devised the following exper-
episodes into training, the agent has learned to                 iment: Assuming that the curiosity policies exhibit
catch itself when falling backwards. This leads to               undirected yet versatile exploratory behaviour, we
the discovery of a sit-down behaviour which does                 investigate how well they could serve as auxiliary
not violate the environment’s torso constraints. Af-             skills in a modular learning setup of a downstream
ter the agent has explored various ‘ground exer-                 task.
cises’ it switches back to walking gaits at around
                                                                    We employ Regularized Hierarchical Policy Opti-
55K episodes. Then, the whole body movement has
                                                                 mization (RHPO) (Wulfmeier et al., 2020a) as this
become considerably more nimble and its move-
                                                                 framework allows us to compose multiple policies
ment repertoire now features quick turns, stum-
                                                                 in a hierarchical manner. In each environment, we
bling reflexes and even safe backward leaps. After
                                                                 define a downstream target task which we are inter-

                                                                                                                    7

## Page 8

Is Curiosity All You Need? On the Utility of Emergent Behaviours from Curious Exploration




Figure 4 | Task evaluation in the OP3 environment over the lifetime of one experiment while the agent
is only trained on the curiosity objective (cf. eq. (2)). A snapshot of the curiosity policy is saved every
100 episodes and evaluated on locomotion (walk_{forward,backward}) tasks. Mean and standard
deviation are plotted over 20 evaluation runs per policy snapshot and the plot is smoothed with an
exponential filter of 𝜎 = 1.5.


ested in learning and provide five policy snapshots              a significant boost which is commensurate with a
from a SelMo experiment as auxiliary exploration                 tuned SAC-X baseline featuring multiple auxiliary
skills. During the SelMo experiment, we optimise                 rewards which have been hand-designed to facili-
solely for the curiosity objective and save a snap-              tate the learning of lift_red. This result is in line
shot of the curiosity policy every 100 episodes. The             with the performance observed in fig. 3 where the
RHPO experiment subsequently samples SelMo                       curiosity-based policy has developed a sustained
policy snapshots and utilises the behaviour exhib-               lifting behaviour between 20K and 35K episodes.
ited by them to assist the exploration for the desired           Consequently, snapshot auxiliaries sampled from
downstream task.                                                 that range are particularly useful when a targeted
                                                                 lifting policy is to be learned.
   For this experiment, we refer again to the JACO
environment where we define the target task to                      This experiment shows that even a simple be-
be lift_red. While the policy for the target task                haviour retention strategy like policy snapshot-
is randomly initialised, the auxiliary policies are              ting can already provide clear benefits for down-
randomly sampled from the SelMo snapshots and                    stream learning of new tasks. The self-discovered
kept fixed during the entire RHPO training. We                   behaviours from a curiosity training phase afford
differentiate between three different phases from                a task learning scaffold which can be commensu-
which the SelMo snapshots are chosen: early com-                 rate with a specifically designed set of auxiliary
prises of snapshots which have been trained on up                reward functions. This is a promising result sug-
to 10K episodes, mid snapshots are from the in-                  gesting that independent curious exploration could
terval between 10K and 20K episodes and late                     be used in lieu of human-engineered task curricula
snapshots are sampled between 20K and 30K train-                 in complex manipulation scenarios.
ing episodes. In fig. 5 we compare the learning
progress of the downstream task with the sampled
SelMo auxiliary skills against a baseline featuring              5. Discussion
hand-designed task curricula in an SAC-X frame-
work (Riedmiller et al., 2018). In the case of the               Our experiments have shown that complex manip-
JACO environment, the agent is given a curriculum                ulation and locomotion behaviour such as grasp-
of reward functions which help to reach and move                 ing, lifting, balancing, sitting and leaping emerges
the red cube.                                                    completely unsupervised in an off-policy curios-
                                                                 ity learning setup on a 9 DoF robot arm and a
  In the case of lift_red on JACO, we find that                  20 DoF humanoid. This observation supports our
SelMo auxiliaries from the mid and late explo-                   hypothesis that self-discovered behaviour can pro-
ration periods give the learning of the lifting policy           vide a valuable skill repertoire for the learning of

                                                                                                                    8

## Page 9

Is Curiosity All You Need? On the Utility of Emergent Behaviours from Curious Exploration




Figure 5 | Learning curves for hierarchical skill learning of lift_red using SelMo auxiliary policies in
the JACO environment. The SAC-X baseline uses auxiliary reward functions {reach,move}_red. Each
RHPO run uses five randomly sampled SelMo policies from the respective intervals as auxiliary skills
(cf. section 4.2). Mean and standard deviation are plotted for five random seeds for each model and the
plot is smoothed with an exponential filter of 𝜎 = 1.5.


new downstream tasks. We add further evidence                    et al., 2018; Sharma et al., 2019, 2020) address this
to this hypothesis by utilising randomly selected                challenge via a latent ‘skill space’ which modulates
policy snapshots from a curiosity training as aux-               the policy network to capture different modes of
iliary skills in a modular learning setup and show               operation like jumping and walking. The temporal
that they provide a learning scaffold commensurate               and hierarchical abstraction provided by the latent
with hand-designed auxiliary reward functions for                vector also facilitates planning over the skill space.
the respective tasks. This suggests that curiosity-              However, the identification of particularly useful
based exploration should be treated as an indepen-               skills worth retaining and comparatively useless
dent aspect of a learning system as opposed to a                 skills which could be overwritten is still an open
mere bonus reward or policy pre-training phase.                  question, especially in never-ending learning set-
In this study, we provide a baseline for harnessing              tings where a curiosity-driven exploration keeps
self-discovered behaviour by randomly sampling                   discovering new behaviours or revisiting old ones.
policy snapshots and treating them as fixed skills
in a modular learning setup. However, more so-
phisticated techniques for identification, retention             Retention and Utilisation of Self-Discovered Be-
and utilisation of behaviour in curious exploration              haviour Closely related to the question of be-
settings are conceivable and will be briefly touched             haviour identification is the question of its retention
upon in this discussion section.                                 and utilisation. In our setup we have treated snap-
                                                                 shots of the same curiosity policy as different skills
                                                                 as they represent different behaviour over time. Us-
Identification of Emerging Behaviour As we                       ing a latent skill space as an arbiter for different
have shown in section 4.1, complex behaviour can                 behaviours in the same policy network (Eysenbach
emerge in an unsupervised way when optimising                    et al., 2018; Sharma et al., 2019) has also been
a policy for a curiosity objective. However, it is               shown to work effectively as this formulation also
revealed in fig. 3 and fig. 4 that pre-conceived re-             enables planning over the learned space of skills.
ward functions are only able to capture a fraction of            However, Lynch et al. (2020) have also demon-
the emergent behaviour like reaching and lifting of              strated the utility of raw play data in the training
individual objects or basic walking gaits. More in-              of versatile goal-conditioned policies which would
volved behaviours are not covered by basic reward                position the curiosity-driven exploration as a data
functions and implementing reward functions to                   collector for a downstream policy distillation in-
identify a broad set of behaviour a priori does not              stead of a re-usable behaviour in itself. Lastly, Ried-
scale well with the unsupervised nature of curiosity             miller et al. (2018) and Hertweck et al. (2020)
learning. Diversity-based approaches (Eysenbach                  have shown the benefits of curricula of reward

                                                                                                                      9

## Page 10

Is Curiosity All You Need? On the Utility of Emergent Behaviours from Curious Exploration



functions for the learning of complex manipulation               Vibhavari Dasagi assisted in compiling related
tasks which opens another avenue for the utilisa-                work and provided feedback on the method and dis-
tion of curiosity-based learning: Instead of using               cussion section. Tim Hertweck provided technical
frozen snapshots of the policy as a repertoire of                support during the implementation and experimen-
skills one could also treat different versions of the            tation phase and created the supplementary videos.
world model as a set of distinct reward functions to             Roland Hafner conducted the SAC-X baseline ex-
encourage the optimisation for diverse behaviour                 periments and provided support in setting up the
during learning of new downstream tasks.                         JACO and OP3 environments. Nicolas Heess pro-
                                                                 vided feedback on the experimental results and
                                                                 during writing and revision of the paper. Martin
6. Conclusion                                                    Riedmiller conceived the idea of self-motivated
                                                                 skill learning, provided conceptual feedback and
In this paper we have studied the emerging be-
                                                                 supervised the project.
haviour when optimising an exploration policy
for a curiosity objective derived from a forward-
predictive world model. To this end, we have pre-
sented SelMo, a curiosity-based, off-policy explo-               References
ration method and applied it in two continuous
                                                                 A. Abdolmaleki, J. T. Springenberg, Y. Tassa,
control domains: a simulated robotic arm and hu-
                                                                 R. Munos, N. Heess, and M. Riedmiller. Maximum
manoid robot. We have observed that complex
                                                                 a posteriori policy optimisation. arXiv preprint
behaviour emerges in both settings and provided
                                                                 arXiv:1806.06920, 2018.
a baseline for the utilisation of this self-discovered
behaviour in a modular downstream learning sce-                  J. Achiam and S. Sastry. Surprise-based intrinsic
nario. Despite the remaining technical challenges,               motivation for deep reinforcement learning. arXiv
we believe that the automatic identification and re-             preprint arXiv:1703.01732, 2017.
tention of useful emerging behaviour from curious                A. Baranes and P.-Y. Oudeyer. R-iac: Robust intrin-
exploration is a fruitful avenue of future investiga-            sically motivated exploration and active learning.
tion in unsupervised reinforcement learning.                     IEEE Transactions on Autonomous Mental Develop-
                                                                 ment, 1(3):155–169, 2009.
Acknowledgements                                                 M. Bellemare, S. Srinivasan, G. Ostrovski, T. Schaul,
                                                                 D. Saxton, and R. Munos. Unifying count-based ex-
We would like to thank Arunkumar Byravan,                        ploration and intrinsic motivation. Advances in neu-
Dushyant Rao, Abbas Abdolmaleki, Yuval Tassa                     ral information processing systems, 29:1471–1479,
and Nathan Lambert for the discussions and feed-                 2016.
back during the conception and execution of this
                                                                 Y. Burda, H. Edwards, D. Pathak, A. Storkey, T. Dar-
project. We would also like to thank Andrea Hu-
                                                                 rell, and A. A. Efros. Large-scale study of curiosity-
ber for facilitating all organisational aspects of this
                                                                 driven learning. arXiv preprint arXiv:1808.04355,
collaboration.
                                                                 2018a.
                                                                 Y. Burda, H. Edwards, A. Storkey, and O. Klimov.
Author Contributions                                             Exploration by random network distillation. arXiv
                                                                 preprint arXiv:1810.12894, 2018b.
Oliver Groth developed and implemented the
SelMo model, conducted the curiosity experiments,                B. Eysenbach, A. Gupta, J. Ibarz, and S. Levine.
studied related work on self-motivated reinforce-                Diversity is all you need: Learning skills without a
ment learning and wrote the paper. Markus                        reward function. arXiv preprint arXiv:1802.06070,
Wulfmeier advised during the implementation and                  2018.
experimentation phase and helped writing the pa-                 K. Gregor, D. J. Rezende, and D. Wierstra.
per. Giulia Vezzani conducted the RHPO experi-                   Variational intrinsic control. arXiv preprint
ments and created the experiment evaluation plots.               arXiv:1611.07507, 2016.

                                                                                                                    10

## Page 11

Is Curiosity All You Need? On the Utility of Emergent Behaviours from Curious Exploration



N. Haber, D. Mrowca, S. Wang, F.-F. Li, and                      S. Mohamed and D. J. Rezende. Variational
D. L. Yamins. Learning to play with intrinsically-               information maximisation for intrinsically moti-
motivated, self-aware agents. In NeurIPS, pages                  vated reinforcement learning. arXiv preprint
8398–8409, 2018.                                                 arXiv:1509.08731, 2015.
R. Hadsell, D. Rao, A. A. Rusu, and R. Pascanu. Em-              O. OpenAI, M. Plappert, R. Sampedro, T. Xu,
bracing change: Continual learning in deep neural                I. Akkaya, V. Kosaraju, P. Welinder, R. D’Sa,
networks. Trends in cognitive sciences, 2020.                    A. Petron, H. P. d. O. Pinto, et al. Asymmetric
T. Hertweck, M. Riedmiller, M. Bloesch, J. T. Sprin-             self-play for automatic goal discovery in robotic
genberg, N. Siegel, M. Wulfmeier, R. Hafner, and                 manipulation. arXiv preprint arXiv:2101.04882,
N. Heess. Simple sensor intentions for exploration.              2021.
arXiv preprint arXiv:2005.07541, 2020.                           P.-Y. Oudeyer and F. Kaplan. What is intrinsic mo-
R. Houthooft, X. Chen, Y. Duan, J. Schulman,                     tivation? a typology of computational approaches.
F. De Turck, and P. Abbeel. Vime: Variational in-                Frontiers in neurorobotics, 1:6, 2009.
formation maximizing exploration. arXiv preprint                 P.-Y. Oudeyer, F. Kaplan, and V. V. Hafner. Intrinsic
arXiv:1605.09674, 2016.                                          motivation systems for autonomous mental devel-
S. H. Huang, M. Zambelli, J. Kay, M. F. Martins,                 opment. IEEE transactions on evolutionary compu-
Y. Tassa, P. M. Pilarski, and R. Hadsell. Learn-                 tation, 11(2):265–286, 2007.
ing gentle object manipulation with curiosity-                   D. Pathak, P. Agrawal, A. A. Efros, and T. Darrell.
driven deep reinforcement learning. arXiv preprint               Curiosity-driven exploration by self-supervised pre-
arXiv:1903.08542, 2019.                                          diction. In International Conference on Machine
D. P. Kingma and J. Ba. Adam: A method                           Learning, pages 2778–2787. PMLR, 2017.
for stochastic optimization. arXiv preprint                      D. Pathak, D. Gandhi, and A. Gupta.             Self-
arXiv:1412.6980, 2014.                                           supervised exploration via disagreement. In
A. S. Klyubin, D. Polani, and C. L. Nehaniv. Em-                 K. Chaudhuri and R. Salakhutdinov, editors, Pro-
powerment: A universal agent-centric measure of                  ceedings of the 36th International Conference on
control. In 2005 ieee congress on evolutionary com-              Machine Learning, volume 97 of Proceedings of Ma-
putation, volume 1, pages 128–135. IEEE, 2005.                   chine Learning Research, pages 5062–5071. PMLR,
                                                                 09–15 Jun 2019. URL http://proceedings.mlr.press/v97/
M. Lopes, T. Lang, M. Toussaint, and P.-Y. Oudeyer.              pathak19a.html.
Exploration in model-based reinforcement learn-
ing by empirically estimating learning progress.                 M. Riedmiller, R. Hafner, T. Lampe, M. Neunert,
In Neural Information Processing Systems (NIPS),                 J. Degrave, T. Wiele, V. Mnih, N. Heess, and J. T.
2012.                                                            Springenberg. Learning by playing solving sparse
                                                                 reward tasks from scratch. In International Con-
K. Lowrey, A. Rajeswaran, S. Kakade, E. Todorov,                 ference on Machine Learning, pages 4344–4353.
and I. Mordatch. Plan online, learn offline: Efficient           PMLR, 2018.
learning and exploration via model-based control.
arXiv preprint arXiv:1811.01848, 2018.                           J. Schmidhuber. A possibility for implementing
                                                                 curiosity and boredom in model-building neural
C. Lynch, M. Khansari, T. Xiao, V. Kumar, J. Tomp-               controllers. In Proc. of the international conference
son, S. Levine, and P. Sermanet. Learning latent                 on simulation of adaptive behavior: From animals to
plans from play. In Conference on Robot Learning,                animats, pages 222–227, 1991.
pages 1113–1132. PMLR, 2020.
                                                                 J. Schmidhuber. Formal theory of creativity, fun,
M. McCloskey and N. J. Cohen. Catastrophic inter-                and intrinsic motivation (1990–2010). IEEE Trans-
ference in connectionist networks: The sequential                actions on Autonomous Mental Development, 2(3):
learning problem. In Psychology of learning and                  230–247, 2010.
motivation, volume 24, pages 109–165. Elsevier,
1989.                                                            J. Schmidhuber. Powerplay: Training an increas-
                                                                 ingly general problem solver by continually search-


                                                                                                                   11

## Page 12

Is Curiosity All You Need? On the Utility of Emergent Behaviours from Curious Exploration



ing for the simplest still unsolvable problem. Fron-            N. Siegel, N. Heess, et al. Data-efficient hindsight
tiers in psychology, 4:313, 2013.                               off-policy option learning. In International Con-
R. Sekar, O. Rybkin, K. Daniilidis, P. Abbeel,                  ference on Machine Learning, pages 11340–11350.
D. Hafner, and D. Pathak. Planning to explore                   PMLR, 2021.
via self-supervised world models. In International
Conference on Machine Learning, pages 8583–8592.
PMLR, 2020.
A. Sharma, S. Gu, S. Levine, V. Kumar, and K. Haus-
man. Dynamics-aware unsupervised discovery of
skills. arXiv preprint arXiv:1907.01657, 2019.
A. Sharma, M. Ahn, S. Levine, V. Kumar, K. Haus-
man, and S. Gu. Emergent real-world robotic skills
via unsupervised off-policy reinforcement learning.
arXiv preprint arXiv:2004.12974, 2020.
E. Shelhamer, P. Mahmoudieh, M. Argus, and
T. Darrell.     Loss is its own reward: Self-
supervision for reinforcement learning. arXiv
preprint arXiv:1612.07307, 2016.
S. Singh, A. G. Barto, and N. Chentanez. Intrinsi-
cally motivated reinforcement learning. Technical
report, MASSACHUSETTS UNIV AMHERST DEPT
OF COMPUTER SCIENCE, 2005.
R. K. Srivastava, B. R. Steunebrink, and J. Schmid-
huber. First experiments with powerplay. Neural
Networks, 41:130–136, 2013.
S. Still and D. Precup. An information-theoretic ap-
proach to curiosity-driven reinforcement learning.
Theory in Biosciences, 131(3):139–148, 2012.
S. Sukhbaatar, Z. Lin, I. Kostrikov, G. Synnaeve,
A. Szlam, and R. Fergus. Intrinsic motivation and
automatic curricula via asymmetric self-play. arXiv
preprint arXiv:1703.05407, 2017.
M. Wulfmeier, A. Abdolmaleki, R. Hafner, J. T.
Springenberg, M. Neunert, T. Hertweck, T. Lampe,
N. Siegel, N. Heess, and M. Riedmiller. Composi-
tional transfer in hierarchical reinforcement learn-
ing. In Robotics: Science and Systems. Robotics:
Science and Systems Foundation, 2020a.
M. Wulfmeier, A. Byravan, T. Hertweck, I. Higgins,
A. Gupta, T. Kulkarni, M. Reynolds, D. Teplyashin,
R. Hafner, T. Lampe, et al. Representation matters:
Improving perception and exploration for robotics.
arXiv preprint arXiv:2011.01758, 2020b.
M. Wulfmeier, D. Rao, R. Hafner, T. Lampe, A. Ab-
dolmaleki, T. Hertweck, M. Neunert, D. Tirumala,


                                                                                                                 12

## Page 13

Is Curiosity All You Need? On the Utility of Emergent Behaviours from Curious Exploration



A. Simulation Environments                                      A.1. JACO Manipulation Environment

In this section we provide details about the two                This environment is designed to study manipula-
robotic simulation domains used in our experi-                  tion tasks like object lifting and stacking with a
ments.                                                          robotic arm (cf. fig. 6). The state observation space
                                                                consists of 72 dimensions: 24 features are used to
                                                                represent the robot’s proprioception as well as the
                                                                state of each object. The action space spans 9 di-
                                                                mensions: 6 concerning the arm and 3 concerning
                                                                the three-point gripper. A detailed description of
                                                                the environment is provided in table 1. Interactions
                                                                with the two objects (O1 = red cube, O2 = blue
                                                                cube) are evaluated using the sparse reward func-
                                                                tions reach_{red,blue} and lift_{red,blue}.
                                                                Each episode in this environment lasts 20 seconds
                                                                or 400 control timesteps.




Figure 6 | The JACO manipulation environment.
The 6 DoF robot arm with a 3 DoF gripper can
interact with multiple same-sized cubes in its
workspace.




Table 1 | State and action space semantics of JACO
environment.


  Fe at u r e                           Dimens ion
                                                                Figure 7 | The OP3 locomotion environment. The
                                                                20 DoF humanoid robot can walk around on a
  arm/joints_pos                                    6           plane. The episode terminates early, if the OP3 is
  arm/joints_vel                                    6
                                                                about to fall over.
  arm/hand/finger_joints_pos                        3
  arm/hand/finger_joints_vel                        3
  arm/hand/fingertip_sensors                        3
  arm/hand/pinch_site_pos                           3
  proprioception
                                               Í
                                                 = 24           A.2. OP3 Locomotion Environment

  O<i>/rel_pos_wrt_tcp                              3           This environment is designed to study locomotion
  O<i>/pos                                          3           with a humanoid robot (cf. fig. 7). The state ob-
  O<i>/orientation                                  4           servation consists of 49 proprioceptive features.
  O<i>/linvel                                       3
                                                                The 20-dimensional action space controls the ori-
  O<i>/angvel                                       3
                                                                entations of the robot’s head, ankle, elbow, hip,
  O<i>/proptype                                     5
  O<i>/dimensions                                   3           knee and shoulder. Actions passed to the robot
  perception per object <i>
                                               Í
                                                 = 24           are smoothed with an exponential filter to reduce
                                                                motion jerk. A detailed description of the envi-
  arm                                              6
                                                                ronment is provided in table 2. The robot always
  hand                                          Í 3             spawns in a standing, upright position. Locomo-
  action space                                   = 9
                                                                tion is evaluated by the dense reward functions
                                                                walk_{forward,backward} for forward and back-

                                                                                                                  13

## Page 14

Is Curiosity All You Need? On the Utility of Emergent Behaviours from Curious Exploration



Table 2 | State and action space semantics of OP3                    elu(·), FC(256), FC(1)]
environment.                                                       • 𝜋 : [FC(256), elu(·), FC(256), elu(·),
                                                                     FC(128), FC(size_action)]

  Fe at u r e                            Dimen s ion
                                                                The size_action is different for each environment
  walker/joints/pos                                 20          (cf. appendix A). The policy is optimised using
  walker/imu/linear_acc                              3          Adam (Kingma and Ba, 2014) with a learning rate
  walker/imu/angular_vel                             3
                                                                of 𝜂𝜋 = 3𝑒 − 4. The reward scale is set to 𝜂𝑟 = 10.0
  walker/imu/gravity                                 3
  scaled/action_filter/state                        20
                                                                across all experiments.
                                                  = 49
                                                Í
  proprioception
  head_{pan,tilt}                                    2          Replays The replays 𝐷 M and 𝐷 𝜋 store trajec-
  {l,r}_ankle_{pitch,roll}                           4          tories with a length of 𝑇 = 50 transitions. The
  {l,r}_elbow                                        2          buffer sizes used are |𝐷 M | = |𝐷 𝜋 | = 5𝑒 4 and each
  {l,r}_hip_{pitch,roll,yaw}                         6
                                                                trajectory in the buffers can be sampled at most
  {l,r}_knee                                         2
  {l,r}_shoulder_{pitch,roll}                        4          𝑛𝑚𝑎𝑥 = 𝑚𝑚𝑎𝑥 = 32 times (cf. section 3). The batch
  action space
                                                Í
                                                  = 20          size of samples drawn from the replays is set to
                                                                𝐵 = 64.

ward walking gaits respectively. Each episode in
this environment lasts 10 seconds or 200 control
timesteps. If the robot’s hip angle deviates more
than 15◦ from an upright orientation, the simu-
lation terminates early effectively preventing the
robot from falling over.


B. Model and Training Details

Across all experiments with the SelMo architecture,
we consistently use the following hyper-parameters
and model architectures. Each SelMo experiment
is run with a single actor for 𝑁 = 1𝑒 5 episodes.


World Model 𝑓𝑑 𝑦𝑛 The world model is im-
plemented as a multi-layer perceptron (MLP)
with the following layer sizes and activa-
tion functions: [FC(256), elu(·), FC(256),
elu(·), FC(size_state)] For each environment,
size_state is the sum of the dimensions for
proprioception and perception (cf. appendix A).
The world model is optimised using Adam (Kingma
and Ba, 2014) with a learning rate of 𝜂 M = 3𝑒 − 4.


Policy Both policy 𝜋 and critic 𝑄 are imple-
mented as two independent MLPs with the follow-
ing layer sizes and activation functions:

  • 𝑄 : [tanh(·), FC(512), elu(·), FC(512),

                                                                                                                  14
