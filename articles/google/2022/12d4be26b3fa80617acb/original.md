# Learning Robust Real-Time Cultural Transmission without Human Data

Source: https://arxiv.org/pdf/2203.00715

## Page 1

(a)                             (b)                            (c)                             (d)

                                        Figure 1 | Freeze-frames from a single episode of test-time evaluation, in chronological order from left to right.
                                        (a) Our cultural transmission agent (blue avatar) is spawned in a held-out task; (b) the agent finds a human
                                        (red avatar); (c) the agent follows the human on a rewarding path through goals while navigating terrain and
                                        obstacles; (d) the agent recalls and reproduces the demonstrated path after the human has dropped out. The




arXiv:2203.00715v1 [cs.LG] 1 Mar 2022
                                        numbers above the avatars indicate cumulative score across the episode. Videos of this agent are available on
                                        the website accompanying this paper.



                                        Learning Robust Real-Time Cultural
                                        Transmission without Human Data
                                        Cultural General Intelligence Team*
                                        * See Section 9 for Authors & Contributions




                                        Cultural transmission is the domain-general social skill that allows agents to acquire and use informa-
                                        tion from each other in real-time with high fidelity and recall. In humans, it is the inheritance process
                                        that powers cumulative cultural evolution, expanding our skills, tools and knowledge across genera-
                                        tions. We provide a method for generating zero-shot, high recall cultural transmission in artificially
                                        intelligent agents. Our agents succeed at real-time cultural transmission from humans in novel con-
                                        texts without using any pre-collected human data. We identify a surprisingly simple set of ingredients
                                        sufficient for generating cultural transmission and develop an evaluation methodology for rigorously
                                        assessing it. This paves the way for cultural evolution as an algorithm for developing artificial general
                                        intelligence.




                                        Corresponding authors: Edward Hughes (edwardhughes@deepmind.com), Richard Everett (reverett@deepmind.com).

## Page 2

Learning Robust Real-Time Cultural Transmission without Human Data



1. Introduction
Intelligence can be defined as the ability to acquire new knowledge, skills, and behaviours efficiently
across a wide range of contexts (Chollet, 2019). Human intelligence is especially dependent on our
ability to acquire knowledge efficiently from other humans. This knowledge is collectively known as
culture, and the transfer of knowledge from one individual to another is known as cultural transmission.
Cultural transmission is a form of social learning, learning assisted by contact with other agents. It
is specialised for the inheritance of culture (Heyes, 2018) via high fidelity, consistent recall, and
generalisation to previously unseen situations. We refer to these properties as robustness (Marcus,
2020). Robust cultural transmission is ubiquitous in everyday human social interaction, particularly
in novel contexts: copying a new recipe as seen on TV, following the leader on a guided tour, showing
a colleague how the printer works, and so on.
    We seek to generate an artificially intelligent agent capable of robust real-time cultural transmission
from human co-players in a rich 3D physical simulation. The motivations for this are threefold. First,
since cultural transmission is an ever-present feature of human social behaviour, it is a skill that
an artificially intelligent agent should possess to facilitate beneficial human-AI interaction. Second,
cultural transmission is the inheritance process that underlies the (Darwinian) evolution of culture
(Blackmore, 2000),1 arguably the fastest known intelligence-generating process (Henrich, 2015).
A convincing demonstration of cultural transmission would pave the way for cultural evolution as
an AI-generating algorithm (Clune, 2019; Leibo et al., 2019). Third, rich 3D physical simulations
with sparse reward pose hard exploration problems for artificial agents, yet human behaviour in this
setting is often highly informative and cheap in small quantities. Cultural transmission provides an
efficient means of structured exploration in behaviour space.
    We focus on a particular form of cultural transmission, known in the psychology and neuroscience
literature as observational learning (Bandura and Walters, 1977) or imitation (Heyes, 2016). In
this field, imitation is defined to be the copying of body movement. It is a particularly impressive
form of cultural transmission because it requires solving the challenging “correspondence problem”
(Nehaniv et al., 2002), instantaneously translating a sensory observation of another agent’s motor
behaviour into a motor reproduction of that behaviour oneself. In humans, imitation provides the
kind of high-fidelity cultural transmission needed for the cultural evolution of tools and technology
(De Tarde, 1903; Meltzoff, 1988). Borrowing the language of cognitive science, we want to know how
the skill of cultural transmission can develop during artificial agent ontogeny, or more colloquially,
childhood (Tomasello, 2016).
    Our artificial agent is parameterised by a neural network and we use deep reinforcement learning
(RL) to train the weights. The resulting neural network (with fixed weights) is capable of zero-
shot, high-recall cultural transmission within a “test” episode on a wide range of previously unseen
tasks. Our approach contrasts with prior methods in which the training itself is a process of cultural
transmission, namely imitation learning (Argall et al., 2009; Edwards et al., 2019; Hussein et al., 2017;
Torabi et al., 2019) and policy distillation (Hinton et al., 2015; Rusu et al., 2016). These methods
are highly effective on individual tasks, but they are not few-shot learners, require privileged access
to datasets of human demonstrations or a target policy, and struggle to generalise to held-out tasks
(Ren et al., 2020). Closer to our setting, Borsa et al. (2017); Ndousse et al. (2020); Woodward et al.
(2020) use RL to generate test-time social learning, but these agents lack the ability of within-episode
recall and only generalise across a limited task space.



   1 Cultural evolution, like all evolution by natural selection, is the inevitable consequence of three processes: variation,
selection and inheritance.



                                                                                                                            2

## Page 3

Learning Robust Real-Time Cultural Transmission without Human Data



    The central novelty in this work is the application of agent-environment co-adaptation (Stooke
et al., 2021; Wang et al., 2019) to generate an agent capable of robust real-time cultural transmission.
To this end, we introduce a new open-ended reinforcement learning environment, GoalCycle3D. This
environment offers a diverse task space by virtue of procedural generation, 3D rigid-body physics,
and continuous first-person sensorimotor control. Here, we explore more challenging exploration
problems and generalisation challenges than in previous literature. We introduce a rigorous cultural
transmission metric and transplant a two-option paradigm from cognitive science (Aplin et al., 2015;
Dawson and Foss, 1965; Whiten, 1998) to make causal inference about information transfer from
one individual to another. This puts us on a firm footing from which to establish state-of-the-art
generalisation and recall capabilities.
    Via careful ablations, we identify a minimal sufficient “starter kit” of training ingredients required
for cultural transmission to emerge, namely function approximation, memory (M), the presence of an
expert co-player (E), expert dropout (D), attentional bias towards the expert (AL), and automatic
domain randomisation (ADR). We refer to this collection by the acronym MEDAL-ADR. Individually,
these components aren’t complex, but together they generate a powerful agent. We analyse the
capabilities and limitations of our agent’s cultural transmission abilities on three axes inspired by
the cognitive science of imitation, namely recall, generalisation, and fidelity. We find that cultural
transmission generalises outside the training distribution, and that agents recall demonstrations
within a single episode long after the expert has departed. Introspecting the agent’s "brain", we find
strikingly interpretable neurons responsible for encoding social information and goal states.




                                                                                                        3

## Page 4

Learning Robust Real-Time Cultural Transmission without Human Data




Figure 2 | The GoalCycle3D task space at a glance.


2. Task space
To train and evaluate our agents, we introduce a 3D physical simulated task space called GoalCycle3D,
inspired by the GoalCycle environment of Ndousse et al. (2020). This task space allows us to explore
cultural transmission of navigational skills: a natural starting point given the importance of navigation
in human and animal culture (Bond, 2020; Jesmer et al., 2018; Mueller et al., 2013; Palacín et al.,
2011) and the prior focus on navigation problems in AI (Alonso et al., 2020; Banino et al., 2018;
Mirowski et al., 2016, 2018).
    Each task contains procedurally-generated terrain, obstacles, and goal spheres, with parameters
randomly sampled on task creation. Each agent is independently rewarded for visiting goals in a
particular cyclic order, also randomly sampled on task creation. The correct order is not provided
to the agent, so an agent must deduce the rewarding order either by experimentation or via cul-
tural transmission from an expert. Our task space presents navigational challenges of open-ended
complexity, parameterised by world size, obstacle density, terrain bumpiness and number of goals.
    Similar to Stooke et al. (2021), we decompose an agent’s task as the direct product of a world, a
game and a set of co-players. The world comprises the size and shape of the terrain and locations
of objects. The game defines the correct order(s) of goals and the reward dynamics for each player.
Co-players are other interactive policies in the world, consuming observations and producing actions.
In the remainder of this section, we provide an overview of the world space, game space and player
interface, summarised in Figure 2. For detailed information, see Appendix A.


                                                                                                       4

## Page 5

Learning Robust Real-Time Cultural Transmission without Human Data



2.1. World space

Each world is built using the Unity game engine (Juliani et al., 2018; Ward et al., 2020). It is a
three-dimensional simulated physical space in which avatars are situated. An avatar is an embodiment
of a player in the virtual world and is capable of perception and movement. Each world is perfectly
square, of size between 16 × 16m2 and 37 × 37m2 . The bumpy terrain is procedurally generated
using Libnoise (Bevins, 2003), parameterised by frequency and amplitude. The playable terrain is
bounded by an impermeable barrier, invisible to players but visible to human observers.
    Within the playable terrain are procedurally-generated horizontal and vertical obstacles, parame-
terised by density. The obstacles create navigational and perception challenges for players. In empty
worlds, the path between two goals is often immediately visible, and typically a straight line. In
worlds with obstacles, visibility can be highly restricted, since obstacles block vision and the LIDAR
sensors used by our agents (see Section 2.3). Moreover, players may need to take complex paths to
reach a goal, including jumping or crouching, requiring continued actions for many steps. Figures A.1
and A.2 illustrate some representative worlds using different parameters and seeds.


2.2. Game space

Players are positively rewarded for visiting goal spheres in particular cyclic orders. In each possible
order, every goal appears exactly once. Therefore, the set of distinct orders may be conveniently
expressed as cyclic permutations of maximum length. To construct a game, given a number of goals
𝑛, an order 𝜎 is sampled uniformly at random. The positively rewarding orders for the game are then
                                                                                                   2
fixed to be {𝜎, 𝜎−1 } where 𝜎−1 is the opposite direction of the order 𝜎. An agent has a chance ( 𝑛−1)! of
selecting a correct order at random at the start of each episode. In all our training and evaluation we
use 𝑛 ≥ 4, so one is always more likely to guess incorrectly. Note that 𝜎 and 𝜎−1 are equally difficult,
equally rewarding options, provided that the world is not chiral.2
    Players receive a reward of +1 for entering a goal in the correct order, given the previous goals
entered. The first goal entered in an episode always confers a reward of +1. If a player enters an
incorrect goal, they receive a reward of −1 and must now continue as if this were the first goal they
had entered. If a player re-enters the last goal they left, they receive a reward of 0. The optimal
policy is to divine a correct order, by experimentation or observation of an expert, and then visit the
spheres in this cyclic order for the rest of the episode. At the start of each episode, goals are placed
randomly in the world, subject to the constraint that they do not overlap, achieved via rejection
sampling. Figure A.3 illustrates some of the game mechanics.
    We can classify paths between goals according to their topology. Distinct topologies are charac-
terised by the number of self-intersections on the path, which we refer to as “crossings”. Different
topologies present players with different challenges, since the relative position of the next goal with
respect to the others is altered. Moreover, topologies with a higher number of crossings tend to
have longer paths. During training, we use rejection sampling to achieve a uniform distribution over
topologies. Figure 3 depicts all possible topologies in games with 4, 5 and 6 goals, which we refer to
as 4-, 5-, and 6-cycle tasks.


2.3. Player interface

Human players observe the environment through an egocentric first-person camera with a resolution
of 640 × 480 pixels. Agents observe the environment through a LIDAR sensor. The LIDAR sensor
   2 That is to say, assuming there is no difference between the world and its mirror image from above with respect to
performing a given trajectory.



                                                                                                                    5

## Page 6

Learning Robust Real-Time Cultural Transmission without Human Data




Figure 3 | An overview of all 4- 5-, and 6-cycle topologies, characterised by the number of crossings in their
shortest paths.


performs raycasts uniformly distributed in polar coordinates, with azimuth ranging from 0° to 360°,
altitude ranging from −90° to +90°, and a grid of 14 × 14 rays. Each ray returns a one-hot encoding
of the object with which the ray has intersected (vertical obstacle, horizontal obstacle, goal, avatar,
terrain), its distance and, for goals only, its RGB color. The ray only returns the first object with
which it collides. Therefore, for agents, all objects are opaque, including goals, and the boundary
of the world is invisible. In addition, each agent is equipped with an AVATAR sensor, which outputs
the 3-dimensional relative distance of the nearest co-player in Cartesian coordinates in the frame of
reference of the avatar.3 Figure 4 compares the human RGB and agent LIDAR observations.




Figure 4 | (left) A third-person camera view at an instant in time. (centre) The human player RGB observation
for the blue avatar. (right) A visualisation of the agent LIDAR observation for the same avatar. Each ray also
reports the distance to the hit point, which is not shown in this rendering. The human player observation
corresponds approximately to the highlighted central 4 × 4 array of the agent LIDAR observation.

    The action space is 5-dimensional and continuous, with each action dimension taking values
in [−1, 1]. The five dimensions represent moving forwards and backwards, moving left and right,
rotating left and right, rotating up and down, and jumping and crouching. Players may take any
combination of actions simultaneously. Humans interact using a discretised action set, with each
action having values in {−1, 0, +1}, mapped to keyboard inputs. Movement dynamics are subject to
inertia: players continue to move in their current direction, albeit at a diminishing rate, even when
not sending any movement actions corresponding to that same direction.
    Avatars can be controlled by a Unity scripted player, which we dub an expert bot. Expert bots are
“oracles”, receiving privileged information about the correct order of goals to traverse, navigating
   3 This is used as a regression target during training but not passed as an input to the agent’s neural network, so is not
required at test time.



                                                                                                                          6

## Page 7

Learning Robust Real-Time Cultural Transmission without Human Data



using the Unity NavMesh (van Toll et al., 2012), and jumping and crouching when colliding with
horizontal obstacles. These movement patterns are simple heuristics, so the expert bots are not
guaranteed to find the most efficient trajectory from one goal to the next.


2.4. Probe tasks

To better understand and compare the performance of our agents under specific conditions, we test
them throughout training on a set of “probe tasks”. These tasks are hand picked and held out from
the training distribution (i.e. they are not used to update any neural network weights). The worlds
and games used in our probe tasks are shown in Figure 5.




            (a) Empty world, 4-goal games.                                 (b) Empty world, 5-goal games.




                                      (c) Complex world, 4- and 5-goal games.

Figure 5 | The worlds and games used as probe tasks. These cover a representative range of crossings and
colour combinations. The complex world probes require clear examples of jumping behaviours and navigation
around vertical obstacles. The human movement pattern in all probes is always goal-directed and near-optimal,
but clearly different from a scripted bot, taking some time to get situated in the first few seconds and not taking
an identical path on repeated cycles, for instance. See example videos.

    Importantly, these tasks are not chosen based on agent performance. Instead, they are chosen to
represent a wide space of possible worlds, games, and co-players. For example, we desire cultural
transmission both in worlds devoid of any obstacles and in worlds that are densely covered. Con-
sequently, we included both in our set of probe tasks. We save checkpoints of agents throughout
training at regular intervals and evaluate each checkpoint on the probe tasks. This yields a held-out
measure of cultural transmission at different points during training, and is a consistent measure to
compare across independent training runs.
    While we seek to generate agents capable of robust real-time cultural transmission from human
co-players, it is infeasible to measure this during training at the scale necessary for conducting effective
research. Therefore we create “human proxy” expert co-players for use in our probe tasks as follows.
A member of the team plays each task alone and with privileged information about the optimal cycle.
For each task, we record the trajectory taken by the human as they demonstrate the correct path. We
then replay this trajectory to generate an expert co-player in probe tasks, disabling the human proxy’s
collision mesh to ensure that the human trajectory cannot be interfered with by the agent under test.



                                                                                                                 7

## Page 8

Learning Robust Real-Time Cultural Transmission without Human Data



3. Learning algorithm
Our hypothesis is that robust cultural transmission is a “cognitive gadget” (Heyes, 2018). We show
that cultural transmission can be reinforcement learned purely from individual reward (Silver et al.,
2021). We require only that the environment contains knowledgeable co-players and that the agent
has a minimal sufficient number of representational and experiential biases (see Section 4). From the
perspective of an agent capable of cultural transmission from an expert, the policy of the expert must
be inferred online using only the transition dynamics of the environment. In other words, the agent
must solve the correspondence problem.
    If our agent learns a cultural transmission policy, it is by observing an expert agent in the world and
correlating improved expected return with the ability to reproduce the other agent’s behaviour. If that
cultural transmission policy is robust, then reinforcement learning (RL) must have favoured imitation
with high fidelity, generalising across a range of contexts, and recalling transmitted behaviours. As
a basis for our claims, we use a state-of-the-art continuous control deep reinforcement learning
algorithm, maximum a posteriori policy optimisation (MPO) (Abdolmaleki et al., 2018a). For details
of the RL formalism and MPO algorithm, see Appendix B.
    A crucial challenge in RL is the balance between exploration and exploitation. Exploration involves
discovering new parts of the state-action space and their implications for value; exploitation involves
using learned information about valuable states and actions to gain reward (Kearns and Singh, 2002).
Exploration is challenging when reward is sparse or deceptive and the state-action space is large.
There may be many steps required to discover an improved strategy which forego the reward offered
by exploitation. In such “hard exploration” problems, RL is prone to falling into local optima. We
show how an independent agent can learn to model its environment, and particularly others therein,
to solve held-out hard exploration problems.
    Reinforcement learning of cultural transmission cannot occur in fully-observed tabular settings
where the environment reward is unaffected by the behaviour of the expert. The proof of this is
straightforward. For an agent to learn cultural transmission, they must be rewarded in states where
the behaviour of an expert co-player is salient. However, in a fully observed setting, these states
also contain perfect information about the environmental features. By assumption these features
determine the agent’s reward independently of the behaviour of the expert. If the setting is tabular,
there is no aliasing of states, so the behaviour of the expert is irrelevant from the perspective of the
Q-function.
    In our setting we violate the assumptions of this lemma in two ways: by operating in a partially
observable setting, and by operating in a rich 3D physical world that necessitates function approxima-
tion. Under these conditions, with appropriate domain randomisation and attention biases, we show
that reinforcement learning on environment reward alone is sufficient to learn a cultural transmission
policy. The corresponding neural network aliases states in such a way that it can both infer hidden
information from the expert and reuse that information after the expert has dropped out.




                                                                                                         8

## Page 9

Learning Robust Real-Time Cultural Transmission without Human Data



4. Methods
Here we describe the minimal sufficient list of ingredients for the emergence of robust real-time
cultural transmission. Individually, none of the ingredients are complex. Yet, from these simple,
general building blocks arises an agent with powerful generalisation and recall.




Figure 6 | The minimal sufficient ingredients that comprise our methods, grouped by the timescale on which
they operate.


4.1. Cultural Transmission (CT) metric

To rigorously evaluate the cultural transmission capability of a fixed neural network, we must first
define precisely what this means. Naïvely, the agent must improve its performance upon witnessing an
expert demonstration, and maintain that improvement within the same episode once the demonstrator
has departed. But this is not quite a sufficient condition, for two reasons.
    First, what seems like test-time cultural transmission might actually be cultural transmission
during training, leading to memorisation (and subsequent deployment) of fixed navigation routes.
To address this, we evaluate cultural transmission in held-out test tasks and with human expert
demonstrators (Anand et al., 2021; Cobbe et al., 2020; Justesen et al., 2018), similar to the familiar
train-test dataset split in supervised learning (Xu and Goodacre, 2018). Capturing this intuition, we
define a scalar cultural transmission metric below.
    Second, what looks like test-time cultural transmission may in fact merely be independent
behaviour, conditioned on the presence of a co-player, but not the information they bear. To address
this, we borrow the “two-option paradigm”, standard in studies of animal imitation (Aplin et al.,
2015; Dawson and Foss, 1965; Whiten, 1998). Every one of our tasks contains two different, equally
difficult, and equally rewarding options, of which the expert demonstrates only one. We find that
our agent consistently displays the same option as the expert, both when together with the expert
and after the expert has dropped out. This provides evidence of test-time cultural transmission (see
Section 6.3). Crucially, there is no option bias during training or testing: in any given task we sample
the expert’s direction uniformly at random from the 2 optimal possibilities.
    Let 𝐸 be the total score achieved by the expert in an episode of a given task. Let 𝐴full be the score
of an agent with the expert present for the full episode. Let 𝐴solo be the score of the same agent
without the expert. Finally, let 𝐴half be the score of the agent with the expert present from the start to
halfway into the episode. These tasks are implemented by using the expert dropout types ‘No’, ‘Full’,
and ‘Half ’, described in Section 4.3. We define the cultural transmission (CT) metric as

                                           1 𝐴full − 𝐴solo 1 𝐴half − 𝐴solo
                                  CT ..=                  +                .                          (1)
                                           2       𝐸        2      𝐸


                                                                                                         9

## Page 10

Learning Robust Real-Time Cultural Transmission without Human Data



    We identify several important values for CT. A completely independent agent doesn’t use any
information from the expert. Therefore it has a value of CT near 0, since 𝐴full , 𝐴solo , and 𝐴half are all
similar. A fully expert-dependent agent has a value of CT near 0.75. This is because 𝐴full ≈ 𝐸, 𝐴solo ≈ 0
and 𝐴half ≈ 0.5 𝐸, making the first term close to 0.5 and the second term close to 0.25. An agent that
follows perfectly when the expert is present, but continues to achieve high scores once the expert is
absent has a value of CT near 1. This is the desired behaviour of an agent from a cultural transmission
perspective, since the knowledge about how to solve the task was transmitted to, retained by and
reproduced by the agent. Note that CT does not distinguish well between perfect following and the
combination of imperfect following and imperfect recall. This motivates the more detailed analysis of
our agent’s capabilities in Section 6.


4.2. Agent architecture and Memory (M)

Our agent architecture is depicted in Figure 7. The encoded observation is fed to a single-layer
recurrent neural network (RNN) with an LSTM core (Hochreiter and Schmidhuber, 1997b) of size
512. This RNN is unrolled for 800 steps during training. The output of the LSTM, which we refer to
as the belief, is passed to a policy, value and auxiliary prediction head. The policy and value heads
together implement the MPO algorithm, while the prediction head implements the attention loss
described in Section 4.4. The AVATAR sensor observation is used as a prediction target for this loss.
Our agent is trained using a large scale distributed training framework, described in Appendix C.1.
Further details of the hyperparameters used for learning are reported in Appendices C.2.




Figure 7 | Agent architecture, including training losses.


4.3. Expert Dropout (ED)

Cultural transmission requires the acquisition of new behaviours from others. For an agent to robustly
demonstrate cultural transmission, it is not sufficient to imitate instantaneously; the agent must also


                                                                                                        10

## Page 11

Learning Robust Real-Time Cultural Transmission without Human Data



internalise this information, and later recall it in order to display the transmitted behaviour. We
introduce expert dropout as a mechanism both to test for and to train for this recall ability.
    At each timestep in an episode, the expert is rendered visible or hidden from the agent. Given a
difficult exploration task which the agent cannot solve through solo exploration, we can measure its
ability to recall information gathered through cultural transmission by observing whether or not it
is able to solve the task during the contiguous steps in which the expert is hidden. During training,
we apply expert dropout in an automatic curriculum to encourage this recall ability, as described in
Section 4.5.
    Mathematically, we formulate expert dropout as follows. Let 𝑒𝑡 ∈ ℤ2 be the state of expert dropout
at timestep 𝑡 . State 0 corresponds to the expert being hidden at time 𝑡 , by which we mean it will not
be detected in any player’s observation. State 1 corresponds to the expert being visible at time 𝑡 . An
expert dropout scheme is characterised by the state transition functions 𝑒𝑡+1 = 𝑓 ( 𝑒𝑡 , 𝑡 ). We define the
following schemes:

No dropout     𝑓 ( 𝑒𝑡 , 𝑡 ) = 1 for all 𝑡 .                   Full dropout         𝑓 ( 𝑒𝑡 , 𝑡 ) = 0 for all 𝑡 .


Half dropout For episodes of length 𝑁 timesteps,
                                                  (
                                                    1 𝑡 ≤ b 𝑁 /2c
                                   𝑓 ( 𝑒𝑡 , 𝑡 ) =                 .                                               (2)
                                                    0 𝑡 > b 𝑁 /2c


Probabilistic dropout Given transition probability 𝑝 ∈ [0, 1],
                                     (
                                       𝑒𝑡 + 1 mod 2 with probability 𝑝
                      𝑓 ( 𝑒𝑡 , 𝑡 ) =                                       .                                      (3)
                                       𝑒𝑡           with probability 1 − 𝑝


4.4. Attention Loss (AL)

To use social information, agents need to notice that there are other players in the world that have
similar abilities and intentions as themselves (Ndousse et al., 2020; Rabinowitz et al., 2018). Agents
observe the environment without receiving other players’ explicit actions or observations, which we
view as privileged information. Therefore, we propose an attention loss which encourages the agent’s
belief to represent information about the current relative position of other players in the world. We
use “attention” here in the biological sense, identifying what is important, in particular, that agents
should pay attention to their co-players. Similar to previous work (e.g. Vezhnevets et al. (2019)), we
use a privileged AVATAR sensor as a prediction target, but not as an input to the neural network, so it
is not required at test time.
    Starting from the belief, we concatenate the agent’s current action, pass this through two MLP
layers of size 32 and 64 with relu activations, and finally predict the egocentric relative position
of other players in the world at the current timestep. The objective is to minimise the 1 distance
between the ground truth and predicted relative positions. The attention loss is set to zero when the
agent is alone (for instance, when the expert has dropped out). For more details, including empirical
determination of attention loss hyperparameters, see Appendix C.3.

4.5. Automatic Domain Randomisation (ADR)

An important ingredient for the development of cultural transmission in agents is the ability to train
over a diverse set of tasks. Without diversity, an agent can simply learn to memorise an optimal


                                                                                                                   11

## Page 12

Learning Robust Real-Time Cultural Transmission without Human Data



route. It will pay no attention to an expert at test-time and its behaviour will not transfer to distinct,
held-out tasks. This diverse set of tasks must be adapted according to the current ability of the agent.
In humans, this corresponds to Vygotsky’s concept of a dynamic “Zone of Proximal Development”
(ZPD). (Vygotsky, 1980). This is defined to be the difference between a child’s “actual development
level as determined by independent problem solving” and “potential development as determined
through problem solving under adult guidance or in collaboration with more capable peers”. We also
refer to the ZPD by the more colloquial term “Goldilocks zone”, one where the difficulty of the task is
not too easy nor too hard, but just right for the agent.
    We use Automatic Domain Randomisation (ADR) (OpenAI et al., 2019) to maintain task diversity
in the Goldilocks zone for learning a test-time cultural transmission ability. To apply ADR, each task
must be parameterised by a set of 𝑑 parameters, denoted by 𝜆 ∈ ℝ𝑑 . In GoalCycle3D, these parameters
may be related to the world, such as terrain size or tree density, the game, such as number of goals,
or the co-players, such as bot speed.
   Each set of task parameters 𝜆 are drawn from a distribution 𝑃𝜙 ( Λ) over the ( 𝑑 − 1)-dimensional
standard simplex, parameterised by a vector 𝜙. We use a product of uniform distributions with 2𝑑
parameters and joint cumulative density function

                                                                   1
                                                            𝑑
                                                            Ö
                                               𝑃𝜙 ( 𝜆 ) =                   ,                         (4)
                                                            𝑖=1
                                                                𝜙𝑖𝐿 − 𝜙𝑖𝐻

defined over the standard simplex given by

                             𝜆 : 𝜆 𝑖 ∈ [ 𝜙𝑖𝐿 , 𝜙𝑖𝐻 ] for 𝑖 ∈ {1, . . . , 𝑑 }, 𝜆 ∈ ℝ𝑑 .                (5)
                           


    Roughly speaking, the simplex boundaries 𝜙𝑖𝐿 or 𝜙𝑖𝐻 are expanded if the training cultural trans-
mission metric exceeds an upper threshold and contracted if the training cultural transmission metric
drops below a lower threshold. This maintains the task distribution in the Goldilocks zone for learning
cultural transmission. For more details, see Appendix C.4.




                                                                                                       12

## Page 13

Learning Robust Real-Time Cultural Transmission without Human Data



5. Training and evaluation
Our agent initialisation and procedural world generation algorithm use seeds for their pseudorandom
number generators. We first describe in detail results for individual representative seeds, then provide
mean and variance statistics across 10 seeds in Section 5.4. We distinguish between the training CT
metric, measured on tasks sampled from the training task distribution, and the evaluation CT metric,
measured on held-out probe tasks defined in Section 2.4. In both cases, we compute a scalar CT
metric from the per-task CT metrics by taking a uniform average. For further results, see Appendix D.


5.1. Training without ADR

In this experiment, we do not control any task parameter using ADR. We study a simple task consisting
of a 4-goal game in a 16 × 16 world with no obstacles and flat terrain. Figure 8 shows the training
cultural transmission metric and the agent score as training progresses.




Figure 8 | Training cultural transmission metric and agent score for training without ADR on 4-goal, 16 × 16
world with no obstacles and flat terrain. Colours indicate four distinct phases of agent behaviour: (1) (red)
startup and exploration, (2) (blue) learning to follow, (3) (yellow) learning to remember, (4) (purple) becoming
independent from expert.

    The training cultural transmission metric shows four distinct phases over the training run, each
corresponding to a distinct social learning behaviour of the agent. In phase 1 (red), the agent starts
to familiarise itself with the task, learns representations, locomotion, and explores, without much
improvement in score. In phase 2 (blue), with sufficient experience and representations shaped by
the attention loss, the agent learns its first social learning skill of following the expert bot to solve the
task. The training cultural transmission metric increases to 0.75, which suggests pure following.
    In phase 3 (yellow), the agent learns the more advanced social learning skill that we call cultural
transmission. It remembers the rewarding cycle while the expert bot is present and retrieves that
information to continue to solve the task when the bot is absent. This is evident in a training cultural
transmission metric approaching 1 and a continued increase in agent score.
    Lastly, in phase 4 (purple), the agent is able to solve the task independently of the expert bot.
The training cultural transmission metric falls back towards 0 while the score continues to increase.
Together, this suggests that the agent is able to achieve high scores with or without the bot. It has
learned an “experimentation” behaviour, which involves using hypothesis-testing to infer the correct
cycle without reference to the bot, followed by exploiting that correct cycle more efficiently than the
bot does, resulting in a continuing increase in score. We do not see this experimentation behaviour
emerge in the absence of prior social learning abilities: social learning creates the right prior for
experimentation to emerge. Example videos corroborate our observations.



                                                                                                             13

## Page 14

Learning Robust Real-Time Cultural Transmission without Human Data



5.2. Training with single-parameter ADR

In this experiment, we use ADR to increase task complexity appropriately to maintain the Goldilocks
zone for the learning of cultural transmission, controlling the world size of the training tasks. Figure 9
shows the training curves for the experiment.




Figure 9 | Training curves for training with ADR controlling the world size parameter. (left) The upper boundary
of the world size randomisation range, the lower boundary is fixed at 16. (centre) The cultural transmission
metric as measured from training environments and held-out probe tasks. (right) The average avatar score
over the training run. Note that the decreasing score does not indicate lower performance, since the maximum
achievable score decreases with increasing world size.

    The difference between Figures 8 and 9 is clear. In Figure 9, the training cultural transmission
increases to near 1 and remains above 0.7 for the duration of the experiment without dropping
towards 0. This shows the effect of applying ADR to a single parameter. At the start of training, before
the world size upper boundary started to increase, all worlds are of size 16 × 16. This is the same as
in the previous experiment, and we see the same progression in the training cultural transmission
metric through phases 1 to 3 as in Figure 8. However, as the training cultural transmission metric
increases above a threshold (0.8 in this experiment), the upper boundary begins to increase in steps
of 1. This continues until the maximum world size of 37 × 37 is reached. The progression of novel
tasks prevents the collapse of the CT metric towards 0: our agent no longer enters phase 4.


5.3. Training with multi-parameter ADR

In this experiment, we train our best cultural transmission agent by using ADR to control the set of
task parameters in Table D.1. The parameters include changes to the world that make navigating the
terrain more difficult (world size, bumpiness), additional skills to be learned (vertical and horizontal
obstacles), and changes to the expert behaviour (bot speed, dropout transition probability). Together,
these parameters interact to create tasks that increase in complexity and decrease in expert reliability.
     Figure 10 shows the expansion of the randomisation ranges for all parameters for the duration of
the experiment. The training cultural transmission metric is maintained between the boundary update
thresholds 0.75 and 0.85. We see an initial start-up phase of around 100 hours when social learning
first emerges in a small, simple set of tasks. Once the training cultural transmission metric exceeds
0.75, all randomisation ranges began to expand. Different parameters expand at different times,
indicating when the agent has mastered different skills such as jumping over horizontal obstacles
or navigating bumpy terrain. For intuition about the meaning of the parameter values, see example
videos at different times during training.
    Figure 11 shows the evaluation cultural transmission metric over time. Note that all probe tasks


                                                                                                             14

## Page 15

Learning Robust Real-Time Cultural Transmission without Human Data




Figure 10 | Expansion of parameter randomisation ranges over time, as controlled by ADR. See Figure D.1 for
training CT metrics used to decide whether to expand or contract range boundaries. Note a sharp reduction
and prolonged instability in world size upper boundary after 200 hours of training. This is likely due to the
lack of coordination between parameter boundaries under ADR.


are strictly out-of-distribution: during training the world size never expands to 32 × 32, and human
demonstrations are qualitatively different from an expert bot. Despite these differences, the evaluation
CT metric on empty 4-goal tasks reaches a final value of 0.85, indicating good generalisation and
recall. In the 5-goal tasks, the evaluation CT metric is lower. As we show in Section 6, our agent is
still capable of recall and generalisation with 5 goals, but performance drops off in larger worlds. The
prominent ‘dip’ in evaluation cultural transmission metrics after 100 training hours is due to ADR
starting to expand randomisation ranges at around 100 training hours. This leads to a momentary
drop in social learning ability, which is amplified by the difficulty of evaluation tasks. ADR pauses the
expansion until the agent recovers at around 150 hours.




Figure 11 | Evaluation cultural transmission metric in three sets of probe tasks.


5.4. Evaluation via ablations

Via ablations, we identify a minimal sufficient set of representational and experiential biases which
give rise to cultural transmission. The five ingredients are memory (M), expert demonstrations (E),
dropout (D), an attention loss (AL), and automatic (A) domain randomisation (DR). We refer to an
agent trained with all of these ingredients as MEDAL-ADR. In this section, we ablate each component
in turn, showing their impact on performance and cultural transmission capability in empty and
complex probe tasks. For more details, see Appendix D.4.



                                                                                                          15

## Page 16

Learning Robust Real-Time Cultural Transmission without Human Data



    For all our ablations, we plot the score achieved throughout training along with the training and
evaluation cultural transmission metrics. We report the mean performance for each of these measures
across 10 initialisation seeds for agent parameters and task procedural generation. The shaded area
on the graphs represents one standard deviation. We also report the expert’s score and the best seed
for scale and upper bound comparisons. Figures 12, 13 and 14 show the results.




Figure 12 | Three different ablated agents, each trained without one crucial ingredient: without an expert
(M––––), memory (–EDAL), or attention loss (MED––). The evaluation CT is calculated on empty world 5-goal
probe tasks. All of these agents fail to even partially solve the task (left). They are unable to rely on social cues
to acquire cultural information during training (centre) and, consequently, during testing (right). The result for
M–––– shows that our task space presents a hard exploration challenge, since this is a pure RL baseline.




Figure 13 | Isolating the importance of expert dropout, we compare our MEDAL agent with the ablated ME–AL
agent. ME–AL is more sample efficient (left), but MEDAL achieves higher CT during training (centre) and when
evaluated on empty world 5-goal probe tasks (right). This is because MEDAL is capable of within-episode
recall, whereas ME-AL is not. ME-AL represents the previous state-of-the-art method (Ndousse et al., 2020).




Figure 14 | Isolating the automatic (A) and domain randomisation (DR) components, we show that our MEDAL-
ADR agent outperforms the ablated MEDAL-–DR and MEDAL-––– agents. The evaluation CT metric is computed
in complex world 5-goal probe tasks (right). MEDAL-–DR is competitive only on some tasks, while MEDAL-–––
hardly learns. Thanks to its adaptive curriculum, MEDAL-ADR achieves the best score and the highest CT.



                                                                                                                  16

## Page 17

Learning Robust Real-Time Cultural Transmission without Human Data



6. Analysis
In this section, we analyse our agent. There are three key strands of novelty compared with previous
work: strong within-episode recall, generalisation over a diverse task space and rigorous measurement
of high-fidelity knowledge transfer. To understand how our agent is capable of this, we “neuroimage”
the memory activations, finding clearly interpretable individual neurons. We use held-out task seeds
in all of our analyses. For full details, see Appendix E.


6.1. Recall

To assess the recall capabilities of our agents, we quantify their performance across a set of tasks
where the expert drops out. The intuition here is that if our agent is able to recall information well,
then its score will remain high for many timesteps even after the expert has dropped out. However, if
the agent is simply following the expert or has poor recall, then its score will instead drop greatly.
    For each task, we evaluate the score of the agent across a number of contiguous 900-step trials,
comprising an episode of experience for the agent. In the first trial, the expert is present alongside
the agent, and thus the agent can infer the optimal path from the expert. However, from the next
trial onwards the expert is dropped out, so the agent must continue to solve the task alone. The
world, agent, and game are not reset between trial boundaries; we use the term “trial” to refer to the
bucketing of score accumulated by each player within the time window. We consider recall from two
different experts, a scripted bot and a human player. For both, we use the worlds from the 4-goal
probe tasks introduced in Section 2.4.
    Figure 15 compares the recall abilities of our agent trained with expert dropout (MEDAL-ADR)
and without (ME–AL, closely related to the prior state of the art in Ndousse et al. (2020)). Notably,
after the expert has dropped out, we see that our MEDAL-ADR agent is able to continue solving
the task for the first trial while the ablated ME–AL agent cannot. MEDAL-ADR maintains a good
performance for several trials after the expert has dropped out, despite the fact that the agent only
experienced 1800-step episodes during training.




Figure 15 | Score of MEDAL-ADR and ME–AL agents across trials since the expert dropped out. (left) The
experts are scripted bots. (right) The experts are human trajectories. MEDAL-ADR is able to recall significantly
better than ME-AL. An accompanying video shows MEDAL-ADR’s memorisation in a 3600-step (4 trial) episode.


6.2. Generalisation

To assess the generalisation capabilities of our agents, we quantify their performance over a distribution
of procedurally-generated tasks. We decompose our analysis of generalisation into world space, game


                                                                                                             17

## Page 18

Learning Robust Real-Time Cultural Transmission without Human Data



space, and expert space. We analyse both “in-distribution” and “out-of-distribution” generalisation,
with respect to the distribution of parameters seen in training (see Table E.1). Out-of-distribution
values are calculated as ±20% of the min/max in-distribution ADR values where possible, and indicated
by cross-hatched bars in all figures.
    In every task, an expert bot is present for the first 900 steps, and is dropped out for the remaining
900 steps. We define the normalised score as the agent’s score in 1800 steps divided by the expert’s
score in 900 steps. An agent which can perfectly follow but cannot remember will score 1. An agent
which can perfectly follow and can perfectly remember will score 2. Values in between correspond to
increasing levels of cultural transmission.


World space The space of worlds is parameterised by the size and bumpiness of the terrain (terrain
complexity) and the density of obstacles (obstacle complexity). To quantify generalisation over this
space, we generate tasks with worlds from the Cartesian product of these complexities, with zero-noise
expert bots, and with games uniformly sampled across the possible number of crossings for 5 goals.




                                                              (b) Example worlds sampled from the extremal values of
                                                                           the distribution parameters.


       (a) Normalised score across complexities.

Figure 16 | MEDAL-ADR generalises across world space parameters, demonstrating both following and re-
membering across much of the space. Obstacle complexity and terrain complexity are defined in Appendix E.
Hatched cells denote out-of-distribution values. Sample videos for the extremal values can be found on the
website.

    From Figures 16 and 17, we conclude that MEDAL-ADR generalises well across the space of worlds,
demonstrating both following and remembering across a majority of the space, including when the
world is out-of-distribution. As both obstacle and terrain complexity increases, the performance of
our agent drops. For example, as both complexities exceed 0.8 (and are therefore out-of-distribution),
the agent’s score drops below 1: while it can follow near-perfectly, it is unable to remember. Score
gradually decreases as each of the world’s individual parameters increases. This is most notable with
the world size parameter. Comparing to Figure 10, this is unsurprising: it is likely that a combination
of more training, a longer recurrent unroll, and a larger memory may be required to generate an
agent capable of cultural transmission in larger worlds, where the number of timesteps for a complete
goal cycle demonstration is larger.



                                                                                                                  18

## Page 19

Learning Robust Real-Time Cultural Transmission without Human Data




Figure 17 | A slice through the world space allows us to disentangle MEDAL-ADR’s generalisation capability
across different world space parameters. For the top parameters (terrain complexity), larger values lead to a
gradual reduction in performance. For the bottom parameters (obstacle complexity), performance is stable
until they reach their larger out-of-distribution values.


Game space The space of games is defined by the number of goals in the world as well as the number
of crossings contained in the correct navigation path between them. To quantify generalisation over
this space, we generate tasks across the range of feasible “ 𝑁 -goal 𝑀 -crossing” games, each with a
zero-noise expert bot in a flat empty world of size 23.
    Figure 18 shows our agent’s ability to generalise across games, including those outside of its
training distribution. Notably, MEDAL-ADR can perfectly remember all numbers of crossings for
the in-distribution 5-goal game. We also see impressive out-of-distribution generalisation, with our
agent exhibiting strong remembering, both in 4-goal and 0-crossing 6-goal games. Even in complex
6-goal games with many crossings, our agent can still perfectly follow. Clearly we require more
randomisation to get good generalisation of memorisation to higher numbers of goals.




Figure 18 | MEDAL-ADR generalises across games, demonstrating remembering capability both inside and
outside the training distribution. Hatched bars denote out-of-distribution values. This can be seen in the videos
of generalisation over the game space.




                                                                                                              19

## Page 20

Learning Robust Real-Time Cultural Transmission without Human Data



Expert space The space of experts is defined by the speed, dropout probability, and action distribu-
tion taken by the expert in the world. To quantify generalisation over this space, we generate tasks
with expert bots from the Cartesian product of movement speed and dropout probability, flat empty
worlds of size 23, and games uniformly sampled across the possible number of crossings for 5-goals.
    Figure 19 demonstrates that MEDAL-ADR generalises well across a range of speeds and dropout
probabilities, with consistent remembering of demonstrated trajectories. Furthermore, we can see
that our agent is also robust to the introduction of noise in the expert’s movement, exhibiting the
ability to divine and recall the optimal path until the noise exceeds 30% and succeeding at the task
before dropout by following even with 50% noise (despite never experiencing expert noise in training).
Above 50% noise, the expert’s policy becomes degenerate and therefore unusable for solving the task.




Figure 19 | Influence of variation in expert’s parameters on MEDAL-ADR’s performance. MEDAL-ADR generalises
when paired with a variety of expert co-players (left), and is robust to significant levels of out-of-distribution
noise in their movement (right). Normalisation in both plots is done with respect to the non-noisy expert bot
with a speed of 13, for interpretability independent of the quality of the expert. In all episodes the bot drops
out fully after 900 steps. Videos of these episodes can be found on the microsite.


6.3. Fidelity

Dawson and Foss (1965) introduced the “two-action task” as a means by which to study imitation of
behaviours. In this experimental set-up, subjects are required to solve a task with two alternative
solutions. Half of the subjects observe a demonstration of one solution, the others observe a demon-
stration of the other solution. If subjects disproportionately use the observed solution, this is evidence
that supports imitation. This experimental approach is widely used in the field of social learning; we
use it as a behavioural analysis tool for artificial agents for the first time, to our knowledge. Using the
tasks from our game space analysis, we record the preference of the agent in pairs of episodes where
the expert demonstrates the optimal cycles 𝜎 and 𝜎−1 . The preference is computed as the percentage
of correct complete cycles that an agent completes which match the direction of the expert cycle.
Evaluating this over 1000 trials, we find that the agent’s preference matched the demonstrated option
100% of the time, i.e. in every completed cycle of every one of the 1000 trials.


                                                                                                               20

## Page 21

Learning Robust Real-Time Cultural Transmission without Human Data



    Trajectory plots reveal the correlation between expert and agent behaviour (see Figure 20).
By comparing trajectories under different conditions, we can argue that cultural transmission of
information from expert to agent is causal. The agent cannot solve the task when the bot is not
placed in the environment (Figure 20a). When the bot is placed in the environment, the agent is
able to successfully reach each goal (Figure 20b). Even when the bot begins performing incorrectly
halfway through the episode, the agent continues to follow (Figure 20b). However, the agent is not
dependent on the bot’s continual presence. When the bot drops out, the agent continues to execute
the demonstrated trajectory, whether right (Figure 20c) or wrong (Figure 20d).




                                     (a) The bot is absent for the whole episode.




               (b) The bot shows a correct trajectory for 900 steps followed by an incorrect trajectory.




               (c) The bot shows a correct trajectory in the first half of the episode and then drops out.




             (d) The bot shows an incorrect trajectory in the first half of the episode and then drops out.

Figure 20 | Trajectory plots for MEDAL-ADR agent for a single episode. The coloured parts of the lines
correspond to the colour of the goal sphere the agent and expert have entered and the ×s correspond to
when the agent entered the incorrect goal. Here, position refers to the agent’s position along the z-axis. Four
corresponding videos are available.


6.4. Neural activations

Here, we “neuroimage” our agents to gain insights into the specific information represented by
neurons in the belief state representation. We find two types of neurons with specialised roles: one,


                                                                                                              21

## Page 22

Learning Robust Real-Time Cultural Transmission without Human Data




Figure 21 | (left) We report the accuracy of three models for predicting the expert’s presence based on the belief
states of three trained agents (MED––, MEDAL, and MEDAL-ADR). We make two causal interventions (in green
and purple) and a control check (in red) on the original test set (yellow). The small error bars, drawn from 10
different initialisation seeds, suggest a widespread consensus across the 10 runs on which neurons are social
and how impactful they are on task performance. (right) Activations for one of MEDAL-ADR’s social neurons.


dubbed the social neuron, encapsulates the notion of agency; the other, called a goal neuron, captures
the periodicity of the task.
    A social neuron crisply encodes the presence or absence of the expert in the world. We detect
such neurons using a linear probing method (Alain and Bengio, 2016; Anand et al., 2019) described
in Appendix E.3. This stark difference between the three agents probed in Figure 21 suggests that
the attention loss is (at least partly) responsible for incentivising the construction of “socially-aware”
representations. Qualitatively, Figure E.1 shows that the activations of the maximally weighted
neurons have meaningfully different magnitudes and opposing signs depending on whether the
expert is present or not.
    The activation of a goal neuron is highly correlated with the entry of an agent into a goal sphere.
We identified a goal neuron by inspecting the variance of belief state neural activations across an
episode. Figure 22 shows that this neuron fires when the agent enters and remains within a goal
sphere. For further empirical observations about the goal neuron, see Appendix C.3.




          (a) Perfect bot for the entire episode.                           (b) No bot for the entire episode.




    (c) Perfect bot drops out after half of the episode.                   (d) Noisy bot for the entire episode.

Figure 22 | Spikes in the goal neuron’s activations correlate with the time the agent remains inside a goal
(illustrated by coloured shading), irrespective of the reward received.




                                                                                                                   22

## Page 23

Learning Robust Real-Time Cultural Transmission without Human Data



7. Related work
Our work continues a long line of research about how to generate artificial agents that imitate human
behaviour online in rich 3D physical environments, most prominently in the robotics community
(see Breazeal and Scassellati (2002) for a review). Much of this work has employed model-based
systems to make online learning sample efficient (e.g. Atkeson and Schaal (1997)), sometimes taking
inspiration from prediction mechanisms in the human brain (e.g. Breazeal et al. (2005); Demiris and
Johnson (2003)). Inspired by this, we ask whether it is possible to use model-free RL to learn an
implicit model in the memory of a neural network, which at test-time is capable of online imitation.
The answer is “yes”. Our approach inherits the scaleability advantages of model-free methods (Geffner,
2018), but retains the sample-efficiency of model-based methods at test time. Because our method
makes heavy use of domain randomisation, it may even be amenable to use in sim-to-real contexts
(Lee et al., 2020).
    Previous works have used model-free reinforcement learning to generate a fixed policy capable of
test-time social learning and generalisation to held out tasks. Borsa et al. (2017) demonstrated that
A3C agents (Mnih et al., 2016) were capable of learning to find and follow an expert co-player in a
grid-world navigation task, purely on the basis of goal-location reward. Agents trained on a four-room
maze generalised in zero-shot to follow in a nine-room maze. When the presence of the expert was
dropped out across training, the agent learned to solve the nine-room maze fully independently.
However, the authors did not produce a fixed policy capable of reproducing a demonstrated trajectory
after expert dropout within a single evaluation episode.
    Ndousse et al. (2020) extend the work of Borsa et al. (2017), demonstrating more rigorously that
learning social learning improves generalisation to held-out tasks and achieves better performance
than solo baselines on hard exploration problems. Crucial to the success of their agents is a next-step
prediction auxiliary loss (Jaderberg et al., 2016; Shelhamer et al., 2016). The authors introduce the
GoalCycle environment where task knowledge comprises navigating goals in the correct order, in
principle providing parameterised, open-ended navigational complexity. Similarly to previous work,
Ndousse et al. (2020) do not generate an agent capable of within-episode recall.
    There have been various works leveraging reinforcement learning to generalise to human co-
play in coordination tasks, without using human data in the training pipeline. FCP (Strouse et al.,
2021) uses a population of self-play agents and their past checkpoints as a training distribution for
a focal agent in a grid-world version of Overcooked (Carroll et al., 2019), producing agents that
generalise well to human co-play on the same task seen in training. LILA (Woodward et al., 2020)
uses multi-agent deep RL to generate an agent capable of inferring a “principal” agent’s goal, namely
the preference for one of two object types, and using this information to assist the principal, achieve
good performance with human co-players in simple grid-worlds. We take inspiration from these
works, but tackle a different problem: high fidelity cultural transmission of long, strategic behaviours.
    A line of work in the card game Hanabi (Bard et al., 2020) is also oriented in this direction,
generating zero-shot coordination with human players via various explicit modelling techniques,
including by exploiting symmetries (Bullard et al., 2021; Hu et al., 2020), learned belief search (Hu
et al., 2021), diversity algorithms (Canaan et al., 2020; Lupu et al., 2021) and modelling theory of
mind (Zhu et al., 2021). Hanabi is a turn-based game in which all actions are visible and each player
has different legal actions, so it is not an appropriate arena in which to study the correspondence
problem.
   We identify a minimal sufficient “starter kit” of ingredients (MEDAL-ADR) that give rise to a fixed
neural network capable of cultural transmission. Many of these ingredients build off prior work.
The importance of memory (M) was already identified via ablations in (Borsa et al., 2017), and


                                                                                                      23

## Page 24

Learning Robust Real-Time Cultural Transmission without Human Data



echoes the presence of recurrent state in meta-RL algorithms Duan et al. (2016); Wang et al. (2016).
Theoretically, our setting is automatically a POMDP, since the policy of the expert and the details of
the task sampling are hidden information. Therefore, we would expect memory to be essential in
de-aliasing states via observation of task dynamics and expert behaviour over time (Wierstra et al.,
2007). The presence of expert co-players (E) was already ablated in (Borsa et al., 2017); we provide
additional ablations that explore how the reliability of the expert affects the learning of cultural
transmission, inspired by the competence dimension of interpersonal perception (Fiske et al., 2002).
    Dropout (D) is a well studied mechanism for reducing overfitting in many fields of machine
learning (Labach et al., 2019), and was used across training episodes in Borsa et al. (2017); Ndousse
et al. (2020). To our knowledge, we are the first to use co-player dropout within the course of an
episode.
    Unsupervised auxiliary losses in reinforcement learning were introduced in Jaderberg et al. (2016),
and are commonly used to shape representations, promoting more efficient learning, and helping to
overcome hard exploration problems. Ndousse et al. (2020) found that a next-step prediction loss was
beneficial to promote social learning in a grid-world setting. Reconstruction losses in particular tend
to have beneficial effects on generalisation (Le et al., 2018). We use a novel unsupervised auxiliary
reconstruction loss focused on the relative position of co-players, which we refer to as an attention
loss (AL).
    Automatic domain randomisation (ADR) is a technique within the broader field of co-adaptation
of agents and environments to yield generalisation. Its precursor, domain randomisation (DR),
used uniform sampling of a diverse set of environments and tasks to bridge the sim-to-real gap in
robotics Peng et al. (2017); Tobin et al. (2017). ADR extended DR by automatically adapting the
randomisation ranges to agent performance, leading to the zero-shot transfer of a policy for a complex,
in-hand manipulation task from simulation to a real-world robot OpenAI et al. (2019). Other forms
of agent-environment co-adaptation include Everett et al. (2019); Jiang et al. (2021); Wang et al.
(2019). In the multi-agent setting, agent-agent interactions provide a rich source of autocurricula
(Baker et al., 2019; Dennis et al., 2020; Leibo et al., 2019; Stooke et al., 2021) in which co-operation
and competition can scale the task difficulty automatically as agents become more capable.
    All of these ingredients have analogues in human and animal cognition. Better working memory
(M) is known to correlate with improved fluid intelligence in humans (Duncan et al., 2012) and the
ability to solve novel reasoning problems (Cattell, 1963), including by imitation (Vostroknutov et al.,
2018). The quality of expert demonstrations (E) is a crucial determinant of the success of cultural
transmission in humans, to the extent that humans possess psychological adaptations to enhance
quality when multiple models are available, such as prestige bias (Henrich and Gil-White, 2001).
    The progressive increase in duration of expert dropout (D) mirrors the development of secure
attachment in attachment theory (Bowlby, 1958; Harlow, 1958), where a human child learns to use
their caregiver as a safe base for independent behaviour when that caregiver is absent. The success of
expert dropout as a means of learning to recall demonstrations across contexts echoes the discovery
that interleaving improves inductive learning (Kornell and Bjork, 2008). The importance of dropout
for successful imitation has also been noted in animals (Galef Jr., 1988): “for the pattern of behaviour
initiated by the leader to become part of the behavioural repertoire of the follower, independent of
the leader, the pattern of behaviour must come under the control of stimuli not dependent on the
presence of the leader”. Humans, along with many animals, have an in-built attentional bias towards
biological motion (Bardi et al., 2011, 2014), mirroring our attention loss (AL).
   Among animals, social learning is known to be preferred over asocial learning in uncertain or
varying ecological contexts (Aplin, 2016; Smolla et al., 2016), environment properties we create via



                                                                                                     24

## Page 25

Learning Robust Real-Time Cultural Transmission without Human Data



domain randomisation (DR). Learning cultural transmission, then, requires that the environment
remains consistently in a “Goldilocks zone” of variability, as observed in autocatalytic models (Boyd
and Richerson, 1988) and empirical data on climate across human evolution (Richerson et al., 2005;
Zachos et al., 2001). We achieve this balance by varying the distributional parameters for domain
randomisation automatically (A) as a function of the current cultural transmission capability of the
agent, keeping the agent in the zone of proximal development (Vygotsky, 1980).
    There has been much laboratory work studying cultural transmission in humans, including in
situations where humans learn a new behaviour and transmit this behaviour across generations (e.g.
Kirby et al. (2008); Saldana et al. (2019); Tessler et al. (2021)). Modelling in such settings is typically
challenging, particularly when it comes to the intricate sensorimotor structure of behaviour which
characterises much human tool use (Guerin et al., 2013). On the other hand, there is a long history
of interaction between cultural evolution and computational systems. In many such systems, the
inheritance step is hard-coded directly (e.g. (Bredeche and Fontbonne, 2022; Gabora, 1995; Hart
and Le Goff, 2022; Rendell et al., 2010b)), pre-defining the abstraction of the behaviours that can be
represented, and potentially limiting the open-endedness of the method. Winfield and Blackmore
(2022) propose a more “data-driven” inheritance system, in which imitation is carried out in third-
person by an explicit online learning algorithm. Our work takes this one step further: the ability of
cultural transmission is itself learned in a rich sensorimotor environment. Therefore, our methods
head towards an even more general and scaleable approach to generating cultural transmission in
artificial agents, and perhaps even offers inspiration for modelling; see Section 8.4.
    In RL algorithms, it is common to explore in the space of actions, such as in 𝜖-greedy and softmax
policies, or when entropy regularisation is used. To overcome local optima in hard exploration
problems, authors have proposed exploring in the space of policies via diversity objectives (Hong
et al., 2018), in the space of states via intrinsic motivation (Bellemare et al., 2016; Burda et al., 2018;
Vamshi and A’Vant), in the space of value functions (Badia et al., 2020; Osband et al., 2019) and in
the space of neural network weights (Fortunato et al., 2019; Plappert et al., 2018). Less common is
work on exploration in the space of structured behaviours pertinent to the task at hand, for instance
in hierarchical RL (Steccanella et al., 2020), the kinds of behaviours that humans naturally exchange
during cultural transmission. This work helps to fill the gap, solving a hard exploration problem
via within-episode cultural transmission, automatically amenable to human interaction. Since this
capability is learned, it can be seen as novel form of “meta-exploration” (Gupta et al., 2018; Liu et al.,
2021).
    We may characterise our setting as a form of meta-learning problem: learning to learn from other
agents. The trained network must be capable of online adaptation (Bottou, 1998) with fixed weights,
behaving in a way that is rational in hindsight (Morrill et al., 2020). The reinforcement learning (RL)
training can be thought of as embedding in the neural network’s weights the logic for a state-machine
capable of (approximately) Bayes-optimal cultural transmission at test time (Mikulik et al., 2020). In
our trained agent, we indeed found particular memory neurons that encode a subset of the sufficient
statistics required for solving the task (Ortega et al., 2019). Our chosen task has a periodic structure,
generating reliable information that an agent can discover and exploit within an episode. Our agent
possesses an LSTM memory (Hochreiter and Schmidhuber, 1997a) and observes its own reward,
inspired by the setup in Duan et al. (2016); Wang et al. (2016). Apart from these minimal affordances,
we do not require any explicit meta-learning algorithms (e.g., Mitchell et al. (2021)) to train our
cultural transmission policy.




                                                                                                        25

## Page 26

Learning Robust Real-Time Cultural Transmission without Human Data



8. Discussion

8.1. Summary

We train an artificial agent capable of robust real-time cultural transmission, and we do so without
using human data in the training pipeline. Our work offers the following novel contributions:

  1. We present a trained neural network solving the full cultural transmission problem, not only
     inferring information about the task from an expert as in prior work, but also remembering that
     information within an episode after the expert has dropped out, and leveraging the information
     to solve hard exploration problems.
  2. We demonstrate that our cultural transmission agent can generalise in few-shot to a wider space
     of held-out tasks than previously considered, varying the positions of objects in the world, the
     structure of the game, and the behaviour of the expert player. Moreover, we show that our agent
     can generalise to cultural transmission from a human expert, a novel step.
  3. Via ablations we identify a minimal sufficient set of ingredients for the emergence of cultural
     transmission, including several elements which were not previously studied in this context,
     namely an other-agent attention auxiliary loss, within-episode expert dropout and automatic
     domain randomisation.

8.2. Commentary

There are two dual perspectives on open-endedness in RL systems. On the one hand, one can try
to construct an agent which has ever increasing reward in a single rich and complex task. On the
other, one can try to construct an agent which achieves a reward threshold in an ever more complex
space of tasks. In this work, we have found it convenient to take the latter view, because it is more
pragmatic for curriculum design. Our agent algorithm itself is surprisingly simple. Perhaps fewer,
stronger components is a natural direction of travel when generating more general, social, adaptive
agents. We expect that representation learning, scaleable RL algorithms and co-adaptation of training
experience will be key for future work in this space.
    We have characterised our approach to generating cultural transmission as memory-based meta-
learning. This has several benefits. Imagine deploying a robot in a kitchen. One would hope that the
robot would adapt quickly online if the spoons are moved, or if a new chef turns up with different
skills. Moreover, one might have privacy concerns about relaying large quantities of data to a central
server for training. Our agent adapts to human cultural data online, on-the-fly and within its local
memory. It is both robust and privacy-preserving.
    We have shown that social learning research scales to complex 3-dimensional task distributions.
However, we emphasise that scale is not a pre-requisite for a research program on cultural evolution in
AI. Indeed, one could implement the same algorithms on a smaller scale and still generate interesting
recall and generalisation capabilities across a targeted range of tasks. The fact that we know that the
approach scales is useful in motivating further research effort, both small-compute and large-compute.

8.3. Limitations

From a safety perspective, our trained agent as an artefact has a case of objective misgeneralisation
(Shah et al., 2022), which we see in Figure 20d. The agent happily follows an incorrect demonstration
and even reproduces that incorrect path once the expert has dropped out. This is unsurprising since
the agent has only encountered near-perfect experts in training. To mitigate this, we hypothesise
that an agent should be trained with a variety of experts, including noisy experts and experts with


                                                                                                    26

## Page 27

Learning Robust Real-Time Cultural Transmission without Human Data



objectives that are different from the agent’s. With such experience, an agent should meta-learn a
selective social learning strategy (Poulin-Dubois and Brosseau-Liard, 2016; Rendell et al., 2010a),
deciding what knowledge to infer from which experts, and when to rely on independent exploration.
    We identify three limitations with our evaluation approach. Firstly, we did not test cultural
transmission from a range of humans, but rather with a single player from within the study team.
Therefore we cannot make statistically significant claims about robustness across a human population.
Secondly, the diversity of reasonable human behaviour is constrained by our navigation task. To gain
more insight into generalisable cultural transmission, we need tasks with greater strategic breadth
and depth. Lastly, we do not distinguish whether our trained agents memorise a geographical path,
or whether they memorise an abstraction over the correct sphere ordering. To disambiguate this, one
could change the geographical location of goal spheres at the moment of expert dropout but leave the
ordering the same.
   Reflecting on whether our method is constrained by our choice of the GoalCycle3D environment,
we note that this is already a large, procedurally-generated task space. Moreover, it is the navigational
representative for an even bigger class of tasks: those which require a repeated sequence of strategic
choices, such as cooking, wayfinding and problem solving. It is reasonable to expect that similar
methods would work well in other representative environments from this class of tasks.
    However, there are environmental affordances that we necessarily assume for our method, in-
cluding expert visibility, dropout and procedural generation. If these are impossible to create or
approximate in an environment, then our method cannot be applied. More subtly there are silent
assumptions: that finding an initial reward is relatively easy, there is no fine-motor control necessary,
the timescale for an episode is relatively short, there are no irreversibilities, the goals are all visible,
the rewarding order remains constant throughout an episode. We encourage readers to relax each of
these requirements in future work, creating new challenges for research.
    Our method is limited in that it requires high-quality co-players for training. We were able to
use a hand-coded bot, but this is not typically available in more challenging domains. One potential
solution to this problem is to bootstrap agent capabilities across generations using generational
training (Stooke et al., 2021; Vinyals et al., 2019). The resulting ratchet effect would lead to agents
gradually becoming more capable at cultural transmission. This is a reasonable hypothesis, since
cultural transmission can be viewed as amortised distillation, and distillation is already known to
work well in generational training.


8.4. Future work

We have focused on the imitation of behaviours. Humans also imitate over more abstract representa-
tions of the task at hand, including beliefs, desires and intentions. Whether co-adaptation of training
experience can lead to such “theory of mind” in artificial agents remains an open question. This
approach would complement explicit model-based methods adopted in prior work (e.g. Bratman
(1987); Rabinowitz et al. (2018)).
    We motivated this work by observing that cultural transmission is the inheritance process in
cultural evolution. In the previous section, we argued that appropriate randomisation over experts
may generate a selection process for knowledge. The final missing ingredient for the evolutionary
ratchet is variation in behaviour space. Fortunately, there are a variety of off-the-shelf techniques
for generating diverse policies (Eysenbach et al., 2018; Parker-Holder et al., 2020; Rakicevic et al.,
2021). Bringing all of these components together, it would be fascinating to validate or falsify the
hypothesis that cultural evolution in a population of agents may yield progressively more generally
capable artificial intelligence.


                                                                                                         27

## Page 28

Learning Robust Real-Time Cultural Transmission without Human Data



    We do not view our MEDAL-ADR method as a direct model for the development of cultural trans-
mission during human ontogeny. However, the time is ripe for such research. The experimental (e.g.
Legare (2017); Saldana et al. (2019)) and theoretical (e.g. Heyes (2018); Tomasello (2019)) fields
are already well-developed, and this work provides plausible AI modelling techniques. Neuroscience
and deep RL have already mutually benefited from collaborations with a modelling flavour (Hassabis
et al., 2017), and the precedent has been set for MARL as a modelling tool in social cognition (McKee
et al., 2020, 2021a). We look forward to fruitful interdisciplinary interaction between the fields of AI
and cultural evolutionary psychology in the future.




                                                                                                     28

## Page 29

Learning Robust Real-Time Cultural Transmission without Human Data



9. Authors and contributions
Below is a list of authors and contributors listed alphabetically by last name. Each name is followed
by the contributions of the individual.

   • Avishkar Bhoopchand: Learning process development, research investigations, infrastructure
     development, technical management, manuscript editing.
   • Bethanie Brownfield: Quality assurance testing.
   • Adrian Collister: Environment development.
   • Agustin Dal Lago: Agent analysis, infrastructure development, code quality.
   • Ashley Edwards: Research investigations, agent analysis.
   • Richard Everett: Cultural general intelligence concept, agent analysis, learning process devel-
     opment, research investigations, infrastructure development, additional environment design,
     technical management, team management.
   • Alexandre Fréchette: Infrastructure development.
   • Yanko Gitahy Oliveira: Environment development.
   • Edward Hughes: Cultural general intelligence concept, research investigations, infrastructure
     development, team management, manuscript editing.
   • Kory W. Mathewson: Learning process development, research investigations, agent analysis,
     team management.
   • Piermaria Mendolicchio: Quality assurance testing.
   • Julia Pawar: Program management.
   • Miruna Pîslar: Learning process development, research investigations, agent analysis, infras-
     tructure development.
   • Alex Platonov: Environment visuals.
   • Evan Senter: Infrastructure development, technical management, team management.
   • Sukhdeep Singh: Program management.
   • Alexander Zacherl: Environment design, environment development, agent analysis.
   • Lei M. Zhang: Learning process development, research investigations, infrastructure develop-
     ment, technical management.


Corresponding authors: Edward Hughes (edwardhughes@deepmind.com), Richard Everett (reverett@
deepmind.com).


Acknowledgements
We would like to thank many, both at DeepMind and in the wider community, for the conversations
that have helped to shape this manuscript. We are particularly grateful to (in alphabetical order by
last name): Lucy Aplin, Michael Azzam, Jakob Bauer, Satinder Baveja, Charles Blundell, Andrew Bolt,
Kalesha Bullard, Max Cant, Nando de Freitas, Seb Flennerhag, Antonio Garcia Castañeda, Thore
Graepel, Abhinav Gupta, Nik Hemmings, Max Jaderberg, Natasha Jaques, Andrei Kashin, Simon Kirby,
Tom McGrath, Hamza Merzic, Alexandre Moufarek, Kamal Ndousse, Sherjil Ozair, Patrick Pilarski,
Drew Purves, Thom Scott-Phillips, Ari Strandburg-Peshkin, DJ Strouse, Kate Tolstaya, Karl Tuyls,
Marcus Wainwright, and Jane Wang.




                                                                                                   29

## Page 30

Learning Robust Real-Time Cultural Transmission without Human Data



References
A. Abdolmaleki, J. T. Springenberg, Y. Tassa, R. Munos, N. Heess, and M. Riedmiller. Maximum a
  posteriori policy optimisation. arXiv preprint arXiv:1806.06920, 2018a.

A. Abdolmaleki, J. T. Springenberg, Y. Tassa, R. Munos, N. Heess, and M. A. Riedmiller. Maximum a
  posteriori policy optimisation. ArXiv, abs/1806.06920, 2018b.

G. Alain and Y. Bengio. Understanding intermediate layers using linear classifier probes. arXiv
  preprint arXiv:1610.01644, 2016.

E. Alonso, M. Peter, D. Goumard, and J. Romoff. Deep reinforcement learning for navigation in aaa
  video games. arXiv preprint arXiv:2011.04764, 2020.

A. Anand, E. Racah, S. Ozair, Y. Bengio, M.-A. Côté, and R. D. Hjelm. Unsupervised state representation
  learning in atari. arXiv preprint arXiv:1906.08226, 2019.

A. Anand, J. Walker, Y. Li, E. Vértes, J. Schrittwieser, S. Ozair, T. Weber, and J. B. Hamrick. Procedural
  generalization by planning with self-supervised world models. arXiv preprint arXiv:2111.01587,
  2021.

L. Aplin. Understanding the multiple factors governing social learning and the diffusion of innovations.
   Current opinion in behavioral sciences, 12:59–65, 2016.

L. M. Aplin, D. R. Farine, J. Morand-Ferron, A. Cockburn, A. Thornton, and B. C. Sheldon. Experi-
   mentally induced innovations lead to persistent culture via conformity in wild birds. Nature, 518
  (7540):538–541, 2015.

B. D. Argall, S. Chernova, M. Veloso, and B. Browning. A survey of robot learning from demonstration.
   Robotics and autonomous systems, 57(5):469–483, 2009.

C. Atkeson and S. Schaal. Learning tasks from a single demonstration. In Proceedings of International
  Conference on Robotics and Automation, volume 2, pages 1706–1712 vol.2, 1997. doi: 10.1109/
  ROBOT.1997.614389.

I. Babuschkin, K. Baumli, A. Bell, S. Bhupatiraju, J. Bruce, P. Buchlovsky, D. Budden, T. Cai, A. Clark,
   I. Danihelka, C. Fantacci, J. Godwin, C. Jones, T. Hennigan, M. Hessel, S. Kapturowski, T. Keck,
   I. Kemaev, M. King, L. Martens, V. Mikulik, T. Norman, J. Quan, G. Papamakarios, R. Ring, F. Ruiz,
   A. Sanchez, R. Schneider, E. Sezener, S. Spencer, S. Srinivasan, W. Stokowiec, and F. Viola. The
   DeepMind JAX Ecosystem, 2020. URL http://github.com/deepmind.

A. P. Badia, P. Sprechmann, A. Vitvitskyi, D. Guo, B. Piot, S. Kapturowski, O. Tieleman, M. Arjovsky,
  A. Pritzel, A. Bolt, and C. Blundell. Never give up: Learning directed exploration strategies, 2020.

B. Baker, I. Kanitscheider, T. M. Markov, Y. Wu, G. Powell, B. McGrew, and I. Mordatch. Emergent
  tool use from multi-agent autocurricula. CoRR, abs/1909.07528, 2019. URL http://arxiv.org/
  abs/1909.07528.

A. Bandura and R. H. Walters. Social learning theory, volume 1. Englewood cliffs Prentice Hall, 1977.

A. Banino, C. Barry, B. Uria, C. Blundell, T. Lillicrap, P. Mirowski, A. Pritzel, M. J. Chadwick, T. Degris,
  J. Modayil, et al. Vector-based navigation using grid-like representations in artificial agents. Nature,
  557(7705):429–433, 2018.




                                                                                                         30

## Page 31

Learning Robust Real-Time Cultural Transmission without Human Data



N. Bard, J. N. Foerster, S. Chandar, N. Burch, M. Lanctot, H. F. Song, E. Parisotto, V. Dumoulin, S. Moitra,
  E. Hughes, et al. The hanabi challenge: A new frontier for ai research. Artificial Intelligence, 280:
  103216, 2020.

L. Bardi, L. Regolin, and F. Simion. Biological motion preference in humans at birth: Role of dynamic
   and configural properties. Developmental science, 14(2):353–359, 2011.

L. Bardi, L. Regolin, and F. Simion. The first time ever i saw your feet: Inversion effect in newborns’
   sensitivity to biological motion. Developmental psychology, 50(4):986, 2014.

B. A. Bari, C. D. Grossman, E. E. Lubin, A. E. Rajagopalan, J. I. Cressy, and J. Y. Cohen. Stable
  representations of decision variables for flexible behavior. Neuron, 103(5):922–933.e7, 2019.

M. G. Bellemare, S. Srinivasan, G. Ostrovski, T. Schaul, D. Saxton, and R. Munos. Unifying count-based
  exploration and intrinsic motivation, 2016.

J. Bevins. Libnoise. 2003.

S. Blackmore. The meme machine, volume 25. Oxford Paperbacks, 2000.

M. Bond. Wayfinding: the Art and Science of How We Find and Lose Our Way. Pan Macmillan, 2020.
 ISBN 9781509841073. URL https://books.google.co.uk/books?id=Vw_QwgEACAAJ.

D. Borsa, B. Piot, R. Munos, and O. Pietquin. Observational learning by reinforcement learning. arXiv
  preprint arXiv:1706.06617, 2017.

L. Bottou. Online learning and stochastic approximations, 1998.

J. Bowlby. The nature of the child’s tie to his mother. International journal of psycho-analysis, 39:
   350–373, 1958.

R. Boyd and P. J. Richerson. Culture and the evolutionary process. University of Chicago press, 1988.

M. Bratman. Intention, plans, and practical reason. 1987.

C. Breazeal and B. Scassellati. Robots that imitate humans. Trends in Cognitive Sciences, 6(11):
  481–487, 2002. ISSN 1364-6613. doi: https://doi.org/10.1016/S1364-6613(02)02016-8. URL
  https://www.sciencedirect.com/science/article/pii/S1364661302020168.

C. Breazeal, D. Buchsbaum, J. Gray, D. Gatenby, and B. Blumberg. Learning from and about others:
  Towards using imitation to bootstrap the social understanding of others by robots. Artificial Life, 11
  (1-2):31–62, 2005. doi: 10.1162/1064546053278955.

N. Bredeche and N. Fontbonne. Social learning in swarm robotics. Philosophical Transactions of the
  Royal Society B, 377(1843):20200309, 2022.

K. Bullard, D. Kiela, F. Meier, J. Pineau, and J. Foerster. Quasi-equivalence discovery for zero-shot
  emergent communication. arXiv preprint arXiv:2103.08067, 2021.

Y. Burda, H. Edwards, A. Storkey, and O. Klimov. Exploration by random network distillation, 2018.

R. Canaan, X. Gao, J. Togelius, A. Nealen, and S. Menzel. Generating and adapting to diverse ad-hoc
  cooperation agents in hanabi. arXiv preprint arXiv:2004.13710, 2020.

M. Carroll, R. Shah, M. K. Ho, T. Griffiths, S. Seshia, P. Abbeel, and A. Dragan. On the utility of
 learning about humans for human-ai coordination. Advances in Neural Information Processing
 Systems, 32:5174–5185, 2019.


                                                                                                         31

## Page 32

Learning Robust Real-Time Cultural Transmission without Human Data



A. Cassirer, G. Barth-Maron, E. Brevdo, S. Ramos, T. Boyd, T. Sottiaux, and M. Kroiss. Reverb: A
  framework for experience replay, 2021.

R. B. Cattell. Theory of fluid and crystallized intelligence: A critical experiment. Journal of educational
  psychology, 54(1):1, 1963.

F. Chollet. On the measure of intelligence. arXiv preprint arXiv:1911.01547, 2019.

J. Clune. Ai-gas: Ai-generating algorithms, an alternate paradigm for producing general artificial
   intelligence. arXiv preprint arXiv:1905.10985, 2019.

K. Cobbe, C. Hesse, J. Hilton, and J. Schulman. Leveraging procedural generation to benchmark
  reinforcement learning. In International conference on machine learning, pages 2048–2056. PMLR,
  2020.

B. V. Dawson and B. Foss. Observational learning in budgerigars. Animal behaviour, 13 4:470–4,
  1965.

G. De Tarde. The laws of imitation. P. Smith, 1903.

Y. Demiris and M. Johnson. Distributed, predictive perception of actions: a biologically inspired
   robotics architecture for imitation and learning. Connection Science, 15(4):231–243, 2003. doi:
  10.1080/09540090310001655129. URL https://doi.org/10.1080/09540090310001655129.

M. Dennis, N. Jaques, E. Vinitsky, A. M. Bayen, S. Russell, A. Critch, and S. Levine. Emergent
 complexity and zero-shot transfer via unsupervised environment design. CoRR, abs/2012.02096,
 2020. URL https://arxiv.org/abs/2012.02096.

Y. Duan, J. Schulman, X. Chen, P. L. Bartlett, I. Sutskever, and P. Abbeel. Rl^2: Fast reinforcement
   learning via slow reinforcement learning. arXiv preprint arXiv:1611.02779, 2016.

J. Duncan, M. Schramm, R. Thompson, and I. Dumontheil. Task rules, working memory, and fluid
   intelligence. Psychonomic bulletin & review, 19(5):864–870, 2012.

A. Edwards, H. Sahni, Y. Schroecker, and C. Isbell. Imitating latent policies from observation. In
  International Conference on Machine Learning, pages 1755–1763. PMLR, 2019.

R. Everett, A. Cobb, A. Markham, and S. Roberts. Optimising worlds to evaluate and influence
  reinforcement learning agents. In Proceedings of the 18th International Conference on Autonomous
  Agents and MultiAgent Systems, pages 1943–1945, 2019.

B. Eysenbach, A. Gupta, J. Ibarz, and S. Levine. Diversity is all you need: Learning skills without a
  reward function. CoRR, abs/1802.06070, 2018. URL http://arxiv.org/abs/1802.06070.

S. T. Fiske, A. J. Cuddy, P. Glick, and J. Xu. A model of (often mixed) stereotype content: competence
   and warmth respectively follow from perceived status and competition. Journal of personality and
   social psychology, 82(6):878, 2002.

M. Fortunato, M. G. Azar, B. Piot, J. Menick, I. Osband, A. Graves, V. Mnih, R. Munos, D. Hassabis,
 O. Pietquin, C. Blundell, and S. Legg. Noisy networks for exploration, 2019.

L. Gabora. Meme and variations: A computational model of cultural evolution. 01 1995.

B. G. Galef Jr. Imitation in animals: History, definition, and interpretation of data from the psycho-
  logical laboratory. In T. R. Zentall and B. G. Galef Jr., editors, Social learning: psychological and
  biological perspectives, pages 3–28. Lawrence Erlbaum Associates, Inc., 1988.


                                                                                                        32

## Page 33

Learning Robust Real-Time Cultural Transmission without Human Data



H. Geffner. Model-free, model-based, and general intelligence. CoRR, abs/1806.02308, 2018. URL
  http://arxiv.org/abs/1806.02308.

F. Guerin, N. Krüger, and D. Kraft. A survey of the ontogeny of tool use: From sensorimotor experience
   to planning. Autonomous Mental Development, IEEE Transactions on, 03 2013. doi: 10.1109/TAMD.
   2012.2209879.

A. Gupta, R. Mendonca, Y. Liu, P. Abbeel, and S. Levine. Meta-reinforcement learning of structured
  exploration strategies. arXiv preprint arXiv:1802.07245, 2018.

H. F. Harlow. The nature of love. American psychologist, 13(12):673, 1958.

E. Hart and L. K. Le Goff. Artificial evolution of robot bodies and control: on the interaction between
   evolution, learning and culture. Philosophical Transactions of the Royal Society B, 377(1843):
  20210117, 2022.

D. Hassabis, D. Kumaran, C. Summerfield, and M. Botvinick. Neuroscience-inspired artificial intelli-
  gence. Neuron, 95:245–258, 07 2017. doi: 10.1016/j.neuron.2017.06.011.

J. Henrich. The secret of our success. Princeton University Press, 2015.

J. Henrich and F. J. Gil-White. The evolution of prestige: Freely conferred deference as a mechanism
   for enhancing the benefits of cultural transmission. Evolution and human behavior, 22(3):165–196,
   2001.

C. Heyes. Homo imitans? seven reasons why imitation couldn’t possibly be associative. Philosophical
  Transactions of the Royal Society B: Biological Sciences, 371(1686):20150069, 2016.

C. Heyes. Cognitive gadgets: The cultural evolution of thinking. Harvard University Press, 2018.

G. Hinton, O. Vinyals, and J. Dean. Distilling the knowledge in a neural network, 2015.

S. Hochreiter and J. Schmidhuber. Long short-term memory. Neural computation, 9(8):1735–1780,
  1997a.

S. Hochreiter and J. Schmidhuber. Long Short-Term Memory. Neural Computation, 9(8):1735–1780,
  11 1997b.

Z.-W. Hong, T.-Y. Shann, S.-Y. Su, Y.-H. Chang, and C.-Y. Lee. Diversity-driven exploration strategy for
   deep reinforcement learning. arXiv preprint arXiv:1802.04564, 2018.

R. A. Howard. Dynamic programming and markov processes. 1960.

H. Hu, A. Lerer, A. Peysakhovich, and J. Foerster. “other-play” for zero-shot coordination. In
  International Conference on Machine Learning, pages 4399–4410. PMLR, 2020.

H. Hu, A. Lerer, N. Brown, and J. Foerster. Learned belief search: Efficiently improving policies in
  partially observable settings. arXiv preprint arXiv:2106.09086, 2021.

A. Hussein, M. M. Gaber, E. Elyan, and C. Jayne. Imitation learning: A survey of learning methods.
  ACM Computing Surveys (CSUR), 50(2):1–35, 2017.

M. Jaderberg, V. Mnih, W. M. Czarnecki, T. Schaul, J. Z. Leibo, D. Silver, and K. Kavukcuoglu.
 Reinforcement learning with unsupervised auxiliary tasks. arXiv preprint arXiv:1611.05397, 2016.




                                                                                                     33

## Page 34

Learning Robust Real-Time Cultural Transmission without Human Data



M. Jaderberg, W. M. Czarnecki, I. Dunning, L. Marris, G. Lever, A. G. Castaneda, C. Beattie, N. C.
 Rabinowitz, A. S. Morcos, A. Ruderman, et al. Human-level performance in 3d multiplayer games
 with population-based reinforcement learning. Science, 364(6443):859–865, 2019.

B. R. Jesmer, J. A. Merkle, J. R. Goheen, E. O. Aikens, J. L. Beck, A. B. Courtemanch, M. A. Hurley,
  D. E. McWhirter, H. M. Miyasaki, K. L. Monteith, et al. Is ungulate migration culturally transmitted?
  evidence of social learning from translocated animals. Science, 361(6406):1023–1025, 2018.

M. Jiang, M. Dennis, J. Parker-Holder, J. Foerster, E. Grefenstette, and T. Rocktäschel. Replay-guided
  adversarial environment design. CoRR, abs/2110.02439, 2021. URL https://arxiv.org/abs/
  2110.02439.

A. Juliani, V.-P. Berges, E. Teng, A. Cohen, J. Harper, C. Elion, C. Goy, Y. Gao, H. Henry, M. Mattar,
  et al. Unity: A general platform for intelligent agents. arXiv preprint arXiv:1809.02627, 2018.

N. Justesen, R. R. Torrado, P. Bontrager, A. Khalifa, J. Togelius, and S. Risi. Illuminating gen-
  eralization in deep reinforcement learning through procedural level generation. arXiv preprint
  arXiv:1806.10729, 2018.

M. Kearns and S. Singh. Near-optimal reinforcement learning in polynomial time. Machine learning,
 49(2):209–232, 2002.

D. P. Kingma and J. Ba. Adam: A method for stochastic optimization. CoRR, abs/1412.6980, 2015.

S. Kirby, H. Cornish, and K. Smith. Cumulative cultural evolution in the laboratory: An experimental
   approach to the origins of structure in human language. Proceedings of the National Academy of
   Sciences, 105(31):10681–10686, 2008.

N. Kornell and R. A. Bjork. Learning concepts and categories: Is spacing the “enemy of induction”?
  Psychological science, 19(6):585–592, 2008.

A. Labach, H. Salehinejad, and S. Valaee. Survey of dropout methods for deep neural networks. arXiv
  preprint arXiv:1904.13310, 2019.

L. Le, A. Patterson, and M. White. Supervised autoencoders: Improving generalization performance
   with unsupervised regularizers. Advances in neural information processing systems, 31:107–117,
   2018.

J. Lee, J. Hwangbo, L. Wellhausen, V. Koltun, and M. Hutter. Learning quadrupedal locomotion over
   challenging terrain. CoRR, abs/2010.11251, 2020. URL https://arxiv.org/abs/2010.11251.

C. H. Legare. Cumulative cultural learning: Development and diversity. Proceedings of the National
  Academy of Sciences, 114(30):7877–7883, 2017.

J. Z. Leibo, E. Hughes, M. Lanctot, and T. Graepel. Autocurricula and the emergence of innovation
   from social interaction: A manifesto for multi-agent intelligence research, 2019.

M. L. Littman. Markov games as a framework for multi-agent reinforcement learning. In Machine
 learning proceedings 1994, pages 157–163. Elsevier, 1994.

E. Z. Liu, A. Raghunathan, P. Liang, and C. Finn. Decoupling exploration and exploitation for
  meta-reinforcement learning without sacrifices, 2021.

A. Lupu, B. Cui, H. Hu, and J. Foerster. Trajectory diversity for zero-shot coordination. In International
  Conference on Machine Learning, pages 7204–7213. PMLR, 2021.


                                                                                                        34

## Page 35

Learning Robust Real-Time Cultural Transmission without Human Data



F. B. Malavazi, R. Guyonneau, J.-B. Fasquel, S. Lagrange, and F. Mercier. Lidar-only based navigation
   algorithm for an autonomous agricultural robot. Computers and Electronics in Agriculture, 154:
   71–79, 2018.

G. Marcus. The next decade in ai: four steps towards robust artificial intelligence. arXiv preprint
  arXiv:2002.06177, 2020.

K. R. McKee, I. M. Gemp, B. McWilliams, E. A. Duéñez-Guzmán, E. Hughes, and J. Z. Leibo. Social
  diversity and social preferences in mixed-motive reinforcement learning. CoRR, abs/2002.02325,
  2020. URL https://arxiv.org/abs/2002.02325.

K. R. McKee, E. Hughes, T. O. Zhu, M. J. Chadwick, R. Koster, A. G. Castañeda, C. Beattie, T. Graepel,
  M. Botvinick, and J. Z. Leibo. Deep reinforcement learning models the emergent dynamics of
  human cooperation. CoRR, abs/2103.04982, 2021a. URL https://arxiv.org/abs/2103.04982.

K. R. McKee, J. Z. Leibo, C. Beattie, and R. Everett. Quantifying environment and population diversity
  in multi-agent reinforcement learning. arXiv preprint arXiv:2102.08370, 2021b.

A. N. Meltzoff. Imitation, objects, tools, and the rudiments of language in human ontogeny. Human
  evolution, 3(1-2):45–64, 1988.

V. Mikulik, G. Delétang, T. McGrath, T. Genewein, M. Martic, S. Legg, and P. A. Ortega. Meta-trained
   agents implement bayes-optimal agents. arXiv preprint arXiv:2010.11223, 2020.

P. Mirowski, R. Pascanu, F. Viola, H. Soyer, A. J. Ballard, A. Banino, M. Denil, R. Goroshin,
  L. Sifre, K. Kavukcuoglu, et al. Learning to navigate in complex environments. arXiv preprint
  arXiv:1611.03673, 2016.

P. Mirowski, M. Grimes, M. Malinowski, K. M. Hermann, K. Anderson, D. Teplyashin, K. Simonyan,
   A. Zisserman, R. Hadsell, et al. Learning to navigate in cities without a map. Advances in Neural
   Information Processing Systems, 31:2419–2430, 2018.

E. Mitchell, R. Rafailov, X. B. Peng, S. Levine, and C. Finn. Offline meta-reinforcement learning with
   advantage weighting. In International Conference on Machine Learning, pages 7780–7791. PMLR,
  2021.

V. Mnih, A. P. Badia, M. Mirza, A. Graves, T. Lillicrap, T. Harley, D. Silver, and K. Kavukcuoglu.
  Asynchronous methods for deep reinforcement learning. In International conference on machine
  learning, pages 1928–1937. PMLR, 2016.

D. Morrill, R. D’Orazio, R. Sarfati, M. Lanctot, J. R. Wright, A. Greenwald, and M. Bowling. Hindsight
  and sequential rationality of correlated play. arXiv preprint arXiv:2012.05874, 2020.

T. Mueller, R. B. O’Hara, S. J. Converse, R. P. Urbanek, and W. F. Fagan. Social learning of migratory
   performance. Science, 341(6149):999–1002, 2013.

A. Muldal, Y. Doron, J. Aslanides, T. Harley, T. Ward, and S. Liu. dm_env: A python interface for
  reinforcement learning environments, 2019. URL http://github.com/deepmind/dm_env.

R. Munos, T. Stepleton, A. Harutyunyan, and M. G. Bellemare. Safe and efficient off-policy reinforce-
  ment learning. In NIPS, 2016.

K. Ndousse, D. Eck, S. Levine, and N. Jaques. Multi-agent social reinforcement learning improves
  generalization. CoRR, abs/2010.00581, 2020.



                                                                                                    35

## Page 36

Learning Robust Real-Time Cultural Transmission without Human Data



C. L. Nehaniv, K. Dautenhahn, et al. The correspondence problem. Imitation in animals and artifacts,
  41, 2002.

OpenAI, I. Akkaya, M. Andrychowicz, M. Chociej, M. Litwin, B. McGrew, A. Petron, A. Paino, M. Plap-
  pert, G. Powell, R. Ribas, J. Schneider, N. Tezak, J. Tworek, P. Welinder, L. Weng, Q. Yuan,
 W. Zaremba, and L. Zhang. Solving rubik’s cube with a robot hand, 2019.

P. A. Ortega, J. X. Wang, M. Rowland, T. Genewein, Z. Kurth-Nelson, R. Pascanu, N. Heess, J. Veness,
   A. Pritzel, P. Sprechmann, S. M. Jayakumar, T. McGrath, K. J. Miller, M. G. Azar, I. Osband,
   N. C. Rabinowitz, A. György, S. Chiappa, S. Osindero, Y. W. Teh, H. van Hasselt, N. de Freitas,
   M. Botvinick, and S. Legg. Meta-learning of sequential strategies. CoRR, abs/1905.03030, 2019.
   URL http://arxiv.org/abs/1905.03030.

I. Osband, B. Van Roy, D. J. Russo, Z. Wen, et al. Deep exploration via randomized value functions. J.
   Mach. Learn. Res., 20(124):1–62, 2019.

C. Palacín, J. C. Alonso, J. A. Alonso, M. Magaña, and C. A. Martín. Cultural transmission and
  flexibility of partial migration patterns in a long-lived bird, the great bustard otis tarda. Journal of
  Avian Biology, 42(4):301–308, 2011.

J. Parker-Holder, A. Pacchiano, K. M. Choromanski, and S. J. Roberts. Effective diversity in pop-
   ulation based reinforcement learning. In H. Larochelle, M. Ranzato, R. Hadsell, M. F. Balcan,
   and H. Lin, editors, Advances in Neural Information Processing Systems, volume 33, pages 18050–
   18062. Curran Associates, Inc., 2020. URL https://proceedings.neurips.cc/paper/2020/
   file/d1dc3a8270a6f9394f88847d7f0050cf-Paper.pdf.

X. B. Peng, M. Andrychowicz, W. Zaremba, and P. Abbeel. Sim-to-real transfer of robotic control with
  dynamics randomization. 2017.

M. Plappert, R. Houthooft, P. Dhariwal, S. Sidor, R. Y. Chen, X. Chen, T. Asfour, P. Abbeel, and
 M. Andrychowicz. Parameter space noise for exploration, 2018.

D. Poulin-Dubois and P. Brosseau-Liard. The developmental origins of selective social learning. Current
  Directions in Psychological Science, 25(1):60–64, 2016. doi: 10.1177/0963721415613962. URL
  https://doi.org/10.1177/0963721415613962. PMID: 27114644.

N. C. Rabinowitz, F. Perbet, H. F. Song, C. Zhang, S. M. A. Eslami, and M. Botvinick. Machine theory
  of mind. CoRR, abs/1802.07740, 2018. URL http://arxiv.org/abs/1802.07740.

N. Rakicevic, A. Cully, and P. Kormushev. Policy manifold search: Exploring the manifold hypothesis
  for diversity-based neuroevolution. In Proceedings of the Genetic and Evolutionary Computation
  Conference, pages 901–909, 2021.

A. Z. Ren, S. Veer, and A. Majumdar. Generalization guarantees for imitation learning. arXiv preprint
  arXiv:2008.01913, 2020.

L. Rendell, R. Boyd, D. Cownden, M. Enquist, K. Eriksson, M. Feldman, L. Fogarty, S. Ghirlanda,
  T. Lillicrap, and K. Laland. Why copy others? insights from the social learning strategies tournament.
  Science (New York, N.Y.), 328:208–13, 04 2010a. doi: 10.1126/science.1184719.

L. Rendell, R. Boyd, D. Cownden, M. Enquist, K. Eriksson, M. W. Feldman, L. Fogarty, S. Ghirlanda,
   T. Lillicrap, and K. N. Laland. Why copy others? insights from the social learning strategies
   tournament. Science, 328(5975):208–213, 2010b.



                                                                                                        36

## Page 37

Learning Robust Real-Time Cultural Transmission without Human Data



P. J. Richerson, R. L. Bettinger, and R. Boyd. Evolution on a restless planet: Were environmental
   variability and environmental change major drivers of human evolution. Handbook of evolution, 2:
   223–242, 2005.

A. A. Rusu, S. G. Colmenarejo, C. Gulcehre, G. Desjardins, J. Kirkpatrick, R. Pascanu, V. Mnih,
  K. Kavukcuoglu, and R. Hadsell. Policy distillation, 2016.

C. Saldana, J. Fagot, S. Kirby, K. Smith, and N. Claidière. Cumulative cultural evolution in a non-
  copying task in children and guinea baboons. In 41st Annual Meeting of the Cognitive Science Society,
  pages 1001–1007. Cognitive Science Society, 2019.

R. Shah, V. Varma, R. Kumar, M. Phuong, V. Krakovna, J. Uesato, and Z. Kenton. Objective misgener-
  alization: A consequential robustness failure. To appear, 2022.

E. Shelhamer, P. Mahmoudieh, M. Argus, and T. Darrell. Loss is its own reward: Self-supervision for
   reinforcement learning. arXiv preprint arXiv:1612.07307, 2016.

D. Silver, S. Singh, D. Precup, and R. S. Sutton. Reward is enough. Artificial Intelligence, 299:103535,
  2021.

M. Smolla, S. Alem, L. Chittka, and S. Shultz. Copy-when-uncertain: bumblebees rely on social
 information when rewards are highly variable. Biology letters, 12(6):20160188, 2016.

L. Steccanella, S. Totaro, D. Allonsius, and A. Jonsson. Hierarchical reinforcement learning for efficient
   exploration and transfer. arXiv preprint arXiv:2011.06335, 2020.

A. Stooke, A. Mahajan, C. Barros, C. Deck, J. Bauer, J. Sygnowski, M. Trebacz, M. Jaderberg, M. Math-
  ieu, N. McAleese, N. Bradley-Schmieg, N. Wong, N. Porcel, R. Raileanu, S. Hughes-Fitt, V. Dalibard,
  and W. M. Czarnecki. Open-ended learning leads to generally capable agents, 2021.

D. Strouse, K. R. McKee, M. Botvinick, E. Hughes, and R. Everett. Collaborating with humans without
  human data. In Neural Information Processing Systems (NeurIPS), 2021.

R. S. Sutton and A. G. Barto. Reinforcement learning: An introduction. MIT press, 2018.

C. Szegedy, V. Vanhoucke, S. Ioffe, J. Shlens, and Z. Wojna. Rethinking the inception architecture
  for computer vision. In 2016 IEEE Conference on Computer Vision and Pattern Recognition (CVPR),
  pages 2818–2826, 2016.

M. H. Tessler, P. A. Tsividis, J. Madeano, B. Harper, and J. B. Tenenbaum. Growing knowledge
 culturally across generations to solve novel, complex tasks. CoRR, abs/2107.13377, 2021. URL
 https://arxiv.org/abs/2107.13377.

J. Tobin, R. Fong, A. Ray, J. Schneider, W. Zaremba, and P. Abbeel. Domain randomization for
   transferring deep neural networks from simulation to the real world. 2017.

M. Tomasello. The ontogeny of cultural learning. Current Opinion in Psychology, 8:1–4, 2016.

M. Tomasello. Becoming human: A theory of ontogeny. Belknap Press, 2019.

F. Torabi, G. Warnell, and P. Stone. Recent advances in imitation learning from observation. arXiv
   preprint arXiv:1905.13566, 2019.

K. P. S. S. A. Vamshi and K. U. J. A’Vant. Curiosity-driven exploration by self-supervised prediction.




                                                                                                       37

## Page 38

Learning Robust Real-Time Cultural Transmission without Human Data



W. van Toll, A. Iv, and R. Geraerts. A navigation mesh for dynamic environments. Computer Animation
  and Virtual Worlds, 23:535–546, 11 2012. doi: 10.1002/cav.1468.

A. S. Vezhnevets, Y. Wu, R. Leblond, and J. Z. Leibo. Options as responses: Grounding behavioural
  hierarchies in multi-agent RL. CoRR, abs/1906.01470, 2019. URL http://arxiv.org/abs/1906.
  01470.

O. Vinyals, I. Babuschkin, W. M. Czarnecki, M. Mathieu, A. Dudzik, J. Chung, D. H. Choi, R. Powell,
  T. Ewalds, P. Georgiev, et al. Grandmaster level in starcraft ii using multi-agent reinforcement
  learning. Nature, 575(7782):350–354, 2019.

A. Vostroknutov, L. Polonio, and G. Coricelli. The role of intelligence in social learning. Scientific
  reports, 8(1):1–10, 2018.

L. S. Vygotsky. Mind in society: The development of higher psychological processes. Harvard university
   press, 1980.

J. X. Wang, Z. Kurth-Nelson, D. Tirumala, H. Soyer, J. Z. Leibo, R. Munos, C. Blundell, D. Kumaran,
   and M. Botvinick. Learning to reinforcement learn. arXiv preprint arXiv:1611.05763, 2016.

R. Wang, J. Lehman, J. Clune, and K. O. Stanley. Paired open-ended trailblazer (poet): Endlessly
  generating increasingly complex and diverse learning environments and their solutions, 2019.

T. Ward, A. Bolt, N. Hemmings, S. Carter, M. Sanchez, R. Barreira, S. Noury, K. Anderson, J. Lemmon,
   J. Coe, P. Trochim, T. Handley, and A. Bolton. Using unity to help solve intelligence, 2020.

A. Whiten. Imitation of the sequential structure of actions by chimpanzees (pan troglodytes). Journal
  of comparative psychology, 112(3):270, 1998.

D. Wierstra, A. Foerster, J. Peters, and J. Schmidhuber. Solving deep memory pomdps with recurrent
  policy gradients. In International conference on artificial neural networks, pages 697–706. Springer,
  2007.

A. F. Winfield and S. Blackmore. Experiments in artificial culture: from noisy imitation to storytelling
  robots. Philosophical Transactions of the Royal Society B, 377(1843):20200323, 2022.

M. Woodward, C. Finn, and K. Hausman. Learning to interactively learn and assist. In Proceedings of
  the AAAI conference on artificial intelligence, volume 34, pages 2535–2543, 2020.

Y. Xu and R. Goodacre. On splitting training and validation set: a comparative study of cross-validation,
   bootstrap and systematic sampling for estimating the generalization performance of supervised
   learning. Journal of Analysis and Testing, 2(3):249–262, 2018.

F. Yang, G. Barth-Maron, P. Stańczyk, M. Hoffman, S. Liu, M. Kroiss, A. Pope, and A. Rrustemi.
   Launchpad: A programming model for distributed machine learning research. arXiv preprint
   arXiv:2106.04516, 2021. URL https://arxiv.org/abs/2106.04516.

J. Zachos, M. Pagani, L. Sloan, E. Thomas, and K. Billups. Trends, rhythms, and aberrations in global
   climate 65 ma to present. science, 292(5517):686–693, 2001.

C. Zhang, O. Vinyals, R. Munos, and S. Bengio. A study on overfitting in deep reinforcement learning.
  arXiv preprint arXiv:1804.06893, 2018.

H. Zhu, G. Neubig, and Y. Bisk. Few-shot language coordination by modeling theory of mind. In
  International Conference on Machine Learning, pages 12901–12911. PMLR, 2021.


                                                                                                      38

## Page 39

Learning Robust Real-Time Cultural Transmission without Human Data



A. Task space in detail

A.1. World space

The playable terrain is perfectly square and varies in size from 324 m2 to 961 m2 . The terrain height
field is generated using multi-octave coherent noise, using the Libnoise library (Bevins, 2003) with
Perlin noise as the underlying pseudorandom number generator. The frequency values of the lowest
octave of noise varies between 0.01 m−1 and 0.1 m−1 . The amplitude of the noise varies between 0 m
and 5 m.
    Vertical obstacles are perpendicular to the terrain and require the player to move around them.
Their density can reach up to 0.05 m−2 . In a flat terrain of size 24 m2 , the maximum value produces
29 vertical obstacles on average. Horizontal obstacles lie flat on the terrain and require the player to
jump over or (in rarer cases) crouch under them. Their density can reach up to 0.007 m−2 . In a flat
terrain of size 24 m2 , the maximum value produces 4 horizontal obstacles on average.
    Obstacles are constrained to spawn only on surfaces with a absolute value of slope < 10° for
vertical obstacles and < 30° for horizontal obstacles. Therefore, given a fixed obstacle density, there
is an inverse relationship between the bumpiness of the terrain and the density of the obstacles. Each
horizontal obstacle is of fixed length 16 m and random rotation in the horizontal plane. Each vertical
obstacle is of diameter sampled uniformly at random between 0.75 m and 2.25 m, and of sufficient
height that no player can jump over it.




Figure A.1 | Three worlds created from the same seed but with different procedural generation parameters.


A.2. Game space

In mathematical terms, the distinct orders are Hamiltonian cycles on the complete graph 𝐾𝑛 where 𝑛
is the number of goals, the nodes of the graph are the goals, and the edges represent equivalence
classes of paths between one goal and another, without passing through any intermediate goal. In
𝐾𝑛 there are ( 𝑛 − 1)! distinct Hamiltonian cycles, as may be readily verified by a counting argument.
More formally, the order 𝜎−1 is the group inverse of 𝜎 when viewed as an element of the symmetric
group 𝑆𝑛 .
    In principle, subcycles may also be positively rewarding, but we show empirically that these are
not optimal on average in Table A.1. Goal sphere colours are sampled uniformly at random without
replacement from a set of 8 possibilities, depicted in Figure 2 (bottom left). The diameter of each
goal sphere is fixed as a function of the world size 𝑤 to be 𝑤8 + 2. Note that sampling the rewarding
cycle and goal positions uniformly at random does not produce a uniform distribution over topologies.


                                                                                                        39

## Page 40

Learning Robust Real-Time Cultural Transmission without Human Data




Figure A.2 | Three worlds generated from the same procedural generation parameters but different random
seeds.




Figure A.3 | On the left, a single player navigates between four goals, with annotations showing when the score
changes. On the right, two players demonstrate the two equally rewarding paths available between five goals.


A.3. Player interface

Players are embodied as physical avatars. Avatars interact with the environment simulation on discrete
timesteps. On each timestep an avatar perceives its surroundings using sensors and converts this to
an observation. This observation is sent to the player who must return an action vector, which the
avatar converts to actuation values passed to the environment simulator. The environment simulator
takes actuation information from all avatars and performs a step of physics simulation to generate
the next global state for the avatars to perceive. The avatar is surrounded by a collision mesh, which
can be disabled to allow evaluation of agents alongside pre-recorded human trajectories.
    Viewing distance for both humans and agents is fixed at 128 m, sufficient to perceive to the edge
of the world from anywhere in the world, for all world sizes used in this work. For humans, obstacles,
terrain and avatars are opaque, goals are translucent and the boundary of the world is visible. Humans
also perceive a box floating above each avatar displaying the avatar’s current score, which is reset
to 0 at the beginning of each episode. LIDAR is a common and efficient observation modality for
real-world robots (e.g. Malavazi et al. (2018)) and in prior multi-agent 3D physical simulated worlds
(e.g. Baker et al. (2019)). For agent LIDAR, the zero direction for the azimuth is fixed to be the
FORWARD direction for the avatar, so rotation of the avatar is meaningful perceptually.




                                                                                                            40

## Page 41

Learning Robust Real-Time Cultural Transmission without Human Data



              Length of subcycle       Average score          Length of subcycle         Average score
                      2                   1.2 ± 1                     2                     1.2 ± 1
                      3                   8.6 ± 1                     3                     8.3 ± 2
                      4                  20.4 ± 2                     4                    12.6 ± 2
                                                                      5                    23.5 ± 3
                                 (a)                                              (b)

Table A.1 | Average scores for subcycles of a representative (a) 4-goal game and (b) 5-goal game. The subcycles
were sampled such that each goal sphere correctly follows the preceding sphere in one of the correct orders of
the full cycle, with a disconnect only allowed at the beginning and end of the subcycle. Each row represents
the average and one standard deviation of the score over 20 samples obtained by an expert bot following a
subcycle of the given length. All the tasks used a 32 × 32 world with flat terrain and no obstacles.




(a) Avatars are surrounded by a spherical collision      (b) LIDAR sensor rays emanate from the centre of an avatar.
mesh, shown on the right in green.                       Here we show only rays that collide with an object in the world.
                                                         An accompanying video is available.

Figure A.4 | Players are embodied as physical avatars. Agents perceive the world through LIDAR.


A.4. Probe tasks

While our training and evaluation probe tasks are sampled from the same procedural generator, we
use different random seeds for training and evaluation to ensure these probe tasks are held out,
following (Jaderberg et al., 2019; McKee et al., 2021b; Zhang et al., 2018). When using ADR, the vast
majority of training tasks have different parameters to our probe tasks and are therefore different by
definition. For identical task parameters, the hold-out is probabilistic in nature. Using a worst-case
argument for 5-goal games (our best agents were never trained on 4-goal games), suppose we placed
goals on a discrete grid with blocks of size 6 m × 6 m (corresponding to the goal sphereradius in
32 m × 32 m worlds) thereby ensuring that overlaps are impossible. This would result in 25 5 = 53130
possible goal placements. We also sample 5 out of 8 colours, giving 3 × 106 possible goal positions
and colours. For flat, empty worlds of size 32 m × 32 m we only ever sample a maximum of 50 such
goal placements and colours during training and 12 during evaluation using different seeds. It is
therefore highly improbable that any single training task is the same as a probe task.
    For the complex tasks with obstacles, consider a grid with blocks of size 1 m × 1 m and an average
                                                              1024
of 3 vertical obstacles and 3 horizontal obstacles. There are 3 = 1.8 × 108 possible placements for
each of these obstacle types (note that obstacle overlaps are allowed by our procedural generator).
Multiplying the number of goal placements and colours by the number of vertical obstacle placements
and horizontal obstacle placements gives 9 × 1022 possible tasks. Again in complex tasks we sample
50 possible world seeds which control the placement of these obstacles, which combined with 50 goal
seeds gives only 2500 possible training tasks with the same task parameters used in our probe tasks.


                                                                                                                      41

## Page 42

Learning Robust Real-Time Cultural Transmission without Human Data



The likelihood of these training tasks overlapping the 12 probe tasks we sample is vanishingly small.
Note that this already conservative argument ignores the random rotation of horizontal obstacles and
also ignores the terrain bumpiness and therefore significantly undercounts the number of possible
tasks in practice.


B. Learning algorithm in detail

B.1. Reinforcement Learning (RL)

Let D ( Ω) denote the space of distributions over the space Ω. A Markov Decision Process (MDP)
(Howard, 1960; Sutton and Barto, 2018) is a tuple hS , A , 𝑇, 𝑟, 𝛾 i where S is a set of states, A is a
set of actions, 𝑇 : S × A → D (S) is a transition function, 𝑟 : S × A → ℝ is a reward function, and
𝛾 ∈ [0, 1] is a discount factor. A mapping 𝜋 : S → D (A) is called a stochastic policy. Given a policy
𝜋 and an initial state 𝑠0 , we define the value function 𝑉𝜋 ( 𝑠0 ) = 𝔼[ ∞     𝑡 =0 𝛾 𝑟 ( 𝑠𝑡 , 𝜋 ( 𝑠𝑡 ))] where 𝑠𝑡 is a
                                                                           Í        𝑡

random variable defined by the recurrence relation 𝑠𝑡 = 𝑇 ( 𝑠𝑡−1 , 𝜋 ( 𝑠𝑡−1 )). Reinforcement learning seeks
to find an optimal policy 𝜋∗ which maximises the value function from an initial state 𝑠0 . We assume
that the agent experiences the world in episodes of finite length 𝑇 . During training, our RL agent
receives many episodes of experience, and updates its policy to become closer to the optimal policy,
as measured on a held-out episode during testing.
    A partially observable Markov Decision Process (POMDP) is defined by the tuple hO , A , 𝑇, 𝑟, 𝛾 i,
where each element of O is a partial observation of a true underlying state in S. Typically, multi-agent
settings are automatically POMDPs because each agent does not have access to the observations,
actions, policies or rewards of their co-players (Littman, 1994). This is especially true in our case,
since co-players may also drop in and drop out of the environment within the course of an episode
(see Section 4.3).
    The optimal policy 𝜋∗ in an environment containing other agents is at least as good as the optimal
policy in the same environment without other agents. This is true because the set of policies in the
augmented world is a superset of the policies in the non-augmented world, by virtue of the richer state
space in the augmented world. Practically speaking, an agent should be able to leverage behaviour of
other agents when beneficial without regressing solo performance.


B.2. Maximum a Posteriori Policy Optimization (MPO)

MPO is an actor-critic, model-free, continuous action-space reinforcement learning algorithm intro-
duced by Abdolmaleki et al. (2018b). Instead of using gradients from the 𝑄 -function, it leverages
samples to compare different actions in a particular state, updating the policy to ensure that better
(according to the current 𝑄 -function) actions have a higher probability of being sampled. As with
other actor-critic algorithms, MPO alternates between policy improvement which updates the policy
(𝜋) using a fixed 𝑄 -function and policy evaluation which updates the estimate of the 𝑄 -function.
    Policy improvement uses Expectation Maximisation (EM) coordinate ascent, alternating between a
non-parametric E-step and a parametric M-step. The E-step re-weights state-action samples, assigning
them weights 𝑞𝑖 𝑗 according to Equation 6. Here 𝑎𝑖 refers to an action sampled under state 𝑠 𝑗 , 𝑄 𝜋
is the Q-function of the current policy 𝜋 ( 𝑘) , 𝑍 𝑗 is a normalisation term and the temperature 𝜂 is a
Lagrange multiplier. The M-step solves the primal optimisation problem in Equation 7 by performing
one iteration of optimising the Lagrange multiplier 𝛼 holding the policy parameters 𝜃 constant,
and then optimising 𝜃 holding 𝛼 constant. The KL regularisation term prevents the policy from
changing “too quickly” based on samples from a potentially inaccurate 𝑄 -function. This regularisation
term is averaged over the 𝐾 states sampled and its strength is controlled by the hyperparameter 𝜖.


                                                                                                                   42

## Page 43

Learning Robust Real-Time Cultural Transmission without Human Data



Retrace (Munos et al. (2016)) is used for policy estimation using off-policy trajectories. When used in
continuous control, MPO fits the mean and covariance of a Gaussian distribution over the joint action
space.

                                                                                                  
                                                                                𝑄 𝜋 ( 𝑠 𝑗 , 𝑎𝑖 )
                                          𝑞𝑖 𝑗 = 𝑞 ( 𝑎𝑖 , 𝑠 𝑗 ) = 𝑍 𝑗 exp
                                                                 −1
                                                                                                       .                                                 (6)
                                                                                       𝜂
                                 "                                                            𝐾
                                                                                                                                                   !#
                                     ∑︁ ∑︁                                                   ∑︁                                               
 max min 𝐿 ( 𝜃, 𝜂) = max min                     𝑞𝑖 𝑗 log 𝜋𝜃 ( 𝑎𝑖 | 𝑠 𝑗 ) + 𝛼 𝜖 − 𝐾 −1                 KL 𝜋 ( 𝑘) ( 𝑎 | 𝑠 𝑗 ) || 𝜋𝜃 ( 𝑎 | 𝑠 𝑗 )          . (7)
   𝜃   𝛼>0            𝜃    𝛼>0
                                      𝑗      𝑖                                                     𝑗



C. Methods in detail

C.1. Training framework




Figure C.1 | High level system architecture diagram, showing the relationship between InferrerLearner, World
and Orchestrator nodes.

    Our distributed training architecture is depicted in Figure C.1. Each experiment has 192 indepen-
dent GoalCycle3D simulations, capable of accepting connections from any number of players (agent
or human). These simulations run on Nvidia Tesla P4 and V100 GPUs, with 8 simulations per GPU.
Connected to each environment is a (World) Controller node which connects to the simulation using
an environment interface. The environment interface collects analytical data from the simulation,
including raw RGB observations from a third-person camera that are stitched together and periodically
saved as videos. The Controller node also manages episodes by keeping track of the (synchronised)
steps taken by connected players and indicating the end of an episode to the simulation after 1800
steps have occurred. The simulation handles synchronisation by blocking until all connected players
have sent their action before stepping. It also signals the end of an episode to connected players by
setting a “last step” flag in the connected player’s observations. The Controller also manages “soft
resetting” of the simulation, where simulation parameters such as number and position of goals, verti-
cal and horizontal and obstacle densities, terrain bumpiness, avatar spawn positions and world size
are updated before re-rendering the simulation. These soft resets are aligned with the synchronised
episode boundaries.
   Each agent in an experiment is controlled by an independent InferrerLearner node. These nodes do


                                                                                                                                                           43

## Page 44

Learning Robust Real-Time Cultural Transmission without Human Data



not communicate with each other. Each InferrerLearner node connects to all of the running simulations
and communicates with these (sending actions and receiving observations) using a remote dm_env
(Muldal et al. (2019)) interface over gRPC. Thus, even though this is a multi-agent architecture, the
problem looks like a local, single agent RL problem to an individual agent. Each InferrerLearner node
is divided into an Inferrer and a Learner, which both run continuously, sharing a single Google Cloud
TPU v2 host. This enables high speed memory access between the Inferrer and Learner for parameter
synchronisation.
    An Inferrer maintains a thread for each environment it is connected to which runs the standard
RL loop of receiving an observation, passing this through the agent network to obtain an action and
returning this action to the environment. Trajectories of observations, rewards, actions and additional
metadata computed by the agent in all threads are saved to a single FIFO experience replay buffer
implemented using Reverb (Cassirer et al. (2021)).
    The learner continuously queries the replay buffer for a batch of trajectories, blocking if insufficient
data is available in the buffer. A copy of the agent’s parameters are updated using gradient descent
on this batch of trajectories, before pushing the updated parameters to the policies running on the
Inferrer threads.
    A final node, called the Orchestrator is responsible for coordinating the connection and disconnec-
tion of InferrerLearner nodes to and from simulations. The Orchestrator also keeps track of aggregate
statistics from Controller nodes including total step counts and average scores, which are used to
calculate a training CT metric. It coordinates simulation parameter updates through the ADR mecha-
nism (see section 4.5). These simulation parameter updates are pushed to the Controller nodes which
store them in a buffer, waiting to apply to them to the simulation when the next episode boundary is
reached.
   The topology of the full distributed system, consisting of Orchestrator, Controller, InferrerLearner
nodes and Reverb replay buffers is configured and mapped to hardware using Launchpad (Yang et al.
(2021)).


C.2. Training hyperparameters




Figure C.2 | Encoder architecture.

   The agent receives observations from the environment, computed by LIDAR and AVATAR sensors
described in Section 2.3. The LIDAR sensor is used as an input to the agent’s neural network, but the
AVATAR sensor is not. We additionally feed the previous step’s reward into the agent’s neural network.
The 14 × 14 × 9 LIDAR sensor is passed through a convolutional layer with 24 square 2 × 2 kernels.
The previous reward is concatenated to the output of this convolutional layer before being passed to


                                                                                                         44

## Page 45

Learning Robust Real-Time Cultural Transmission without Human Data



a linear layer of size 128. Layer norm is applied before a tanh activation followed by 2 linear layers
of size 256 with elu activation in between. The encoder is illustrated in figure C.2, resulting in an
encoded observation.
    Table C.1 presents the hyperparameters used during training of our agents . The values were
either the defaults found in the DeepMind JAX Ecosystem (Babuschkin et al., 2020) or were set using
small-scale sweeps early in experimentation.

 Hyperparameter Description                                                                  Value
 MPO Hyperparameters (See Abdolmaleki et al. (2018b) for details)
 Policy Samples      Number of actions to sample from the policy                             100
 Min stdev           A minimum (epsilon) standard deviation to add to the pre-               1e-4
                     dicted value to prevent it from being 0.
 Action embedding Transformation function applied to action samples                          tanh
 Alpha Init          Initial value of Lagrange multiplier for KL mean and covari-            1
                     ance
 Epsilon Alpha KL Epsilon for Lagrange multiplier for KL mean                                2.4e-2
 mean
 Epsilon Alpha KL Epsilon for Lagrange multiplier for KL covariance                          7e-5
 cov
 Temperature Init    Initial value of temperature Lagrange multiplier                        0.325
 Epsilon Tempera- Epsilon for temperature Lagrange multiplier                                2e-2
 ture
 Gamma               Discount factor applied to returns                                      0.99387
 Training hyperparameters
 Critic    learning Learning rate of ADAM optimiser (Kingma and Ba, 2015)                    4.8e-4
 rate                applied only to the critic neural network
 Actor     learning Learning rate of ADAM optimiser applied to policy, encoder,              2e-4
 rate                RNN and attention loss networks
 Network update Number of steps after which the online network is replaced                   100
 period              with the target network
 Attention      loss Relative weight of the attention loss relative to the MPO loss          10
 weight
 Attention loss step The (future) prediction step used by the attention loss                 0
 Batch size          The batch size for learner steps                                        32
 Trajectory length The number of steps over which the RNN is unrolled in each                800
                     learner step
 Episode length      The number of steps making up an episode. The agent’s state             1800
                     is reset and it respawns at a random location at the beginning
                     of an episode.

Table C.1 | Hyperparameters.


C.3. Attention Loss (AL)

Following up from section 4.4, we provide a discussion and some extra empirical findings that support
the design choices in our attention loss. These include: (1) the time step at which to make the
prediction; (2) the weight of the attention loss and (3) adding noise to the prediction targets.

The prediction time step is, by default, the current step for all our agents. However, predicting


                                                                                                       45

## Page 46

Learning Robust Real-Time Cultural Transmission without Human Data



      a past or a future step is also a sensible alternative. More formally, we can predict scaled
      coordinates (ˆ𝑥𝑡+𝑛 , 𝑦ˆ𝑡+𝑛 , 𝑧ˆ𝑡+𝑛 ) for arbitrary choices of 𝑛, as in Equation 8 below. Positive values of
      𝑛 correspond to a future step, potentially helping the agent build a model of the world and the
      other players. Negative values of 𝑛 target a past step, potentially enhancing the agent’s memory.
      Having tried several values for 𝑛, we conclude that predicting the present (i.e., setting 𝑛 to 0)
      results in the best performance, as shown in Figure C.3a. This choice gives our attention loss
      the flavour of a reconstruction loss and resembles working memory. Note that we don’t consider
      𝑛 of 1 (as used in Ndousse et al. (2020)) or -1 because the difference between single timesteps
      in our complex 3D simulation is small compared to a 2D grid-world.

                                      𝑥𝑡+𝑛 , 𝑦ˆ𝑡+𝑛 , 𝑧ˆ𝑡+𝑛 ) = 𝑀 𝐿𝑃 ( [ 𝐿𝑆𝑇 𝑀 ( 𝑠𝑡 ); 𝑎𝑡 ]) ∈ [0, 1] .
                                     (ˆ                                                                                     (8)

The attention loss weight is the hyper-parameter deciding the importance of the attention loss
     relative to our agents’ primary policy optimisation loss. Figure C.3b shows that an agent
     becomes more socially adept and learns to pay more attention to the expert with a higher weight
     on the attention loss. Therefore, in all our experiments, we use a weight of 10.0.

Noisy targets are a common technique for increasing the robustness to noise and regularise the label
     predictions during training (Szegedy et al., 2016). However, in our case, noisy predictions did
     not make a significant difference (see Figure C.3c).




        (a) Prediction step                             (b) Loss weight                                  (c) Target noise

Figure C.3 | Extra empirical findings on the attention loss, ablating past, present, and future steps as alternatives
for the prediction time (a), the weight of the attention loss (b), and the amount of normal noise added on top
of the prediction targets (c).


C.4. Automatic Domain Randomisation (ADR)

To train on a diverse set of tasks, the Orchestrator (see Appendix C.1) periodically re-samples all
of the task parameters according to 𝜆 ∼ 𝑃𝜙 and configures the environment simulations using the
sampled parameters synchronously. Hence, between these resampling instances, the agent is trained
on tasks distributed according to 𝑃𝜙 . Note that the resampling interval is set to be 10 minutes, much
longer than the time it takes to complete the number of steps in an episode. In practice, 30 to 50
episodes are run using a task with the same parameters.
   To adapt the task distribution to the agent’s Goldilocks zone, the distribution parameters 𝜙 are
updated before sampling task parameters in the Orchestrator. To facilitate this update, we follow two
techniques from the original ADR: boundary sampling and threshold updates.
   When sampling a parameter 𝜆 , with probability 𝑝𝑏 ∈ [0, 1] (referred to as the boundary sampling
probability) a task parameter 𝜆 𝑏 is chosen uniformly at random to be fixed to one of its ‘boundaries’:


                                                                                                                             46

## Page 47

Learning Robust Real-Time Cultural Transmission without Human Data



{𝜙𝑏𝐿 , 𝜙𝑏𝐻 }. In general, both boundaries are updated by ADR and the boundary value is randomly
sampled from the two options. We also allow cases where only one of the boundaries is updated by
ADR, while other is fixed (for example, if a parameter is non-negative). In these cases, the variable
boundary is used as the sampled value. Once 𝜆 𝑏 is determined, the remaining components of 𝜆 are
sampled according to 𝑃𝜙 . Finally, with probability 1 − 𝑝𝑏 , 𝜆 is sampled directly from 𝑃𝜙 .
    Each task parameter that was boundary sampled contains one component at index 𝑏 that matches
either 𝜙𝑏𝐿 or 𝜙𝑏𝐻 . Let 𝑏 ( 𝜆 ) ∈ {1, . . . , 𝑑 } × { 𝐿, 𝐻 } denote the mapping from a task parameter to the
boundary to which 𝜆 𝑏 was fixed, specified by a tuple: ( 𝑏, 𝐿) or ( 𝑏, 𝐻 ). At the end of an Orchestrator
update interval, each simulation sends its training cultural transmission metric (see Section 4.1) to
the queue 𝑞 ( 𝑏 ( 𝜆 )). Note that up to 2𝑑 separate queues are required. Simulations where 𝜆 was not
boundary sampled do not push their cultural transmission metrics.
   A training cultural transmission metric for a given set of task parameters is obtained by collecting
agent scores in 3 special episodes with: no dropout, full dropout, and half dropout of the expert bot.
These episodes are run every time the Orchestrator resamples task parameters.
    To update 𝜙𝑖𝐿 (and similarly 𝜙𝑖𝐻 ), we simply average 𝑞 ( 𝑖, 𝐿) and compare the average training
cultural transmission metric 𝑐¯( 𝑖, 𝐿) against fixed thresholds: th𝐿 , th 𝐻 . 𝜙𝑖𝐿 is updated according to

                                    
                                    
                                     𝜙𝑖𝐿 − Δ𝑖     𝑐¯( 𝑖, 𝐿) > th 𝐻
                                                                                                        (9)
                                    
                                    
                               𝜙𝑖𝐿 = 𝜙𝑖𝐿 + Δ𝑖      𝑐¯( 𝑖, 𝐿) < th 𝐿                  ,
                                    
                                     𝜙𝐿           otherwise or q(i, L) empty
                                    
                                     𝑖

and 𝜙𝑖𝐻 according to
                                   
                                   
                                    𝜙𝑖𝐻 + Δ𝑖      𝑐¯( 𝑖, 𝐻 ) > th 𝐻
                                                                                                       (10)
                                   
                                   
                              𝜙𝑖𝐻 = 𝜙𝑖𝐻 − Δ𝑖       𝑐¯( 𝑖, 𝐻 ) < th 𝐿                     ,
                                   
                                   𝜙𝐻             otherwise or q(i, H) empty
                                   
                                    𝑖
for Δ𝑖 a fixed, positive step size.


D. Training and evaluation in detail

D.1. Training without ADR

Of the 4 phases of behaviours shown in Figure 8, phases 2 and 3 demonstrate social learning abilities.
Moreover, the follow and remember strategy learned in phase 3 is more rewarding than the pure
following strategy learned in phase 2. We hypothesise that phases 1 and 2 are necessary for the
training of agents that follow and remember. To avoid phase 4, we must control the training task
complexity appropriately so that social learning is always better than independence. In other words,
we are required to maintain an information asymmetry between the expert and our agent, so that
social learning remains rewarding. We refer to the just-right task complexity as a “Goldilocks zone”
from which cultural transmission strategies can emerge. We verify this hypothesis in the experiments
in sections 5.2 and 5.3. One might question why we deliberately avoid the interesting behaviour of
phase 4 henceforth. The reason is quite simply expediency: in this work, we are particularly focused
on generating the strong and useful prior provided by robust and generalisable cultural transmission.
Phase 4 clearly points to a rich seam of future work by fine-tuning this prior.




                                                                                                         47

## Page 48

Learning Robust Real-Time Cultural Transmission without Human Data



D.2. Training with single-parameter ADR

As the world size randomisation range expands, the evaluation cultural transmission metric increases
correspondingly. This is expected since the held-out evaluation scenarios only contain worlds of size
32 × 32. Thus, ADR creates a curriculum that allows cultural transmission to emerge in simple 16 × 16
worlds, then gradually expand to larger worlds including 32 × 32. Note that even after exceeding
the evaluation world size, the evaluation cultural transmission metric remains lower than training
cultural transmission metric. This is likely due to other modifications in the evaluation scenarios from
the training setup. For example, the expert bot is replaced by recorded human demonstrations. We
highlight the advantage of using the training cultural transmission metric to adapt boundaries in
ADR rather than the agent score used in OpenAI et al. (2019). As a threshold-based method, ADR
is sensitive to the scale and normalisation of the parameter used to adapt boundaries. As Figure 9
shows, the CT metric is insensitive to changes in the maximum achievable score as the set of training
tasks changes.


D.3. Training with multi-parameter ADR

The process of emergent social learning with increasing task difficulty is gradual and the experiment
run spanned more than 300 hours (1.5 weeks). To provide a sense of the experience consumed,
the average rate of inference steps for the agent was approximately 4 × 106 per hour, and inference
data was reused on average 55 times for learning. We note that all parameters controlled by ADR
expanded significantly over the experiment run.

       Parameter                                              Min         Initial         Max       Step
       World size                                              20           20             32        1
       Horizontal obstacle density                           0.0001       0.0001          0.01    0.0001
       Vertical obstacle density                               0.0          0.0            0.2    0.0005
       Bumpy terrain max value                                10.0         10.0           15.0      0.1
       Bumpy terrain frequency                                0.01         0.01            0.1     0.002
       Bot speed                                               7.0         11.0           14.0      0.1
       Probabilistic dropout transition probability          2/1800      20/1800        40/1800   2/1800

Table D.1 | Task parameters controlled by ADR.

    Figure D.2 shows the agent and expert bot scores over the training run. As before, when ADR
expanded the parameter boundaries, the maximum achievable score (approximately the bot score)
decreased. The agent score also showed a corresponding decrease. The successful expansion of ADR
reinforces our correct choice of using the cultural transmission metric to adapt ADR, in order to avoid
scale and normalisation issues with score. Finally, we observe the “spikes” in both bot and agent scores
over the training run, likely due to expansions and contractions of world parameter randomisation
ranges by ADR.


D.4. Evaluation via ablations

In our ablations, we take a top-down approach: starting from an agent of reference, we remove, in
turn, only one single component at a time and train the ablated agent in the same manner as the
reference. Across our ablations, we use two reference agents:

  1. MEDAL-ADR is our highest performing agent, using full ADR, as described in Section 5.3. We
     use this agent as a reference only for ablating ADR.


                                                                                                           48

## Page 49

Learning Robust Real-Time Cultural Transmission without Human Data




Figure D.1 | Training CT metrics. ADR adapts each randomisation range boundary by expanding when the
metric is above an update threshold high of 0.85 and contracting when the metric is below an update threshold
low of 0.75.




Figure D.2 | Agent and bot scores over ADR training. Smoothed using a simple moving average of length 5.


   2. MEDAL is our best performing non-ADR agent, trained on a fixed 20 × 20 world size with no
      vertical obstacles and few horizontal obstacles. The usual randomised procedural generation of
      the environment is, however, preserved. We use MEDAL as our reference agent when ablating
      all other components, except ADR. The choice of MEDAL over MEDAL-ADR provides a higher
      chance for the ablated variants to show their full potential in a simpler environment. Note that
      using MEDAL as a reference only permits sound evaluations in simple probe tasks because it
      never learns to navigate complex worlds without ADR.

    Expert, Memory, and Attention are crucial ingredients. Figure 12 shows that the agent cannot
solve the task without these (achieves 0 score) and therefore also doesn’t pick up any social cues from
the expert (if present), accounting for a mean 0 CT metric.
    The presence of another agent (in our case, an expert) is necessary given the exploration difficulty
of our task. By removing expert demonstrations – and, consequently, all dependent components, the
dropout (D) and attention loss (AL) – the agent must learn to determine the correct goal ordering
(also called solo training). Under the default exploration strategy built into MPO, the solitary agent is
too risk-averse to solve the task. We noticed in video recordings that these solitary agents learn to
avoid goal spheres altogether.
   Without memory, our agent does not form connections to the previously seen cues, be they social,


                                                                                                          49

## Page 50

Learning Robust Real-Time Cultural Transmission without Human Data



behavioural, or environmental. When replacing the LSTM with an equally sized MLP (keeping the
same activation functions and biases, but removing any recurrent connections), our agent’s ability to
register and remember a solution is drastically reduced.
     Lastly, having an expert at hand is futile if the agent cannot recognise and pay attention to it. When
we turn off the attention loss, the resulting agent, MED––, treats other agents as noisy background
information, performing the task as if it were alone. Our agent needs to use social cues to bootstrap
its knowledge about the task and the attention loss is an essential component that encourages it to do
so.
   Dropout is necessary to equip the agent with the ability to internalise new behaviours, rather
than simply copy them live. Together with the attention loss, it strikes a balance between dependence
on others and independent behaviour. Without expert dropout, the ablated agent, ME–AL, achieves
more cumulative score early on in training because it can rely on the expert at all times. That
comes, however, at the expense of lower cultural transmission. This is because the agent becomes
dependent on the presence of the expert and cannot solve the task without it. However, our full
MEDAL agent learns to be robust to different observations, recognises when it can bootstrap another
agent’s knowledge and when it needs to act on its own, which is a clear advantage.
    ADR ensures adaptability to different levels of task difficulty, environmental complexity, and
expert behaviour. In this ablation, we alter the training setup in two ways: (1) We set up the task to
match the end-points of ADR, but remove any automatic adaptation. The agent needs to cope with the
highest level of task complexity from the very beginning. We refer to this as the MEDAL-––– agent;
(2) We sample uniformly the same values as in MEDAL-ADR; therefore, the agent sees an amalgam of
settings that do not follow a curriculum (referred to as the MEDAL-–DR agent). MEDAL-ADR achieves
the highest cultural transmission in all probes, as shown in Figure 14. MEDAL-–DR, lacks robustness,
achieving only half the CT of MEDAL-ADR. MEDAL-––– on the other hand, struggles to train at all: the
endpoint for the ADR curriculum is too challenging as a starting point for RL. These results emphasise
the importance of maintaining the task in the Goldilocks zone for cultural transmission (with robust
following and remembering) to be successful.


E. Analysis in detail
Because the ADR parameter ranges can fluctuate over the duration of an ADR experiment, we use
the following criteria to select the agent for analysis. First, we normalise the ADR parameter ranges
at every training time step by the maximum range allowed according to Table D.1. The ranges are
further averaged to obtain the mean ADR range. We also average the training cultural transmission
metric of all ADR parameter boundaries at every training time step. Finally, we select a training time
step that satisfies the following criteria:

   • Mean normalised ADR range ≥ 0.55
   • Mean training cultural transmission metric ≥ 0.80
   • Min normalised ADR range ≥ 0.10


E.1. Generalisation

We define obstacle complexity as the tuple (horizontal obstacle density, vertical obstacle density).
Each component is normalised by its minimum and maximum values listed in Table E.1 to yield a
value between 0 and 1. For example, an obstacle complexity of 0 corresponds to an empty world,
while a value of 1 corresponds to a world with a density of 0.003 and 0.031 of the horizontal and


                                                                                                        50

## Page 51

Learning Robust Real-Time Cultural Transmission without Human Data



  Parameter                                           In-distribution range          Out-of-distribution ranges
  World size                                                 [20, 26]                    [18, 19], [26, 31]
  Horizontal obstacle density                           [0.0001, 0.0024]               0.0, [0.0025, 0.003]
  Vertical obstacle density                               [0.0, 0.0255]                    [0.026, 0.031]
  Bumpy terrain max value                                   [0.0, 3.4]                       [3.5, 4.1]
  Bumpy terrain frequency                                  [0.01, 0.1]              [0.0, 0.008], [0.102, 0.12]
  Bot speed                                                [9.0, 13.7]                [7.2, 8.6], [13.8, 16.4]
  Probabilistic dropout transition probability         [2/1800, 40/1800]             0.0, [42/1800, 48/1800]

Table E.1 | In-distribution and out-of-distribution parameter values for the evaluated MEDAL-ADR agent.


vertical obstacles respectively. Similarly, we define terrain complexity as the tuple (world size, bumpy
terrain amplitude, bumpy terrain frequency), all normalised.
    Results from the evaluation over this space, alongside example worlds from its extremal values,
are shown in Figure 16. In addition, results for each parameter are given in Figure 17 to disentangle
MEDAL-ADR’s generalisation capabilities across the different components. In the per-parameter plots,
all other parameters are held fixed at the mean of their in-distribution value.

E.2. Fidelity

We plot trajectories of the MEDAL-ADR agent and expert bots to further investigate the correlation
between their behaviours within a single episode (Figure 20). In particular, we first plot the trajectory
of the agent and bot as the bot performs the task optimally, and then plot the trajectory after the
bot either (1) drops out of the environment or (2) begins acting sub-optimally halfway through the
episode. We additionally plot the agent’s trajectory when the bot provides an incorrect demonstration
and then drops out. Finally, we measure the agent’s performance without ever placing the bot in the
environment to qualitatively investigate whether the agent is capable of solving the task on its own.
Together, these scenarios provide a visual indication of the fidelity with which an agent can imitate
an expert’s demonstration, and the fidelity with which an agent can reproduce that demonstration in
the absence of the expert.

E.3. Neural activations

The linear probing method for identifying a social neuron is as follows.

  1. Data collection We load a trained agent and run its policy (without further training) for 200
     episodes, randomising the goal and the timestep at which dropout occurs. We collect pairs of
     features, namely the agent’s belief state and a corresponding binary label indicating whether or
     not the expert is present for every timestep in each episode.
  2. Training We randomise and split the previously collected dataset into a train (70%) and test
     set (30%). We train a new classification model that predicts whether the expert was present or
     not at each timestep based on the agent’s associated belief state (already trained and frozen).
     The model is parameterised by an attention map of the same size as the belief (i.e., 512),
     learning the relative importance of each of its neurons. The attention-weighted belief then
     passes through a linear layer and is projected onto a 2D space, corresponding to the task’s
     classes. Under this training strategy, we identify social neurons as the maximally attended
     neurons, those for which the attention weight is higher than a threshold, which we set to 0.05.
     Figure E.2 proves that we picked this threshold sensibly: the social neurons selected under this
     criterion account for more than 90% of the probability mass.


                                                                                                                  51

## Page 52

Learning Robust Real-Time Cultural Transmission without Human Data



  3. Evaluation We first check the accuracy of the newly trained classification model on the test
     set. To causally probe our earlier assumptions, we also make two interventions on the test
     set: one replaces the identified social neurons with random activations; the other replaces all
     neurons except the identified social neurons with random activations. Note that we have drawn
     these random values from a normal distribution resembling that neuron’s original activation
     distribution in the training set. We also report the accuracy on the test set when setting all
     neurons to random activations drawn from their distributions (random baseline).
  4. Analysis Finally, we look at the trained attention map and activations of the identified social
     neurons across episodes.




         (a) MEDAL’s learned attention map                          (b) One of MEDAL’s social neuron activations




      (c) MEDAL-ADR’s learned attention map                          (d) MEDAL-ADR’s social neuron activations

Figure E.1 | Having identified social neurons as those maximally weighted in the attention map (a, c), we
observe a sharp sign or magnitude change in the activations of the social neurons when the expert drops out.
As an example, we plot these across one randomly selected episode for MEDAL (b) and MEDAL-ADR (d).

   We perform the steps above for three of our ablated agents: MED––, MEDAL, and MEDAL-ADR.
Comparing their accuracies on the causal and control probes (see Figure 21), it is apparent that,
on the one hand, the classifier trained on MED––’s representations achieves low accuracy, with no
neurons surpassing the attention weight threshold; on the other hand, the classifiers trained on
MEDAL and MEDAL-ADR’s representations have high accuracies, and their identified social neurons
play a role in maintaining and reliably predicting the expert’s presence on their own.
    We make some empirical remarks about the nature and behaviour of the goal neuron found in our
MEDAL-ADR agent. It suddenly fires when it enters a goal area and remains high as long as the agent
remains inside. Interestingly, the neuron signals its anticipation of exiting the potentially rewarding
zones with a slight decrease in the magnitude of its activation, followed by a sharp drop and levelling
around zero. To see these, compare the activations of the goal neuron when the agent completes the
task, aided by a bot (Figure 22a), and when the agent fails to do so because it is alone (Figure 22b).
    Note that it is not the presence or the following of an expert that determines the spikes. Figure 22c,
probing the activations of the goal neuron in a dropout scenario, demonstrates this. After performing
the task with the bot, the agent, when left alone, also tries to solve it independently. Despite the
absence of an expert, its goal neuron spikes every time it enters an expected rewarding zone. Note
that it is not the observation of a positive reward that causes the neuron’s spiking. Figures 22b and
22d (around steps 200 and 950, respectively) show that the agent can enter the same goal twice and
spike each time, although it receives a reward only the first time.


                                                                                                                   52

## Page 53

Learning Robust Real-Time Cultural Transmission without Human Data




                     (a) MEDAL                                                    (b) MEDAL-ADR

Figure E.2 | Ordering the neurons based on their corresponding (log) attention weight, we notice a considerable
gap between the social neurons and the rest of the neurons. The identified social neurons account for more
than 90% of the total probability mass. This result is consistent across both MEDAL (a) and MEDAL-ADR
(b), and motivate the choice of our deliberately loose threshold (0.05). The other agent used for comparison,
MED––, does not have any social neurons because none of the neurons surpasses the threshold.


    Not fulfilling the agent’s expectation of a rewarding goal reduces the magnitude of the goal
neuron’s spike. That is manifested either by accumulating a negative point (Figure 22c) or by entering
the same goal twice (Figure 22b) in the absence of an expert. However, the expert’s presence cancels
out the effect of negative rewards on spikes, as shown in Figure 22d featuring a noisy scenario. We
hypothesise that the identified goal neuron spikes in anticipation of reward and thus correlates with
decisiveness and intention. It carries some resemblance to the analysis of persistent decision variables
introduced by Bari et al. (2019), where changes in firing rates occur around the moment of choices
and outcomes.




Figure E.3 | We provide a snapshot of the activations of 45 neurons in MEDAL-ADR’s belief state, where we
identify neuron 123 as a “goal neuron”. At first glance, and using the neighbouring neurons for contrast, the
goal neuron is characterised by a distinctive periodic variation in its firing pattern across the episode.




                                                                                                            53
