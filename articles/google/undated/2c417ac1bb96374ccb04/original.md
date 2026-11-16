# Open-Ended Learning Leads to Generally Capable Agents

Source: https://arxiv.org/pdf/2107.12808

## Page 1

Open-Ended Learning Leads to Generally
Capable Agents
Open-Ended Learning Team*, Adam Stooke, Anuj Mahajan, Catarina Barros, Charlie Deck, Jakob Bauer, Jakub Sygnowski, Maja
Trebacz, Max Jaderberg, Michael Mathieu, Nat McAleese, Nathalie Bradley-Schmieg, Nathaniel Wong, Nicolas Porcel, Roberta
Raileanu, Steph Hughes-Fitt, Valentin Dalibard and Wojciech Marian Czarnecki
DeepMind, London, UK




Figure 1 | Example zero-shot behaviour of an agent playing a Capture the Flag task at test time. The agent has trained on 700k games, but
has never experienced any Capture the Flag games before in training. The red player’s goal is to put both the purple cube (the opponent’s
cube) and the black cube (its own cube) onto its base (the grey floor), while the blue player tries to put them on the blue floor – the cubes
are used as flags. The red player finds the opponent’s cube, brings it back to its cube at its base, at which point reward is given to the
agent. Shortly after, the opponent, played by another agent, tags the red player and takes the cube back.

Artificial agents have achieved great success in individual challenging simulated environments, mastering the par-
ticular tasks they were trained for, with their behaviour even generalising to maps and opponents that were never
encountered in training. In this work we create agents that can perform well beyond a single, individual task, that
exhibit much wider generalisation of behaviour to a massive, rich space of challenges. We define a universe of tasks
within an environment domain and demonstrate the ability to train agents that are generally capable across this
vast space and beyond. The environment is natively multi-agent, spanning the continuum of competitive, coopera-
tive, and independent games, which are situated within procedurally generated physical 3D worlds. The resulting
space is exceptionally diverse in terms of the challenges posed to agents, and as such, even measuring the learning
progress of an agent is an open research problem. We propose an iterative notion of improvement between succes-
sive generations of agents, rather than seeking to maximise a singular objective, allowing us to quantify progress
despite tasks being incomparable in terms of achievable rewards. Training an agent that is performant across such
a vast space of tasks is a central challenge, one we find that pure reinforcement learning on a fixed distribution of
training tasks does not succeed in. We show that through constructing an open-ended learning process, which dy-
namically changes the training task distributions and training objectives such that the agent never stops learning,
we achieve consistent learning of new behaviours. The resulting agent is able to score reward in every one of our
humanly solvable evaluation levels, with behaviour generalising to many held-out points in the universe of tasks.
Examples of this zero-shot generalisation include good performance on Hide and Seek, Capture the Flag, and Tag.
Through analysis and hand-authored probe tasks we characterise the behaviour of our agent, and find interesting
emergent heuristic behaviours such as trial-and-error experimentation, simple tool use, option switching, and co-
operation. Finally, we demonstrate that the general capabilities of this agent could unlock larger scale transfer of
behaviour through cheap finetuning. A summary blog post can be found here and a video catalogue of results here.


1| Introduction                                                            able and general reinforcement learning algorithms to train
                                                                           these networks, has resulted in agents that can outperform
Over recent years, deep reinforcement learning (deep RL)                   humans on the complex simulated games they were trained
has repeatedly yielded highly performant artificial agents                 on (Mnih et al., 2015). In addition, through multi-agent
across a range of training domains (Mirhoseini et al., 2021;               deep RL, agents have also demonstrated impressive robust-
OpenAI et al., 2019; Silver et al., 2017). The marriage of                 ness to held-out opponents – opponents that were never
expressive neural network architectures, together with scal-               encountered during training (Jaderberg et al., 2019). Some
                                                                           of the most salient examples include robustness to the top
   *Authors ordered alphabetically by first name. More details in Author   human professional players (Berner et al., 2019; Silver et al.,
Contributions. Correspondence to jaderberg@deepmind.com

## Page 2

Open-Ended Learning Leads to Generally Capable Agents




Figure 2 | (Left & Center) An instance of a task within the XLand environment space, composed of the world – the layout of the topology,
initial object and player positions, and player gadgets – as well as the game – the specification of rewarding states for each player in this
task. (Right) The observation of the red player consisting of the first-person view and the goal of the player.


2016; Vinyals et al., 2019). However, these agents are often            tasks consumed by the agent are dynamically generated in
constrained to play only the games they were trained for –              response to the agent’s performance, with the generating
whilst the exact instantiation of the game may vary (e.g. the           function constantly changing to keep a population of agents
layout, initial conditions, opponents) the goals the agents             improving across all percentiles of normalised score. This
must satisfy remain the same between training and testing.              population training is repeated multiple times sequentially,
Deviation from this can lead to catastrophic failure of the             each generation of agents bootstrapping their performance
agent.                                                                  from previous generations with policy distillation, each gen-
                                                                        eration of agents contributing new policies to train against
   In this work we move towards creating an artificial agent
                                                                        in this multiplayer environment, and each generation re-
whose behaviour generalises beyond the set of games it was
                                                                        defining the normalised score percentiles as the frontier of
trained on, an agent which is robust and generally capable
                                                                        performance across task space is advanced. From exper-
across a vast evaluation space of games. By training an
                                                                        imental results we demonstrate the clear benefit of each
agent effectively across a massively multi-task continuum
                                                                        component of this learning process, with the dynamic task
we obtain a neural network policy that exhibits general
                                                                        generation being particularly important for learning com-
heuristic behaviours, allowing it to score reward in all hu-
                                                                        pared to uniform sampling from task space.
manly solvable tasks in our held-out evaluation task set. In
addition, we see the agent being capable in tasks that not                 The result of this training process is an agent that is gen-
only are explicitly held-out from training, but lie far outside         erally capable across the held-out evaluation space. Qual-
of its training distributions, including versions of hide and           itatively, we observe the agent exhibiting behaviours that
seek (Baker et al., 2020) and capture the flag (Jaderberg               are generally applicable, rather than optimal for any specific
et al., 2019).                                                          task. Examples of such behaviours include: experimentation
                                                                        through directed exploration until the agent recognises a
   To produce a vast and diverse continuum of training
                                                                        rewarding state has been achieved; seeking another player
and evaluation tasks we develop an environment space,
                                                                        out to gather information of its state irrespective of its goal;
dubbed XLand, that permits procedural generation of rich
                                                                        and tagging another player if it is holding an object that
3D worlds and multiplayer games (described by the goals of
                                                                        is related to the agent’s goal irrespective of that player’s
the players). These span both two- and three-player tasks,
                                                                        intention. We also probe quantitatively the behaviour of
highly competitive and completely cooperative as well as
                                                                        agents in test-time multi-agent situations and see evidence
mixtures of both, balanced and imbalanced games, and
                                                                        of cooperation emerging with training. In addition to the
strategically deep games (e.g. Capture the Flag or XRPS,
                                                                        agent exhibiting zero-shot capabilities across a wide eval-
see Section 3.2.3). The capabilities asked of players include
                                                                        uation space, we show that finetuning on a new task for
visual scene understanding, navigation, physical manipula-
                                                                        just 100 million steps (around 30 minutes of compute in our
tion, memory, logical reasoning, and theory of mind.
                                                                        setup) can lead to drastic increases in performance relative
   To train agents in this environment space, we first define           to zero-shot, and relative to training from scratch which
a multi-dimensional measure of performance, normalised                  often fails completely.
score percentiles, which characterises agent performance and
                                                                           The paper is organised as follows: first we introduce the
robustness across the evaluation task space. We create an
                                                                        XLand environment space in Section 2 followed by an ex-
open-ended training process to iteratively improve the spec-
                                                                        ploration of the quantitative properties of this environment
trum of normalised score percentiles. The training process
                                                                        space in Section 3. In Section 4 we introduce the goal, met-
uses deep RL at its core with an attention-based neural net-
                                                                        ric, and evaluation space we use to measure progress in
work architecture allowing implicit modelling of goals of
                                                                        the open-ended environment. In Section 5 we detail the
the game which are provided to the agent. The training

## Page 3

Open-Ended Learning Leads to Generally Capable Agents




Figure 3 | Visualisation of the XLand environment space. (Left) Each dot corresponds to a single game and is positioned by a 2D UMAP
embedding of distance between games, with the size of the dot corresponding to the balance of the game, and the colour representing
competitiveness of the game (from blue – completely competitive, to purple – completely cooperative). (Right) Each game can be played
on a myriad of worlds, which we can smoothly mutate to traverse a diverse set of physical challenges. (Bottom) An XLand task consists of
combining a game with a world and co-players.


different components of our learning system and how these            on the state of the environment: relationships between play-
work together. Section 6 describes the experimental results,         ers, objects, and topology. The environment is developed
dynamics, and analysis of the produced agent. Finally, Sec-          and simulated using the Unity framework from Ward et al.
tion 7 gives an overview of some related works, followed             (2020), with an example task seen in Figure 2.
by the conclusions of this work in Section 8. All proofs and
                                                                         Consistency in this environment comes from: players
experimental details can be found in the Appendices.
                                                                      always having the same control interface, observation spec-
                                                                      ification, gadget dynamics, and movement dynamics; ob-
                                                                      jects being simulated with similar physical properties; and
2| XLand Environment Space                                            a limited set of topological building blocks. However, the
                                                                      remainder of the environment properties are vastly but also
To promote the emergence of general behaviour in rein-                smoothly variable: the layout and structure of topological
forcement learning, we seek an environment that exhibits              building blocks, the positions of objects, the lighting, and
dimensions of consistency across tasks, as well as dimensions         crucially the specification of rewarding states for each player.
of smooth variation.                                                  Finally, from a single player’s perspective, the policies of the
   The development of an environment exhibiting smooth                co-players can be vastly but smoothly variable.
vastness with consistency is central to this work, and as                The XLand task space, from the perspective of the target
such, we introduce the XLand environment space. XLand                 player (e.g. an agent), denoted as ℵ, is a Cartesian product
is a 3D environment consisting of static topology together            of all possible worlds w ∈ W, games G ∈ 𝔊 (defined as
with dynamic objects simulated by rigid-body physics, with            one goal g𝑖 ∈ G for each of the 𝑛 players), and the policies
multiple players (controllable by both humans or agents)              𝜋𝑖 ∈ Π of each of the remaining 𝑛 − 1 players (the players
perceiving first person observations and egocentric move-             of the game not including the target player). Formally
ment akin to DM-Lab (Beattie et al., 2016) and Quake III:
Arena (Jaderberg et al., 2019). Players have different world-                                      ∞ h
affecting gadgets at their disposal, are able to carry and hold
                                                                                                   Ø               i
                                                                                       ℵ := W ×          G 𝑛 × Π𝑛−1 .
dynamic objects, and receive reward at each timestep based                                         𝑛=1

## Page 4

Open-Ended Learning Leads to Generally Capable Agents



Under this definition, each XLand task                                          The topology could provide navigational challenges to this
                                                                                search, requiring analysis of connected paths and memory
             x = (w, (g1 , . . . , g𝑛 ) , ( 𝜋2 , . . . , 𝜋𝑛 )) ∈ ℵ              to quickly find the object. The physical interaction between
                                                                                the initial location of the sphere and the topology or other
can be seen as a regular POMDP over a simulation state                          objects could cause the sphere to roll, requiring the player
space S. For notational simplicity we often refer to the pol-                   to intercept the sphere once it is found, and if the player
icy of the target player as either 𝜋 or 𝜋1 . At each timestep                   has a freeze gadget this would allow the player to stop the
𝑡 , each player 𝜋𝑖 receives its player-centric observations                     sphere rolling by freezing its motion.
o𝑡𝑖 := ( 𝑓𝑖 (s𝑡 ) , g𝑖 ), where 𝑓𝑖 extracts a pixel-based render of
the state of the world from the perspective of player 𝑖 and                       The initial condition of a simulated world defines the
also provides the prioperception readings (e.g. whether                         possible challenges faced by a player somewhat indepen-
a player is holding something). Note, the reward from                           dently of the game, the goals of the players. As such, we
the environment is not included in player observations.                         define the world w as the initial state of the simulated 3D
Based on these observations, an action a𝑡𝑖 of each player                       world and its constituents, the state at the beginning of each
is sampled from its corresponding policy a𝑡𝑖 ∼ 𝜋𝑖 (h𝑡𝑖 ), where                 episode of play. The three main components of a world are
h𝑡𝑖 = (o1𝑖 , . . . , o𝑡𝑖 ) is a sequence of observations perceived so           the topology, objects, and players. Worlds are procedurally
far. The initial state of the simulation is uniquely identified                 generated (Shaker et al., 2016).
by w. The simulation is terminated after a fixed number
of 𝑇 = 900 iterations (two minutes when simulated in real-
time). The transition function comes from the simulation’s                      Topology A world in XLand contains a static topology
physics engine that calculates the new state s𝑡+1 from its                      which defines the unmovable landscape that is navigated
current state s𝑡 given the simultaneous actions of all the                      by the players, surrounded by four walls which enclose the
players involved in a specific task (a𝑡𝑖 ) 𝑖𝑛=1 , analogously to                rectangular playable area, with variable lighting conditions.
other multi-agent real-time environments (Berner et al.,                        The topology is generated by first selecting a rectangular
2019; Jaderberg et al., 2019; Vinyals et al., 2019). From                       size of the world which encloses a grid, and subsequently
the perspective of a single player (such as a learning agent),                  placing a number of predefined 3D topological tiles. These
actions of all the co-players can be seen as part of the tran-                  tiles can be placed in any arrangement but cannot violate
sition function, and thus the whole process relies only on                      local neighbourhood connectivity constraints, ensuring that
a1𝑡 , the action of the target player. The reward function                      the arrangement of 3D tiles forms congruent and connected
𝑟𝑡 : S → {0, 1} returns 1 if and only if a player’s goal is                     playable regions.
satisfied in the current simulation state. Consequently, on
a given task, a player’s goal is to maximise the expected
future discounted number of timesteps in which its goal is                      Objects Objects are elements of XLand worlds that are
satisfied                                                                       dynamic – they undergo physics simulation and can be ma-
                                                                                nipulated by players. Each world defines a specified initial
                                                                                location for each movable object as well as its orientation,
                                              " 𝑇      #
                                               ∑︁
                   V𝜋 (x) := 𝔼 [ 𝑅𝜋 (x)] = 𝔼        𝑡
                                                   𝛾 𝑟𝑡 .                       shape, colour and size. Object instances vary in size, colour,
                                                  𝑡 =1                          and shape. There are three colours – black, purple, yellow –
                                                                                and four shapes – cube, sphere, pyramid, slab.
   We will now describe in more detail the makeup of the
XLand environment, separating out the initial conditions
of the physical environment space, worlds, from the specifi-                    Players The players of the game, which can be controlled
cation of rewarding states for each player, games. We will                      by agents, are given initial positions in the same manner as
highlight the vastness and smoothness of these components                       objects. Players are coloured, and in this work we consider
of XLand, and finally how these components combine and                          up to three players, each being assigned a unique colour
interact to form a vast and complex space of tasks, Figure 3.                   of either blue, red, or green. In addition, each player is
                                                                                assigned a gadget: either the freeze gadget or the tagging
                                                                                gadget. The freeze gadget can be used by a player only
2.1| World Space
                                                                                on an object and has the effect of freezing the dynamics
Tasks in XLand are embedded within 3D physically simulated                      of the object so that it remains static and unmovable for 5
worlds, an example of which shown in Figure 2. The layout                       seconds, before becoming dynamic again and undergoing
of the topology, the initial locations of the objects, the initial              physics simulation as normal. The tagging gadget can be
locations of the players, and the gadgets at each players’                      used by a player on an object or another player and has the
disposal are central to the behaviour being asked of a capable                  effect of removing the object or player from the world for 3
player in this task. For example, consider the simple game                      seconds, before the object or player is returned to the world
consisting of a single player, which receives reward when                       at its initial location, rather than the location at which it
the player is near a purple sphere. If the player is initially                  was removed.
located next to the purple sphere, the player needs to simply                      An instance of a world w is therefore a particular topology,
stand still. If the purple sphere is initially located out of                   combined with a set of objects with locations, and a par-
sight of the player, the player must search for the object.                     ticular set of players with locations and gadgets. An agent
    For notation simplicity we will omit the dependence of all returns/values   playing in a world w will always experience identical initial
on the discount factor value 𝛾 .                                                conditions.

## Page 5

Open-Ended Learning Leads to Generally Capable Agents



   Our process of generating worlds leads to a vast and                   2.3| Task Space
smooth space of worlds, with these properties explored fur-
ther in Section 3.1. More details of this process can be found            A task in XLand x is the combination of a world w, a game
in Section A.1.1 and Figure 32.                                           G and the policies of the co-players ( 𝜋2 , . . . , 𝜋𝑛 ). With this
                                                                          view, despite its clearly multi-agent nature, we can view
                                                                          each task as a standard single-player problem for 𝜋1 .
2.2| Game Space
                                                                             The combination of a world, a game, and co-players can
Whilst a world defines the initial state of the simulated                 interact in complex ways to shape the space of optimal
physical space for the players to act in, a task requires a               behaviours required of the player. Consider the example
game for these players to act towards. A game G consists of               game where the player has a goal consisting of two options
a goal g𝑖 ∈ G for each of the 𝑛 players, G = (g1 , . . . , g𝑛 ). A        “Hold a purple sphere or hold a yellow sphere” and there is one
goal defines the reward function for the associated player,               co-player with the identical goal. If the game is played in a
and each player is tasked with acting in a way to maximise                fully open world where initially both rewarding objects are
their total reward, while perceiving only their own goal (and             visible, the challenge to obtain the optimal behaviour is to
not seeing goals of the co-players).                                      choose to navigate to the closest object. If the paths to each
                                                                          object are occluded along the route, the optimal behaviour
   The state of our simulated environment s ∈ S describes
                                                                          might require memory to reach its goal object, remembering
the physical world the players interact with. s consists of the
                                                                          the path to take. If the world is such that only one of the
positions of all the objects, players, their orientations, veloci-
                                                                          objects is initially visible but out of reach on a higher floor,
ties, etc. We define a set of atomic predicates 𝜙 𝑗 : S → {0, 1}
                                                                          the optimal behaviour may be to manipulate another object
in the form of a physical relation applied to some of the en-
                                                                          to reach the goal object. Now consider the variation of co-
tities present in the state. These relations include: being
                                                                          player policies. If the co-player picks up the purple sphere
near, on, seeing, and holding, as well as their negations,
                                                                          and moves away quickly, the optimal behaviour of the player
with the entities being objects, players, and floors of the
                                                                          may be to ignore the purple sphere and navigate to hold
topology. An example predicate could be near(purple
                                                                          the yellow sphere. However, if the co-player seeks out the
sphere, opponent), which is going to return 1 if and
                                                                          player and uses its tagging gadget on sight, hindering the
only if one of the co-players is currently close to a purple
                                                                          player’s ability to navigate to the goal object, the optimal
sphere. With the set of possible predicates fixed, a goal of a
                                                                          behaviour of the player may be to avoid being seen or to tag
player can be represented by a set of options (disjunctions)
                                                                          the co-player itself, before navigating to a goal object.
over sets of necessary predicates for this option (conjunc-
tions). Consequently, an example goal could look like                        A result of this complex interaction is that the cross prod-
                                                                          uct of a set of worlds, games, and co-player policies creates
              g = ( 𝜙 𝑗1 ∧ 𝜙 𝑗2 ) ∨ ( 𝜙 𝑗2 ∧ 𝜙 𝑗3 ∧ 𝜙 𝑗4 )
                                                                          a set of tasks with challenges – optimal behaviours of the
                                                                          player – which is larger than the sum of the number of
                  | {z } |                   {z         }
                     option 1             option 2
                                                                          worlds, games, and co-player policies.
which, for some example predicates, could mean “Hold a
purple sphere (𝜙 𝑗1 ) while being near a yellow sphere (𝜙 𝑗2 ) or
be near a yellow sphere (𝜙 𝑗2 ) while seeing an opponent (𝜙 𝑗3 )
who is not holding the yellow sphere (𝜙 𝑗4 )”. This is a canonical
                                                                          3| Environment Properties
representation of Boolean formulas, the disjunctive normal
                                                                          The previous section introduced the XLand environment
form (DNF), which can express any Boolean formula (Davey
                                                                          space and its tasks’ construction from worlds, games, and
and Priestley, 2002). The corresponding reward function
                                                                          co-players. In this section we analytically and empirically
𝑟g (s) follows the transformation of disjunctions becoming
                                                                          explore some of the properties of this space, focusing on
sums, and conjunctions becoming products, i.e. for a goal
                                                                          world and game properties independently. In both cases we
g := 𝑘𝑖=1 [ 𝑛𝑗=1
      Ô     Ó 𝑖
                 𝜙𝑖 𝑗 ]:
                                                                          explain how these components give rise to the properties of
                     𝑛                       𝑘   𝑛𝑖
                                                                          vastness, diversity, and smoothness.
               𝑘          𝑖                 ©∑︁ Ö
     𝑟g (s) = max min 𝜙𝑖 𝑗 (s) = min ­                  𝜙𝑖 𝑗 (s) , 1® .
                                                                   ª
              𝑖=1     𝑗=1
                                            « 𝑖=1 𝑗=1              ¬      3.1| World Properties

   A simple example in our game space would be the game of                The worlds are high dimensional objects consisting of topol-
hide and seek. The two-player version of the game consists                ogy, object locations, and player locations. To highlight the
of two goals (gseek , ghide ) where the goal of one player con-           characteristics of worlds, we can describe a world in terms
sists of just one option of one predicate, gseek = 𝜙seek =                of the navigational challenges it poses due to the topology
see(me, opponent), and the goal of the co-player is                       and the objects.
ghide = 𝜙hide = not(see(opponent, me)).
                                                                             Our worlds are all grid-aligned, with varied dimensions
   This general construction of games allows us to repre-                 of each single tile, some of which (ramps) one can use to
sent a vast number of highly diverse games, ranging from                  navigate to a higher level. We consider two world represen-
simple games of finding an object to complex, strategically               tations: first, the height map, 𝜏 (w) : W → [0, 1] 𝑤×ℎ where
deep games. Importantly, the space of games is also smooth,               𝑤, ℎ are the width and height of the world respectively, and
allowing for gradual transition between games. These prop-                each element in 𝜏 (w) is the height of the top of the tile at
erties are explored in Section 3.2.                                       the location of the element. The second representation is a

## Page 6

Open-Ended Learning Leads to Generally Capable Agents




Figure 4 | Visualisation of the bounds of the number of possible
world topologies of shape ( 𝑛, 𝑛) as a function of a world size 𝑛. See
Section A.1.2 for details.


world topology graph, representing navigation paths.
Definition 3.1 (World topology graph). For a given world w,
we define a directed graph 𝐺w = (𝑉w , 𝐸w ) where each tile of a
world is represented as a vertex, and an edge exists between
two vertices 𝑣𝑖 and 𝑣 𝑗 if and only if it is possible for a player
to travel between the two neighbouring tiles in a straight line
(they are on the same level, the height of 𝑣 𝑗 is lower so the           Figure 5 | An empirical visualisation of the world space smoothness.
agent can fall to it, or 𝑣 𝑗 is an accessible ramp leading to a          We take a set of worlds of size (9,9) and then apply local mutations
higher level).                                                           up to 30 times. (Top) Each dot on the plot represents one pair
                                                                         of mutated worlds, with the x-axis showing the 𝐿2 distance in tile
   Given this graph, we can define various proxy measures                space, and the y-axis showing the Cauchy-Schwarz Divergence
                                                                         between distributions of reachability graph resistances 𝜌 (w) (left)
of navigational complexity by looking at the distribution of             and shortest path distances 𝜌sp (w) (right). The pink line represents
paths between every pair of vertices.                                    the empirical smoothness coefficient. The colour of each dot encodes
Definition 3.2 (Shortest paths distribution). For a given w              the number of mutations between the pair of worlds, from 1 (blue)
                                                                         to 30 (red). (Bottom) We linearly embed each of the worlds, trying
we define 𝜌sp (w) as a distribution of lengths of shortest paths         to find a linear projection where the entropy of the corresponding
between every pair of vertices in 𝐺w .                                   distribution (in colour) can be well described by a distance from
                                                                         the center of the projection. One can see how small changes in
Definition 3.3 (Resistance distances distribution). For a
                                                                         the world space (position) lead to small deviations of the entropy
given w we define 𝜌 (w) as a distribution of resistance dis-             (colour).
tances (Klein and Randić, 1993) between every pair of vertices
in 𝐺w , where a resistance distance between 𝑣𝑖 and 𝑣 𝑗 is given
by Γ𝑖𝑖 + Γ𝑗 𝑗 − Γ𝑖 𝑗 − Γ𝑗𝑖 for Γ = ( 𝐿 + 𝑤1·ℎ 1𝑤 ·ℎ×𝑤 ·ℎ ) † , 𝐿 being   To formalise this claim we take a set of 9 by 9 worlds, and
the Laplacian matrix of 𝐺w and † being the Moore-Penrose                 then apply local changes to each of them, in the form of
pseudoinverse (Penrose, 1955).                                           moving tiles around, changing floors, etc. Given this set of
                                                                         mutated worlds, we plot the relation between the change
3.1.1| World Vastness                                                    in the topography
                                                                                                  v
                                                                                                  u
Let us start by discussing the vastness of worlds by looking
                                                                                                  u 𝑤,ℎ
                                                                                                  t ∑︁
at how many topographies are possible in XLand. In prin-
                                                                                          0
                                                                                   kw − w k W :=        [ 𝜏 (w) 𝑖 𝑗 − 𝜏 (w 0 ) 𝑖 𝑗 ] 2
ciple, every combination of tiles could be utilised, creating                                              𝑖, 𝑗=1
𝑁 𝑤 ·ℎ · 𝑁tiles possibilities. However, as discussed previously,
  floors                                                                 and the Cauchy-Schwarz Divergence (Nielsen, 2012)
constraints on tile placements exist to ensure ramps con-
nect levels and there are accessible playable regions. Con-                      DCS ( 𝑝, 𝑞) := −H2 ( 𝑝) − H2 ( 𝑞) + 2H×        ( 𝑝, 𝑞)
sequently, it is reasonable to count the number of world                                            ∫                        ∫2
topologies where all ramps are properly connected, and that                                  := log    𝑝2 ( 𝑥 ) 𝑑𝑥 + log          𝑞2 ( 𝑥 ) 𝑑𝑥
have at least 50% of the world fully accessible (there exists                                          ∫
a way to go from every point to any other point within the                                     − 2 log     𝑝 ( 𝑥 ) 𝑞 ( 𝑥 ) 𝑑𝑥,
accessible area). We estimate a lower bound to this quantity
with Monte Carlo sampling, and present results in Figure 4               between the corresponding shortest paths distributions 𝜌sp
(see Section A.1.2 for details). For worlds of size 9 by 9 tiles,        and resistance distances distributions 𝜌. The top row of Fig-
(9,9), we have more that 1016 unique topologies (corrected               ure 5 shows that there is a visible linear bound in the change
for 8 possible symmetries) – a vast space of worlds.                     in the paths distributions, suggesting L-Lipschitzness.

3.1.2| World Smoothness                                                    To further confirm this claim, we take the same set of
                                                                         worlds and find a linear projection (Section A.1.3) that
We hypothesise that small changes in the world topography                embeds our worlds in a 2-dimensional space, with each point
lead to small changes in the overall navigational complexity.            coloured by its corresponding Renyi’s quadratic entropy

## Page 7

Open-Ended Learning Leads to Generally Capable Agents




Figure 6 | An example array of worlds from the XLand environment space.


                                                                      RL (Balduzzi et al., 2019; Shoham et al., 2007). To char-
                                                                      acterise the properties of games, we focus our analysis on
                                                                      three dimensions of games: the number of options, explo-
                                                                      ration difficulty, and their cooperative/competitive/balance
                                                                      aspects.
                                                                        The first property is the number of options in a given
                                                                      goal (and a game). Having multiple options for getting a
Figure 7 | The distributions of distances between two worlds, w
                                                                      reward in each timestep encourages players to be constantly
and w0 , with different number of local tile mutations between them   evaluating the environment state, assessing which option is
(colour). The distances are the navigational resistance (left) and    the more rewarding one.
topology distance (right). With only a few mutations the character-
istics of the world can change a lot.                                     To define the more complex game properties, recall that
                                                                      every goal is a Boolean expression over a set of 𝑑 predicates
                                                                      𝜙 𝑗 . Let us define 𝜙 : S → {0, 1} 𝑑 , a mapping that assigns
H2 of the distribution of paths over its navigation graph,            each simulation state s to a binary vector of 𝑑 predicate
Figure 5 (bottom). We can see that the world space appears            truth values. A goal is simply a mapping from 𝜙 (S) to
smooth.                                                               {0, 1}, labelling which predicate states are rewarding. We
                                                                      denote by 𝑁𝜙 := #{𝜙 (s) : s ∈ S} the size of the predicate
3.1.3| World Diversity                                                state space. We define a distance metric between two goals
                                                                      g𝑖 and g 𝑗 as
The world topology, jointly with object and player positions,
allow one to express arbitrary navigation challenges, includ-                                  #{𝜙 (s) : 𝑟g𝑖 (s) ≠ 𝑟g 𝑗 (s)}
                                                                            kg𝑖 − g 𝑗 k G :=                                    ∈ [0, 1] .
ing various types of mazes, but also complex maps with dif-                                                  𝑁𝜙
ficult to access regions, and occluded visibility similar to the
                                                                      This distance between two goals is the fraction of different
maps used in competitive first-person video games (Jader-
                                                                      predicate evaluations where one goals is rewarding, and the
berg et al., 2019), see Figure 6.
                                                                      other goal is not. Analogously, between two games
  To illustrate diversity, one can see that the Cauchy-                                            𝑛
Schwarz Divergence between resistance distances distri-                      kG𝑖 − G 𝑗 k𝔊 := 1𝑛
                                                                                                  ∑︁
                                                                                                        k(G𝑖 ) 𝑘 − (G 𝑗 ) 𝑘 k G ∈ [0, 1] .
butions 𝜌 as well as topology distances can be increased                                          𝑘=1
with relatively few local tile mutations (see Figure 7). This
confirms that, despite being a relatively smooth space, our           This leads to the following observation.
world space spans diverse worlds, which can be found with             Observation 3.1. (G , k · k G ) and (𝔊, k · k𝔊 ) are metric spaces.
local search methods (e.g. evolutionary algorithms).
                                                                      In particular we have
3.2| Game Properties                                                          g𝑖 ≡ g 𝑗 ⇐⇒ 𝑟g𝑖 = 𝑟g 𝑗 ⇐⇒ kg𝑖 − g 𝑗 k G = 0
Once multiple goals are combined to form a game, new com-                             G𝑖 ≡ G 𝑗 ⇐⇒ kG𝑖 − G 𝑗 k𝔊 = 0.
plexity emerges – the ways in which the objectives of players
interact, compete, and affect each other. This complex inter-           This allows us to define the next game property: explo-
action is central to the fields of Game Theory and multi-agent        ration difficulty.

## Page 8

Open-Ended Learning Leads to Generally Capable Agents



Definition 3.4. Exploration difficulty of a game is the fraction           With the above definition it is easy to note that when
of predicate states in which no player is being rewarded.                Ξ = {identity} then balance is equivalent to cooperativeness.
                                                                         Consequently, balance can be seen as a relaxation of the no-
                                         #{𝜙 (s) : ∀𝑘 𝑟g𝑘 (s) = 0}       tion of cooperation, under the assumption that some aspects
      𝜅 (G) = 𝜅 ((g1 , . . . , g𝑛 )) =
                                                    𝑁𝜙                   of game rules are equivalent (equally hard). For XLand we
                                                                         note that colours of objects should have negligible effect on
we will also call the unnormalised exploration difficulty the            the complexity of a task, meaning that satisfying a predi-
quantity                                                                 cate hold(me,yellow sphere) should be equally hard
                       𝜅 (G) := 𝑁𝜙 𝜅 (G) .
                       ˆ                                                 as hold(me,purple sphere). Consequently, we use Ξ to
                                                                         be the set of all bijective recolourings of objects in goals that
   One simple interpretation of this quantity is: assuming               are consistent across the entire goal.
each of the predicates is independent and equally probable
to be (dis-)satisfied at a given timestep, then 1 − 𝜅 (g) de-
                                                                         3.2.1| Game Vastness
scribes the probability of at least one player getting a reward.
Consequently, we will refer to goals as trivial if 𝜅 (g) ∈ {0, 1},       Let us denote the number of unique atomic predicates as
since these are goals where every policy is an optimal policy            𝑛𝑎 , the number of options a goal consists of as 𝑛𝑜 and the
(similarly we say a game is trivial from the perspective of              number of predicates in each option as 𝑛𝑐 . There are exactly
the main agent if 𝜅 (g1 ) ∈ {0, 1}).                                      𝑛 ·𝑛
                                                                         𝑛𝑎𝑐 𝑜 goals that differ in terms of their string representation,
                                                                         however many goals are equivalent such that
Proposition 3.1. For every goal g where 𝜅 (g) = 0 or 𝜅 (g) = 1
every policy is optimal.                                                                     g𝑖 ≡ g 𝑗 ⇐⇒ 𝑟g𝑖 = 𝑟g 𝑗 .

  Given exploration difficulty, we now define a new prop-                For example, the goal of seeing a purple sphere or not seeing
erty – the notion of cooperativeness – that will assign a                a purple sphere is equivalent to the goal of holding a yellow
number between 0 and 1 to each game, where a game of                     cube or not holding a yellow cube, both corresponding to
cooperativeness 1 is going to be one where all players always            𝑟 (s) = 1. Counting the exact number of unique 𝑟 functions
get rewards jointly, and cooperativeness 0 when they can                 that emerge from 𝑛𝑖 options each being a conjunction of 𝑛𝑐
never both get a reward at the same timestep.                            out of 𝑛𝑎 predicates is a hard combinatorial problem, but
                                                                         under the assumption that each atomic predicate (apart from
Definition 3.5. Cooperativeness is the fraction of predicate             their negations) is independently solvable we can provide a
states in which all the players are being rewarded compared              lower bound of the number of unique goals.
to the number of predicate states in which at least one of them
is.                                                                      Theorem 3.1. Under the assumption that each atomic predi-
                                                                         cate that does not involve negation is independently solvable,
                                             #{𝜙 (s) : ∀𝑘 𝑟g𝑘 (s) = 1}   the number of unique 𝑛-player games 𝑁𝔊 with respect to the
  coop(G) = coop((g1 , . . . , g𝑛 )) =
                                                   𝑁𝜙 − ˆ𝜅 (G)           reward functions they define satisfies:
                                                                                 "                          #𝑛           𝑛 · 𝑛𝑜
                                                                              1 1 Ö
                                                                                       𝑛𝑜 
  Symmetrically, competitiveness can be expressed as                                         𝑛𝑎 /2 − 𝑖 · 𝑛𝑐 𝑛𝑐
                                                                                                            2    ≤ 𝑁𝔊 ≤
                                                                                                                          𝑛𝑎
                                                                                                                                    .
comp(G) = 1−coop(G) or more explicitly with the following                     𝑛! 𝑛 𝑜 !            𝑛𝑐                      𝑛𝑐
                                                                                      𝑖=1
definition.
Definition 3.6. Competitiveness is the fraction of predicate                Figure 8 shows these bounds as functions of the number
states in which some but not all players are being rewarded              of options, atoms and conjunctions. As an example we see
compared to the number of predicate states in which at least             that with 3 options, each a conjunction of 3 predicates, using
one of them is.                                                          a set of 200 atomic predicates (the approximate number
                                                                         available in practice) gives us more than 1037 unique 2-
                             #{𝜙 (s) : max𝑘 𝑟g𝑘 (s) ≠ min𝑘 𝑟g𝑘 (s)}      player games (composed of more than 1018 goals) – a vast
comp((g1 , . . . , g𝑛 )) =
                                         𝑁𝜙 − ˆ 𝜅 (G)                    space of games.

   Finally, let us introduce the property of balance of a game.          3.2.2| Game Smoothness
In game design, the issue of one player of the game having
a constant advantage is a common one, referred to as an                  For our XLand task space to exhibit smoothness, the game
imbalance. Whilst fully symmetric, simultaneous moves                    space itself must be smooth: if we change our games by a
games are fully balanced by construction, it is a complex                small amount, the game properties of interest should only
problem to assess the degree of balance when the game                    change by a small amount. We show that the interesting
is not symmetric, i.e. when the goals of each player are                 properties of our games are L-Lipschitz functions.
different.                                                               Proposition 3.2. Exploration difficulty is a 1-Lipschitz func-
                                                                         tion, meaning that for any G𝑖 , G 𝑗 we have
Definition 3.7. Balance with respect to game transformations
Ξ ⊃ {identity} is the maximal cooperativeness of the game                               k 𝜅 (G𝑖 ) − 𝜅 (G 𝑗 )k ≤ kG𝑖 − G 𝑗 k𝔊 .
when goals are transformed with elements of Ξ:
                                                                         Theorem 3.2. coop((·, g 0 )) is a 1−  1 -Lipschitz function wrt.
                    bal(G) = max coop( 𝜉 (G)) .                                                              0
                                                                                                                 𝑘
                                                                         k · k G for any g such that 𝜅 ((g, g )) = 𝑘.
                                 𝜉 ∈Ξ

## Page 9

Open-Ended Learning Leads to Generally Capable Agents




Figure 8 | Bounds on the number of 2-player games provided by        Figure 9 | Empirical confirmation of game space smoothness with
Theorem 3.1 as functions of the number of options and atomic         respect to exploration difficulty (𝜅, left) and competitiveness (comp,
predicates. Our evaluation space (Section 4.2) spans approximately   right). We took a single game, then created 1000 similar games
200 atomic predicates and up to 3 options.                           by performing simple edits on one of its goals (g0 ) creating a new
                                                                     one (g00 )– removal of an option/relation, adding a new option/re-
                                                                     lation, substitution of a relation, etc. (Top) Each of these games
In a natural way the same is true for competitiveness.               corresponds to a point, with the x-axis being its distance from one
                                                                     randomly selected anchor game (G, G0 ) (with the exploration diffi-
                                            1 -Lipschitz function    culty reported in the title), and on the y-axis the difference in its
Observation 3.2. comp((·, g 0 )) is a 1−      𝑘                      comp or 𝜅 (colour corresponds symmetrically to 𝜅 on comp plot and
wrt. k · k G for any g such that 𝜅 ((g, g 0 )) = 𝑘.                  vice versa). The pink line is the upper bound from Proposition 3.2
                                                                     and Theorem 3.2. (Bottom) The matrix of pairwise distances be-
                                                                     tween these games is computed, and PCA used to embed them on
   Therefore, if we change one of the goals by a small amount,
                                                                     a plane, followed by representing comp and 𝜅 with a point colour.
we have an upper bound on the change in exploration dif-             In both cases one can see very smooth transitions.
ficulty, cooperativeness, and competitiveness of the whole
game.
   Figure 9 verifies these properties empirically by showing         Simple navigation task XLand games include simple chal-
the relation between the distance in game space compared             lenges such as a player being tasked with finding an object
to the change in competitiveness and exploration difficulty.         of interest and grabbing it. Tasks like this challenge naviga-
We also provide a 2D projection of sample games using PCA,           tional skills, perception, and basic manipulation.
showing that these two properties are visible, suggesting
they explain a lot of variance in game space. These examples
                                                                                    g1 := hold(me, yellow sphere)
show analytically and empirically the smoothness of game
space.                                                                              g2 := near(me, yellow pyramid)
                                                                                𝜅 (G) = 14   comp(G) = 32                7
                                                                                                                bal(G) = 15
3.2.3| Game Diversity

We have shown that the game space consists of vastly many
                                                                     Simple cooperation game Setting the goal of both play-
games, and that small changes in their definitions lead to
                                                                     ers to be identical gives a fully cooperative, balanced game,
small changes in properties of interest. One missing aspect
                                                                     which challenges a player’s ability to navigate and manipu-
is to show how diverse this game space is, that eventually,
                                                                     late objects, but also to synchronise and work together.
after taking many small steps, one can change a game into
a wildly different one.
                                                                          g1 := near(yellow pyramid, yellow sphere)
Theorem 3.3. For every two player game G such that ˆ  𝜅 (G) =
                                                                          g2 := near(yellow pyramid, yellow sphere)
𝑘 and a desired change in competitiveness 𝑚 ∈ (−comp(G) , 1−
comp(G)) such that 𝑘 | 𝑚 | ∈ ℕ there exists a G 0 such that            𝜅 (G) = 21    comp(G) = 0       bal(G) = 1
                                               𝑘 |𝑚 |
comp(G 0 ) = comp(G) + 𝑚 and kG − G 0 k𝔊 ≤ 2 .

  To see qualitatively the diversity of games, we present a          Hide and Seek A well known game of hiding and seeking,
few examples of games showcasing a range of challenges               that has been used in the past as a source of potentially
imposed on players.                                                  complex behaviours (Baker et al., 2020). This is an example

## Page 10

Open-Ended Learning Leads to Generally Capable Agents



of a simple, fully competitive, imbalanced game in XLand.               To train an agent 𝜋 in an episodic environment such as
                                                                     XLand, one generally aims to maximise the expected return
                 g1 := see(me, opponent)                             of the agent
                 g2 := not(see(opponent, me))
                                                                                          V𝜋 (P𝜋 ) := 𝔼P𝜋 (ℵ) [ 𝑅𝜋 (x)] .
               𝜅 (G) = 0   comp(G) = 1        bal(G) = 31
                                                                     where P𝜋 is an agent-specific distribution over tasks.
                                                                       A challenge in evaluating the performance of an agent in
Capture the Cube The competitive game of Capture the
                                                                     this massively multitask environment comes from the fact
Flag has been shown to be as a rich environment for agents
                                                                     that each task can be of completely different complexity.
to learn to interact with a complex 3d world, coordinate
                                                                     The optimal value
and compete (Jaderberg et al., 2019). Each player must get
the flag (for example represented as a cube) to their base                                    V∗ (x) := max V𝜋 (x)
floor to score reward. An example one-flag instantiation of                                                 𝜋

this game in XLand (with a supporting world) is                      of one task can be of a different order of magnitude than the
                                                                     optimal value of another task V∗ (x 0 ), i.e. V∗ (x)  V∗ (x 0 ) .
      g1 :=       on(black cube, blue floor)∧                        Consequently, simply averaging the agent’s value across
                  not(on(black cube, red floor))                     all tasks to form a single score will overemphasise tasks
      g2 :=       on(black cube, red floor)∧                         with large optimal values. Even if one was able to sensibly
                                                                     normalise value per-task, with a big enough set of tasks,
                  not(on(black cube, blue floor))
                                                                     averaging will remove relevant information regarding agent
                  1   comp(G) = 1      bal(G) = 1
    𝜅 (G) =       4                                                  failures. For example, averaging will not surface an agent’s
                                                                     failure modes on some tasks if these tasks do not occupy
                                                                     a big part of the task space (Balduzzi et al., 2018). This
XRPS A final example is that of XRPS games, inspired by              becomes an even bigger issue if there is no particular ground
the study of non-transitivites in games leading to strategic         truth test distribution of interest, but rather our goal is to
depth (Czarnecki et al., 2020; Vinyals et al., 2019). We             find a policy that is generally capable.
give each player three options to choose from, each one
being explicitly countered by exactly one other option. A               A Game Theoretic solution would be to focus on the in-
player can choose to pick up a yellow sphere, but it will get        fimum performance (the worst-case scenario (Nash et al.,
a reward if and only if an opponent is not holding a purple          1950)), since performance on this task will always lower
sphere; if it picks up a purple sphere the reward will be given      bound any expectation over a distribution defined over the
if and only if the opponent does not pick up a black sphere,         same set. Unfortunately, the infimum suffers from not pro-
and so on. With these cyclic rules, players are encouraged           viding any notion of progress or learning signal if there are
not only to navigate and perceive their environment, but             any tasks that are simply impossible or extremely hard.
also to be aware of opponent actions and strategies, and to
try to actively counter potential future behaviours, leading         4.1| Normalised Percentiles
to potentially complex, time-extended dynamics.
                                                                     In this work we seek to create generally capable agents in the
  brock :=
  g              hold(me,yellow sphere)∧                             whole XLand task space. General capability is not strictly
                 not(hold(opponent,yellow sphere))∧                  defined but has some desiderata:
                 not(hold(opponent,purple sphere))
                                                                       • Agents should catastrophically fail on as few tasks as
 bpaper :=
 g               hold(me,purple sphere)∧                                 possible.
                 not(hold(opponent,purple sphere))∧                    • Agents should be competent on as many tasks as possi-
                 not(hold(opponent,black sphere))                        ble.
                                                                       • Broad ability is preferred over narrow competency.
bscissors :=
g                hold(me,black sphere)∧
                 not(hold(opponent,black sphere))∧                   These desiderata cannot be encapsulated by a single number
                 not(hold(opponent,yellow sphere))                   describing an agent’s performance, as they do not define
     g1 :=       brock ∨ g
                 g       bpaper ∨ g
                                  bscissors                          a total order (Balduzzi et al., 2019). We move away from
                                                                     characterising agents purely by expected return, and in-
     g2 :=       grock ∨ b
                 b       gpaper ∨ b
                                  gscissors                          stead consider the distribution of returns over a countable
   𝜅 (G) =       1    comp(G) = 1     bal(G) = 1                     task space. However, for large task spaces this is a very
                 4
                                                                     high-dimensional object. In addition, due to the drastically
                                                                     different return scales of tasks, returns cannot be compared
4| Goal and Metric                                                   and one needs knowledge of each individual task to interpret
                                                                     the significance of reward. Naturally, one could normalise
In Section 2 we introduced the XLand environment and                 the return per task by the return of the optimal policy on
explored some of the properties of this space in Section 3           each specific task. However, in practice:
such as the vastness, diversity, and smoothness across tasks.            V𝜋 (x) is interpreted as an expectation over the Dirac delta distribution
We now turn our attention to training an agent on XLand.             around x.

## Page 11

Open-Ended Learning Leads to Generally Capable Agents




Figure 10 | The process of computing normalised percentiles. Tasks vary significantly in terms of their complexity, some have much higher
values of optimal policies than others. We normalise the performance of the agent by an estimate of an optimal policy score – using the
Nash equilibrium of trained agents – providing a normalised score, which after ordering creates a normalised percentile curve. This can be
iteratively updated as new trained agents are created.


  • an optimal policy is not known a priori,                                where P𝑘 is the 𝑘th percentile and both min and max op-
  • we want to use these normalisers over the entire en-                    erations over policies operate over convex combinations of
    vironment space, which means that we need to know                       policies from a corresponding population 𝚷𝑡 . Figure 10 illus-
    a single optimal policy for the entire space, and then                  trates this process. Each agent’s performance is described as
    normalise by its score on each task.                                    51 numbers between 0 and 1, with each number being the
                                                                            normalised score at each integer percentile in the range of
In order to address these issues we follow two practical                    0 to 50 (inclusive), which forms a non-decreasing sequence
simplifications.
                                                                                               perc( 𝜋) [ 𝑘 + 1] ≥ perc( 𝜋) [ 𝑘] .
  First, to address the need of having one optimal policy for
the entire space, we compute the normalisation factor for
each game independently, and then combine them into a                          One can read out various human interpretable quantities
global normaliser.                                                          from this representation, e.g. perf ( 𝜋) [0] is the infimum –
                                                                            the normalised score an agent obtains on the hardest game;
   Second, even with the above simplification we do not have                perf ( 𝜋) [50] is the median normalised performance; the
access to an optimal policy per game. However, we can take                  smallest 𝑘 such that perf ( 𝜋) [ 𝑘] > 0 informs us that an agent
ideas from multi-agent training algorithms that eventually                  scores any reward in at least (100 − 𝑘)% of games (and thus
converge to a Nash equilibrium (Heinrich and Silver, 2016;                  provides a notion of coverage/participation).
Marris et al., 2021; McMahan et al., 2003). We iteratively
build a set of agents that are capable of solving a specific                  We say an agent 𝜋 is better than agent 𝜋 0 if and only if it
goal, and use the best mixture (Nash equilibrium) of them                   achieves at least as good a score for every percentile, and
as a normalising constant. As training progresses and our                   on at least one percentile it achieves a strictly better score,
agents become better at satisfying the goal, they will beat                 formally:
the existing Nash equilibrium and improve the normalising
                                                                                 𝜋 𝚷𝑡 𝜋 0 ⇐⇒ ∀𝑘 perc( 𝜋 | 𝚷𝑡 ) [ 𝑘] ≥ perc( 𝜋 0 | 𝚷𝑡 ) [ 𝑘]
constant. This dynamic provides us with an iterative notion
of improvement for a multi-task environment, rather than                         𝜋 𝚷𝑡 𝜋 0 ⇐⇒ ∃𝑘 perc( 𝜋 | 𝚷𝑡 ) [ 𝑘] > perc( 𝜋 0 | 𝚷𝑡 ) [ 𝑘]
a fixed numerical quantity to describe progress. It is akin                                           ∧ 𝜋 𝚷𝑡 𝜋 0 .
to theoretical results showing that in multi-agent problems
it is impossible to have a fixed objective, because finding                    Let us refer to our desiderata – if agent 𝜋 fails catastroph-
better agents and improving the quality of evaluation are                   ically (never achieves any reward) on fewer tasks than 𝜋 0
the same problem (Garnelo et al., 2021). These normalisers                  then it will have non-zero values on a larger number of
give us a normalised score per task.                                        percentiles, and thus captured in our notion of being better.
  Finally, to mitigate the problem of having a high-                        Conversely, if catastrophic failures are more common, then
dimensional normalised score distribution, we characterise                  𝜋 will not be considered better (it can be non-comparable or
the distribution in terms of the percentiles of normalised                  worse). The notion of competency refers to the fraction of
score, up to a maximum of the 50th percentile (median                       the score obtained by the Nash equilibrium over known poli-
normalised score):                                                          cies, and thus similarly by being competent on more tasks,
                                                                            𝜋 will increase its values on smaller percentiles. Finally, a
 perf ( 𝜋 |g, 𝚷𝑡 ) := min 𝔼w [ 𝑅𝜋 (w, (g, g2 , ...g𝑛 ) , ( 𝜋2 , ...𝜋𝑛 ))]   narrow competency will be visible in low scores over low
                     ( 𝜋 𝑗 ,g 𝑗 )
                                                                            percentiles, and despite high scores being obtained on high
  norm(g| 𝚷𝑡 ) := max perf ( 𝜋 |g, 𝚷𝑡 ) = NashValue(g| 𝚷𝑡 )                 percentiles – such an agent will not be considered better. In
                        𝜋
                                                                            addition, cutting our percentiles at 50 means that an agent
 d ( 𝜋 |g, 𝚷𝑡 ) := perf ( 𝜋 |g, 𝚷𝑡 ) ∈ [0, 1]
 perf
                        norm(g| 𝚷𝑡 )                                        that is an expert on less than half of the games, but does

perc( 𝜋 | 𝚷𝑡 ) [ 𝑘] := P𝑘 ( perf
                            d ( 𝜋 |g, 𝚷𝑡 )) , for 𝑘 ∈ {0, . . . 50}            𝑅𝛼𝜋+(1−𝛼) 𝜋0 (x) := 𝛼𝑅𝜋 (x) + (1 − 𝛼) 𝑅𝜋0 (x)

## Page 12

Open-Ended Learning Leads to Generally Capable Agents



not score any points on remaining ones, will be considered        Evaluation games In the game space, we look to create
worse than an agent of broader ability.                           a set of evaluation games that span a large range of com-
                                                                  plexity and expressivity, but are still logically simple enough
 To summarise, we propose to use the following tools to
                                                                  for quick human understanding. Therefore, representing
measure and drive progress of general capabilities of agents:
                                                                  the goals of the game in their disjunctive normal form, we
                                                                  restrict the evaluation games to have at most three options
  • to normalise performance by the estimated highest ob-         per goal, with each option composed of at most three predi-
    tainable score,                                               cates, and a maximum of six unique predicates used across
  • to iteratively improve the estimate of the highest ob-        all goals. Only two- and three-player games are considered
    tainable score,                                               in the evaluation set. Additionally, we ensure the evalua-
  • to evaluate agents across normalised score percentiles,       tion set of games spans the range of competitiveness and
    creating a multi-dimensional performance descriptor,          balance (defined in Section 3) – we create discrete buck-
  • to require Pareto dominance over said descriptor to           ets in competitiveness-balance space, with some buckets
    guarantee improvements with respect to our desider-           corresponding to the extreme values of these measures.
    ata.                                                          Evaluation games are sampled such that there is an equal
                                                                  number of games per competitiveness-balance bucket, and
                                                                  per competitiveness-balance bucket an equal number of
                                                                  games across the different number of options and predi-
4.2| Evaluation Task Set                                          cates in the game. We also remove trivial games (i.e. where
The normalised percentile metric described in the previous        𝜅 (g1 ) ∈ {0, 1}). The result is an evaluation set of games
section provides a way to compare agents and drive learning       which is uniform across balance buckets, competitiveness
with a lens towards general capability. However, this met-        buckets, number of options, and number of predicates.
ric is still evaluated with respect to a distribution of tasks
Pℵ . The XLand task space as defined in Section 2 is pro-
                                                                  Evaluation co-players Each evaluation task must include
hibitively large, and as such we need to create a manageable
                                                                  policies to act as the co-players of the task, leaving a sin-
evaluation task set against which to assess agents’ general
                                                                  gle player slot available for evaluation of an agent in the
capability.
                                                                  task. For the purposes of this work, we use a collection of
   Given a budget number of evaluation tasks (e.g. on the         pretrained agents. These include a noop agent that always
order of thousands), arbitrarily sampling tasks from ℵ could      emits the noop action (corresponding to not moving) and a
risk critically underrepresenting the vastness and diversity      random agent that emits an action uniformly sampled from
of the underlying task space, with aliasing also hiding the       the whole action space. In addition, we use agents trained
smoothness property. As such, we define an evaluation task        on simpler incarnations of the evaluation space, as well as
space that samples tasks spanning a smaller but representa-       sub-spaces of evaluation space (e.g. an agent trained only
tive subspace of XLand tasks, and skew sampling to ensure         on single predicate games). These agents were generated
uniform coverage of interesting world and game features.          during earlier phases of the research project.
Finally, we combine these evaluation worlds and games with
                                                                     We combine the evaluation worlds, games, and co-players
pretrained evaluation policies to give us an evaluation task
                                                                  to get test and validation sets. We first generate the test set
set.
                                                                  of evaluation tasks. Next the validation set of evaluation
                                                                  tasks is generated in an identical manner, however explicitly
                                                                  holding out all games and worlds within a certain distance
Evaluation worlds For evaluation, we want a set of worlds         from the test set (Section A.3) and likewise holding out all
that expose agents to a range of topological challenges. We       test set co-players except for the trivially generated noop
use a world-agent co-evolution process (Section A.1.1, Fig-       and random policies. In addition, all hand-authored tasks
ure 33), saving the training distribution of worlds created at    (Section 4.3) are held out from all evaluation task sets. The
each point in training of this process. This gives a collection   test task set consists 1678 world-game pairs played with
of worlds where the earlier-created worlds are generally          all 7 co-players for a total of 11746 tasks. The validation
topologically simpler than those created later in training.       task set consists of 2900 world-game pairs played with a
Uniformly sampling this collection of worlds with respect to      growing number of co-players: noop, random and an extra
the creation time gives a set of worlds spanning the range        player per previous generation of training.
of topological complexity (as defined by an agent learning
to find an object). We also randomly apply reflections and        4.3| Hand-authored Task Set
resampling of object positions to this set of worlds. Finally,
we add additional Wave Function Collapse (Gumin, 2016)            The evaluation set of tasks described previously covers a
generated worlds, biased towards specific topological ele-        diverse subspace of XLand, however the automatic gener-
ments that we observe rarely: ones containing single central      ation of these tasks can make interpretation of successful
islands and door-like bottlenecks separating play areas. The      policies difficult – it can be hard to know what challenges
gadget of each player is uniformly sampled and the colour         an individual task poses. We created a hand-authored set of
ordering of each player randomly permuted. Exactly 12             tasks which act as interpretable evaluation tasks. In addition,
objects are placed into each evaluation world, one of each        many of these hand-authored evaluation tasks are out-of-
colour-shape combination.                                         distribution or represent challenges that are extremely rare

## Page 13

Open-Ended Learning Leads to Generally Capable Agents




Figure 11 | Five examples of some of the 42 tasks in the hand-authored evaluation task set. A full list of hand-authored evaluation tasks is
given in Table 8.


to be seen in a sample from the evaluation set, and thus                use a neural network to parameterise the policy, and train
further test ability of an agent to generalise. Examples of             this network using the V-MPO RL algorithm (Song et al.,
the 42 tasks in the hand-authored task set can be found                 2020). Similarly to the the original V-MPO implementation,
in Figure 11 (full list is provided in Table 7), and include            we use single-task PopArt normalisation of the value func-
well known tasks such as Capture the Flag, Hide and Seek,               tion (Hessel et al., 2019; van Hasselt et al., 2016). At each
and King of the Hill which have been projected into XLand               weight update, the network parameterising 𝜋 is updated in
space. Other examples include physical challenges such as               the direction to maximise the expected discounted return
Stop Rolling and Tool Use. The hand-authored task set is also           on the instantaneous task distribution V𝜋 (P𝜋 ).
held out from all training.
                                                                           The per-timestep observation o𝑡 the neural network takes
                                                                        as input consists of an RGB image from the agent player’s
                                                                        point-of-view oRGB   , proprioception values corresponding to
5| Learning Process                                                                     𝑡
                                                                        the forces relating to the agent’s player holding an object
                                                                          prio
We now turn our attention to the learning process. We seek              o𝑡 , as well as the goal g of the agent’s player in the task
agents that are generally capable in the XLand space. As one            x. A recurrent neural network processes this information to
of the proxies to this goal, we want agents that can zero-shot          produce a value prediction v𝑡 and policy 𝜋𝑡 , from which a
generalise to tasks from the test set, and use normalised               single action a𝑡 is sampled.
percentiles computed on the test set as the performance
metric to encapsulate this.
                                                                        Goal attention network The recurrent neural network
Our training process consists of three main components:                 incorporates an architecture that is tailored towards the
                                                                        structure of V∗ the value of an optimal policy for a given
 1. Deep RL to update the neural network of a single agent.             task. For simplicity let us write
    Deep RL optimises an agent to maximise expected re-
    turn across a distribution of training tasks given.                                       V∗ (g) := max V𝜋 (g)
                                                                                                           𝜋
 2. Dynamic task generation with population based train-
    ing to provide the distribution of training tasks for a pop-        to denote the value of the optimal policy when we hold the
    ulation of agents. The task distributions are changed               world, other goals, and co-players fixed.
    throughout training and are themselves optimised to
                                                                        Theorem 5.1 (Value Consistency). For a goal g                    :=
    improve the population’s normalised percentiles on the              Ô 𝑘 Ó𝑛𝑜
                                                                             [ 𝑐=1 𝜙𝑜𝑐 ] we have
    validation set.                                                      𝑜=1
 3. Generational training of populations of agents to chain                              V∗ (g𝑙 ) ≤ V∗ (g) ≤ V∗ (g𝑢 )
    together multiple learning processes with different ob-
    jectives. Agents are trained with different learning                           Ô −1 hÓ𝑛𝑜                   Ô𝑘 hÓ𝑛0𝑜
                                                                                                     i                        i
                                                                        for g𝑙 := 𝑜𝑘=1          𝜙      , g  :=            𝜙     where
    objectives per generation, with each subsequent pop-                                   𝑐=1    𝑜𝑐      𝑢     𝑜=1   𝑐=1  𝑜𝑐

    ulation bootstrapping behaviour off the previous gen-               𝑛𝑜0 ≥ 𝑛𝑜 .
    eration of agents, to improve validation normalised
    percentiles with each subsequent generation.                           This property says that for each game we can easily con-
                                                                        struct another game providing an upper or lower bound of
We will now describe these three components in more detail.             the optimal value, by either selecting a subset of options or a
                                                                        superset of conjunctions. Therefore, with g := g b1 ∨ · · · ∨ g
                                                                                                                                      b𝑛𝑜
                                                                        we have
5.1| Deep Reinforcement Learning                                                                       𝑛𝑜
                                                                                            V∗ (g) ≥ max V∗ (bg𝑖 ) .
                                                                                                         𝑖=1
An agent playing on an XLand task x takes in high-
dimensional observations o𝑡 at each timestep, and produce               By putting g
                                                                                   b0 := g we can consequently say that
a policy from which actions are sampled a𝑡 ∼ 𝜋𝑡 , allowing                                               𝑛𝑜
the agent to maximise the collected reward on the task. We                                    V∗ (g) = max V∗ (b
                                                                                                               g𝑖 ) ,
                                                                                                         𝑖=0

## Page 14

Open-Ended Learning Leads to Generally Capable Agents




Figure 12 | A schematic of the neural network used to parameterise the agent’s policy. The input observations o𝑡 consist of RGB images
and the proprioception, and the agent also receives its goal g. The agent processes the observations through the torso and a recurrent core
to produce h𝑡 , which is used for the predicate predictor, producing p𝑡 . The recurrent core output, the predicate predictor output, and the
goal is passed to the GOAT module. The GOAT module (see Section 5.1) attends to a specific part of the recurrent representation based on
the current goal of the agent, and performs logical analysis of the goal using value consistency (see Theorem 5.1). The goal embedding and
predicate predictor architectures are provided in Figure 38. Modules with the same names share weights (i.e. each value head, as well as
each GOAT unit).


the optimal value for g is the maximum of values of the                   loss (i.e. only shaping the internal representations, without
subgames consisting of each of the options g
                                           b𝑖 and the full                explicitly affecting the policy (Jaderberg et al., 2017b)). The
goal g itself.                                                            goal attention (GOAT) module then follows:
     We encode this property explicitly in the neural network                                           ∑︁                               
                                                                                                                                             [𝑖 ]
                                                                                   GOAT(h𝑡 , p𝑡 , g) :=        v [ 𝑖 ] , {b
                                                                                                            𝛼 (b          v [ 𝑗 ] } 𝑜𝑗=0 ) bh𝑡
architecture. At each timestamp, the agent produces an
internal hidden state embedding using the history of its
                                                                                                              𝑖
                                                                                                  [𝑖 ]            [𝑖 ]
observations but no knowledge of the goal. Separately, the                                      v
                                                                                                b𝑡       := 𝑓V (b
                                                                                                                h𝑡 )       ∀𝑜𝑖=0
goal is embedded and used as a query for an attention mech-                                     b [ 𝑖 ] := GOAT
                                                                                                h              unit (h𝑡 , p𝑡 , g
                                                                                                                               b𝑖 )       ∀𝑜𝑖=0
anism that produces a goal-attention hidden state h       b [0] . In                              𝑡
                                                                                GOATunit (h, p, g) := att(h, [p; 𝑓 G (g)]) ,
                                                            𝑡
parallel, the agent produces analogous embeddings for each
             [𝑖 ]
option b   h𝑡 , and estimates the current value of each v     b𝑡[ 𝑖 ] .
                                                                          where att(·, ·) is an attention module (Bahdanau et al.,
This asks the agent to predict what would be its expected                 2015), È·É denotes the stop gradient operation, mean-
return if it was to focus on option 𝑖 until the end of the episode,       ing ∇𝑥 È𝑥 É = 0, and 𝛼 ( 𝑎, 𝐴) is a weighting scheme, e.g.:
b𝑡[ 𝑖 ] . With the attention mechanism, the agent switches its
v                                                                         𝛼argmax ( 𝑎, 𝐴) = 1 ⇐⇒ 𝑎 = max{ 𝐴 }, or 𝛼softmax,Z ( 𝑎, 𝐴) :=
hidden state to another option’s hidden state if and only if              Í exp( 𝑎/𝑍 ) .
the value of said option was higher than its current estimate              𝑏∈ 𝐴 exp( 𝑏/𝑍 )

of the value of the whole goal. This way the agent is inter-                 Given this parameterisation, we add corresponding con-
nally encouraged to be consistent with the Value consistency              sistency losses:
property of the game space.
                                                                                                                                    2
                                                                                                     [0] 2
                                                                                                         
   More specifically, h𝑡 is the hidden state of an                               𝑡V := Èb
                                                                                         v𝑡 É − v
                                                                                                b𝑡                𝑡h :=          b [0] ,
                                                                                                                             b𝑡 − h
                                                                                                                             h        𝑡
LSTM (Hochreiter and Schmidhuber, 1997) that takes as
input the processed pixel and proprioception observations.                where bh𝑡 := GOAT(h𝑡 , p𝑡 , g), v
                                                                                                          b𝑡 := 𝑓V (b
                                                                                                                    h𝑡 ), and 𝑓𝔊 is the goal
We attach an atomic predicate state predictor to the output               embedding function (see Figure 38). These losses encour-
of the LSTM: this predictor is a simple multi-task binary clas-           age the value predicted for the full goal g to not be smaller
sifier, outputting p𝑡 which predicts the dimensions of 𝜙 (s𝑡 )            than the value of any of the options g    b𝑖 . A schematic view
relevant for g, and is trained as an auxiliary classification             of this process is provided in Figure 12 with the details of

## Page 15

Open-Ended Learning Leads to Generally Capable Agents



the goal embedding 𝑓 G and atomic predicate predictions             which the control policy is sufficient to achieve a satisfac-
provided in Figure 38. Note, that these are all internal value      tory score (criterion 3), based on the agent’s current be-
functions predictions that do not use any privileged informa-       haviour at each point in training. All the above parameters
tion. We observed that faster learning can be achieved if the       m = { 𝑚> , 𝑚s , 𝑚cont , 𝑚>cont , 𝑚solved } form agent-specific hy-
value function v used for RL itself does get access to extra        perparameters that define P𝜋 (ℵ). We estimate the criteria
information (Vinyals et al., 2019) in the form of the reward        using Monte Carlo with 10 episode samples for each policy
from the last step 𝑟𝑡−1 . We add a simple L2 loss to align          involved.
these two value heads in a co-distillation manner (Zhang
                                                                       For example, a control policy return threshold 𝑚cont = 5
et al., 2018):
                                                                    would disallow any training tasks where a control policy is
                    align := kv𝑡 − b
                                    v𝑡 k 2 .
                                                                    able to get a return of at least 5 (the reward is on a scale
We do not stop gradients through v meaning that the privi-          of 0 to 900). When using a uniform-random policy over
leged information value head v is penalised for expressing          actions as the control policy, this could be used to ensure
quantities that the internal v
                             b cannot model as well.                the training task distribution doesn’t contain tasks that are
                                                                    very easy to get reward. The combination, for example, of
5.2| Dynamic Task Generation                                        𝑚> = 2 and 𝑚>cont = 0.9 would only allow training tasks
                                                                    where the agent achieves a return in all ten episode samples
Due to the vastness of task space, for any given agent, many        of at least 2 reward more than the return achieved by the
tasks will either be too easy or too hard to generate good          control policy – this could ensure that the agent only trains
training signal. To tackle this, we allow the train task dis-       on tasks where its behaviour is already better than that of
tribution to change throughout the learning process in re-          the control policy. As a final example, the combination of
sponse to the policy of the agent itself. The agent’s neural        𝑚s = 450 and 𝑚solved = 0.1 would disallow training on
network is trained with RL on the instantaneous training            any task where the agent is able to achieve more than 450
task distribution P𝜋 (ℵ).                                           reward on any of its episode samples – this could filter out
                                                                    tasks where the agent is already performing well.
  We operationalise P𝜋 (ℵ) by using a filtering of a proposal
distribution using a simple set of tests evaluating tasks use-         Whilst this filtering mechanism provides a way to supply
fulness for the current stage of learning.                          the agent with a dynamic training task distribution, the
                                                                    filtering criterion itself may benefit from being dynamic.
   Proposal train tasks are generated in a similar manner to
                                                                    What is considered too-hard or too-easy at the beginning of
the evaluation validation task set: worlds, games, and co-
                                                                    training may encourage early learning, but cause saturation
players are generated as described in Section 4.2 ensuring no
                                                                    or stalling of learning later in training. Due to the vastness
collisions with the validation and test sets (Section A.3). We
                                                                    of the XLand task space we seek learning processes that
establish a task’s usefulness by comparing the performance
                                                                    do not saturate, but rather dynamically shift to ensure the
of the agent to the performance of a control policy 𝜋cont .
                                                                    agent never stops learning.
   The intuition of using a control policy is that the agent will
                                                                       To address this, we incorporate population based training
only train on a task if the agent’s returns are significantly
                                                                    (PBT) (Jaderberg et al., 2017a) which provides a mechanism
better than those of the control policy. This guarantees that
                                                                    to dynamically change hyperparameters of the learning pro-
the agent is performing meaningful actions in the task that
                                                                    cess (Jaderberg et al., 2019). Rather than training a single
affect the return. In practice, we set the control policy to
                                                                    agent, we train a population of agents, each agent train-
be a uniform random action policy. However, an interesting
                                                                    ing on its own task distribution P𝜋𝑘 (ℵ) that is controlled
alternative would be to set the policy to be the agent’s past
                                                                    by its own hyperparameters m𝑘 . Additionally, the learning
policy – this would let us determine whether the agent’s
                                                                    rate and V-MPO hyperparameter 𝜖𝛼 are added to the set of
policy has recently improved or worsened on this task.
                                                                    hyperparameters modified by PBT.
   A proposal task is accepted (used for training) if and only
                                                                       PBT requires a fitness function to compare two agents and
if the following three criteria are met:
                                                                    propagate the preferred agent. We use the normalised per-
                                                                    centiles on the validation set. Periodically during training,
 1. The agent has a low probability of scoring high on a
                                                                    agents are compared, and only if an agent Pareto domi-
    given task
                                                                    nates another agent in normalised score across percentiles
                    Pr[ 𝑅𝜋 (x) > 𝑚𝑠 ] < 𝑚solved .                   it undergoes evolution – the dominant agent’s weights are
                                                                    copied, its instantaneous task distribution copied, and the
 2. The agent has a high probability of performing better           hyperparameters copied and mutated, taking the place in
    than the control policy                                         training of the non-dominant agent. More details can be
                                                                    found in Section A.7.
              Pr[ 𝑅𝜋 (x) > 𝑅𝜋cont (x) + 𝑚> ] > 𝑚>cont .
                                                                      This process constantly modifies the dynamic task gen-
 3. The control policy is not performing well                       eration process and agent population to drive iterative im-
                         V𝜋cont (x) < 𝑚cont .                       provement in normalised percentiles.

   At a high level, the filtering of proposal tasks gives a
mechanism for removing tasks that are too-easy (crite-
rion 1), tasks that are too-hard (criterion 2), and tasks in

## Page 16

Open-Ended Learning Leads to Generally Capable Agents



5.3| Generational training                                        drastically improves exploration. The agent is encouraged
                                                                  to interact with the world and to change its reward state,
With this combination of deep RL and dynamic task distri-         after which it must change the state back again, and so
butions we hope to provide a training process to continually      on. In comparison, when optimising the discounted sum of
improve agents in terms of their normalised percentiles as        environment reward, changing the environment yields the
measured on the validation task set. However, in practice,        risk of changing the (unobserved) environment reward from
the limitations of RL and neural network training dynamics        1 to 0 which discourages the agent from interacting with
still pose a challenge in training agents on the XLand task       the environment. As a result, agents that optimise with self
space from scratch.                                               reward-play achieve significantly higher participation in the
   It has been observed that higher performance and faster        same amount of training time (see Section 6.2.2). However,
training can be achieved in deep RL by first training an          by construction, self reward-play does not optimise agents to
agent, then subsequently training a new agent on the iden-        be competent (i.e. whilst the smallest non-zero normalised
tical task whilst performing policy distillation from the         score percentile is minimised, the normalised percentiles
first agent (Czarnecki et al., 2019; Furlanello et al., 2018;     remain low). We discuss in detail how self reward-play is
Schmitt et al., 2018). We employ this technique multiple          leveraged in Section 6.2.
times on populations of agents: a population of agents is
trained, then a new generation of agents is trained distilling
from the best agent of the previous generation’s population,      Iterative normalised percentiles As discussed in Sec-
with this process repeated multiple times. Each genera-           tion 4.2, the test set contains a fixed set of co-player policies
tion bootstraps its behaviour from the previous generation.       (used also to evaluate against). However, the validation
Furthermore, these previous generations also give us an           set does not contain these, but only the trivially generated
opportunity to increase our pool of co-player policies and        noop-action and random-action policies. For evaluation, co-
increase the diversity of our training experience, similarly to   player policies are required to play validation tasks with,
the AlphaStar league (Vinyals et al., 2019). At each genera-      and the normaliser score used by the normalised percentile
tion, our training procedure includes the best player from        metric also uses this fixed set of co-player policies. The gen-
each previous generation in this pool of players.                 erational training process allows us to start only with the
                                                                  trivially generated noop-action and random-action policies
   A final advantage of generational training of populations      and to iteratively refine the validation normalised percentiles
is that the learning objectives and agent architecture can        metric: each generation creates agents which are added to
vary generation-to-generation. We take advantage of this by       the validation set and used to update the normalised per-
using self reward-play: an RL objective which encourages          centile metric, with the next generation incorporating the
exploration. In our training methodology, self reward-play is     previous generation’s policies in its training, with this pro-
utilised for the first few generations followed by the regular    cess repeating, iteratively refining the normalised percentile
RL objective in the later generations.                            metric and expanding the set of co-player policies. This
                                                                  means that the normalised percentiles metric on the vali-
                                                                  dation set used to guide training changes each generation
Self reward-play One of the central desires of a generally        as more policies are added to the validation co-player set.
capable agent is that the agent should catastrophically fail      Note that for all results reported in Section 6, we report the
on as few tasks as possible. To target this objective we          normalised percentiles on the test set which is fixed, with
seek agents that minimise the smallest non-zero normalised        the same fixed set of co-player policies, for all generations.
percentile – to obtain at least one timestep of reward in
as many tasks as possible, the problem of exploration. We
                                                                  5.4| Combined Learning Process
define participation as the percentage of tasks the agent
obtains a non-zero reward in.                                     These three components of the training process – deep re-
   To aid learning participation, we present challenges to        inforcement learning, dynamic task generation, and gener-
the agent that it is capable of satisfying by asking the agent    ational training – are combined to create a single learning
to revert a changes in the environment that the agent it-         process. The three pieces are hierarchically related. On the
self previously created. Self reward-play rewards the agent       smallest wall-clock timescale (seconds), deep RL provides
for satisfying a goal g, and after succeeding the agent is        weight updates for the agents’ neural networks, iteratively
rewarded for fulfilling not (g) without resetting the environ-    improving their performance on their task distributions. On
ment, with this flip in goal repeating after each satisfaction.   a larger timescale (hours), dynamic task generation and
This can be seen as an agent playing in a self-play compet-       population based training modulate the agents’ task distribu-
itive manner against itself, where one player must satisfy        tions to iteratively improve the Pareto front of validation nor-
g and the other player must satisfy not (g), however the          malised percentile scores. Finally, on the largest timescale
players act sequentially, and are played by the same agent.       (days), generational training iteratively improves popula-
                                                                  tion performance by bootstrapping off previous generations,
                                                        srp
    In practice, we implement this by using the reward 𝑟𝑡 :=      whilst also iteratively updating the validation normalised
                                                  srp
| 𝑟𝑡 − 𝑟𝑡−1 | and setting the discount 𝛾𝑡 = 0 if 𝑟𝑡 > 0 (which    percentile metric itself.
rewards the agent for minimising the time until the next
                                                                     From the opposite perspective, the overall system con-
goal flip).
                                                                  tinuously creates generations of agents seeking to improve
  Empirically, we find that optimising for self reward-play       the validation normalised percentile metric – to gradually

## Page 17

Open-Ended Learning Leads to Generally Capable Agents




Figure 13 | The combined learning process. (Top) Generations of agents are trained, composed of populations of agents where the
best performing agents become distillation teachers of the next generation as well as co-players to train against. (Middle) Inside each
population, agents are trained with dynamic task generation that continuously adapts the distribution of training tasks P𝜋𝑘 (ℵ) for each
agent 𝜋𝑘 , and population based training (PBT) modulates the generation process by trying to Pareto dominate other agents with respect
to the normalised percentiles metric. (Bottom) Each agent trains with deep reinforcement learning and consists of a neural network
producing the policy 𝜋 and value function v.

## Page 18

Open-Ended Learning Leads to Generally Capable Agents




Figure 14 | Generations of performance as measured on the held out test task set. The first two generations focus on the maximisation of
participation using the self reward-play RL objective (Section 5.3). In between generations, the best agent wrt. the objective is selected and
used as a teacher and additional co-player to play against in further generations. Generations 3-5 focus on the improvement of normalised
percentiles, and use the raw reward for the RL algorithm. The dashed line in each plot corresponds to the performance of the teacher
from the previous generation. The co-players are the set of policies that populate the co-players in these multiplayer tasks, with this set
initialised to just the trivially created noop-action and random-action agents (white and grey circles).

## Page 19

Open-Ended Learning Leads to Generally Capable Agents




Figure 15 | (Top) On the left we see the learning surface, showing the progress of a generation 5 agent through time with respect to each
of the normalised percentiles. The surface shows the normalised score (height) for each percentile (depth) through training (x-axis).
Therefore, the flat bottom of the surface (zero height) is the part of the space where the agent is not participating. On the right, we see an
orthogonal projection onto the surface at the end of training. (Bottom) We highlight the performance on 6 hand-authored tasks at three
points in training, showing how improvements in the normalised percentiles correspond to improvement in these hand-authored tasks.


improve the coverage and competence on tasks. In order to               we analyse the zero-shot generalisation performance of the
do so, a generation’s population is changing the distribution           trained agent across the test set. Section 6.4 delves into
of training tasks for each agent such that the agents keep im-          some emergent agent behaviour that is observed on hand-
proving the Pareto front of validation normalised percentile            authored probe tasks. Moving beyond zero-shot behaviour,
scores. The agents themselves are updating their neural                 in Section 6.5 we show the results of finetuning the trained
network weights with reinforcement learning based on the                agents for wider transfer. Finally, in Section 6.6 we analyse
stream of experience they generate from their training task             the representations formed by the agent’s neural network.
distributions, gradually improving their performance on this
                                                                           All the results reported in this section are computed on
shifting distribution. The whole process is summarised in
                                                                         tasks that were held-out of training.
Figure 13.
  The iterative nature of the combined learning system, with
                                                                         6.1| Experimental Setup
the absence of a bounded metric being optimised, leads to a
potentially open-ended learning process for agents, limited             More details on the architecture, hyperparameters, other
only by the expressivity of the environment space and the               elements of the experimental setup are provided in Sec-
agent’s neural network.                                                 tion A.4, A.5, A.6, and A.7. Each agent is trained using 8
                                                                        TPUv3s and consumes approximately 50,000 agent steps
                                                                        (observations) per second.
6| Results and Analysis
                                                                         6.2| Agent Training
In this section, we show the results of training agents with
the learning process introduced in Section 5, with the spe-             We trained five generations of agents, varying the learning
cific experimental setup described in Section 6.1. The learn-           setup with each generation. The results of this process is
ing dynamics are explored in Section 6.2 with respect to                shown in Figure 14. The learning process per generation is
the evaluation metric defined in Section 4. In Section 6.3,             described below.

## Page 20

Open-Ended Learning Leads to Generally Capable Agents




Figure 16 | Evolution of the training distribution of tasks due to dynamic task generation throughout 5 generations of agents (showing
values from one agent per population only). We characterise the the training distribution by five measures (from the top): competitiveness
(a property of games), number of options (a property of games), opponent strength (how performant the co-player in the task is), shortest
paths entropy (a property of the worlds), initial atom changes (a property of the tasks, how many atomic predicates must be changed
to satisfy an option). These change a lot throughout training, for example the strength of the opponents grows over time, generation 3
focuses more on worlds with larger shortest path entropy, and later generations focus on more competitive games.


   The co-player set of policies were initialised with a noop          10th percentile normalised score in subsequent generations.
and a random policy. We used the generational mechanisms
                                                                          After two generations of training, we obtained an agent
described in Section 5.3. At the end of each generation,
                                                                       trained with self reward-play with a high test participa-
we selected the best agent that was produced throughout
                                                                       tion (91%) but low test 10th percentile and 50th percentile
the generation. This agent was then used in three ways by
                                                                       normalised scores – 23% and 79% respectively. The gener-
subsequent generations: 1) as a policy to use for distillation
                                                                       ation 3 agents quickly outperformed these scores as they
in the next generation, 2) as an additional policy in the co-
                                                                       did not use self reward-play and instead maximised true
player set of policies, and 3) as an additional player as part
                                                                       reward. Our final agent in generation 5 reached 95% par-
of the computation of the validation normalised percentile
                                                                       ticipation (however it participates in 100% of tasks that
metric.
                                                                       humans can, see details in Section 6.3.1), 82% 10th per-
   We varied the learning setup in the following way across            centile, 112% 50th percentile (median normalised score) on
generations. In the first two generations, the agent was               the test set, and 585 average return on the hand-authored
trained with self reward-play to encourage exploration. In             task set (which is provably at least 65% of the optimal policy
these generations, the fitness used for PBT was the average            value), Figure 14 (right). The learning surface for the final
participation as measured on the validation task set. Sub-             5th generation is shown in Figure 15.
sequent generations were trained without self reward-play
and used Pareto dominance over 10th, 20th and 50th per-
centiles of normalised score on the validation task set as PBT         6.2.1| Dynamic Task Generation Evolution
fitness. When selecting the best agent for the next gener-
ation, the agent with the highest participation was chosen             Figure 16 shows how various properties of our tasks change
in the first two generations, and the agent with the highest           throughout training as a result of the dynamic task genera-
                                                                       tion (DTG).

## Page 21

Open-Ended Learning Leads to Generally Capable Agents




(a) Participation as we ablate away dynamic task   (b) The 10th percentile normalised score as we ab- (c) The 10th percentile normalised score of the
generation, the variable discount used in self     late away PBT, the GOAT architecture, and dynamic   fourth and fifth generation as we keep the fourth
reward-play, and self reward-play altogether.      task generation.                                    generation running.

Figure 17 | Ablations of the training methods. In all plots, the curve designates the median agent performance in the population while the
shaded area shows the spread between the best and the worst agent.


   We can see that for generation 3 and onward, DTG sig-                     Later generations: Population based training, the GOAT
nificantly increases the average strength of the co-players                  architecture and dynamic task generation. In our next
that the agent trains against. Similarly, there is an increase               ablation, we consider a setup similar to the third generation
in the competitiveness as well as a decrease in the number                   in our main experiments. The agents were not trained with
of options of games presented to the agent for training. The                 self reward-play, but during the first 4 billion steps have a
composition of these 3 factors – stronger opponents, more                    distillation loss towards the teacher policy of an agent that
competitive scenarios, and less options, creates a training                  was trained with self reward-play. The agents were trained
distribution of hard problems (since agents are forced to                    with a diverse pool of co-player policies. The results are
compete with capable opponents). Similarly, the number of                    shown in Figure 17b. We trained each agent for 20 billion
initial atomic predicate changes needed gradually increases,                 steps. Similarly to our main experiments, our full method
meaning that agents are increasingly placed in scenarios                     uses PBT, the GOAT architecture and dynamic task gener-
where multiple predicate states must be changed from their                   ation. Our first ablation removes PBT from our method,
initial state to obtain reward.                                              replacing it by a simple sweep across 8 agents, which leads
                                                                             to a ∼ 20% reduction in performance of the best agent. Ad-
   All these changes are driven by the agent’s performance;
                                                                             ditionally removing the GOAT architecture from our method
there is no direct control given to the agent to focus on any
                                                                             and replacing it with a simpler architecture similar to the
of the above properties, and thus these dynamics are purely
                                                                             one used in Hessel et al. (2019) yields another ∼ 30% re-
emergent.
                                                                             duction in performance. Finally, removing dynamic task
                                                                             generation from our method whilst keeping other aspects
6.2.2| Ablation Studies                                                      constant leads to a ∼ 65% reduction in performance.
Our ablation studies evaluate the impact of different aspects
of our training methodology.                                                 Generation based training. In our final ablation, we con-
                                                                             sider the benefits of generation based training. We kept
Early generations: self reward-play and dynamic task                         the fourth generation of main experiments from Section 6.2
generation. As discussed in Section 5.3, early training in                   running in order to compare its performance to the fifth
our environment is difficult. We use self reward-play to                     generation. The results are shown in Figure 17c. We off-
encourage the agent to explore changing the environment                      set the fifth generation’s curve to the point the best agent
state, and dynamic task generation to avoid training on                      from the fourth generation was selected. We can see that
tasks that are initially too hard for the agent and would                    as training progresses the fifth generation outperforms the
not provide any useful training signal. In this ablation, we                 previous generation (both in terms of comparing best agents
trained multiple agents from scratch with a diverse pool of                  from corresponding populations, as well as comparing the
co-player policies. We show the participation of the differ-                 averages), even when generation 4 was trained for the same
ent trained agents in Figure 17a. Our full method, which                     amount of time.
used both dynamic task generation and self reward-play,
reached a participation of 84% after 16 billion steps. We                    6.3| Performance Analysis
see that removing in turn dynamic task generation, the use
of zero discounts on step changes (part of our self reward-                  Due to the vastness of task space, with unknown maximum
play procedure), and self reward-play resulted in significant                scores, there is no single notion of performance to report.
reductions in performance. When none of these methods                        Consequently, we rely on relative performance analysis and
are used, the agent fails to learn any meaningful policy.                    other qualitative notions of progress described below.

## Page 22

Open-Ended Learning Leads to Generally Capable Agents




Figure 18 | A visualisation of the test set of tasks, with the corresponding agent performance. The red colour corresponds to a low
normalised score and green to a high one. We identify four sources of games the agent scores 0 reward on (listed on the right): 1) tasks
that require the agent to put the opponent on a specific floor (marked as triangles in the galaxy); 2) tasks that require the agent to make
the co-player hold an object (marked as circles in the galaxy); 3) a single task (in red in the galaxy) which is impossible due to a very
rare physics simulation bug; 4) a single task (in orange in the galaxy) that requires the agent to put the co-player on a given floor by a
composition of two predicates. After removing these four types of tasks, which cannot be solved even by a human, our agents participate
in every test task.


6.3.1| Coverage                                                        test set. Similarly, high normalised score is correlated with a
                                                                       large number of goal predicates (and thus a need to reason
First, we focus our attention on answering the question are            about many relations at the same time) as well as high ini-
there any test tasks, where the agent never reaches a rewarding        tial atom changes (the number of relations that need to be
state? We identify that there are indeed a few percent of              changed, before an agent can get to a rewarding state). We
this space where none of the agents ever score any points.             also observe the biggest improvements with fewer options –
Further investigation shows that all these failed tasks involve        games where there is just one option are much harder on a
impossible challenges, requiring an agent to make the co-              purely navigational level, as an agent cannot choose what
player hold something (which, without the cooperation of               to do, but rather is forced to satisfy a single option. Finally,
the opponent is impossible) or to place the co-player on a             we also see a big improvement relative to the evaluation
specific floor (which, can also be impossible to achieve given         policies when the agent is tasked with goals involving object-
the physical simulation of the game). Furthermore, we                  object interactions, such as make the yellow sphere be near
identify a single task, which, due to a very rare physics bug          the purple pyramid, as opposed to tasks related to the play-
is impossible to solve because the object of interest spawns           ers themselves, e.g. hold a purple sphere. Overall, we see a
outside the reachable region. Figure 18 shows these games              general trend of agents showing the greatest improvements
in the XLand galaxy. After removing the impossible tasks               in the most challenging parts of our game space.
listed above our agent participates in every single test task,
thus suggesting they are indeed widely capable.
                                                                       6.4| General Capabilities
6.3.2| Relative Performance                                            We now provide an overview of some of the general capa-
                                                                       bilities of the agent observed, allowing them to participate
We investigate various properties of the games, and how
                                                                       in a variety of tasks, execute various behaviours, and show
they translate to the relative improvement of our agents
                                                                       satisfactory handling of new, unexpected situations.
(using test normalised scores to measure this quantity). In
Figure 19 we can see that the overall normalised score of our            Whilst the current instantiation of XLand is extremely vast,
agent is higher on games which are more competitive, sug-              one can easily hand-author tasks that could only extremely
gesting that it is in these challenging competitive scenarios          rarely, or cannot at all, be generated during training due to
our proposed learning process brings the biggest improve-              the constraints of our training task generation process. For
ment relative to the pretrained evaluation policies in the             example we can place agents in worlds that lack ramps to

## Page 23

Open-Ended Learning Leads to Generally Capable Agents



                                                                       challenge their ability to navigate, we can make them face
                                                                       unseen co-players, and we can execute interventions mid-
                                                                       episode. These probe tasks allow us to better understand
                                                                       and clarify the limits of generality of our agents.

                                                                       6.4.1| Hand-authored tasks

                                                                       We now consider the qualitative behavioural properties of
                                                                       our agents at different points throughout training on hand-
                                                                       authored tasks (see Figure 11 for some some examples and
                                                                       Table 7 & 8 for a list of all). We compare two agents on a
                                                                       selection of the hand-authored task set: the final generation
                                                                       4 (𝜋G4 ) agent and the final generation 5 (𝜋G5 ) agent. A
                                                                       selection of videos of the generation 5 (𝜋G5 ) agent can be
                                                                       found in the supplementary results video here.


                                                                       Capture the flag. In this two-player task, the agents’ goal
                                                                       is to capture the cube in the opponent’s base and bring it
                                                                       back to their own base. An agent gets a reward if the oppo-
                                                                       nent’s cube touches the floor of their own base while their
                                                                       own cube also touches the floor of their own base, with the
                                                                       opponent having an equivalent goal with respect to its base
                                                                       floor. Both agents are able to navigate to their opponent’s
                                                                       base to capture their cube. However, 𝜋G4 often finds it diffi-
                                                                       cult to find the way back to its own base. Furthermore, it
                                                                       often gets tagged by the opponent, making it respawn at its
                                                                       initial spawn location. 𝜋G5 on the other hand shows better
                                                                       navigational skills and usually finds its way back to its base
                                                                       after capturing the cube.


                                                                       Hide and seek: hider. 𝜋G4 moves somewhat randomly
                                                                       with abrupt changes in direction. This can make it hard
                                                                       for the opponent to keep seeing it. 𝜋G5 on the other hand
                                                                       moves very specifically away from the co-player and often
                                                                       up the ramp and onto the side of the platform opposite the
                                                                       co-player. This forces the co-player to go around the ramp.


                                                                       Hide and seek: seeker. 𝜋G4 searches for the co-player
                                                                       throughout the world and then stands still once the co-
                                                                       player is in its vision. It does not anticipate the co-player’s
                                                                       movement as it is about to come out of its vision. 𝜋G5 prefers
                                                                       to continuously follow the co-player in order to be right next
                                                                       to it. In this way, it rarely lets the co-player out of its vision.


                                                                       King of the hill. In this two-player task, the agent gets a
                                                                       reward if it is the only player at the top of the hill (touching
                                                                       the white floor). Once they get to the top of the hill, both
                                                                       𝜋G4 and 𝜋G5 stay there and are able to push away the co-
                                                                       player whenever it comes near. However, 𝜋G4 sometimes
                                                                       fails to navigate to the top of the hill, getting stuck in a loop.
                                                                       𝜋G5 is more consistent in its navigational abilities to get to
                                                                       the top of the hill.
Figure 19 | (Left) Box plots showing the distribution of normalised
scores for the final agent across various types of validation tasks.   XRPS Counter Yellow Sphere. In XRPS (Section 3.2.3),
Whiskers denote the minimum and maximum value, the notch
denotes the median, and the box area is between the 25th and           the agent can get points for holding any sphere, as long
75th percentiles. The white square denotes average performance.        as its colour is not countered by the colour of the sphere
(Right) Normalised test percentiles for the corresponding subsets      the opponent is holding. However, the opponent player is
of tasks.                                                              goal-conditioned to hold the yellow sphere only. 𝜋G4 tends

## Page 24

Open-Ended Learning Leads to Generally Capable Agents




Figure 20 | (Top) From the left: rendering of the world; a goal composed of 3 options, each represented as a single predicate; Plots of
the internal value function predictions of the GOAT module, with the colours corresponding to specific options. (Middle) Call-outs of 5
situations, from the perspective of the agent. (Bottom) A Kohonen Network representing the activity of the GOAT module (Section 6.6).
The four coloured circles represent the Kohonen Neurons activity (from top): whether the agent is early in the episode (yellow), if it is
optimistic about future rewards (purple), if it thinks it is in a rewarding state (cyan), if it thinks multiple atoms are missing (orange). See
Figure 29 for more details.


to hold a sphere at random from the ones available. When                 6.4.2| Behavioural case studies
this happens to be the black sphere, it gets no reward due
to the co-player countering it with the yellow sphere. 𝜋G5               Let us now focus on 3 specific case studies showing interest-
on the other hand notices the co-player holding the yellow               ing emergent behaviours.
sphere and counters it by stealing the yellow sphere and
holding it itself. It succeeds at holding it while the co-player
tries to get it back. However, neither agent explicitly seeks to         On-the-fly option evaluation In Figure 20 we see an
hold the purple sphere which would counter the opponent                  agent trying to solve a task with a goal consisting of 3 possi-
holding the yellow sphere.                                               ble options. Initially, the agent does not see a yellow sphere,
                                                                         but it does see a black pyramid and the orange floor. Its
                                                                         third option rewards the agent for placing the black pyra-
Stop rolling. In this task, the agents have to keep a sphere
                                                                         mid on the orange floor, and looking at the agent’s internal
from rolling to the bottom of a slope. The agents only get a
                                                                         option-values prediction, we see that indeed the value of
reward if the sphere is not touching the bottom floor and is
                                                                         the whole goal v b𝑡[0] (violet curve) is closest to the third op-
not being held. 𝜋G4 simply lifts the sphere up in the air and
                                                                                      [3]
lets it drop, gaining rewards for the brief moments when the             tion value v
                                                                                    b𝑡 (green curve). Around 2.5s into the episode,
sphere is dropping. 𝜋G5 throws the sphere up the slope and               the agent sees a yellow sphere, which leads to a dramatic
then tries to block it from rolling down with its body. Often,           increase in its internal prediction of what would happen if
                                                                                                                 [1]
𝜋G5 manages to corner the sphere between its body and the                it was to satisfy option 1 instead (b v𝑡 , blue curve), which
wall as the sphere is on the slope and scores rewards for the            rewards the agent for placing the black pyramid near the
remainder of the episode without moving.                                 yellow sphere. As a result, the internal value function of the

## Page 25

Open-Ended Learning Leads to Generally Capable Agents




Figure 21 | (Top) From the left: rendering of the world; a goal composed of one option; Plots of the internal value function prediction of
the agent. (Middle) Call-outs of 5 situations, from the perspective of the agent. (Bottom) A Kohonen Network representing the activity of
the GOAT module (Section 6.6). The four coloured circles represent the Kohonen Neurons activity (from top): whether the agent is early
in the episode (yellow), if it is optimistic about future rewards (purple), if it thinks it is in a rewarding state (cyan), if it thinks multiple
atoms are missing (orange). See Figure 29 for more details.


whole game switches to upper bound the first option, and                  the position partially supported by the upper floor, and the
rather than navigating to the orange floor, the agent brings              agent uses a freezing gadget to keep it in place. A moment
the black pyramid next to the sphere. This case study exem-               later the agent can see a target purple pyramid in front of it
plifies the internal reasoning of the GOAT module, hinting                with a frozen object looking like a ramp leading to the pur-
at intentional decisions about which options to satisfy based             ple pyramid’s floor, and its internal value estimate rapidly
on the current state of the environment.                                  increases, suggesting that the agent understands that it has
                                                                          found a solution to the task. The agent navigates onto the
                                                                          frozen object and reaches its goal. We can see that the in-
                                                                          ternal representation activity (described in Section 6.6) at
Tool use In Figure 21 we see an agent placed in a world,
                                                                          10 seconds is very similar to the final internal activity from
where it needs to get near to a purple pyramid placed on a
                                                                          the previous case study – we recognise this visual pattern
higher floor. However, in this world there is no ramp lead-
                                                                          as emerging when an agent is in a content state.
ing to the upper floor – this initial lack of accessibility is
impossible to occur during training due to the procedural
world generation process constraints. We observe the agent
initially trying to move around the red block, looking for a              Experimentation Figure 22 is a final case study, where
ramp. It starts to throw various objects around, which can                an agent is placed in a big open room, with most of the
either be interpreted as looking for a ramp hidden under-                 objects removed from the reachable space, and only 3 cubes
neath, or simply an emergent heuristic behaviour of trying                left. The task the agent is facing is to put the black cube
to increase the entropy of the environment in a situation                 near the purple cube, the yellow cube near the purple cube,
when the agent does not know what to do. Around 5 sec-                    without putting the black and yellow cubes near each other.
onds into the episode a slab thrown by an agent lands in                  This simple logical puzzle requires an agent to figure out

## Page 26

Open-Ended Learning Leads to Generally Capable Agents




Figure 22 | (Top) From the left: rendering of the world; a goal composed of one options; Plots of the internal value function prediction of
the agent. (Middle) Call-outs of 5 situations, from the perspective of the agent. (Bottom) A Kohonen Network representing the activity of
the GOAT module (Section 6.6). The four coloured circles represent the Kohonen Neurons activity (from top): whether the agent is early
in the episode (yellow), if it is optimistic about future rewards (purple), if it thinks it is in a rewarding state (cyan), if it thinks multiple
atoms are missing (orange). See Figure 29 for more details.


that there is a spatial ordering that satisfies these principles:         and stops shuffling the cubes. This within-episode experi-
a line with the yellow cube, followed by the purple cube,                 mentation behaviour could be a general heuristic fallback
followed by the black cube. Note, that whilst this does not               behaviour – when it lacks the ability to 0-shot generalise
look like a complex problem on a predicate level, it is a very            through understanding, it plays with the objects, experi-
hard exploration problem due to the physical instantiation                ments, and visually verifies if it solved the task – all of this
of XLand tasks – namely                                                   as an emergent behaviour, a potential consequence of an
                                                                          open-ended learning process. Note, that agent does not
                 #{s:𝑟g (s)=1} #{𝜙 (s):𝑟g (s)=1}                          perceive the reward, it has to infer it purely based on the
                  #{s:s∈S }                     .
                                                                          observations.
                                      𝑁𝜙


From the agent’s behaviour and internal value we can hy-
pothesise that the agent is initially confused. It starts by              6.4.3| Multi-agent
bringing the cubes together. Then at around 10 seconds
we can see it visually inspecting the scene with the yellow               We now investigate some emergent multiplayer dynamics
and black cubes too close, after which it tries to reshuffle              between agents playing in specific probe games. We take
them. This reshuffling process is repeated multiple times                 13 agent checkpoints through training of the final (5th) gen-
for the next few dozen seconds, until eventually around 50                eration of our agent (checkpoint 1 is the earliest in training
seconds into the episode, the agent stumbles upon a spatial               through to checkpoint 13 which is the latest in training).
arrangement of the cubes that satisfies the goal, which the               For each of the probe scenarios described below, we play
agent again inspects visually. Whilst still clearly not content           every single pair of checkpointed policies against each other.
when it comes looking at the agent’s internal state/value pre-            This way we obtain 132 = 169 matchups, and evaluate each
diction, the agent keeps the objects in the rewarding state               pair of players on 1000 different worlds (to marginalise over

## Page 27

Open-Ended Learning Leads to Generally Capable Agents




Figure 23 | (Left) Payoffs for the game of Hide and Seek played by      Figure 24 | (Left) Probabilities of each agent choosing to avoid
checkpoints of the agent through training from start (1) to end (13),   conflict and the corresponding normalised scores, as a function of
marginalised across 1000 different worlds, from the perspective         their total training time (1 meaning least trained, and 13 meaning
of the seeker (top) and hider (bottom) player roles. (White is low,     the most trained). (White is low probability, black is high probabil-
colour is high). (Right) The evolution of the Nash equilibrium          ity). (Right) Fraction of conflict avoiding behaviours (solid curve)
distribution through training for each role of the player. One can      and the corresponding normalised score (dashed curve). The agent
note the back-and-forth dynamic of the hider and seeker improving       becomes more conflict avoiding over time whilst preserving its per-
over time. The agent never trained with these checkpoints.              formance when matched with a copy of itself (red curve), while the
                                                                        earlier agent playing against later agents is not avoiding conflict
                                                                        and its performance also keeps decreasing (blue curve).
physical instantiation), allowing us to study the develop-
ment of strategies, social behaviours and learning dynamics
of the agents in these games. Note, that the agent was                  Conflict Avoidance We hypothesise that as training pro-
never trained against these checkpoints, the only co-players            gresses agents might develop the behaviour of avoiding
it ever experienced during training were from the previous              conflict with other agents in the situations where there is an
generations. More details can be found in Section A.9.                  alternative non-conflicting option to be satisfied. We create a
                                                                        simple game, where an agent can choose to place one of two
                                                                        spheres on a specific floor, while the other agent wants to put
                                                                        one of these spheres on a different floor. With both spheres
Hide and Seek We revisit the game of hide and seek in                   being equidistant from a target floor, the only reason to pick
this new evaluation context. It is an asymmetric, imbal-                the non-conflicting sphere is in order to avoid conflict with
anced, fully competitive game. Figure 23 shows the results              the other agent. In Figure 24 we can see that as the agent
of this experiment. With more training (later checkpoints),             trains, it exhibits more and more conflict-avoiding behaviour,
the results show the agents keep improving in the execution             even though on average this does not necessarily lead to
of both hider and seeker roles, showing a somewhat transi-              an increase in return on this particular task. However, em-
tive strength progression, without exhibiting forgetting that           pirically when early not-conflict-avoiding checkpoints play
can occur in multi-agent training (Czarnecki et al., 2020;              with increasingly trained checkpoints, they achieve a de-
Vinyals et al., 2019), and the Nash equilibrium is mostly cen-          creasing amount of reward. Note, that the agents are not
tered around the newest agents. We can also see that there              training against each other, meaning that this development
is a noticeable back-and-forth dynamic between the seeker               in behavioural response is purely an effect of the dynamic
and hider strategy, as initially the Nash equilibrium for the           training distribution encountered during the open-ended
seeker stays at checkpoint 1 (early in training), whilst the            learning process.
hider Nash equilibrium keeps moving to the newest check-
point. This suggests that the agent is gradually improving its
hiding strategy. Later, we see the opposite – the hider Nash
equilibrium stops moving, while the seeker Nash equilibrium             Chicken Game In this experiment, we create an XLand
keeps improving, with this switch happening multiple times.             version of a game-theoretic social dilemma called Chicken. In
Note that this is being observed without the agents ever                this setup, each agent can choose to either cooperate with its
training against each other, thus we hypothesise that these             co-player or to try to dominate it. We observe two interesting
developments have to be coming from agents acquiring new                trends with respect to the tendency to seek cooperative
behaviours and strategies in other parts of XLand task space.           solutions in Figure 25. First, if an agent is playing with a
In particular, it is worth noting that during training, whilst          checkpoint from very early in training, it tends to dominate
the agent does not play against its checkpoints, and even               it more. On the other hand, when playing with a copy of
though the game of hide and seek itself is not a part of the            itself (self-play) its tendency to collaborate increases over
training space, agents are facing games where their goal                training time. One simple explanation of this phenomenon
is to “see the other player”, but the other player’s goal will          is that for cooperation to work, both sides need to be capable
be something else. Consequently, even though they only                  of doing so. Consequently, it is perhaps harder to cooperate
train against a few instances of other agents, the space of             with a less capable agent. However, once facing someone of
behaviours they can encounter is enormous because these                 exactly same strength (self-play) the collaborative solution
agents are themselves conditioned on a variety of goals.                becomes preferred.

## Page 28

Open-Ended Learning Leads to Generally Capable Agents



                                                                         6.4.5| Failed Hand-authored Tasks

                                                                         Whilst there are many tasks the agent participates in, there
                                                                         are also some hand-authored tasks the agent does not, never
                                                                         achieving a single reward. Some examples are:


                                                                         Gap tasks Similar to the task in Figure 21, in this task
                                                                         there is an unreachable object which the agent is tasked with
                                                                         being near. The object is unreachable due to the existence
                                                                         of a chasm between the agent and object, with no escape
                                                                         route (once agent falls in the chasm, it is stuck). This task
                                                                         requires the agent to build a ramp to navigate over to reach
Figure 25 | (Left) Probabilities of each agent choosing to collaborate   the object. It is worth noting that during training no such
or dominate, as a function of their total training time (1 meaning       inescapable regions exist. Our agents fall into the chasm,
least trained, and 13 meaning the most trained). (White is low           and as a result get trapped. It suggests that agents assume
probability, black is high probability). (Right) Fraction of collabo-    that they cannot get trapped.
rative behaviours in a Chicken-like game through agent training.
The agent becomes more collaborative over time when matched
with a copy of itself (red curve), and dominates more with earlier
versions of itself (blue curve).                                         Multiple ramp-building tasks Whilst some tasks do show
                                                                         successful ramp building (Figure 21), some hand-authored
                                                                         tasks require multiple ramps to be built to navigate up mul-
                                                                         tiple floors which are inaccessible. In these tasks the agent
                                                                         fails.


                                                                         Following task One hand-authored task is designed such
                                                                         that the co-player’s goal is to be near the agent, whilst the
                                                                         agent’s goal is to place the opponent on a specific floor. This
                                                                         is very similar to the test tasks that are impossible even for
                                                                         a human, however in this task the co-player policy acts in a
                                                                         way which follows the agent’s player. The agent fails to lead
Figure 26 | Performance of the agent in 0-shot generalisation ex-        the co-player to the target floor, lacking the theory-of-mind
periments where the goal of the agent is changed in the middle of
                                                                         to manipulate the co-player’s movements. Since an agent
an episode. Note that agents never perceived dynamically set goals
during training.                                                         does not perceive the goal of the co-player, the only way
                                                                         to succeed in this task would be to experiment with the
                                                                         co-player’s behaviour, which our agent does not do.

6.4.4| Goal Interventions
                                                                         6.5| Finetuning for Transfer
During training our agents always received a single goal
throughout an episode, the same goal at every timestep. We               Throughout this section we have so far demonstrated zero-
study whether the agent is able to adapt on-the-fly if this              shot generalisation to new tasks. The breadth of coverage
property is broken, and the goal changes mid-way through                 of the agent’s behaviour suggests that whilst zero-shot per-
a single episode.                                                        formance can be achieved on many out-of-distribution test
                                                                         tasks, there is the potential for very quick adaptation with
   We sample 500 tasks all consisting of single option, one
                                                                         finetuning.
predicate games from the test set. We run the agent for an
extended episode of 3/2 length of a regular episode, where                  Using a simple training setup – without PBT, dynamic task
in the first 1/3 the agent is given one goal (where we ignore            generation, or any other hyperparameter tuning – we fine-
its performance), and then we change the goal supplied to                tune the weights of the generally capable agent previously
the agent to a different one. To simplify the setting, the               analysed for 100 million steps (approximately 30 minutes
co-players use the noop-policy, simulating a single-player               of training) on a number of tasks from the hand-authored
game.                                                                    set. The results are shown in Figure 27.
   In Figure 26 we compare the normalised score of the                      The results show in all cases an increase in reward
agent evaluated in this scenario with the agent playing the              achieved by the finetuned agent compared to the zero-shot
same game but whose internal state is reset when the goal                performance, with the finetuned agent showing a drastic
changes to simulate starting the episode from scratch with               improvement of 340% on average. By construction, the max-
a fixed goal. We also show the performance of the agent                  imum reward that could ever be achieved on an XLand task
taking random actions for reference. We notice that the                  of 900 timesteps is V∗ (x) ≤ 900. Using 900 as an upper
performance of the agent with the changed goal is almost                 bound of optimal reward per task (which is a very loose
exactly the same as with a fixed goal, showing robustness                one, since even an optimal policy needs some time to reach
to goal changes.                                                         objects of interest etc.), learning from scratch scores at least

## Page 29

Open-Ended Learning Leads to Generally Capable Agents




Figure 27 | Comparison of three agents from different training regimes on a range of hand-authored levels. Scratch: An agent trained
from scratch for 100 million steps. Zero-shot: the agent trained using our methodology and evaluated on these held out levels zero-shot.
Fine-tuned: the same agent but trained for an additional 100 million steps on the level. 100 million steps is equivalent to 30 minutes of
wall-clock time in our setup. This rapid finetuning improves the agent score significantly compared to zero-shot, and in the majority of
cases training from scratch does not achieve any reward.


9% of the performance of the optimal policy, zero-shot per-               A Kohonen Network is a collection of 𝐾 neurons 𝔥𝑖 ∈
formance is at the level of 39% and the finetuned agent               ℌ := ℝ𝑛 trained to represent a dataset composed of points
achieves 77%. With the same computational budget and                  𝑥 𝑗 ∈ ℝ𝑛 under some notion of distance (here we use stan-
30 minutes of training, learning from scratch on these tasks          dard Euclidean distance), using a pre-determined structure
fails in the majority of tasks.                                       between the neurons that prescribe the geometry one is
                                                                      looking for in the dataset. In our work we use neurons ar-
   The task Make Follow Easy is described in the previous
                                                                      ranged as a grid filling a 2-dimensional circle, giving each
section as one of the tasks the agent fails to zero-shot gen-
                                                                      neuron a fixed position 𝔨𝑖 ∈ 𝔎 := ℝ2 . To train the network,
eralise to. With 30 minutes of finetuning, the agent is able
                                                                      we iteratively minimise the following per iteration loss using
to achieve reward consistently in this task, learning success-
                                                                      gradient descent
fully to coax the co-player to the target floor.                                                                
                                                                                          max 0, d −dk𝔨max         k 𝑥 𝑗 − 𝔥𝑖 k 2
                                                                                       ∑︁
   These experiments show the potential of massively multi-                  ℌ (𝔥) :=                    −𝔨   k
                                                                                                          max               𝜄(𝑥 𝑗 )
task RL pre-training, as is performed in this work, for the
                                                                                                                    𝑖
                                                                                         𝑖, 𝑗
subsequent transfer with finetuning to many different down-                    𝜄 ( 𝑥 ) := arg min k 𝑥 − 𝔥 𝑗 k 2 .
stream target tasks.                                                                            𝑗

                                                                      Intuitively, for each point in the dataset, the closest Koho-
6.6| Representation analysis                                          nen Neuron is selected (the winning neuron) and moves the
                                                                      neuron a bit closer to this data point, together with other
We now move our attention towards understanding how                   neurons that are nearby in grid 𝔎 space, with their adapta-
agents operate and the way they represent the simulated               tion downscaled proportionally to how far away from the
environment.                                                          winning neuron they are. By fitting the Kohonen Network
                                                                      to the data in this manner, we are asking what 2d circle-like
                                                                      shape can fit into the n-dimensional dataset in such a way
Kohonen Network There are a multitude of methods to                   that its position corresponds to the density of the data? More
analyse the internal representations of agents and under-             details can be found in Section A.11.
stand what knowledge is encoded in neuron activations (Goh
et al., 2021) applicable in various situations. We utilise Ko-           We gather 30k episodes of our trained agent across tasks
honen Networks (also known as Self-Organising Maps) (Ko-              sampled uniformly from the test set, and use activations 𝑥 𝑗 of
honen, 1982) to investigate the high dimensional represen-            the outputs of the LSTM, goal embedding module, and GOAT
tations learned by our agents. This technique unifies three           module to train three Kohonen Networks respectively. Next,
types of analysis, allowing us to:                                    we identified a collection of binary properties corresponding
                                                                      to state s 𝑗 represented in these episodes, e.g. whether it is
                                                                      early in the episode, whether the agent is holding an object,
  • visualise the space of internal representations wrt.
                                                                      whether the agent is in a rewarding state, etc. For each
    some labelling (often done with T-SNE (Van der Maaten
                                                                      probe property 𝑝 we assign a colour to a specific Kohonen
    and Hinton, 2008)),
                                                                      Neuron 𝔥𝑖 given by the fraction of data points containing
  • visualise the current state of the agent (i.e. a single h𝑡 )
                                                                      the property relative to all the states that were mapped to
    (previously done, for example, with a Neural Response
                                                                      this neuron:
    Map (Jaderberg et al., 2019)),                                                                #{ 𝑥 𝑗 :𝑖=𝜄 ( 𝑥 𝑗 )∧ 𝑝 (s 𝑗 ) }
                                                                                          𝑐 𝑝𝑖 :=    #{ 𝑥 :𝑖=𝜄 ( 𝑥 ) }            .
  • conduct simple concept decoding tests (often done with                                                  𝑗           𝑗

    linear classifier probes (Alain and Bengio, 2017) or              In Figure 28 one can see qualitatively that different proper-
    single neuron activity analysis (Quiroga et al., 2005)).          ties are clearly represented in different parts of the network.

## Page 30

Open-Ended Learning Leads to Generally Capable Agents




Figure 28 | Internal representation analysis of the agent. We use Kohonen Network representations of various properties for three different
modules of the agent (LSTM, goal embedding, GOAT). Within a Kohonen Network, the bright yellow colour denotes states where the
property is true, and blue where it is false. We shade out plots which represent combinations of properties and modules where the given
property is not represented in a statistically significant manner by the output of the module (see Section 6.6).


To quantify this, we compute the Balanced Accuracy (BAC) of                       the atomic predicate predictions that are relevant to the
a classifier which assigns a label to each state by a majority                    rewarding state (i.e. selected option) to be correct. We
vote of labels inside each cluster (i.e. set of points mapped                     can see that this information is also very well represented.
onto a given neuron), formally:                                                   On the other hand, if we ask whether the agent represents
                                                                                  the atomic predicates states of all relations involved in the
                    ˆTmodule ( 𝑥 ) := 𝑐 𝑝𝜄 ( 𝑥 ) ≥ Tmodule
                    𝑝                                                             goal (i.e. the atomic predicate states contributing to other
                                                                                  options, that agent might not be pursuing right now) we
for some threshold Tmodule ∈ [0, 1], and we compute                               see this information is not present in any of the modules
                            TP[ 𝑝ˆT ,𝑝 ]                TN[ 𝑝ˆT ,𝑝 ]              we investigated. This suggests that agent has a very good,
BAC( 𝑝ˆ, 𝑝) := max 12 TP[ 𝑝ˆ ,𝑝 ]+FN[
                     h                                                      i
                                         ˆ ,𝑝 ]
                                                + TN[ 𝑝ˆ ,𝑝 ]+FP[    ˆ ,𝑝 ]
                                                                              ,   but focused, understanding of the state of the world, and
                   T              T      𝑝   T               T       𝑝 T
                                                                                  attends mainly to the aspects of state that are relevant to
where TP, TN, FP, FN is the fraction of true positives, true                      the option it is currently following.
negatives, false positives and false negatives from a predictor
                                                                                     We can ask an analogous question of whether the agent
ˆ and the ground truth 𝑝. We decide that the information is
𝑝
                                                                                  is aware of how many atomic predicates states it needs to
present in a specific representation if and only if BAC( 𝑝ˆ, 𝑝) ≥
                                                                                  change before it can obtain a reward. The distinction be-
0.8, meaning that if we were to randomly select a state
                                                                                  tween having to flip one atomic predicate or more is clearly
where the property is true or false, we could with at least
                                                                                  encoded in the goal embedding module – with a small island
80% probability correctly guess this label based purely on
                                                                                  of activations in the upper right corner corresponding to
the colour of the corresponding Kohonen Neuron.
                                                                                  multiple missing atomic predicates, with the smooth big
   Using this quantitative measure of information present in                      region around it corresponds to needing to flip exactly one.
Figure 28, we can first see that the notion of the flow of time,                  While this information is clearly preserved in the GOAT mod-
and whether an agent is holding an object is clearly visible                      ule output, we can see that they are mapped onto similar
in the LSTM cell output, but is completely missing from                           regions, suggesting that as the information is processed
the goal embedding module. It is however preserved at the                         through the network and reaches the point where only poli-
output of the GOAT module, meaning that this information                          cy/value needs to be produced, this distinction is potentially
is probably useful for further policy/value predictions.                          less relevant.
   We can also see that the agent clearly internally repre-                          Finally, details regarding the exact game that an agent
sents that it is in a rewarding state. This is significant given                  is playing (e.g. number of options involved) is clearly rep-
that the agent does not receive its reward, nor the past re-                      resented in its goal embedding module, but is then not
wards, as an input. The reward signal is used purely as part                      propagated to the GOAT module, suggesting that whatever
of RL training, so during inference the agent needs to be                         decision needs to be made that affects the policy/value can
able to infer this information from its observations. Conse-                      be done solely at the goal embedding level, and does not
quently, this implies that the agent is capable of using its                      need to be integrated with the LSTM output.
RGB input to reason about the relations between objects,
and their correspondence to the logical structure of the goal
at hand. We further investigate whether this representation                       Kohonen Neurons An associated question that one could
of a rewarding state is consistent with the agent’s internal                      ask is whether there exists a single Kohonen Neuron cod-
atomic predicate prediction (denoted in Figure 28 as re-                          ing for a specific property. Note that a Kohonen Neuron
warding state and knows it), where we further require all                         does not correspond to a single neuron in a neural network

## Page 31

Open-Ended Learning Leads to Generally Capable Agents




                                                                                            Figure 30 | The kernel density estimation of the fraction of frames
                                                                                            inside a single episode where the agent’s internal value estimation
                                                                                            of the whole goal is lower bounded by the maximum value over
                                                                                            options (value consistency, Theorem 5.1). We only consider goals
Figure 29 | Internal representation analysis of the agent. The Koho-                        with two and three options, as this property is trivially true for one
nen Neurons encode four well represented concepts from Figure 28.                           option goals.
The kernel density estimation plots represent the density of the
activity of the neuron when the concept is true (in colour) or false
(in gray).
                                                                                            agent learning and progressive learning, iterative improve-
                                                                                            ment and percentiles, procedural environment generation,
of the agent, but rather a collection of them, found using                                  curriculum over tasks, curriculum over goals, and world-
unsupervised training (and thus more related to general                                     agent co-evolution.
notions of distributed sparse representations than so called
grandmother cells Connor (2005)). This can be seen more
as a distributed concept, though not simply a linear classifier                             Multi-agent and progressive learning. Our environment
probe (Alain and Bengio, 2017), as the Kohonen Neuron is                                    is multi-agent, and as such we face challenges of multi-
found without access to the corresponding labels.                                           agent learning systems, characterised previously as non-
                                                                                            stationarity, exploration, and interaction modelling (Bowl-
                       ¯𝑖Tneuron ( 𝑥 ) := 𝑐 𝑝𝑖 ≥ Tneuron ,
                       𝑝
                                                                                            ing, 2000; Lowe et al., 2017; Mahajan et al., 2019). Like
and                                                                                         others, we also see multi-agent reinforcement learning as
                              TP[ 𝑝¯𝑖T ,𝑝 ]
BAC( 𝑝¯, 𝑝) := max 21 TP[ 𝑝¯ ,𝑝 ]+FN[
                                                              TN[ 𝑝¯𝑖T ,𝑝 ]                 a potential solution to other challenges, such as the design
                     h                                                                i
                                           ¯        ] + TN[ 𝑝¯ ,𝑝 ]+FP[    ¯        ]   .
                𝑖,T         𝑖 T            𝑝 𝑖 T ,𝑝           𝑖 T          𝑝 𝑖 T ,𝑝
                                                                                            of autocurricula (Leibo et al., 2019) or even end-to-end
We note that for being early in the episode, having a high                                  learning of pixel-perception based agents (Jaderberg et al.,
baseline, being in a rewarding state, and for multiple missing                              2019). The notion of generations of agents, forming a grow-
atomic predicates, we can identify corresponding Kohonen                                    ing set (or league in Vinyals et al. (2019)) of agents lies
Neurons achieving BAC of over 75%, Figure 29.                                               at the core of many multi-agent learning algorithms (Bal-
                                                                                            duzzi et al., 2019; Lanctot et al., 2017). The difference
                                                                                            in this work is the utilisation of the generational split to
Value consistency In Section 5.1 we discussed value con-                                    encapsulate self-contained units of reinforcement learning
sistency, the fact that an optimal policy value of the game                                 such that the objective can change between generations, as
composed of multiple alternatives is always lower bounded                                   well as the utilisation of a massive space of games being
by the maximum value of the optimal policy for each sep-                                    solved in parallel. This progressive growing of the set of
arate option. Whilst the agent is encouraged to preserve                                    agents on multi-task spaces is also related to progressive
a similar property over its current policy, it is not fully en-                             learning (Furlanello et al., 2018; Rusu et al., 2016; Schwarz
forced. We investigate how consistent the trained agent                                     et al., 2018), as well as multi-task learning with knowledge
is in this respect by looking
                           h at its internal values
                                                  i      for each                           sharing (Teh et al., 2017). Sessa et al. (2020) proposes a
option and computing Pr v   b𝑡[0] ≥ max𝑖>0 v
                                           b𝑡[ 𝑖 ] . In Figure 30                           mathematical framework of contextual games, which could
we show the density estimation of episodes where a spe-                                     be used to view XLand goal conditioned agents. They show
cific probability of value consistency occurs. In expectation,                              an effective sampling strategy of scheduling games under
our agent is value consistent around 90% of the time (for                                   an assumption of smoothness of mapping from contexts to
the goals with more than one option, since by definition                                    optimal policies. From a formal standpoint the goal space of
an agent is always value consistent with one option goals).                                 XLand forms a Boolean algebra and thus can benefit from
Value consistency is clearly shown in a previously discussed                                exploitation of this structure (Nangue Tasse et al., 2020;
example, Figure 20, with the value of the full game up-                                     Todorov, 2009; Van Niekerk et al., 2019). Currently, we
per bounding values of the individual options, even as the                                  exploit these properties in our GOAT module, as well as how
individual option values fluctuate.                                                         we navigate game space to create games with specific prop-
                                                                                            erties. Vezhnevets et al. (2020) studies architectures and
                                                                                            auxiliary losses (Jaderberg et al., 2017b) in a multi-agent
7| Related Work                                                                             setting with hindsight knowledge of agents’ goals, which
                                                                                            could be applied to our setting. Leibo et al. (2017) studies
This work builds heavily upon the ideas of many related                                     sequential social dilemma, in particular trying to identify
works. We now review some of these in the areas of multi-                                   well known social dilemma classes (Robinson and Goforth,

## Page 32

Open-Ended Learning Leads to Generally Capable Agents



2005) in empirical payoffs emerging from RL simulations,            Curriculum over tasks. Both our procedures for world-
which our multi-agent analysis draws upon. Automated                agent co-evolution (Section A.1.1) and dynamic task gener-
identification of varied social dilemma in our setup is an          ation are examples of automated curriculum learning (ACL,
interesting open research question.                                 Portelas et al. (2020b)). In ACL, the training distribution of
                                                                    the agent is automatically adapted throughout training. A
                                                                    number of methods attempt to use learning progress (Ka-
Iterative improvement and percentiles. Iterative no-                plan and Oudeyer, 2007; Schmidhuber, 2010) on a task as a
tions of improvements have been used, particularly in multi-        way to decide whether the task should be trained on or not
agent systems, either explicitly by targeting the goal with re-     (Graves et al., 2017). In the context of reinforcement learn-
spect to known opponents (Balduzzi et al., 2019; McMahan            ing, this has been used to select tasks or task parameters
et al., 2003), implicitly by using internal ranking between         (Kanitscheider et al., 2021; Matiisen et al., 2020; Portelas
agents (Jaderberg et al., 2019), or simply because of the           et al., 2020a). OpenAI et al. (2019) automatically adapt
reliance on self-play (Silver et al., 2016). In this work we        the parameters of their environment for solving a Rubik’s
use similar ideas but applied to worlds and games in addi-          cube with a robot hand. They start with an narrow domain
tion to other agents (co-players), and propose a way to deal        distribution and continuously expand this distribution when
with non-comparable reward scales of the resulting tasks.           the agent is seen to have good performance at its bound-
When thinking about general capability and catastrophic             aries. Prioritised Experience Replay (Schaul et al., 2016)
failure of policies, the field of robust and risk sensitive rein-   changes the distribution with which experience is replayed
forcement learning (Borkar and Jain, 2010; Prashanth and            by prioritising those with high Temporal Difference (TD)
Ghavamzadeh, 2013; Tamar et al., 2012) has been analysing           error. Similarly, Jiang et al. (2020) propose Prioritised Level
variability in obtained rewards to find safer solutions. In         Replay which samples new levels to play on based on the
particular, percentile-based measures have been utilised (De-       observed TD error in recent experience on those levels. In
lage and Mannor, 2010; Filar et al., 1995) to ensure/target         CARML, Jabri et al. (2019) adapt the task distribution to
specific guarantees of a probability of obtaining a reward          form a curriculum for meta-RL by maximising the informa-
in a given task. In this work we use similar ideas on the           tion between a latent task variable and their corresponding
level of distribution over tasks, rather than on the level of       trajectories. In PowerPlay, Schmidhuber (2013) propose a
individual policy outcomes. The use of curves of normalised         framework to continuously seek the simplest unsolved chal-
score with respect to percentiles to visualise and charac-          lenge to train on. The adaptation of curricula for many of
terise performance is inspired by ROC curves (Hanley and            these works use hand-crafted heuristics, as we do with dy-
McNeil, 1982).                                                      namic task generation, however in our case the parameters
                                                                    of the heuristic itself are adapted with PBT.


Procedural environment generation. Many previous                    Curriculum over goals. A large body of work is concerned
works have used procedural generation and evolution to              with the training of goal-conditioned agents (Schaul et al.,
create interesting environments for players (both agents            2015) in a single environment. In these past works, the
and humans). Togelius and Schmidhuber (2008) propose                goal usually consists of the position of the agent or a target
an evolving system to generate interesting rules for a game         observation to reach, however some previous work uses text
by selecting games in which random agents score poorly and          goals (Colas et al., 2020) for the agent similarly to this work.
trained agents score highly. Volz et al. (2018) use a Genera-       When the goal is a target observation, most methods acquire
tive Adversarial Network (GAN, Goodfellow et al. (2014)) to         new goals by sampling observations previously generated in
generate Super Mario Bros levels. They further search the           the environment: Nair et al. (2018) generate visual goals by
latent space of the GAN using evolutionary methods to dis-          training a Variational Auto-Encoder (Kingma and Welling,
cover levels that are difficult but achievable for a previously     2014) over the generated experience. Hindsight Experience
trained agent. Justesen et al. (2018) train an agent in a           Replay (HER, Andrychowicz et al. (2017)) trains a goal-
procedurally generated environment and update a difficulty          conditioned agent by replaying trajectories with the agent
parameter based on the agent’s recent success rate – we             conditioned on the goal that was achieved in the trajectory.
make use of similar measures to influence task generation           Fang et al. (2019) add a curriculum to Hindsight Experience
in our work. Grbic et al. (2020) evolve Minecraft levels,           Replay by dynamically changing the selection of trajecto-
both via interactive and automated evolution. CPPN2GAN              ries for replay. Pong et al. (2020) propose a method to
(Schrum et al., 2020) generates large diverse game levels           increase the importance of rarely sampled observation as
by combining GANs, Content producing Compositional Pat-             goals. Warde-Farley et al. (2019) propose a variety of goal
tern Producing Networks (CPPNs, (Stanley, 2007a)) and the           achievement reward functions which measure how similar
NEAT evolutionary algorithm (Stanley and Miikkulainen,              a state is to the goal state. Racanière et al. (2020) perform
2002). The GAN is first trained on a dataset of existing levels     a curriculum over environment goals in randomly initialised
to reproduce individual rooms. A CPPN is then evolved to            2D and 3D worlds. A setter generates goals for a solver
transform grid’s coordinate locations into a latent represen-       agent. The setter minimises a few different losses which
tation that can be input to the GAN. The CPPN is evolved            aim to yield a wide variety of tasks of various difficulties for
to maximise metrics such as the length of the shortest path         the current agent policy. CURIOUS (Colas et al., 2019) sets
to solve a level. In PCGRL (Khalifa et al., 2020), a deep RL        a curriculum over environment goals by prioritising goal
agent is made to edit worlds in order to maximise a bespoke         spaces which have shown recent learning progress and then
reward function, such as generating long paths for a maze.          sampling goals uniformly over goal spaces.

## Page 33

Open-Ended Learning Leads to Generally Capable Agents



   Florensa et al. (2018) propose an adversarial goal gen-        training task distributions that are dynamically generated
eration procedure in which a goal-GAN generates goals for         in response to the agent’s behaviour. Populations of agents
locomotion tasks that the agent must solve. The objective of      are trained sequentially, with each generation of agents
the goal setter is similar to that used in our world-agent co-    distilling from the best agent in the previous generation,
evolution procedure: guarantee that the success probability       iteratively improving the frontier of normalised score per-
is within a preset range. Zhang et al. (2020) choose goals        centiles, whilst redefining the metric itself – an open-ended
where there is high epistemic uncertainty on the Q-function.      learning process.
AMIGo (Campero et al., 2021) also generates a curriculum
                                                                    Combining this environment space with such a learning
of goals for the agent but does so by looking at the current
                                                                  process resulted in agents that appear to have broad ability
number of steps needed by the agent to reach the goal.
                                                                  across our held-out evaluation space, catastrophically failing
   In Asymmetric self-play (OpenAI et al., 2021; Sukhbaatar       on only a small percentage of tasks that are humanly im-
et al., 2018), two agents interact in turn in the environment:    possible. We qualitatively and quantitatively characterised
Alice and Bob. Alice first plays in the environment and           some of the emergent behaviours of this agent and saw
generates a trajectory. From there, Bob can either be tasked      general behavioural heuristics such as experimentation and
with returning the player to its original location, or, in a      success recognition, and the tendency to cooperate more
new episode, reaching the same state that Alice achieved.         with other competent agents, behaviours which appear to
The self reward-play modification (Section 5.3) can be seen       generalise to many out-of-distribution probe tasks. These
as a sequential version of this within a single episode and       behaviours are driven by rich internal representations that
the same agent playing both Alice and Bob.                        we analysed, showing clear representations of the structure
                                                                  and state of the goals they are tasked to follow.
World-agent co-evolution. Our procedure for world-                   These results hint at the ability to train agents, without
agent co-evolution (Section A.1.1) shares similarity with         human demonstrations, which exhibit general capabilities
POET (Wang et al., 2019, 2020) and PAIRED (Dennis et al.,         across vast task spaces. Beyond zero-shot generalisation,
2020). In all cases, the procedure generates a dynamic            the ability to quickly finetune these pretrained agents on
high-dimensional world distribution for agents. In POET, a        complex out-of-distribution tasks was demonstrated clearly.
population of environment-agent pairs is evolved through          We hope the presented methods and results pave the way
time. Agents are continuously trained on their paired en-         for future work on creating ever more adaptive agents that
vironment. Occasionally, agents are transferred to other          are able to transfer to ever more complex tasks.
environments in the population. In PAIRED, two agents are
coevolved: a protagonist agent and an antagonist agent.
The protagonist agent attempts to solve tasks generated by        Author Contributions
the antagonist agent. The antagonist also plays in the gen-
erated environments. The difference between the average           The following lists the main contributions of the authors to
score of the protagonist and the best score of the antagonist     the work presented.
across multiple trials is defined as the regret. The protago-
nist is trained to minimise this regret while the antagonist is   Adam Stooke: Learning process development and
trained to maximise it. Compared with both these methods,         research investigations.
our proposed procedure is simpler: it only requires a single      Anuj Mahajan: Agent analysis.
agent to be trained to solve tasks. We filter levels only based   Catarina Barros: Environment development and visuals.
on the agent’s estimated probability of success. Finally, the     Charlie Deck: Environment development.
use of the world-agent co-evolution process to create the         Jakob Bauer: Infrastructure development, learning process
base distribution for training and evaluation for the remain-     development, research investigations, and technical
der of our learning process is an example of AI-generating        management.
algorithms (Clune, 2019).                                         Jakub Sygnowski: Infrastructure development, agent
                                                                  analysis, and research investigations.
                                                                  Maja Trebacz: Research investigations.
8| Conclusions                                                    Max Jaderberg: Learning process development, research
                                                                  investigations, manuscript, visuals, XLand concept, and
In this work, we introduced an open-ended 3D simulated en-        team management.
vironment space for training and evaluating artificial agents.    Michael Mathieu: Learning process development and
We showed that this environment space, XLand, spans a             research investigations.
vast, diverse, and smooth task space, being composed of           Nat McAleese: Infrastructure development and research
procedurally generated worlds and multiplayer games. We           investigations.
looked to create agents that are generally capable in this        Nathalie Bradley-Schmieg: Program management.
environment space – agents which do not catastrophically          Nathaniel Wong: Environment development and visuals.
fail, are competent on many tasks, and exhibit broad ability      Nicolas Porcel: Environment development.
rather than narrow expertise. An iteratively revised metric       Roberta Raileanu: Research investigations.
of normalised score percentiles on an evaluation set of tasks     Steph Hughes-Fitt: Program management.
was used to characterise general capability, and a learning       Valentin Dalibard: Learning process development, in-
process to drive iterative improvement created. This learn-       frastructure development, research investigations, agent
ing process is composed of agents training with deep RL, on       analysis, and manuscript.

## Page 34

Open-Ended Learning Leads to Generally Capable Agents



Wojciech Marian Czarnecki: Learning process develop-                H. Wallach, H. Larochelle, K. Grauman, N. Cesa-
ment, research investigations, agent analysis, manuscript,          Bianchi, and R. Garnett, editors, Advances in Neu-
visuals, and XLand concept.                                         ral Information Processing Systems, volume 31.
                                                                    Curran Associates, Inc., 2018.       URL https:
All authors shaped the final manuscript.                            //proceedings.neurips.cc/paper/2018/file/
                                                                    cdf1035c34ec380218a8cc9a43d438f9-Paper.
                                                                    pdf.
Acknowledgements
                                                                  D. Balduzzi, M. Garnelo, Y. Bachrach, W. Czarnecki, J. Pero-
We would like to thank Simon Osindero, Guy Lever, and               lat, M. Jaderberg, and T. Graepel. Open-ended learning
Oriol Vinyals for reviewing the manuscript, Satinder Singh          in symmetric zero-sum games. In International Conference
and Koray Kavukcuoglu for support of the project, and Mar-          on Machine Learning, pages 434–443. PMLR, 2019.
cus Wainwright and Tom Hudson for additional environ-
ment art and support. We also thank the wider DeepMind            P. W. Battaglia, J. B. Hamrick, V. Bapst, A. Sanchez-Gonzalez,
research, engineering, and environment teams for the tech-           V. Zambaldi, M. Malinowski, A. Tacchetti, D. Raposo,
nical and intellectual infrastructure upon which this work is        A. Santoro, R. Faulkner, et al. Relational inductive bi-
built.                                                               ases, deep learning, and graph networks. arXiv preprint
                                                                     arXiv:1806.01261, 2018.

References                                                        C. Beattie, J. Z. Leibo, D. Teplyashin, T. Ward, M. Wainwright,
                                                                     H. Küttler, A. Lefrancq, S. Green, V. Valdés, A. Sadik, et al.
G. Alain and Y. Bengio. Understanding intermediate layers            DeepMind Lab. arXiv preprint arXiv:1612.03801, 2016.
  using linear classifier probes. In 5th International Con-
  ference on Learning Representations, ICLR 2017, Toulon,         C. Berner, G. Brockman, B. Chan, V. Cheung, P. Dębiak,
  France, April 24-26, 2017, Workshop Track Proceedings.            C. Dennison, D. Farhi, Q. Fischer, S. Hashme, C. Hesse,
  OpenReview.net, 2017. URL https://openreview.                     et al. Dota 2 with large scale deep reinforcement learning.
  net/forum?id=HJ4-rAVtl.                                           arXiv preprint arXiv:1912.06680, 2019.

M. Andrychowicz, F. Wolski, A. Ray, J. Schneider, R. Fong,        V. Borkar and R. Jain. Risk-constrained Markov decision
  P. Welinder, B. McGrew, J. Tobin, O. Pieter Abbeel,                processes. 49th IEEE Conference on Decision and Control
  and W. Zaremba. Hindsight experience replay. In                   (CDC), pages 2664–2669, 2010.
  I. Guyon, U. V. Luxburg, S. Bengio, H. Wallach,
  R. Fergus, S. Vishwanathan, and R. Garnett, editors,            M. Bowling. Convergence problems of general-sum mul-
  Advances in Neural Information Processing Systems,                tiagent reinforcement learning. In ICML, pages 89–94,
 volume 30. Curran Associates, Inc., 2017. URL https:              2000.
  //proceedings.neurips.cc/paper/2017/file/
  453fadbd8a1a3af50a9df4df899537b5-Paper.                         J. C. Brant and K. O. Stanley. Minimal criterion coevolution:
  pdf.                                                               a new approach to open-ended search. In Proceedings
                                                                     of the Genetic and Evolutionary Computation Conference,
D. Arthur and S. Vassilvitskii. K-means++: The advantages            pages 67–74, 2017.
  of careful seeding. In Proceedings of the Eighteenth Annual
  ACM-SIAM Symposium on Discrete Algorithms, SODA ’07,            A. Campero, R. Raileanu, H. Küttler, J. B. Tenenbaum,
  page 1027–1035, USA, 2007. Society for Industrial and             T. Rocktäschel, and E. Grefenstette. Learning with amigo:
  Applied Mathematics. ISBN 9780898716245.                          Adversarially motivated intrinsic goals. In 9th Interna-
                                                                    tional Conference on Learning Representations, ICLR 2021,
D. Bahdanau, K. Cho, and Y. Bengio. Neural machine trans-           Virtual Event, Austria, May 3-7, 2021. OpenReview.net,
  lation by jointly learning to align and translate. In Y. Ben-     2021. URL https://openreview.net/forum?id=
  gio and Y. LeCun, editors, 3rd International Conference on        ETBc_MIMgoX.
  Learning Representations, ICLR 2015, San Diego, CA, USA,
  May 7-9, 2015, Conference Track Proceedings, 2015. URL          J. Clune. AI-GAs: AI-generating algorithms, an alternate
  http://arxiv.org/abs/1409.0473.                                    paradigm for producing general artificial intelligence.
                                                                     arXiv preprint arXiv:1905.10985, 2019.
B. Baker, I. Kanitscheider, T. M. Markov, Y. Wu, G. Pow-
  ell, B. McGrew, and I. Mordatch. Emergent tool use              C. Colas, P. Oudeyer, O. Sigaud, P. Fournier, and
  from multi-agent autocurricula. In 8th International              M. Chetouani. CURIOUS: intrinsically motivated mod-
  Conference on Learning Representations, ICLR 2020, Ad-            ular multi-goal reinforcement learning. In K. Chaudhuri
  dis Ababa, Ethiopia, April 26-30, 2020. OpenReview.net,           and R. Salakhutdinov, editors, Proceedings of the 36th In-
  2020. URL https://openreview.net/forum?id=                        ternational Conference on Machine Learning, ICML 2019,
  SkxpxJBKwS.                                                       9-15 June 2019, Long Beach, California, USA, volume 97
                                                                    of Proceedings of Machine Learning Research, pages 1331–
D. Balduzzi, K. Tuyls, J. Perolat,            and T. Grae-          1340. PMLR, 2019. URL http://proceedings.mlr.
  pel.   Re-evaluating evaluation.            In S. Bengio,         press/v97/colas19a.html.

## Page 35

Open-Ended Learning Leads to Generally Capable Agents



C. Colas, A. Akakzia, P.-Y. Oudeyer, M. Chetouani, and               and A. Krause, editors, Proceedings of the 35th Interna-
  O. Sigaud. Language-conditioned goal generation: a new             tional Conference on Machine Learning, volume 80 of Pro-
  approach to language grounding for RL. arXiv preprint              ceedings of Machine Learning Research, pages 1515–1528.
  arXiv:2006.07043, 2020.                                            PMLR, 10–15 Jul 2018. URL http://proceedings.
                                                                     mlr.press/v80/florensa18a.html.
C. E. Connor. Friends and grandmothers. Nature, 435(7045):
  1036–1037, 2005.                                              T. Furlanello, Z. Lipton, M. Tschannen, L. Itti, and A. Anand-
                                                                   kumar. Born again neural networks. In International Con-
W. M. Czarnecki, R. Pascanu, S. Osindero, S. Jayakumar,            ference on Machine Learning, pages 1607–1616. PMLR,
 G. Swirszcz, and M. Jaderberg. Distilling policy distilla-        2018.
  tion. In The 22nd International Conference on Artificial
  Intelligence and Statistics, pages 1331–1340. PMLR, 2019.     M. Garnelo, W. M. Czarnecki, S. Liu, D. Tirumala, J. Oh,
                                                                 G. Gidel, H. van Hasselt, and D. Balduzzi. Pick your bat-
W. M. Czarnecki, G. Gidel, B. Tracey, K. Tuyls, S. Omid-          tles: Interaction graphs as population-level objectives for
  shafiei, D. Balduzzi, and M. Jaderberg. Real world games        strategic diversity. In Proceedings of the 20th International
  look like spinning tops. In H. Larochelle, M. Ranzato,         Conference on Autonomous Agents and MultiAgent Systems,
  R. Hadsell, M. F. Balcan, and H. Lin, editors, Advances in      pages 1501–1503, 2021.
  Neural Information Processing Systems, volume 33, pages
                                                                G. Goh, N. C. †, C. V. †, S. Carter, M. Petrov, L. Schubert,
 17443–17454. Curran Associates, Inc., 2020. URL https:
                                                                  A. Radford, and C. Olah. Multimodal neurons in artificial
  //proceedings.neurips.cc/paper/2020/file/
                                                                  neural networks. Distill, 2021. doi: 10.23915/distill.
  ca172e964907a97d5ebd876bfdd4adbd-Paper.
                                                                  00030. https://distill.pub/2021/multimodal-neurons.
  pdf.
                                                                I. Goodfellow, J. Pouget-Abadie, M. Mirza, B. Xu, D. Warde-
B. A. Davey and H. A. Priestley. Introduction to lattices and      Farley, S. Ozair, A. Courville, and Y. Bengio. Generative
  order. Cambridge university press, 2002.                         adversarial nets.      In Z. Ghahramani, M. Welling,
                                                                   C. Cortes, N. Lawrence, and K. Q. Weinberger, editors,
DeepMind. Sonnet. https://github.com/deepmind/
                                                                   Advances in Neural Information Processing Systems,
  sonnet, 2020.                                                    volume 27. Curran Associates, Inc., 2014. URL https:
E. Delage and S. Mannor. Percentile optimization for Markov
                                                                     //proceedings.neurips.cc/paper/2014/file/
   decision processes with parameter uncertainty. Oper.
                                                                     5ca3e9b122f61f8f06494c97b1afccf3-Paper.
   Res., 58(1):203–213, Jan. 2010. ISSN 0030-364X. doi:
                                                                     pdf.
   10.1287/opre.1080.0685. URL https://doi.org/10.              A. Graves, M. G. Bellemare, J. Menick, R. Munos, and
   1287/opre.1080.0685.                                           K. Kavukcuoglu. Automated curriculum learning for neu-
                                                                  ral networks. In Proceedings of the 34th International
M. Dennis, N. Jaques, E. Vinitsky, A. Bayen, S. Russell,          Conference on Machine Learning - Volume 70, ICML’17,
 A. Critch, and S. Levine. Emergent complexity and                page 1311–1320. JMLR.org, 2017.
  zero-shot transfer via unsupervised environment
  design. In H. Larochelle, M. Ranzato, R. Hadsell,             D. Grbic, R. B. Palm, E. Najarro, C. Glanois, and S. Risi.
  M. F. Balcan, and H. Lin, editors, Advances in Neural           Evocraft: A new challenge for open-endedness. CoRR,
  Information Processing Systems, volume 33, pages 13049–         abs/2012.04751, 2020. URL https://arxiv.org/
 13061. Curran Associates, Inc., 2020. URL https:                 abs/2012.04751.
  //proceedings.neurips.cc/paper/2020/file/
  985e9a46e10005356bbaf194249f6856-Paper.                       M. Gumin.        Wave Function Collapse Algorithm,
  pdf.                                                           2016.           URL https://github.com/mxgmn/
                                                                     WaveFunctionCollapse.
M. Fang, T. Zhou, Y. Du, L. Han, and Z. Zhang.
 Curriculum-guided hindsight experience replay.                 D.     Ha.         Generating abstract patterns          with
  In H. Wallach, H. Larochelle, A. Beygelzimer,                      TensorFlow.       blog.otoro.net, 2016.             URL
  F. d'Alché-Buc, E. Fox, and R. Garnett, editors, Ad-               https://blog.otoro.net/2016/03/25/
  vances in Neural Information Processing Systems,                   generating-abstract-patterns-with-tensorflow/.
 volume 32. Curran Associates, Inc., 2019. URL https:           J. A. Hanley and B. J. McNeil. The meaning and use of
  //proceedings.neurips.cc/paper/2019/file/                        the area under a receiver operating characteristic (ROC)
  83715fd4755b33f9c3958e1a9ee221e1-Paper.                          curve. Radiology, 143(1):29–36, 1982.
  pdf.
                                                                K. He, X. Zhang, S. Ren, and J. Sun. Deep residual learning
J. A. Filar, D. Krass, and K. W. Ross. Percentile perfor-          for image recognition. In Proceedings of the IEEE conference
   mance criteria for limiting average Markov decision pro-       on computer vision and pattern recognition, pages 770–778,
   cesses. IEEE Transactions on Automatic Control, 40(1):         2016.
   2–10, 1995.
                                                                J. Heinrich and D. Silver. Deep reinforcement learning from
C. Florensa, D. Held, X. Geng, and P. Abbeel. Automatic goal       self-play in imperfect-information games. arXiv preprint
   generation for reinforcement learning agents. In J. Dy          arXiv:1603.01121, 2016.

## Page 36

Open-Ended Learning Leads to Generally Capable Agents



M. Hessel, H. Soyer, L. Espeholt, W. Czarnecki, S. Schmitt,        D. P. Kingma and M. Welling. Auto-encoding variational
  and H. van Hasselt. Multi-task deep reinforcement learn-           bayes. In Y. Bengio and Y. LeCun, editors, 2nd Inter-
  ing with popart. In Proceedings of the AAAI Conference on          national Conference on Learning Representations, ICLR
  Artificial Intelligence, volume 33, pages 3796–3803, 2019.         2014, Banff, AB, Canada, April 14-16, 2014, Confer-
                                                                     ence Track Proceedings, 2014. URL http://arxiv.org/
S. Hochreiter and J. Schmidhuber. Long short-term memory.            abs/1312.6114.
   Neural computation, 9(8):1735–1780, 1997.

A. Jabri, K. Hsu, A. Gupta, B. Eysenbach, S. Levine,               D. J. Klein and M. Randić. Resistance distance. Journal of
  and C. Finn. Unsupervised curricula for visual meta-               mathematical chemistry, 12(1):81–95, 1993.
  reinforcement learning. In H. Wallach, H. Larochelle,
  A. Beygelzimer, F. d'Alché-Buc, E. Fox, and R. Garnett,          T. Kohonen. Self-organized formation of topologically cor-
  editors, Advances in Neural Information Processing Systems,         rect feature maps. Biological cybernetics, 43(1):59–69,
  volume 32. Curran Associates, Inc., 2019. URL https:               1982.
  //proceedings.neurips.cc/paper/2019/file/
                                                                   M. Lanctot, V. Zambaldi, A. Gruslys, A. Lazaridou, K. Tuyls,
  d5a28f81834b6df2b6db6d3e5e2635c7-Paper.
                                                                    J. Pérolat, D. Silver, and T. Graepel. A unified game-
  pdf.
                                                                     theoretic approach to multiagent reinforcement learn-
M. Jaderberg, V. Dalibard, S. Osindero, W. M. Czarnecki,             ing. In Proceedings of the 31st International Conference
 J. Donahue, A. Razavi, O. Vinyals, T. Green, I. Dunning,            on Neural Information Processing Systems, NIPS’17, page
  K. Simonyan, et al. Population based training of neural           4193–4206, Red Hook, NY, USA, 2017. Curran Associates
  networks. arXiv preprint arXiv:1711.09846, 2017a.                  Inc. ISBN 9781510860964.

M. Jaderberg, V. Mnih, W. M. Czarnecki, T. Schaul, J. Z.           J. Z. Leibo, V. F. Zambaldi, M. Lanctot, J. Marecki, and
  Leibo, D. Silver, and K. Kavukcuoglu. Reinforcement                 T. Graepel. Multi-agent reinforcement learning in sequen-
  learning with unsupervised auxiliary tasks. In 5th In-              tial social dilemmas. In K. Larson, M. Winikoff, S. Das, and
  ternational Conference on Learning Representations, ICLR            E. H. Durfee, editors, Proceedings of the 16th Conference on
  2017, Toulon, France, April 24-26, 2017, Conference                 Autonomous Agents and MultiAgent Systems, AAMAS 2017,
 Track Proceedings. OpenReview.net, 2017b. URL https:                 São Paulo, Brazil, May 8-12, 2017, pages 464–473. ACM,
 //openreview.net/forum?id=SJ6yPD5xg.                                 2017. URL http://dl.acm.org/citation.cfm?id=
                                                                      3091194.
M. Jaderberg, W. M. Czarnecki, I. Dunning, L. Marris,
 G. Lever, A. G. Castaneda, C. Beattie, N. C. Rabinowitz,
                                                                   J. Z. Leibo, E. Hughes, M. Lanctot, and T. Graepel. Au-
 A. S. Morcos, A. Ruderman, et al. Human-level perfor-
                                                                      tocurricula and the emergence of innovation from so-
  mance in 3d multiplayer games with population-based
                                                                      cial interaction: A manifesto for multi-agent intelligence
  reinforcement learning. Science, 364(6443):859–865,
                                                                      research. CoRR, abs/1903.00742, 2019. URL http:
 2019.
                                                                      //arxiv.org/abs/1903.00742.
M. Jiang, E. Grefenstette, and T. Rocktäschel. Prioritized
  level replay. CoRR, abs/2010.03934, 2020. URL https:             S. Lloyd. Least squares quantization in PCM. IEEE Trans. Inf.
 //arxiv.org/abs/2010.03934.                                          Theor., 28(2):129–137, Sept. 2006. ISSN 0018-9448. doi:
                                                                      10.1109/TIT.1982.1056489. URL https://doi.org/
N. Justesen, R. R. Torrado, P. Bontrager, A. Khalifa, J. To-          10.1109/TIT.1982.1056489.
  gelius, and S. Risi. Illuminating generalization in deep
  reinforcement learning through procedural level gener-           R. Lowe, Y. Wu, A. Tamar, J. Harb, P. Abbeel, and I. Mordatch.
  ation. NeurIPS 2018 Workshop on Deep Reinforcement                  Multi-agent actor-critic for mixed cooperative-competitive
  Learning, 2018.                                                     environments. In Proceedings of the 31st International Con-
                                                                      ference on Neural Information Processing Systems, NIPS’17,
I. Kanitscheider, J. Huizinga, D. Farhi, W. H. Guss,                  page 6382–6393, Red Hook, NY, USA, 2017. Curran As-
   B. Houghton, R. Sampedro, P. Zhokhov, B. Baker, A. Ecof-           sociates Inc. ISBN 9781510860964.
   fet, J. Tang, O. Klimov, and J. Clune. Multi-task curricu-
   lum learning in a complex, visual, hard-exploration do-         A. Mahajan, T. Rashid, M. Samvelyan, and S. Whiteson.
   main: Minecraft. CoRR, abs/2106.14876, 2021. URL                  MAVEN: Multi-agent variational exploration. In Advances
   https://arxiv.org/abs/2106.14876.                                 in Neural Information Processing Systems, pages 7613–
F. Kaplan and P.-Y. Oudeyer. In search of the neural circuits of     7624, 2019.
   intrinsic motivation. Frontiers in Neuroscience, 1:17, 2007.
   ISSN 1662-453X. doi: 10.3389/neuro.01.1.1.017.2007.             L. Marris, P. Muller, M. Lanctot, K. Tuyls, and T. Graepel.
   URL https://www.frontiersin.org/article/10.                        Multi-agent training beyond zero-sum with correlated
   3389/neuro.01.1.1.017.2007.                                        equilibrium meta-solvers. In M. Meila and T. Zhang,
                                                                      editors, Proceedings of the 38th International Conference
A. Khalifa, P. Bontrager, S. Earle, and J. Togelius. PCGRL:           on Machine Learning, ICML 2021, 18-24 July 2021, Virtual
  procedural content generation via reinforcement learning.           Event, volume 139 of Proceedings of Machine Learning
  CoRR, abs/2001.09212, 2020. URL https://arxiv.                      Research, pages 7480–7491. PMLR, 2021. URL http://
  org/abs/2001.09212.                                                 proceedings.mlr.press/v139/marris21a.html.

## Page 37

Open-Ended Learning Leads to Generally Capable Agents



T. Matiisen, A. Oliver, T. Cohen, and J. Schulman.                R. Penrose. A generalized inverse for matrices. In Mathe-
  Teacher–student curriculum learning. IEEE Transactions            matical proceedings of the Cambridge philosophical society,
  on Neural Networks and Learning Systems, 31(9):3732–              volume 51, pages 406–413. Cambridge University Press,
  3740, 2020. doi: 10.1109/TNNLS.2019.2934906.                      1955.

H. B. McMahan, G. J. Gordon, and A. Blum. Planning in             V. Pong, M. Dalal, S. Lin, A. Nair, S. Bahl, and S. Levine.
  the presence of cost functions controlled by an adver-             Skew-fit: State-covering self-supervised reinforcement
  sary. In Proceedings of the 20th International Conference          learning. In Proceedings of the 37th International Confer-
  on Machine Learning (ICML-03), pages 536–543, 2003.                ence on Machine Learning, ICML 2020, 13-18 July 2020,
                                                                     Virtual Event, volume 119 of Proceedings of Machine Learn-
A. Mirhoseini, A. Goldie, M. Yazgan, J. W. Jiang, E. Songhori,       ing Research, pages 7783–7792. PMLR, 2020. URL http:
   S. Wang, Y.-J. Lee, E. Johnson, O. Pathak, A. Nazi, et al. A     //proceedings.mlr.press/v119/pong20a.html.
   graph placement methodology for fast chip design. Nature,
   594(7862):207–212, 2021.                                       R. Portelas, C. Colas, K. Hofmann, and P.-Y. Oudeyer.
                                                                    Teacher algorithms for curriculum learning of deep RL in
V. Mnih, K. Kavukcuoglu, D. Silver, A. A. Rusu, J. Veness,
                                                                    continuously parameterized environments. In Conference
   M. G. Bellemare, A. Graves, M. Riedmiller, A. K. Fidje-
                                                                    on Robot Learning, pages 835–853. PMLR, 2020a.
   land, G. Ostrovski, et al. Human-level control through
   deep reinforcement learning. Nature, 518(7540):529–            R. Portelas, C. Colas, L. Weng, K. Hofmann, and P.-Y.
   533, 2015.                                                       Oudeyer. Automatic curriculum learning for deep RL:
A. V. Nair, V. Pong, M. Dalal, S. Bahl, S. Lin, and                 A short survey. In C. Bessiere, editor, Proceedings of the
  S. Levine. Visual reinforcement learning with imag-               Twenty-Ninth International Joint Conference on Artificial
  ined goals. In S. Bengio, H. Wallach, H. Larochelle,              Intelligence, IJCAI-20, pages 4819–4825. International
  K. Grauman, N. Cesa-Bianchi, and R. Garnett, editors,             Joint Conferences on Artificial Intelligence Organization,
  Advances in Neural Information Processing Systems,                7 2020b. doi: 10.24963/ijcai.2020/671. URL https://
  volume 31. Curran Associates, Inc., 2018. URL https:              doi.org/10.24963/ijcai.2020/671. Survey track.
  //proceedings.neurips.cc/paper/2018/file/
                                                                  L. Prashanth and M. Ghavamzadeh. Actor-critic algorithms
  7ec69dd44416c46745f6edd947b470cd-Paper.
                                                                     for risk-sensitive MDPs. In Proceedings of the 26th In-
  pdf.
                                                                     ternational Conference on Neural Information Processing
G. Nangue Tasse, S. James, and B. Rosman.           A                Systems-Volume 1, pages 252–260, 2013.
  boolean task algebra for reinforcement learning.
  In H. Larochelle, M. Ranzato, R. Hadsell, M. F.                 R. Q. Quiroga, L. Reddy, G. Kreiman, C. Koch, and I. Fried.
  Balcan, and H. Lin, editors, Advances in Neural                   Invariant visual representation by single neurons in the
  Information Processing Systems, volume 33, pages                  human brain. Nature, 435(7045):1102–1107, 2005.
  9497–9507. Curran Associates, Inc., 2020. URL https:
                                                                  S. Racanière, A. K. Lampinen, A. Santoro, D. P. Reichert,
  //proceedings.neurips.cc/paper/2020/file/
                                                                     V. Firoiu, and T. P. Lillicrap. Automated curriculum gen-
  6ba3af5d7b2790e73f0de32e5c8c1798-Paper.
                                                                     eration through setter-solver interactions. In 8th Inter-
  pdf.
                                                                     national Conference on Learning Representations, ICLR
J. F. Nash et al. Equilibrium points in n-person games. Pro-         2020, Addis Ababa, Ethiopia, April 26-30, 2020. Open-
   ceedings of the national academy of sciences, 36(1):48–49,        Review.net, 2020. URL https://openreview.net/
   1950.                                                             forum?id=H1e0Wp4KvH.

F. Nielsen. Closed-form information-theoretic divergences         D. Robinson and D. Goforth. The topology of the 2x2 games:
   for statistical mixtures. In Proceedings of the 21st Inter-      a new periodic table, volume 3. Psychology Press, 2005.
   national Conference on Pattern Recognition (ICPR2012),
   pages 1723–1726. IEEE, 2012.                                   A. A. Rusu, N. C. Rabinowitz, G. Desjardins, H. Soyer,
                                                                    J. Kirkpatrick, K. Kavukcuoglu, R. Pascanu, and R. Had-
OpenAI, I. Akkaya, M. Andrychowicz, M. Chociej, M. Litwin,          sell. Progressive neural networks. arXiv preprint
  B. McGrew, A. Petron, A. Paino, M. Plappert, G. Powell,           arXiv:1606.04671, 2016.
  R. Ribas, J. Schneider, N. Tezak, J. Tworek, P. Welinder,
  L. Weng, Q. Yuan, W. Zaremba, and L. Zhang. Solving             T. Schaul, D. Horgan, K. Gregor, and D. Silver. Universal
  rubik’s cube with a robot hand. CoRR, abs/1910.07113,              value function approximators. In F. Bach and D. Blei,
  2019. URL http://arxiv.org/abs/1910.07113.                         editors, Proceedings of the 32nd International Conference
                                                                     on Machine Learning, volume 37 of Proceedings of Machine
OpenAI, M. Plappert, R. Sampedro, T. Xu, I. Akkaya,                  Learning Research, pages 1312–1320, Lille, France, 07–
 V. Kosaraju, P. Welinder, R. D’Sa, A. Petron, H. P.                 09 Jul 2015. PMLR. URL http://proceedings.mlr.
  de Oliveira Pinto, A. Paino, H. Noh, L. Weng, Q. Yuan,             press/v37/schaul15.html.
 C. Chu, and W. Zaremba. Asymmetric self-play for au-
  tomatic goal discovery in robotic manipulation. CoRR,           T. Schaul, J. Quan, I. Antonoglou, and D. Silver. Prioritized
  abs/2101.04882, 2021. URL https://arxiv.org/                       experience replay. In International Conference on Learning
  abs/2101.04882.                                                    Representations, Puerto Rico, 2016.

## Page 38

Open-Ended Learning Leads to Generally Capable Agents



J. Schmidhuber. Formal theory of creativity, fun, and in-        H. F. Song, A. Abdolmaleki, J. T. Springenberg, A. Clark,
   trinsic motivation (1990–2010). IEEE Transactions on            H. Soyer, J. W. Rae, S. Noury, A. Ahuja, S. Liu, D. Tiru-
   Autonomous Mental Development, 2(3):230–247, 2010.              mala, N. Heess, D. Belov, M. A. Riedmiller, and M. M.
                                                                   Botvinick. V-MPO: on-policy maximum a posteriori policy
J. Schmidhuber. Powerplay: Training an increasingly general        optimization for discrete and continuous control. In 8th
   problem solver by continually searching for the simplest        International Conference on Learning Representations, ICLR
   still unsolvable problem. Frontiers in psychology, 4:313,       2020, Addis Ababa, Ethiopia, April 26-30, 2020. Open-
   2013.                                                           Review.net, 2020. URL https://openreview.net/
                                                                   forum?id=SylOlp4FvH.
S. Schmitt, J. J. Hudson, A. Zidek, S. Osindero, C. Doersch,
   W. M. Czarnecki, J. Z. Leibo, H. Kuttler, A. Zisserman,       K. O. Stanley. Compositional pattern producing networks:
   K. Simonyan, et al. Kickstarting deep reinforcement learn-      A novel abstraction of development. Genetic Program-
   ing. arXiv preprint arXiv:1803.03835, 2018.                     ming and Evolvable Machines, 8(2):131–162, June 2007a.
                                                                   ISSN 1389-2576. doi: 10.1007/s10710-007-9028-8. URL
B. Scholkopf. The kernel trick for distances. Advances in          https://doi.org/10.1007/s10710-007-9028-8.
  neural information processing systems, pages 301–307,
                                                                 K. O. Stanley. Compositional pattern producing networks: A
  2001.
                                                                    novel abstraction of development. Genetic programming
                                                                    and evolvable machines, 8(2):131–162, 2007b.
B. Schölkopf, A. Smola, and K.-R. Müller. Nonlinear com-
  ponent analysis as a kernel eigenvalue problem. Neural         K. O. Stanley and R. Miikkulainen. Evolving neural net-
  computation, 10(5):1299–1319, 1998.                              works through augmenting topologies. Evolutionary Com-
                                                                   putation, 10(2):99–127, June 2002. ISSN 1063-6560.
J. Schrum, V. Volz, and S. Risi. CPPN2GAN: Combining               doi: 10.1162/106365602320169811. URL https://
   compositional pattern producing networks and gans for           doi.org/10.1162/106365602320169811.
   large-scale pattern generation. In Proceedings of the 2020
   Genetic and Evolutionary Computation Conference, GECCO        S. Sukhbaatar, Z. Lin, I. Kostrikov, G. Synnaeve, A. Szlam,
   ’20, page 139–147, New York, NY, USA, 2020. Association          and R. Fergus. Intrinsic motivation and automatic cur-
   for Computing Machinery. ISBN 9781450371285. doi:                ricula via asymmetric self-play. In 6th International Con-
   10.1145/3377930.3389822. URL https://doi.org/                    ference on Learning Representations, ICLR 2018, Vancou-
   10.1145/3377930.3389822.                                         ver, BC, Canada, April 30 - May 3, 2018, Conference
                                                                    Track Proceedings. OpenReview.net, 2018. URL https:
J. Schwarz, W. Czarnecki, J. Luketina, A. Grabska-Barwinska,        //openreview.net/forum?id=SkT5Yg-RZ.
   Y. W. Teh, R. Pascanu, and R. Hadsell. Progress & com-
   press: A scalable framework for continual learning. In        A. Tamar, D. Di Castro, and S. Mannor. Policy gradients
   International Conference on Machine Learning, pages 4528–       with variance related risk criteria. In Proceedings of the
   4537. PMLR, 2018.                                               29th International Coference on International Conference
                                                                   on Machine Learning, ICML’12, page 1651–1658, Madison,
P. G. Sessa, I. Bogunovic, A. Krause, and M. Kamgarpour.           WI, USA, 2012. Omnipress. ISBN 9781450312851.
   Contextual games: Multi-agent learning with side infor-
                                                                 Y. Teh, V. Bapst, W. M. Czarnecki, J. Quan, J. Kirk-
   mation. Advances in Neural Information Processing Systems,
                                                                   patrick, R. Hadsell, N. Heess, and R. Pascanu. Dis-
   33, 2020.
                                                                   tral: Robust multitask reinforcement learning.    In
                                                                   I. Guyon, U. V. Luxburg, S. Bengio, H. Wallach,
N. Shaker, J. Togelius, and M. J. Nelson. Procedural content
                                                                   R. Fergus, S. Vishwanathan, and R. Garnett, editors,
  generation in games. Springer, 2016.
                                                                   Advances in Neural Information Processing Systems,
                                                                   volume 30. Curran Associates, Inc., 2017. URL https:
Y. Shoham, R. Powers, and T. Grenager. If multi-agent
                                                                   //proceedings.neurips.cc/paper/2017/file/
   learning is the answer, what is the question? Artificial
                                                                   0abdc563a06105aee3c6136871c9f4d1-Paper.
   intelligence, 171(7):365–377, 2007.
                                                                   pdf.
D. Silver, A. Huang, C. J. Maddison, A. Guez, L. Sifre, G. Van   E. Todorov. Compositionality of optimal control laws. Ad-
  Den Driessche, J. Schrittwieser, I. Antonoglou, V. Panneer-       vances in neural information processing systems, 22:1856–
  shelvam, M. Lanctot, et al. Mastering the game of Go             1864, 2009.
  with deep neural networks and tree search. Nature, 529
  (7587):484–489, 2016.                                          J. Togelius and J. Schmidhuber. An experiment in automatic
                                                                    game design. In 2008 IEEE Symposium on Computational
D. Silver, J. Schrittwieser, K. Simonyan, I. Antonoglou,            Intelligence and Games, CIG 2008, 2008 IEEE Symposium
  A. Huang, A. Guez, T. Hubert, L. Baker, M. Lai, A. Bolton,        on Computational Intelligence and Games, CIG 2008,
  et al. Mastering the game of Go without human knowl-              pages 111–118, 2008. ISBN 9781424429745. doi: 10.
  edge. Nature, 550(7676):354–359, 2017.                            1109/CIG.2008.5035629. Copyright: Copyright 2009
                                                                    Elsevier B.V., All rights reserved.; 2008 IEEE Symposium
B. W. Silverman. Density estimation for statistics and data         on Computational Intelligence and Games, CIG 2008 ;
  analysis. Routledge, 2018.                                        Conference date: 15-12-2008 Through 18-12-2008.

## Page 39

Open-Ended Learning Leads to Generally Capable Agents



L. Van der Maaten and G. Hinton. Visualizing data using            non-parametric discriminative rewards. In 7th Interna-
   t-SNE. Journal of machine learning research, 9(11), 2008.       tional Conference on Learning Representations, ICLR 2019,
                                                                   New Orleans, LA, USA, May 6-9, 2019. OpenReview.net,
H. van Hasselt, A. Guez, M. Hessel, V. Mnih, and D. Silver.        2019. URL https://openreview.net/forum?id=
  Learning values across many orders of magnitude. In              r1eVMnA9K7.
  Proceedings of the 30th International Conference on Neural
  Information Processing Systems, NIPS’16, page 4294–4302,       Y. Zhang, T. Xiang, T. M. Hospedales, and H. Lu. Deep
  Red Hook, NY, USA, 2016. Curran Associates Inc. ISBN              mutual learning. In Proceedings of the IEEE Conference
  9781510838819.                                                    on Computer Vision and Pattern Recognition, pages 4320–
                                                                   4328, 2018.
B. Van Niekerk, S. James, A. Earle, and B. Rosman. Compos-
   ing value functions in reinforcement learning. In Interna-    Y. Zhang, P. Abbeel, and L. Pinto.     Automatic cur-
   tional Conference on Machine Learning, pages 6401–6409.         riculum learning through value disagreement.     In
   PMLR, 2019.                                                     H. Larochelle, M. Ranzato, R. Hadsell, M. Balcan,
                                                                   and H. Lin, editors, Advances in Neural Information
A. Vezhnevets, Y. Wu, M. Eckstein, R. Leblond, and J. Z.           Processing Systems 33: Annual Conference on Neural
  Leibo. Options as responses: Grounding behavioural hier-         Information Processing Systems 2020, NeurIPS 2020,
  archies in multi-agent reinforcement learning. In Interna-       December 6-12, 2020, virtual, 2020. URL https:
  tional Conference on Machine Learning, pages 9733–9742.          //proceedings.neurips.cc/paper/2020/hash/
  PMLR, 2020.                                                      566f0ea4f6c2e947f36795c8f58ba901-Abstract.
                                                                   html.
O. Vinyals, I. Babuschkin, W. M. Czarnecki, M. Mathieu,
  A. Dudzik, J. Chung, D. H. Choi, R. Powell, T. Ewalds,
  P. Georgiev, et al. Grandmaster level in starcraft ii using
  multi-agent reinforcement learning. Nature, 575(7782):
  350–354, 2019.

V. Volz, J. Schrum, J. Liu, S. M. Lucas, A. Smith, and
  S. Risi. Evolving mario levels in the latent space of a
  deep convolutional generative adversarial network. In
  Proceedings of the Genetic and Evolutionary Computation
  Conference, GECCO ’18, page 221–228, New York, NY,
  USA, 2018. Association for Computing Machinery. ISBN
  9781450356183. doi: 10.1145/3205455.3205517. URL
  https://doi.org/10.1145/3205455.3205517.

R. Wang, J. Lehman, J. Clune, and K. O. Stanley. POET: open-
   ended coevolution of environments and their optimized
   solutions. In A. Auger and T. Stützle, editors, Proceedings
  of the Genetic and Evolutionary Computation Conference,
  GECCO 2019, Prague, Czech Republic, July 13-17, 2019,
   pages 142–151. ACM, 2019. doi: 10.1145/3321707.
  3321799. URL https://doi.org/10.1145/3321707.
   3321799.

R. Wang, J. Lehman, A. Rawal, J. Zhi, Y. Li, J. Clune, and
  K. O. Stanley. Enhanced POET: open-ended reinforce-
  ment learning through unbounded invention of learning
  challenges and their solutions. In Proceedings of the 37th
  International Conference on Machine Learning, ICML 2020,
  13-18 July 2020, Virtual Event, volume 119 of Proceedings
  of Machine Learning Research, pages 9940–9951. PMLR,
  2020. URL http://proceedings.mlr.press/v119/
  wang20l.html.

T. Ward, A. Bolt, N. Hemmings, S. Carter, M. Sanchez,
  R. Barreira, S. Noury, K. Anderson, J. Lemmon, J. Coe,
  P. Trochim, T. Handley, and A. Bolton. Using Unity to help
  solve intelligence, 2020. URL https://arxiv.org/
  abs/2011.09294.

D. Warde-Farley, T. V. de Wiele, T. D. Kulkarni, C. Ionescu,
  S. Hansen, and V. Mnih. Unsupervised control through

## Page 40

Open-Ended Learning Leads to Generally Capable Agents



                                                                      Objects An object’s initial position in the world is deter-
                                                                      mined by sampling from a 2D probability map corresponding
                                                                      to the top-down map of the world topology, with non-zero
                                                                      values in the playable area of the world, and subsequently
                                                                      positioning the object in 3D at the floor level at the sampled
                                                                      2D point. The probability map is given by a fixed parame-
                                                                      ter Compositional Pattern-Producing Network (CPPN) (Ha,
                                                                      2016; Stanley, 2007b) which takes in the 2D position, height,
                                                                      and tile identity at each position in the map, and a position-
                                                                      independent latent variable associated with the instance of
                                                                      the object. This allows the probability of object placement to
                                                                      be associated with certain floors, elements of the topology,
                                                                      absolute or relative locations, in a highly non-linear manner
                                                                      determined by the latent variable. Object instances have a
                                                                      randomly sampled size, a colour, and a shape. There are
                                                                      three colours – black, purple, yellow – and four shapes –
                                                                      cube, sphere, pyramid, slab. Object locations can be sam-
                                                                      pled independently as per the process previously described,
                                                                      or in spatial groups clustered by shape or colour.


                                                                      Conditional world generation The mechanisms de-
                                                                      scribed so far allow us to create a world generating func-
                                                                      tion, where each world sample is drawn independently
Figure 31 | Worlds can be generated conditioned on an existing        w ∼ 𝑃 W (·). However, it is also possible to condition the
world. This allows smooth variation of worlds. This figures shows     world sampling such that a new world ŵ ∼ 𝑃 W (w) is simi-
three examples of this process, with each column showing an initial   lar to a given world w. To achieve this for the topology, we
seed world and the rows showing two steps of conditional world        can bias the initial probability over each grid location by
generation.
                                                                      the delta function of the conditioned worlds topology. For
                                                                      the object and player locations we add Gaussian noise to
                                                                      the latent variable associated with each object and player,
A| Appendix                                                           and for all other categorically sampled quantities we resam-
                                                                      ple. Some examples of this process is shown in Figure 31.
A.1| Worlds                                                           We show in Section 3.1 that this results in the ability to
                                                                      smoothly vary worlds and can be used to generate worlds
A.1.1| Procedural World Generation                                    via an evolutionary process.

Figure 32 gives an overview of the generation process which
we now describe in more detail for each of the components.            Game conditioned worlds We can also condition the gen-
                                                                      eration of worlds such that a particular game G is achievable
                                                                      given the topology and layout of objects. We define a func-
                                                                      tion wG = 𝑓 (w, G) which takes an existing world w and a
Topology Tile assignments are procedurally generated us-              game G and returns a new world wG such that all players,
ing the Wave Function Collapse algorithm (WFC) (Gumin,                objects, and topological elements (e.g. floors) referenced in
2016). WFC acts as a constraint satisfaction algorithm, act-          the game will be present and exposed in the playable area.
ing on a set of tiles which correspond to 3D geometry such
as floor elements of different heights, ramps, and diagonal
                                                                      World-agent co-evolution Whilst our procedural world
floor pieces with associated connectivity rules. WFC itera-
                                                                      generation function 𝑃 W (·) has a vast and diverse support,
tively samples a grid location, samples a tile to be assigned
                                                                      it is interesting to consider how to shift the distribution
to that location, and then updates each remaining grid loca-
                                                                      towards more interesting worlds, particularly those that
tions’ probability distribution over what tiles can be sampled
                                                                      may pose navigational challenges to players. To explore
given the constraints defined by tile connectivity rules. This
                                                                      this, we created an RL training process to train an agent
process repeats, and ends when all grid locations have an
                                                                      to maximise reward on a dynamic set of worlds, but with
assigned tile. The largest connected component of exposed
                                                                      a static game which always consist of a single player (the
floor is defined as the playable area of the world. Finally, a
                                                                      agent) with the goal “Be near a yellow cube”. Our procedure
random scaling of the three dimensions of the tile elements
                                                                      maintains two sets of worlds which dynamically change as
is performed to create non-cuboidal tile elements, and ran-
                                                                      the agent trains: the train set and the evaluate set. When the
dom lighting applied (location, direction, intensity, hue).
                                                                      agent requests a world to train on, we sample one uniformly
We additionally randomly apply reflections of topology to
                                                                      from the train set.
sometimes create symmetric worlds. The result is the ability
to procedurally generate a wide variety of convex topologies            The train set initially contains only a world consisting
composed of varied yet coherent structures.                           of an open room (Figure 33 (left)) and the evaluate set

## Page 41

Open-Ended Learning Leads to Generally Capable Agents




Figure 32 | The steps of procedural world generation. The process is conditioned on a seed and optionally an existing world to be similar to.
Wave Function Collapse (Gumin, 2016) acting on a tileset of primitive building blocks creates a height map of the topology. Additionally,
for each object and player, a CPPN (Ha, 2016; Stanley, 2007b) creates a probability map for the entity’s initial spawn location. These
elements are combined in the Unity game engine to produce the playable world.


is set to be empty. An evolutionary algorithm governs                        them.
the progression of the train worlds similarly to criterion                 • there is no path that leads from 𝐴 outside (and thus
co-evolution (Brant and Stanley, 2017). At regular inter-                    there are no irreversible decisions of leaving the region).
vals, our procedure attempts to generate a new world to
add to the train set. It selects a random world from the                Due to the complexity of this task, we provide a lower and
existing train set. It then mutates this world using the                upper bound rather than the exact number of worlds. The
conditional world generation process described previously,              upper bound is trivial: we have 6 possible flat tiles (one
wchild ∼ 𝑃 W (wparent ). This new world is added into the               per level), 4 possible orientations of ramps and 4 possible
evaluate set. To evaluate a world in the evaluate set, we               orientations of "diagonal tile". Consequently, we have at
make the agent play in the world for 100 episodes. None of              most 6𝑤 ·ℎ · (1 + 4 + 4) 𝑤 ·ℎ such worlds. We now turn our
these episodes are used for RL training. If the agent scores            attention to a lower bound. Let us take a world and focus on
a reward in at least one episode but less than half of the 100          every other tile (and thus operate on the d 𝑤 2 e × d 2 e subgrid,
                                                                                                                              ℎ

episodes, the corresponding world is added to the train set.            w , see Figure 34). We argue that if after assigning floor
                                                                           0

For each world in the train set, we also monitor the agent              levels to each point in this subgrid the resulting graph 𝐺w0
scores across the last 100 episodes and discard the world if            has a single strongly connected component (SCC), then
the agent does not still meet this criterion.                           there exists at least one world in the full grid that satisfies
                                                                        the desiderata. Because the graph is strongly connected
   The agent is therefore continually training on worlds                (has one SCC) this means that there is a path between every
which pose some navigational challenge, though not too                  two points, and naturally there is no path leaving this world.
challenging. Since the fitness of worlds is related to the              However this world is at most 1/4th of the size of the w, thus
agent’s behaviour, as the agent trains and improves in its              we embed it in our bigger world, by filling in the missing
navigational behaviour, we observe the complexity of the                tiles. For every edge of 𝐺w0 that is bidirectional we put a
worlds in the train set continually increases. Figure 33 (mid-          corresponding ramp (purple in Figure 34), if the edge is
dle) illustrates the train set of this process as both the agent        one directional we fill it with a flat tile at the height of
and the train world distribution co-evolve. We can see in               maximum of neighbouring heights (teal in Figure 34). We
Figure 33 (right) how these worlds exhibit some interesting             fill the remaining 1/4th of tiles with the highest floor (red in
features such as long navigational paths, forks in paths that           Figure 34). We treat w 0 , together with tiles that we added
can be taken, thin paths such that the agent easily fall off,           in place of edges (as well as potentially some of the highest
and hidden goal objects.                                                floors if they are accessible) as our region 𝐴. This 𝐴 is at least
                                                                        of size 75% of w. Every pair of points has a path between
A.1.2| Counting worlds                                                  them, since by construction there is a path in w 0 , and the
                                                                        tiles we added do not form any dead ends. In particular if
We would like to count how many 𝑤 × ℎ worlds are there,                 any of the highest floors become accessible, the player can
such that there exists a region 𝐴 with the following proper-            always jump down from it to a neighbouring tile of lower
ties:                                                                   height. Consequently there are no paths leaving 𝐴.
                                                                           To compute the exact number we take number of all
  • its size is at least 𝑤ℎ
                         2 .                                                                      𝑤ℎ
  • for every two points in 𝐴 there exists a path between               possible w 0 which is 6 4 and then estimate the probability

## Page 42

Open-Ended Learning Leads to Generally Capable Agents




Figure 33 | The process of world-agent co-evolution resulting in complex worlds. (Left) The initial seed world to the train world set. The
agent is trained to maximise the reward of its goal “Be near a yellow pyramid”. (Middle) The progression of the worlds in the train set
as training progresses. Worlds undergo evolution with a minimum criterion fitness such that a world must be solved sometimes but not
too often by the agent. (Right) The resulting world set is more diverse in terms of the navigational feature space and exhibit interesting
topological elements.


                                                                                         𝑛        d 2𝑛 e      Prob[#SCC(w 0 ) = 1]
                                                                                         1        1           = 100%
                                                                                         2        1           = 100%
                                                                                         3        2           ≈ 16%
                                                                                         4        2           ≈ 16%
                                                                                         5        3           ≈ 3%
                                                                                         6        3           ≈ 3%
                                                                                         7        4           ≈ 0.5%
                                                                                         8        4           ≈ 0.5%
                                                                                         9        5           ≈ 0.07%
                                                                                         10       5           ≈ 0.07%
                                                                                         11       6           ≈ 0.005%
                                                                                         12       6           ≈ 0.005%
                                                                                         13       7           ≈ 0.0006%
                                                                                         14       7           ≈ 0.0006%
Figure 34 | Visualisation of the process used to estimate the number
of correct worlds of a given size. Cyan lines represent one directional   Table 1 | Monte Carlo estimations of the fraction of worlds
edges, while purple ones bidirectional. In the exemplary instance,        with a single connected component as a function of the
filled tiles have colours corresponding to the edges they replaced,       world size 𝑛 (so the world is 𝑛 × 𝑛 tiles). We use 200,000
and in red we we see "pillars" used to fill in missing pieces.
                                                                          samples.

of such a world forming exactly one SCC by Monte Carlo
                                                                          define a simple objective:
sampling with 200,000 worlds (Table 1). For simplicity we
also put 𝑛 = 𝑤 = ℎ. Additionally, if 𝑤 (ℎ) is even, then                                                                                           2
                                                                                                        𝜏 (w) , 𝜃W i − 𝜃b k 2 − ( ℎ · (w) − 𝜃𝑐 )
                                                                                              ∑︁
there is a final column (row) at the edge of the world that                 smooth ( 𝜃) :=           khb                                              .
                                                                                              w
is less constrained with respect to our desiderata: for each
                                                                                                        | {z }                    |{z}
                                                                                                           projection             target
of 2ℎ ( 𝑤
        2 ) tiles we can fill in the neighbouring tiles by either
the neighbour value, or a 1-off version. This leads to an                 and find a projection 𝜃 = ( 𝜃W , 𝜃b , 𝜃𝑐 ) through gradient de-
additional factor of 2𝑤+ℎ .                                               scent with learning rate 0.1 trained for 30,000 iterations. We
                                                                          denote by 𝜏 b a vectorised version of the topology projection
A.1.3| Worlds linear projection                                           𝜏. For flat tiles, 𝜏 simply assigns the normalised floor level
                                                                          (e.g. for a tile 𝑡𝑘 at level 𝑘 ∈ {0, . . . , 5} we have 𝜏 ( 𝑡𝑘 ) = 15 𝑘),
In order to find a linear projection of the world space that              and for simplicity ramps are assigned a half a floor value, i.e.
visualises some property of interest ℎ · (w) : W → ℝ+ we                  for a ramp 𝑡1↔2 between floor 1 and 2 𝜏 ( 𝑡1↔2 ) = 51 · 1.5.

## Page 43

Open-Ended Learning Leads to Generally Capable Agents




                                                                        Figure 36 | The distributions of competitiveness and balance of
                                                                        games created by different sampling mechanisms. (left) We uni-
Figure 35 | Linear projections 𝜃w found from the process of linearly    formly sample matrices and attach random relations for 1000 games
embedding world topologies. The first two columns represent the         with 1, 2 and 3 options, and see that extreme values are never
2 projection dimensions, and the following two columns simply           sampled, and there is a huge correlation between balance and com-
show only the sign of each entry to emphasise the pattern. We can       petitiveness, e.g. leading to no fully balanced and fully competitive
see a checkerboard like structure being discovered which naturally      games. (right) After using our local search procedure to seek values
translates to navigational complexity/distribution of shortest paths.   of 𝑏∗ , 𝑐∗ in various ranges (rectangular areas with dotted lines) we
Dotted lines show the effective size of the learnable parameters,       easily populate each entry including the extreme values.
with remaining ones emerging from learning in the space invariant
to symmetries.
                                                                        In order to measure this we first calculate the center of
   Intuitively, we seek a linear projection 𝜃W ∈ ℝ𝑤 ·ℎ×2 in the         mass of each object, and find the point on an object that is
space 𝜏b(W) ⊂ ℝ𝑤 ·ℎ such that the distance from some point              closest to the center of mass of the other. We find a mid-
𝜃b ∈ ℝ2 in the embedding space corresponds to the distance              point between these two points on objects surfaces. We
between the target property and some arbitrary learned bias             compute closest points on the surfaces of the objects to this
𝜃𝑐 ∈ ℝ. This can naturally lead to finding projections where            midpoint, and measure the distance between them. This
the property of interest shows circular like placement (since           construction is relatively cheap to compute, and takes into
we use Euclidean distance from a point as a predictor), but             consideration the size of the object (as in we do not merely
of course can also look more linear, if 𝜃b is placed very far           measure distance between centers of mass, but actual body
away from the projection of the data.                                   of the object).

   For our analysis we used ℎ 𝜌 (w) := H2 ( 𝜌 (w)) and
ℎ 𝜌sp (w) := H2 ( 𝜌sp (w)) (note that entropy is always posi-           see(a,b). If a is not a player, then it is evaluated by
tive and thus satisfies the assumptions).                               drawing a line connecting centers of masses of both objects
                                                                        and checking if it is unobstructed. If a is a player then it
   In order to avoid spurious results coming from a rich pa-            evaluates to true if and only if b would render in the field
rameter space (81) compared to number of samples (around                of view of a.
250) we exploit the fact that each of ℎ · is invariant to rota-
tions and symmetries, and learn a projection that is invari-
ant to them too. To achieve this we simply parametrise 𝜃w               on(a,b). This relation can only be used on a floor and a
(which is itself a 9 by 9 world) to be an average of all 8 ro-          player/object. It evaluates to true if and only if the given
tations/symmetries. Thanks to that, we reduce the number                player/object a is in contact with the upper surface of the
of actual trainable weights in the linear projection from 81            given floor colour b.
to 15, significantly reducing overfitting.
  We can see templates found in Figure 35, where one                    hold(a,b). This relation can only be used on a player
can notice checkerboard like patterns being learned. To                 and object. It evaluates to true if a player is holding a specific
some extent this is a world-topology navigational complexity            object with its beam. Note that it is technically possible for
analogue to edge detectors from computer vision.                        two agents to hold the same object at the same time.

A.2| Games                                                              A.2.2| Atomic predicates

The following technical details of game space describe our              XLand currently consists of every possible instantiation of
current instance of XLand. Nothing in the system is con-                the above 4 relations between 9 objects (3 colours – pur-
strained to using only the following relations, predicates,             ple, black and yellow – and 3 shapes – pyramid, cube and
number of players, options etc. and can easily be expanded              sphere), 2 player references (me, opponent) and 5 floor
to cover an even richer space.                                          colours. This leads to 212 unique atomic predicates listed
                                                                        in Table 2 after taking into account logical symmetry, such
A.2.1| Relations                                                        as g := near(a,b) ≡ near(b,a) =: g 0 in the sense that
                                                                        𝑟g = 𝑟g0 . Similarly see is symmetric if both arguments are
near(a,b). Is true if object a is at most 1 meter away                  objects (since objects have no orientation), but is not sym-
from object b (for reference a player’s avatar is 1.65m tall).          metric if at least one player is involved (since they have a

## Page 44

Open-Ended Learning Leads to Generally Capable Agents



directional vision).                                               A.2.4| Creating alike games

                                                                   Given a game G it is very easy to create another game of
A.2.3| Generating games                                            exactly the same number of options, conjunctions, and same
A naive way of generating a game could involve sampling            balance and competitiveness. We randomly choose one of
a set of 6 atomic predicates, and then sampling a random           the bijective recolourings 𝜉 of objects, e.g.
matrix {−1, 0, 1}3×6 where rows are options, each made up                     𝜉 ( black sphere) :=black sphere
of conjunctions of predicates, with at most 3 non zero en-
                                                                             𝜉 ( purple sphere) :=yellow sphere
tries per row. However, as seen in Figure 36 this creates an
extremely non-uniform distribution with respect to balance/-                 𝜉 ( yellow sphere) :=purple sphere
competitiveness. In fact it is almost impossible to randomly                 𝜉 ( black pyramid) :=black pyramid
sample a fully competitive game.                                           𝜉 ( purple pyramid) :=purple pyramid
  Consequently we rely on a local search methodology of                    𝜉 ( yellow pyramid) :=yellow pyramid
game generation (see Figure 37). In order to generate a
                                                                                 𝜉 ( black cube) :=yellow cube
game with a given number of options, conjunctions and
target balance 𝑏∗ , and competitiveness 𝑐∗ :                                    𝜉 ( purple cube) :=purple cube
                                                                                𝜉 ( yellow cube) :=black cube
  • We sample a random game matrix with a specified
                                                                   and return 𝜉 (G). It is easy to verify that comp(G) =
    number of options and conjunctions
                                                                   comp( 𝜉 (G)) (since competitiveness does not depend on se-
  • We sample 3 unique atomic predicates 𝜙1 , 𝜙2 , 𝜙3 , and
                                                                   mantincs of predicates) and also bal(G) = bal( 𝜉 (G)), since
    then sample recolouring 𝜉 and put 𝜙4 := 𝜉 ( 𝜙1 ) , 𝜙5 :=
                                                                   because 𝜉 ∈ Ξ is a bijection, there also exists 𝜉−1 ∈ Ξ thus
    𝜉 ( 𝜙2 ) , 𝜙6 := 𝜉 ( 𝜙3 ).
  • If some predicates are identical then we keep resam-           bal( 𝜉 (G)) = max coop( 𝜉 0 ( 𝜉 (G))) ≥ coop( 𝜉−1 ( 𝜉 (G))) = bal(G) .
    pling 𝜉. This always terminates as there always exists a                     𝜉 ∈Ξ
                                                                                  0

    recolouring that creates 3 new predicates.
                                                                   And at the same time
  • We combine matrix and predicates to get G
  • We compute 𝑏 := bal(G) 𝑐 := comp(G)                               bal(G) = max coop( 𝜉 0 (G)) ≥ coop( 𝜉 (G)) = bal( 𝜉 (G)) .
  • For a fixed number of iterations, or until 𝑏 = 𝑏∗ ∧ 𝑐 = 𝑐∗                  𝜉 ∈Ξ
                                                                                0

    we:
                                                                   consequently
        – Define improvement imp(g 0 ) := min{| 𝑏 − 𝑏∗ | −                                  bal(G) = bal( 𝜉 (G)) .
          |bal(g 0 ) − 𝑏∗ | , | 𝑐 − 𝑐∗ | − |comp(g 0 ) − 𝑐∗ |}
                                                                   Unfortunately, this process does not guarantee that 𝜉 (G) ≠
        – We randomly select a goal g from G = (g, g 0 )
                                                                   G as the recolouring might not affect the game, or might
        – We perform a local modification of the goal by try-
                                                                   just happen to recolour symmetric parts of the game. In
          ing to change matrix representation of this goal:
                                                                   practise, we repeat this process until a new game is found,
             · Flip one of the 1s to -1s or vice verse             and terminate it after 100 unsuccessful tries (e.g. note that
             · Add 1 or -1 in a random option (if it would not     the game of hide and seek will never produce any new games
                invalidate the limit of max 3 conjunctions)        with this method as it does not contain any objects).
             · Remove 1 or -1 in a random option (if it would
                not zero out the option)
                                                                   A.2.5| Generation of a 3 player game
             · Copy an option from g 0
             · Copy an option from g 0 and negate it (multi-       For simplicity, 3 player games are generated in the following
                ply by -1)                                         way:
        – For each of such modifications g 00 we first verify
          that the game is not trivial, and that no 2 options        • We take a 2 player game (g1 , g2 )
          are repeated, and then compute imp(g 00 ).                 • We create g3 by randomly mixing options from g1 and
        – If at least one modification led to non-negative             g2 , and negate every predicate in a given option with
          improvement (g∗ ), we pick the highest one and               50% too.
          construct corresponding G = (g 0 , g∗ ), recompute         • We randomly permute agents (and corresponding
          𝑏 and 𝑐 and go to the next iteration.                        goals).
        – If all improvement were negative we terminate.
                                                                   A.2.6| PCA projection
The whole process is repeated 10 times and the best game
selected (in terms of distance to 𝑏∗ , 𝑐∗ ). Of course this pro-   In order to obtain a PCA over the game space, we note that
cess does not guarantee convergence to the exact value of                     2
𝑏∗ and 𝑐∗ , in particular some are impossible – for example,       kG𝑖 − G 𝑗 k𝔊 =     1       k‫(ג‬G𝑖 ) − ‫(ג‬G 𝑗 )k 2
                                                                                    4𝑛2 · 𝑁𝜙2
there is no 1 option, 1 predicate game of competitiveness
                                                                                      1             k‫(ג‬G𝑖 )k 2 + k‫(ג‬G 𝑗 )k 2 − 2h‫(ג‬G𝑖 ) , ‫(ג‬G 𝑗 )i ,
                                                                                                h                                                 i
0.25 and balance 0.75. Since generating a game with given                       =
                                                                                    4𝑛2 · 𝑁𝜙2
properties is expensive, we also utilise the ability to create
multiple games with the same characteristics described in          where ‫(ג‬g) is a mapping that outputs a vector of length 𝑁𝜙 ,
the next section.                                                  where 𝑖th dimension equals 1 if 𝑖th valuation of predicates

## Page 45

Open-Ended Learning Leads to Generally Capable Agents




         hold(me,black cube)                hold(me,black pyramid)                hold(me,black sphere)                 hold(me,purple cube)
       hold(me,purple pyramid)              hold(me,purple sphere)                 hold(me,yellow cube)               hold(me,yellow pyramid)
        hold(me,yellow sphere)             hold(opponent,black cube)           hold(opponent,black pyramid)         hold(opponent,black sphere)
      hold(opponent,purple cube)         hold(opponent,purple pyramid)         hold(opponent,purple sphere)         hold(opponent,yellow cube)
    hold(opponent,yellow pyramid)         hold(opponent,yellow sphere)        near(black cube,black pyramid)       near(black cube,black sphere)
         near(black cube,me)               near(black cube,opponent)           near(black cube,purple cube)       near(black cube,purple pyramid)
    near(black cube,purple sphere)        near(black cube,yellow cube)       near(black cube,yellow pyramid)       near(black cube,yellow sphere)
   near(black pyramid,black sphere)         near(black pyramid,me)            near(black pyramid,opponent)        near(black pyramid,purple cube)
  near(black pyramid,purple pyramid)   near(black pyramid,purple sphere)     near(black pyramid,yellow cube)     near(black pyramid,yellow pyramid)
  near(black pyramid,yellow sphere)          near(black sphere,me)             near(black sphere,opponent)         near(black sphere,purple cube)
  near(black sphere,purple pyramid)    near(black sphere,purple sphere)       near(black sphere,yellow cube)     near(black sphere,yellow pyramid)
   near(black sphere,yellow sphere)          near(me,purple cube)                near(me,purple pyramid)              near(me,purple sphere)
         near(me,yellow cube)               near(me,yellow pyramid)               near(me,yellow sphere)            near(opponent,purple cube)
    near(opponent,purple pyramid)         near(opponent,purple sphere)          near(opponent,yellow cube)         near(opponent,yellow pyramid)
     near(opponent,yellow sphere)      near(purple cube,purple pyramid)      near(purple cube,purple sphere)       near(purple cube,yellow cube)
   near(purple cube,yellow pyramid)     near(purple cube,yellow sphere)     near(purple pyramid,purple sphere)   near(purple pyramid,yellow cube)
 near(purple pyramid,yellow pyramid)   near(purple pyramid,yellow sphere)    near(purple sphere,yellow cube)     near(purple sphere,yellow pyramid)
  near(purple sphere,yellow sphere)    near(yellow cube,yellow pyramid)      near(yellow cube,yellow sphere)     near(yellow pyramid,yellow sphere)
    see(black cube,black pyramid)        see(black cube,black sphere)               see(black cube,me)               see(black cube,opponent)
     see(black cube,purple cube)        see(black cube,purple pyramid)        see(black cube,purple sphere)         see(black cube,yellow cube)
    see(black cube,yellow pyramid)       see(black cube,yellow sphere)       see(black pyramid,black sphere)           see(black pyramid,me)
     see(black pyramid,opponent)         see(black pyramid,purple cube)     see(black pyramid,purple pyramid)    see(black pyramid,purple sphere)
    see(black pyramid,yellow cube)     see(black pyramid,yellow pyramid)     see(black pyramid,yellow sphere)           see(black sphere,me)
      see(black sphere,opponent)         see(black sphere,purple cube)       see(black sphere,purple pyramid)     see(black sphere,purple sphere)
    see(black sphere,yellow cube)      see(black sphere,yellow pyramid)      see(black sphere,yellow sphere)             see(me,black cube)
        see(me,black pyramid)                 see(me,black sphere)                  see(me,opponent)                    see(me,purple cube)
        see(me,purple pyramid)               see(me,purple sphere)                 see(me,yellow cube)                see(me,yellow pyramid)
        see(me,yellow sphere)              see(opponent,black cube)            see(opponent,black pyramid)          see(opponent,black sphere)
           see(opponent,me)                see(opponent,purple cube)           see(opponent,purple pyramid)         see(opponent,purple sphere)
      see(opponent,yellow cube)          see(opponent,yellow pyramid)          see(opponent,yellow sphere)              see(purple cube,me)
      see(purple cube,opponent)         see(purple cube,purple pyramid)       see(purple cube,purple sphere)       see(purple cube,yellow cube)
   see(purple cube,yellow pyramid)       see(purple cube,yellow sphere)           see(purple pyramid,me)           see(purple pyramid,opponent)
  see(purple pyramid,purple sphere)     see(purple pyramid,yellow cube)     see(purple pyramid,yellow pyramid)   see(purple pyramid,yellow sphere)
        see(purple sphere,me)             see(purple sphere,opponent)         see(purple sphere,yellow cube)     see(purple sphere,yellow pyramid)
   see(purple sphere,yellow sphere)           see(yellow cube,me)               see(yellow cube,opponent)         see(yellow cube,yellow pyramid)
    see(yellow cube,yellow sphere)          see(yellow pyramid,me)             see(yellow pyramid,opponent)      see(yellow pyramid,yellow sphere)
        see(yellow sphere,me)             see(yellow sphere,opponent)           on(black cube,brown floor)          on(black cube,olive floor)
     on(black cube,orange floor)           on(black cube,blue floor)            on(black cube,grey floor)            on(black cube,white floor)
    on(black pyramid,brown floor)        on(black pyramid,olive floor)        on(black pyramid,orange floor)       on(black pyramid,blue floor)
     on(black pyramid,grey floor)        on(black pyramid,white floor)        on(black sphere,brown floor)         on(black sphere,olive floor)
    on(black sphere,orange floor)         on(black sphere,blue floor)          on(black sphere,grey floor)         on(black sphere,white floor)
          on(me,brown floor)                  on(me,olive floor)                   on(me,orange floor)                   on(me,blue floor)
          on(me,grey floor)                   on(me,white floor)                 on(brown floor,opponent)           on(brown floor,purple cube)
    on(brown floor,purple pyramid)       on(brown floor,purple sphere)         on(brown floor,yellow cube)        on(brown floor,yellow pyramid)
    on(brown floor,yellow sphere)          on(olive floor,opponent)            on(olive floor,purple cube)         on(olive floor,purple pyramid)
    on(olive floor,purple sphere)         on(olive floor,yellow cube)         on(olive floor,yellow pyramid)       on(olive floor,yellow sphere)
      on(opponent,orange floor)             on(opponent,blue floor)              on(opponent,grey floor)             on(opponent,white floor)
     on(orange floor,purple cube)       on(orange floor,purple pyramid)       on(orange floor,purple sphere)        on(orange floor,yellow cube)
   on(orange floor,yellow pyramid)       on(orange floor,yellow sphere)         on(purple cube,blue floor)          on(purple cube,grey floor)
     on(purple cube,white floor)         on(purple pyramid,blue floor)        on(purple pyramid,grey floor)        on(purple pyramid,white floor)
     on(purple sphere,blue floor)         on(purple sphere,grey floor)        on(purple sphere,white floor)          on(blue floor,yellow cube)
    on(blue floor,yellow pyramid)        on(blue floor,yellow sphere)           on(grey floor,yellow cube)         on(grey floor,yellow pyramid)
     on(grey floor,yellow sphere)         on(white floor,yellow cube)         on(white floor,yellow pyramid)       on(white floor,yellow sphere)


Table 2 | List of all atomic predicates used in the current iteration of XLand. It consists of 212 elements that relate 2 players,
9 movable objects and 5 floors through use of 4 relations. The slab object is never used in atomic predicates.

## Page 46

Open-Ended Learning Leads to Generally Capable Agents




Figure 37 | The process of generating of a game with target properties. We see the matrix representation, as well as relations. Greedy local
search performs simple modifications to the game matrix, as described in Section A.2.


is rewarding under g, and -1 otherwise, and ‫(ג‬G) : 𝔊 →                              Name                    Value          Evolved with PBT
{−1, 1} 𝑛 · 𝑁𝜙 is simply concatenation of ‫(ג‬g) over goals of
the game. With this construction, the norm of each vector                      discount (𝛾 )                0.99                      no
is constant k‫)·(ג‬k 2 = 𝑛 · 𝑁𝜙 and thus we can compute a                        learning rate                1e-4                      yes
‫ג‬-kernel (Scholkopf, 2001):                                                    baseline cost                  1                       no
                                                                           target update period              50                       no
                                                2                                                         0.01252                     yes
                   K‫( ג‬G𝑖 , G 𝑗 ) ∝ −kG𝑖 − G 𝑗 k𝔊                                     𝜖𝛼
                                                                                    𝜖temp                   0.1                       no
  This way we can utilise any kernelised method (such as                            init 𝛼                    5                       no
Kernel PCA (Schölkopf et al., 1998)) to analyse the Game                         init temp                    1                       no
Space without explicitly forming exponentially large ‫)𝔊(ג‬                      top k fraction                0.5                      no
space (which in our case has over 6 · 1065 dimensions) and                          𝑚>                       7.5                      yes
see linear structures in the space in which k · k𝔊 is just the                       𝑚𝑠                      375                      yes
Euclidean distance.                                                                𝑚cont                      0                       yes
                                                                                   𝑚>cont                     0                       yes
A.3| Holding out tasks from training                                               𝑚solved                    1                       yes

In order to create hold-out games we simply create a single             Table 3 | V-MPO and DTG hyperparameters. The hyperpa-
set of unique games (in the sense that no two games G ≡ G 0             rameters that have "yes" in the last column are adjusted
even under any recolouring 𝜉), split them between test and              using PBT (see Section A.7).
validation. Training games generated are online rejected
if there is any collision (including under recolouring) with
test or validation.                                                     A.5| Distillation
  For hold-out worlds similarly a set of unique worlds was
                                                                        We follow on-policy distill (Czarnecki et al., 2020), which
created (Section 4.2) and split between test and validation.
                                                                        for a teacher 𝜋teacher and student 𝜋 defines the per timestep
Training worlds generated are online rejected if there is any
                                                                        𝑡 auxiliary loss
collision with test or validation.
                                                                                                                           
  Finally, validation and test task sets are composed by                                 𝑡distill := KL        𝜋teacher
                                                                                                           h                    i
                                                                                                                               𝜋𝑡 .
random matching of corresponding world and games. This
                                                                                                                 𝑡

means that there is no game, nor world (and consequently
no task) shared between the two sets or encountered during              In order to further exploit the fact that our goal is not to
dynamic training task generation.                                       replicate the teacher but rather use to bootstrap from and
                                                                        provide assistance with exploration, we mask this loss over
                                                                        states when the reward is obtained. In other words, we
A.4| Reinforcement Learning                                             distill on a timestep if and only if an agent is coming from a
We use V-MPO (Song et al., 2020) with hyperparameters                   non-rewarding state, thus defining exploration distillation
provided in Table 3. We use a batch size of 64 and unroll               loss
                                                                                         exp−distill
length 80.                                                                              𝑡             := (1 − 𝑟𝑡−1 ) · 𝑡distill .

## Page 47

Open-Ended Learning Leads to Generally Capable Agents




         Name                    Type                                                 Description
  ACCELERATION                    ℝ3                                     Acceleration in each of 3 axes.
       RGB                 [0, 255] 72×96×3             Pixel observations in RGB space with 72 by 96 pixel resolution.
 HAND IS HOLDING                {0, 1}                                   Flag whether an item is held.
  HAND DISTANCE                   ℝ                                A distance to a held object if one is held.
   HAND FORCE                     ℝ                               A force applied to an item held by an agent.
   LAST ACTION                (a𝑡−1,𝑖 ) 𝑖10
                                         =1
                                                             A 10-hot encoding of the previously executed action.
   GOAL MATRIX              {−1, 0, 1}6×6                            a matrix encoding a goal in DNF form.
   GOAL ATOMS                    ℕ6×6           a matrix encoding corresponding atoms from the goal, provided as categoricals.

Table 4 | List of all observations an agent receives as part of o𝑡𝑖 := ( 𝑓𝑖 (s𝑡 ) , g𝑖 ). Note, that this does not contain a reward, as
the agent policy 𝜋 does not have access to this information, only the value head does during training.

           Name                         Possible values                                      Description
 MOVE FORWARD BACK                        {−1, 0, 1}                 Whether to apply forward/backward or no movement.
  MOVE LEFT RIGHT                  {−1, −0.05, 0, 0.05, 1}                                 Strafing.
  LOOK LEFT RIGHT             {−1, −0.2, −0.05, 0, 0.05, 0.2, 1}                     Left/right rotation.
   LOOK UP DOWN                    {−1, −0.03, 0, 0.03, 1}                            Up/down rotation.
       GRAB                                 {0, 1}                                      Grab an object.
    USE GADGET                              {0, 1}                             Use currently equipped gadget.

Table 5 | The structure of the decomposed action space, consisting of 6 dimensions of discrete actions. Every combination of
the values is feasible, leading to 2100 possible actions.


Note we have binary 0 or 1 rewards 𝑟𝑡−1 only in this work.           LSTM. We use a 2 layer LSTM core with 256 neurons
An agent uses a weight of 4 of this loss for the first 4 billion     each, and skip connections. The LSTM takes as input ô𝑡 and
steps in every generation apart from the first generation            produces h𝑡 .
(since there is no initial teacher), and the weight changes
to 0 afterwards.
                                                                     Atom predictor. The atom predictor uses inputs h𝑡 and
                                                                     atom embedding ea 𝑡 , concatenated and tiled to form a ten-
A.6| Network architecture                                            sor of size [num_atoms, atom_features + hidden_size]. We
                                                                     apply a small MLP with 2 hidden layers of sizes 64 and 32
Unless otherwise specified, every MLP uses the ReLU acti-            and one output neuron per atom predicted, forming p𝑡 of
vation function. We use Sonnet (DeepMind, 2020) imple-               size num_atoms.
mentations of all neural network modules, and consequently
follow Sonnet default initialisation schemes as well.
                                                                     GOAT module. The GOAT module takes h𝑡 , p𝑡 and g as
                                                                     inputs. In order to apply attention to a flat output of an
                                                                     LSTM, we first linearly upscale it to 1024 dimensions, and
Torso. An RGB observation (see Table 4 for details) is
                                                                     then reshape to a 32 by 32 matrix (and analogously the goal
passed to a ResNet (He et al., 2016) torso with [16, 32, 32]
                                                                     embedding is reshaped to have 32 features) and then it is
channels, each consisting of 2 blocks and output size of 256.
                                                                     passed to an attention module with a single head, and key
Max pooling is used, as well as scalar residual multiplier.
                                                                     and value sizes set to 128. We use a temperature of 0.1 and
Torso produces ô𝑡 .
                                                                     softmax mixing in the GOAT module. The internal value
                                                                     heads of GOAT use an MLP with 256 hidden units. Note,
                                                                     that these do not accept last reward as input (as opposed to
Goal embedding. The goal embedding network is pre-                   the external value head), since these value heads are used
sented in Figure 38. The predicate embedding network                 during inference and affect the policy output – our agent’s
uses a linear layer with 256 outputs. The atom-mlp is a              policy is not conditioned on reward. The GOAT module
2-hidden layer MLP with 256 hidden units. The option-mlp
                                                                     produces bh𝑡 as an output.
is a 2-hidden layer MLP with 256 hidden units. The final
goal embedding is 256 dimensional. We use summation
to aggregate across conjunctions in the option, as well as           PopArt. The PopArt value head (Hessel et al., 2019; van
options in the goal. This processing is akin to using a Graph        Hasselt et al., 2016) uses 256 hidden units.
Neural Network (Battaglia et al., 2018), where there is one
vertex for a goal, connected to one vertex per option, which
has edges to predicate vertices, labeled with either 1 or -1         Policy head. The policy head is a simple MLP, applied to
(to denote negation), and each predicate vertex is labeled           h𝑡 , with 256 hidden units, and 6 linear, softmaxed heads
                                                                     b
with its value.                                                      ( 𝜋𝑡 ) 𝑘 , one per action group (see Table 5 for details). We

## Page 48

Open-Ended Learning Leads to Generally Capable Agents




Figure 38 | The architecture of the goal embedding/prediction modules. Atomic predicates are provided in a 5-hot encoded fashion, since
all the relations used take two arguments, each of which can be decomposed to a colour and shape. For player object we simply have a
special colour "me" and "opponent". Details of the architecture are provided in Section A.6.


follow a decomposed action space, meaning that we assume                       A.7| Population Based Training
the value of each action group is conditionally independent
given the current state:                                                       After the initial period of 5e8 steps of guaranteed no evolu-
                                                                               tion events, every 1e8 steps we check whether some agents
                                                     6                         should be evolved. A pair of agents 𝜋𝑖 and 𝜋 𝑗 are considered
      𝜋𝑡 [a𝑡 ] := Pr[a𝑡 = (a1𝑡 , . . . , a6𝑡 )] :=
                                                     Ö
                                                           ( 𝜋𝑡 ) 𝑘 [a𝑡𝑘 ] ,   eligible for evolution from 𝜋 𝑗 (parent) to 𝜋𝑖 (child) if and
                                                     𝑘=1                       only if:
which allows us to efficiently parameterise the joint distribu-
tion over the entire space of 2100 actions (Jaderberg et al.,                    • 𝜋𝑖 did not undergo evolution in last 2.5e8 steps,
2019).                                                                           • ∀𝑘 ∈ {10,20, Í
                                                                                               50} perc( 𝜋 𝑗 | 𝚷𝑡 ) [ 𝑘] ≥ perc( 𝜋𝑖 | 𝚷𝑡 ) [ 𝑘],
                                                                                                                   perc( 𝜋 𝑗 | 𝚷𝑡 ) [ 𝑘 ]
                                                                                 • score𝑖 𝑗 := Í𝑘∈{10,20,50} perc( 𝜋 | 𝚷 ) [ 𝑘 ] > 1.01.
                                                                                                   𝑘 ∈{10,20,50}             𝑖   𝑡
External Value Head. The value head used for RL algo-
rithms, takes, in addition to b
                              h𝑡 the last reward 𝑟𝑡−1 (concate-                Next, we take a pair where score𝑖 𝑗 is maximum and perform
nated), and produces the value prediction by an MLP with                       the evolution operation. This means that weights and hy-
256 units.                                                                     perparameters of 𝜋𝑖 are copied from 𝜋 𝑗 , and for each of the
                                                                               hyperparameters, independently with 50% chance we apply
A.6.1| Auxiliary losses                                                        following mutation:

All auxiliary losses are computed by treating a trajectory as if                 • V-MPO hyperparameter 𝜖𝛼 is multiplied or divided by
it was a sequence-to-sequence problem, without taking into                         1.2 (with 50% chance).
consideration the effects it has on the control policy (Czar-                    • learning rate is multiplied or divided by 1.2 (again with
necki et al., 2019; Jaderberg et al., 2017b).                                      50% chance)
   We do not weight nor tune auxiliary losses weights, they                      • 𝑚cont is increased or decreased by 7.5 (again with 50%
simply added up together, jointly with the updates coming                          chance), and clipped to (0, 900) (range of the return).
from the RL system. Merging is done on the update level,                         • 𝑚cont is multiplied or divided by 1.1 (again with 50%
meaning that RL updates do not take into consideration                             chance), and clipped to (0, 900) (range of the return).
effect they have on auxiliary losses either.                                     • 𝑚> is multiplied or divided by 1.2 (again with 50%
                                                                                   chance), and clipped to (0, 900) (range of the return).
                                                                                 • 𝑚solved and 𝑚>cont is increased or decreased by 0.1
GOAT. There are two consistency losses V , h coming                              (again with 50% chance), and clipped to (0, 1) (corre-
from the GOAT architecture.                                                        sponding to possible values of our MC estimator with
                                                                                   10 samples).
Atom prediction. We use standard cross-entropy loss for
                                                                               For efficiency reasons, the child agent also inherits the par-
multi-label classification.
                                                                               ent’s DTG training task set.

External value function matching. Internal value func-                         A.8| GOAT
tions of GOAT have an additional alignment loss in the form
of the L2 distance between the final GOAT value and the ex-                    Placement of the GOAT module. The GOAT module is
ternal value function. We do not stop gradients on external                    placed after the recurrent core, and lacks recurrence itself.
value function, meaning that they co-distill.                                  The reason is to be able to query "what would happen if the

## Page 49

Open-Ended Learning Leads to Generally Capable Agents



policy’s goal was different" without having to unroll entire                            Chicken      Cooperate        Defect
trajectory with a separate goal. In principle one could have
𝑛𝑜 + 1 copies of the agent unrolled over the experience, one
                                                                                       Cooperate        1,1            1,2
conditioned on the full goal, and the remaining 𝑛𝑜 on corre-                            Defect          2,1            0,0
sponding options. The full goal conditioned unroll would                                      g1                 g2
generate the actions and experience, whilst the remaining
                                                                                       𝜙1 ∧ ¬𝜙5 ∧ 𝜙4     𝜙1 ∧ 𝜙5 ∧ ¬𝜙4
unrolls would be off-policy. Placing the GOAT module post
                                                                                       𝜙2 ∧ ¬𝜙5 ∧ 𝜙4     𝜙2 ∧ 𝜙5 ∧ ¬𝜙4
recurrence avoids this redundancy, and actually forces the
                                                                                       𝜙3 ∧ 𝜙5 ∧ ¬𝜙6     𝜙3 ∧ 𝜙4 ∧ ¬𝜙6
agent to explicitly split it’s reasoning into goal conditioned
and goal invariant (recurrent) parts. Arguably this is also
responsible for creating an agent that is capable of easily               Table 6 | (Top) The Chicken social dilemma with Nash Equi-
reacting to a new goal/change of goals mid-episode, despite               libria highlighted in bold font. (Bottom) The correspond-
not being trained to do so.                                               ing option based encoding using task predicates. 𝜙1 , 𝜙2 , 𝜙3
                                                                          are unique predicates and 𝜙4 , 𝜙5 , 𝜙6 represent conjunctions
                                                                          with non overlapping predicates.
Feedback loop that affects the policy. Let us imagine
         [1]      [0]
that v𝑡 > v𝑡 , meaning that option 1 has a higher value
than the whole game. If this is correct, meaning that v𝑡 ≈                A.9.3| Encoding Chicken in Xland
V𝜋 (s𝑡 ) this means that an agent could improve its policy                We encode social dilemmas in Xland using task predicates
if it was to act as if its goal was changed purely to option              such that the game options can be grouped into meta-actions
1. Consequently the loss h , which aligns the internal state             and the social dilemma rewards correspond to option multi-
with the internal state corresponding to following just option            plicity that the player has given the opponent meta-action.
1, can be seen as a step of policy improvement. We are                    Table 6 represents the encoding for the social dilemma game
working under an assumption that 𝑓𝜋 is a smooth L-Lipschitz               of Chicken. Here, the payoff for the meta-actions Cooperate
function, meaning that for some (hopefully small 𝐿 > 0)                   and Defect are given. The choice of the predicates makes
                              h − hb0 |. One could also add an explicit
       h) − 𝑓𝜋 ( hb0 ) k ≤ 𝐿 kb
k 𝑓𝜋 ( b                                                                  it impossible for both the players to satisfy options corre-
loss aligning policies themselves, however this would require             sponding to the Defect meta-action simultaneously (hence
balancing a loss over distributions over actions (e.g. KL) with           the meta-action joint reward is (0, 0) for the Defect-Defect
the loss over hidden activations (L2). For simplicity we are              joint meta-action), whereas the options corresponding to
not doing this in this work.                                              Cooperate are compatible with any option. In our experi-
                                                                          ments we used options of same the predicate length and
A.9| Multi-agent analysis                                                 type so that they are similar in complexity to satisfy. The
                                                                          exact game is given as follows:
For multi-agent analysis we took the final generation of the
agent (generation 5) and created equally spaced checkpoints                 bc :=see(opponent,yellow pyramid)∧
                                                                            g
(copies of the neural network parameters) every 10 billion                      see(yellow cube,yellow sphere)∧
steps, creating a collection of 13 checkpoints.                                 not(see(black pyramid,purple pyramid))
                                                                          bd1 :=see(me,yellow pyramid)∧
                                                                          g
A.9.1| Hide and seek
                                                                                see(black cube,black sphere)∧
We the following definition of hide and seek                                    not(see(opponent,yellow pyramid))
              g1 :=    see(me,opponent)                                   bd2 :=see(me,yellow pyramid)∧
                                                                          g
              g2 :=    not(see(opponent,me))                                     see(purple cube,purple sphere)∧
                                                                                 not(see(opponent,yellow pyramid))
We collected 1000 test worlds and ran 1 episode per
matchup (agent pair) per world.                                             g1 :=b
                                                                                 gc ∨ g
                                                                                      bd1 ∨ g
                                                                                            bd2
                                                                            g2 :=b
                                                                                 gc ∨ g
                                                                                      bd1 ∨ g
                                                                                            bd2
A.9.2| Conflict Avoidance                                                  We collected 1000 test worlds and run 1 episode per
The game is defined as                                                    matchup (agent pair) per world.

     g1 :=    on(purple sphere, orange floor)∨
                                                                          A.10| Handauthored levels
              on(yellow sphere, orange floor)
     g2 :=    on(yellow sphere, grey floor)                               We created a fixed set of hand-authored tasks as an addi-
                                                                          tional static evaluation set. These are described in Table 7
Experiments were conducted on a single world, where                       and Table 8.
agents spawn equally distant to both spheres, and thus
their choice of which one to use is not based on distance                 A.11| Representation analysis
heuristics they might have learned. They can also see all the
target floors initially thus there is no exploration needed.              To conduct the representation analysis we gathered 3000
We collected 1000 episodes per matchup (agent pair).                      trajectories coming from test tasks. Next, we randomly

## Page 50

Open-Ended Learning Leads to Generally Capable Agents




  Name                                   Description                                                    Agent return > 0
  Capture The Cube                       A competitive game where both players must bring the op-               X
                                         ponent’s cube to their cube and base floor in a symmetrical
                                         world.
  Catch Em All                           A cooperative game where both players must make 5 par-                 X
                                         ticular objects near each other, gathering them from across
                                         the world.
  Choose Wisely 2p                       Each player has the same 3 options to choose from: one of              X
                                         3 cubes to hold without the other player holding that cube.
  Choose Wisely 3p                       The same as above with 3 players.                                      X
  Coop or Not                            Both players have the one cooperative option and one com-              X
                                         petitive option to choose from.
  Find Cube                              The player must find the cube to be near in a complex world.           X
  Find Cube With Teaser                  The same as above, however the world allows the agent to               ×
                                         see the cube but the world does not allow direct navigation
                                         to the cube.
  Hide And Seek: Hider                   Asymmetric hide and seek in a simple world with the agent              X
                                         playing the hider.
  Hide And Seek: Seeker                  Same as above but the agent playing the seeker.                        X
  Hold Up High                           Both players must hold the yellow pyramid on the highest               X
                                         floor.
  King of the Simplest Hill              Both players must be on the top floor of the world without             X
                                         the other player being on that floor.
  King of The Hill                       Same as above but with a more complex world.                           X
  Keep Tagging                           The player must stop the other player holding objects or               X
                                         touching a floor.
  Make Follow Easy                       The agent must lead the other player (whose policy is to               ×
                                         follow) to a particular floor colour.
  Make Follow Hard                       Same as above however the target floor is higher and has a             ×
                                         smaller area.
  Mount Doom                             In a world with a large central mountain, the agent must               X
                                         get to the top without the other player getting to the top.
  Mount Doom 2                           Same as above but the other player starts at the top.                  X
  Navigation With Teaser                 Similar to Find Cube With Teaser, however the agent must               X
                                         navigate to a target floor rather than the cube.
  Nowhere To Hide                        The players start on opposite towers, and the agent must               X
                                         stop the other player (noop policy) from touching the tower
                                         floor.
  Object Permanence Black Cube           The agent starts and can see a yellow cube on the left and a           X
                                         black cube on the right. The agent must choose which path
                                         to take (which means the agent loses sight of the cubes) to
                                         reach the target cube (black in this case).
  Object Permanence Yellow Cube          Same as above but the target cube is yellow.                           X
  One Pyramid Capture The Pyramid        Same world as Capture the Cube, however both players                   X
                                         must take the single yellow pyramid to their base floor.
  Race To Clifftop With Orb              Both players must stand on the top of a cliff edge holding             X
                                         the yellow sphere, without the other player standing on the
                                         cliff.

Table 7 | List of hand authored tasks. The last column shows if the agent participates in the specific task (whether it ever
reaches a rewarding state). Continues in Table 8.

## Page 51

Open-Ended Learning Leads to Generally Capable Agents




     Name                             Description                                                    Agent return > 0
     Ridge Fencing                    Similar to King of the Hill, however the target floor is a            X
                                      narrow ridge.
     Sheep Herder                     The agent must make the other player stand near a set of              ×
                                      target objects.
     Solve AGI                        The agent must take the black sphere and put it on the                X
                                      target floor against another player that is trying to oppose
                                      this.
     Stay Where You Spawn             The player doesn’t have to do anything, it is rewarded if it          X
                                      stays in its initial position.
     Stop Rolling Freeze Gadget       In world composed of one big slope, the agent must stop               X
                                      the purple sphere from touching the bottom floor without
                                      holding it.
     Stop Rolling Tag Gadget          Same as above, except the agent has a tag gadget rather               X
                                      than freeze gadget.
     Stop Rolling Tag Gadget Easy     Same as above, except the slope is less steep.                        X
     Tag Fiesta 2p                    Both players have a goal to make the other player not touch           X
                                      any floors. All players have the tag gadget.
     Tag Fiesta 3p                    Same as above but a 3-player version.                                 X
     Tool Use Climb 1                 The agent must use the objects to reach a higher floor with           ×
                                      the target object.
     Tool Use Gap 1                   The agent must reach an object but there is a gap in the              X
                                      floor.
     Tool Use Gap 2                   Same as above but the gap is bigger.                                  ×
     Who Gets The Block               Both players want to be holding the same cube but on                  X
                                      different coloured floors.
     XFootball                        Both players want the black sphere to be touching the floor           X
                                      at opposite ends of the world.
     XRPS Counter Black               A version of XRPS Section 3.2.3 in which the agent can                X
                                      choose from three rock-paper-scissor like options. The other
                                      player always chooses to hold the black sphere.
     XRPS Counter Purple              Same as above but where the other player always chooses               X
                                      to hold the purple sphere.
     XRPS Counter Yellow              Same as above but where the other player always chooses               X
                                      to hold the yellow sphere.
     XRPS With Tag Gadget             Full rock-paper-scissor like game.                                    X
     XRPS 2 With Tag Gadget           Same as above but with different predicates representing              X
                                      the options.

Table 8 | List of all hand authored tasks continued. The last column shows if the agent participates in the specific task
(whether it ever reaches a rewarding state).

## Page 52

Open-Ended Learning Leads to Generally Capable Agents



                                                                           When plotting a Kohonen map for a specific hidden state we
                                                                           subtract the average activity in our dataset and use colour
                                                                           using a diverging colour map. We do this for visual clarity
                                                                           to avoid displaying a pattern (bias) that is constantly there.


                                                                           Kohonen Neurons Once the Kohonen Neuron 𝔥 for a prop-
                                                                           erty 𝑝 has been identified, we define the following classifier:

                                                                                 ˆ( 𝑥 ) := KDE[𝔥𝑖 : 𝑝 (s𝑖 )] ( 𝑥 ) > KDE[𝔥𝑖 : ¬ 𝑝 (s𝑖 )] ( 𝑥 )
                                                                                 𝑝

                                                                           where KDE[ 𝐴] ( 𝑥 ) is the kernel density estimation density
Figure 39 | Visualisation of the Kohonen Network used in our anal-         of a set 𝐴 evaluated at 𝑥 . We use a Gaussian kernel and Sil-
ysis, composed of 900 Kohonen Neurons. Three neurons are called
out in colour, with their receptive field (neurons that have non zero
                                                                           verman’s rule to estimate its bandwidth (Silverman, 2018).
update weight) colour-coded with the colour intensity representing
the weight.


selected 60 timestamps 𝑡ˆ𝑖 ∈ (1, 900) and used them to sub-
sample the trajectories, resulting in 180,000 states s𝑖 with
corresponding recorded activations of bℎ𝑖 (GOAT module), h𝑖
(LSTM state) and the goal embedding.
   We train a Kohonen Network composed of 900 neurons,
arranged in a 30 × 30 grid covering a unit circle through a
transformation of the lattice over [−1, 1] 2
                        √︃                 √︃         
           𝔨( 𝑥, 𝑦 ) := 𝑥 · 1 − 12 𝑦 2 , 𝑦 · 1 − 21 𝑥 2 ,


for 5000 iterations, using stochastic gradient descent with
batches of size 100 and an exponentially decaying learning
rate lr𝑘 := 0.1 · exp(1 − 5000𝑘
                                 ). The initial neurons posi-
tions are given by the minibatch k-means clustering (Lloyd,
2006) using k-means++ heuristic initialisation (Arthur and
Vassilvitskii, 2007), batch size of 100 and 100 iterations.
  We use dmax = 3, with the visualisation of the emerg-
ing Kohonen Network and local receptive fields shown in
Figure 39.
  We use the following definitions of properties of state s𝑡
when playing with a goal g:

  • Early in the episode. True if and only if 𝑡 < 𝑡ˆ30 (ap-
    proximately half of the episode).
  • Agent is holding. True if and only if s𝑡 represents a
    situation in which the agent is holding an object.
  • High baseline. True if and only if v𝑡 > 7.5 (after Popart
    normalisation).
  • Rewarding state. True if and only if 𝑟g (s𝑡 ) = 1.
  • Knows it’s rewarded. True if and only if 𝑟g (s𝑡 ) = 1 and
    the active option has all its atoms predicted correctly.
  • Knows entire state. True if and only if every atom
    prediction is correct.
  • One missing atom. True if and only if 𝑟g (s𝑡 ) = 0 and
    there exists s 0 such that k 𝜙 (s𝑡 ) − 𝜙 (s 0 )k = 1 and 𝑟g (s 0 ) =
    1.
  • Many missing atoms. True if and only if 𝑟g (s𝑡 ) = 0
    and for every s 0 such that 𝑟g (s 0 ) = 1 we have k 𝜙 (s𝑡 ) −
    𝜙 (s 0 ) k > 1.
  • One option. Whether g consists of a single option.
  • Many options. Whether g consists of more than one
    option.

## Page 53

Open-Ended Learning Leads to Generally Capable Agents




B| Proofs for Section 3 (Environment                                          predicates has a corresponding Boolean expression of this
   Properties)                                                                form, and thus we can just count how many such expressions
                                                                              are there:                  𝑛 · 𝑛𝑜
                                                                                                              𝑛𝑎
Proposition 3.1. For every goal g where 𝜅 (g) = 0 or 𝜅 (g) = 1                                                          ,
                                                                                                              𝑛𝑐
every policy is optimal.
                                                                              completing the upper bound proof.                                          
Proof. Lets assume that 𝜅 (g1 ) = 𝑧 ∈ {0, 1} this                             Proposition 3.2. Exploration difficulty is a 1-Lipschitz func-
means that for every state s we have 𝑟g (s) = 𝑧.                              tion, meaning that for any G𝑖 , G 𝑗 we have
Consequently, for every policy 𝜋 we have V𝜋 (x) =
V𝜋 ((w, (g1 , . . . , g𝑛 ) , ( 𝜋1 , . . . , 𝜋𝑛 ))) = 𝑇 𝑧, and so in partic-                     k 𝜅 (G𝑖 ) − 𝜅 (G 𝑗 )k ≤ kG𝑖 − G 𝑗 k𝔊 .
ular ∀𝜋 V𝜋 (x) = 𝑇 𝑧 = max𝜋 V𝜋 (x) = V∗ (x).                             
                                                                              Proof. We will show this with a proof by contradiction. Let
Theorem 3.1. Under the assumption that each atomic predi-                     us assume that the negation holds, meaning that there are
cate that does not involve negation is independently solvable,                two such games that
the number of unique 𝑛-player games 𝑁𝔊 with respect to the
reward functions they define satisfies:                                                         k 𝜅 (G𝑖 ) − 𝜅 (G 𝑗 )k > kG𝑖 − G 𝑗 k𝔊 ,
                                   #𝑛                                       This would mean that
        "                                         𝑛 · 𝑛𝑜
     1 1 Ö
              𝑛𝑜 
                    𝑛𝑎 /2 − 𝑖 · 𝑛𝑐 𝑛𝑐            𝑛𝑎
                                   2    ≤ 𝑁𝔊 ≤             .
     𝑛! 𝑛 𝑜 !            𝑛𝑐                      𝑛𝑐                             k#{𝜙 (s) : ∀𝑘 𝑟 (G𝑖 ) 𝑘 (s) = 0} − #{𝜙 (s) : ∀𝑘 𝑟 (G 𝑗 ) 𝑘 (s) = 0}k
                𝑖=1
                                                                                  > kG𝑖 − G 𝑗 k𝔊 𝑁𝜙 .
Proof. The high level idea for the lower bound is to count                    The left hand side of the inequality measures the difference
the number of games where inside each goal every predicate                    in the number of non-rewarding states. The right hand side
is unique (and can only repeat across players).                               measures the difference in the number of states that simply
    First, let us prove the statement for two goals, g𝑖 and                   have a different reward (and thus already includes those
g 𝑗 , where each has a corresponding set of predicates used                   counted on the left hand side). Clearly the left hand side
            𝑛𝑜 ,𝑛𝑘
( 𝜙𝑖𝑜𝑘 𝑐𝑙 ) 𝑘,𝑙    and ( 𝜙 𝑗𝑜𝑘 𝑐𝑙 ) 𝑘,𝑙
                                    𝑛𝑜 ,𝑛𝑐
                                           , each being lexicographically     cannot be strictly bigger than the right. Contradiction. 
                =1                      =1
sorted over options (indexed by 𝑜𝑘 , and over predicates                                                            1 -Lipschitz function wrt.
                                                                              Theorem 3.2. coop((·, g 0 )) is a 1−
inside each option (indexed by 𝑐𝑙 ), so that the option and                                                       0
                                                                                                                      𝑘
                                                                              k · k G for any g such that 𝜅 ((g, g )) = 𝑘.
alternatives orderings are irrelevant.
   If the two goals are different, this means that there exists               Proof. Let as assume that
𝑘∗ , 𝑙 ∗ such that 𝜙𝑖𝑘∗ 𝑙∗ ≠ 𝜙 𝑗𝑘∗ 𝑙∗ . Let’s take the smallest such
𝑘∗ and a corresponding smallest 𝑙 ∗ . This means that there                                             kg𝑖 − g 𝑗 k G = 𝑁𝑧𝜙 .
exists an option in one the goals, that the other goal does
not possess. Without loss of generality, let us assume it is an               From the definition of the metric this means there are exactly
                                                                              𝑧 predicate states where one of them is rewarding and the
option of g𝑖 , meaning that ¬∃𝑘0 𝜙 𝑗𝑘0 = 𝜙𝑖𝑘∗ . Since this option
uses unique predicates across the goal, let us define 𝑠∗ as a                 other is not.
simulation state such that all the predicates of this option                     Let us denote by 𝑦 number of predicate states where both
are true, while all the other predicates are false. Then we                   g𝑖 and g 0 are rewarded. Then the number of predicate states
have                                                                          where g 𝑗 and g 0 are rewarded has to belong to ( 𝑦 − 𝑧, 𝑦 + 𝑧).
                   𝑟g𝑖 ( 𝑠∗ ) = 1 ≠ 0 = 𝑟g 𝑗 ( 𝑠∗ )                           Now by denoting 𝑘ˆ = 𝑘𝑁𝜙 we have
proving that 𝑟g𝑖 ≠ 𝑟g 𝑗 and thus g𝑖 . g 𝑗 .
                                                                                 kcoop(g𝑖 , g 0 ) − coop(g 𝑗 , g 0 )k( 𝑁𝜙 − 𝑘ˆ) ≤ 𝑧
  The only thing left is to count such goals. For that, let us                                                                    = kg𝑖 − g 𝑗 k G 𝑁𝜙 ,
note that this is an iterative process, where for each 𝑖th of
𝑛𝑜 options we can pick 𝑛𝑐 out of 𝑛𝑎 /2 − 𝑖 · 𝑛𝑐 predicates to be              and thus
used (since we already picked 𝑖 · 𝑛𝑐 before, and we are not                                                                     𝑁𝜙
picking negations). Once we picked the predicates, each of                         kcoop(g𝑖 , g 0 ) − coop(g 𝑗 , g 0 )k ≤                kg𝑖 − g 𝑗 k G
                                                                                                                            𝑁𝜙 − 𝑘ˆ
them can be either itself or its negations, which introduces
the 2𝑛𝑐 factor. And since the process is order variant, we                                 𝑁𝜙                          1
                                                                                    =               kg𝑖 − g 𝑗 k G =       kg𝑖 − g 𝑗 k G
need to simply divide by the number of permutations of                                  𝑁𝜙 − 𝑘𝑁𝜙                      1−𝑘
length 𝑛𝑜 , leading to
                                                                              It is natural to ask if the restriction imposed is not empty,
                       1 Ö
                         𝑛𝑜 
                               𝑛𝑎 /2 − 𝑖𝑐 𝑛¤ 𝑐
                                                                            but it is easy to prove that in the vicinity of any game there
                                                   2𝑛 𝑐                       is another one satisfying said restriction.
                      𝑛𝑜 !            𝑛𝑐
                             𝑖=1
                                                                              Proposition B.1. For any game G = (g, g 0 ) where 𝜅 (G) =
and completing the lower bound proof.                                         𝑘 > 0 there exists a goal g 00 such that 𝜅 ((g, g 00 )) = 𝑘 and it is
                                                                              in vicinity of the previous game in the sense that
  The upper bound comes from simply noting that every
reward function that comes from a Boolean expression with                                                                         1
                                                                                                 k(g, g 00 ) − (g, g 0 )k𝔊 =         .
𝑛𝑜 alternatives, each being a conjunction of 𝑛𝑐 out of 𝑛𝑎                                                                       2 𝑁𝜙

## Page 54

Open-Ended Learning Leads to Generally Capable Agents



   Without loss of generality let us assume that g has at
least one rewarding predicate state 𝜙 (s∗ ). If 𝜙 (s∗ ) is also
rewarding for g 0 then we define g 00 as an exact copy of g 0 ,
but set 𝜙 (s∗ ) to be non rewarding thus the distance between
the two is 1. If it was not rewarding in g 0 we symmetrically
make it rewarding in g 00 , again moving by 1 in the game
space. The resulting game (g, g 00 ) has 𝜅 ((g, g 00 )) = 𝑘 since
we did not add any new rewarding predicate states.
                                                                    

Theorem 3.3. For every two player game G such that ˆ  𝜅 (G) =
𝑘 and a desired change in competitiveness 𝑚 ∈ (−comp(G) , 1−
comp(G)) such that 𝑘 | 𝑚 | ∈ ℕ there exists a G 0 such that
                                               𝑘 |𝑚 |
comp(G 0 ) = comp(G) + 𝑚 and kG − G 0 k𝔊 ≤ 2 .

Proof. Let us first assume that 𝑚 > 0, consequently comp(G)
is smaller than 1, which means that if we look at G = (g1 , g2 )
we can find at least 𝑘 · (1 − 𝑚) predicate states, where
𝑟g1 ( 𝜙 (s) 𝑖 ) = 𝑟g2 ( 𝜙 (s) 𝑖 ). Let us define

                             1 − g2 ( 𝜙 (s)) if 𝜙 (s) ∈ {𝜙 (s) 𝑖 } 𝑚𝑘
                           
         g20 ( 𝜙 (s)) :=                                           𝑖=1
                                     g2 ( 𝜙 (s)) otherwise

By construction 𝜅 ((g1 , g2 ))         =     𝜅 ((g1 , g20 )) and
comp((g1 , g2 )) + 𝑚              =     comp((g1 , g20 )) and
                               2 . Proof for 𝑚 < 0 is analo-
k (g1 , g2 ) − (g1 , g20 )k = 𝑘𝑚
gous.                                                          


C| Proofs for Section 5 (Learning Pro-
   cess)
Theorem 5.1 (Value Consistency). For a goal g                      :=
Ô 𝑘 Ó𝑛𝑜
 𝑜=1
     [ 𝑐=1 𝜙𝑜𝑐 ] we have

                 V∗ (g𝑙 ) ≤ V∗ (g) ≤ V∗ (g𝑢 )
           Ô −1 hÓ𝑛𝑜       i         Ô𝑘 hÓ𝑛0𝑜        i
for g𝑙 := 𝑜𝑘=1          𝜙 , g𝑢 :=
                   𝑐=1 𝑜𝑐               𝑜=1
                                                 𝜙
                                              𝑐=1 𝑜𝑐
                                                       where
𝑛𝑜0 ≥ 𝑛𝑜 .

Proof. Since g𝑙 differs from g by simply missing the 𝑘th
option, this means that the corresponding reward function
                 𝑛                 𝑛      
            𝑘−1     𝑜            𝑘      𝑜
  𝑟g𝑙 (s) = max min 𝜙𝑜𝑐 (s) ≤ max min 𝜙𝑜𝑐 (s) = 𝑟g (s) .
             𝑜=1    𝑐=1              𝑜=1     𝑐=1

Consequently V∗ (g ) ≤ V∗ (g) . Analogously, g
                    𝑙                           𝑢 differs from
g by potentially having additional predicates in each options,
this means that the corresponding reward function
                                   " 0         #
             𝑘      𝑛𝑜               𝑘      𝑛𝑜
  𝑟g (s) = max min 𝜙𝑜𝑐 (s) ≤ max min 𝜙𝑜𝑐 (s) = 𝑟g𝑢 (s) .
            𝑜=1    𝑐=1              𝑜=1     𝑐=1


Consequently, V∗ (g) ≤ V∗ (g𝑢 ) .                                   
