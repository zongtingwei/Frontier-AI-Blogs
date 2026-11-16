# Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning

Source: https://arxiv.org/pdf/2205.06760

## Page 1

2022-5-16




                                         Emergent Bartering Behaviour in Multi-Agent
                                         Reinforcement Learning
                                         Michael Bradley Johanson1 , Edward Hughes1 , Finbarr Timbers1 and Joel Z. Leibo1
                                         1
                                             DeepMind



                                         Advances in artificial intelligence often stem from the development of new environments that abstract
                                         real-world situations into a form where research can be done conveniently. This paper contributes such an
                                         environment based on ideas inspired by elementary Microeconomics. Agents learn to produce resources in
                                         a spatially complex world, trade them with one another, and consume those that they prefer. We show that
                                         the emergent production, consumption, and pricing behaviors respond to environmental conditions in the




arXiv:2205.06760v1 [cs.AI] 13 May 2022
                                         directions predicted by supply and demand shifts in Microeconomics. We also demonstrate settings where
                                         the agents’ emergent prices for goods vary over space, reflecting the local abundance of goods. After the
                                         price disparities emerge, some agents then discover a niche of transporting goods between regions with
                                         different prevailing prices—a profitable strategy because they can buy goods where they are cheap and sell
                                         them where they are expensive. Finally, in a series of ablation experiments, we investigate how choices in
                                         the environmental rewards, bartering actions, agent architecture, and ability to consume tradable goods
                                         can either aid or inhibit the emergence of this economic behavior. This work is part of the environment
                                         development branch of a research program that aims to build human-like artificial general intelligence
                                         through multi-agent interactions in simulated societies. By exploring which environment features are
                                         needed for the basic phenomena of elementary microeconomics to emerge automatically from learning,
                                         we arrive at an environment that differs from those studied in prior multi-agent reinforcement learning
                                         work along several dimensions. For example, the model incorporates heterogeneous tastes and physical
                                         abilities, and agents negotiate with one another as a grounded form of communication. To facilitate further
                                         work in this vein we will release an open-source implementation of the environment as part of the Melting
                                         Pot suite (Leibo et al., 2021).


                                         Contents

                                         1 Introduction                                                                                              3

                                         2 Related Work                                                                                              8
                                           2.1 Exploration and the road to AGI . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           8
                                               2.2 Pure conflicting interests . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   10
                                               2.3 Pure common interest . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       11
                                               2.4 Mixed motivation settings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      11
                                               2.5 Agent-Based Computational Economics . . . . . . . . . . . . . . . . . . . . . . . . . .          14
                                               2.6 AI Economist . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     18
                                               2.7 Comparison to this work . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      19

                                         3 Background                                                                                               20
                                               3.1 Markov Games . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       20
                                               3.2 Reinforcement learning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       21


                                         Corresponding author(s): Mike Johanson (mjohanson@deepmind.com) or Joel Leibo (jzl@deepmind.com)

## Page 2

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



  3.3 Multi-agent reinforcement learning . . . . . . . . . . . . . . . . . . . . . . . . . . . .      22
  3.4 Supply and Demand . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       23

4 The Fruit Market Environment                                                                        25
  4.1 Movement, Production, and Consumption . . . . . . . . . . . . . . . . . . . . . . . . .         27
  4.2 Offers and Exchanges . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      28
  4.3 Opportunity Costs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     33
  4.4 Distributed Training . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    33
  4.5 Overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    33

5 Experiments                                                                                         34
  5.1 Production, Consumption, and Trade . . . . . . . . . . . . . . . . . . . . . . . . . . .        34
  5.2 Supply and Demand Shifts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      41
  5.3 Marketplaces . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    48
       5.3.1 Moving the Marketplace . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       51
  5.4 Trade Radius . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    56
  5.5 Regions, Borders, and Merchant Behavior (Arbitrage) . . . . . . . . . . . . . . . . . . .       57
       5.5.1 Quantifying the Neutral Region Advantage . . . . . . . . . . . . . . . . . . . .         64
       5.5.2 Emergence of Merchant Behaviour . . . . . . . . . . . . . . . . . . . . . . . . .        65
       5.5.3 Merchant Behaviour in Other Settings . . . . . . . . . . . . . . . . . . . . . . .       71

6 Ablations and Tuning                                                                                76
  6.1 Hunger penalty . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    76
  6.2 Movement Penalty . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      81
  6.3 Agent Architecture . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    83
  6.4 Trade Mechanics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     85
       6.4.1 Drop and Give Actions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      85
       6.4.2 Compatible versus Inverse Offer Resolution . . . . . . . . . . . . . . . . . . . .       87
       6.4.3 Accept Actions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     90
       6.4.4 Dynamic Offer Actions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      99

7 Future Work                                                                                        103

8 Conclusion                                                                                         104

Appendices                                                                                           114

A Agent Architecture                                                                                 114




                                                                                                       2

## Page 3

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



1. Introduction

We would like to build artificial agents capable of innovating as humans do. We believe that theoretical
and algorithmic frameworks such as decision theory and reinforcement learning (or RL) are relevant
to this goal. However, one reason we have not yet succeeded in building such agents stems from a
fundamental tension between what these theories are good at—mainly strengthening weak and unlikely
behaviors so they become more prevalent and refined—and what we actually want them to do: discover
truly novel and innovative behaviors that do not occur with any frequency at all at the start of their
learning.
    As anyone who ever tried to train a pigeon to bowl will attest, if you must wait to provide the first
reward until the pigeon naturally emits an approximation of the desired behavior, you will have to wait a
very long time indeed (Peterson, 2004). In terms of Bayesian decision theory, the prior distribution must
contain the novel behavior within its support. Otherwise, no amount of evidence for its superiority will
suffice to nudge its probability off zero (Kalai and Lehrer, 1993). L. J. Savage illustrated the problem
with a pair of proverbs. A small world is one where you can always “look before you leap”. A large world
is one where you must sometimes “cross that bridge when you come to it” (Binmore, 2007; Savage,
1951). Bayesian decision theory is only valid in small worlds. Yet the real world is large.
    In large worlds, RL becomes a theory of how to strengthen weak behaviors, not a theory of how
to generate wholly new ones. This is because an innovative behavior cannot be reinforced until a
close-enough approximation to it has been emitted for the first time. RL researchers employ a variety of
methods to encourage agents to continually emit novel behaviors. Many amount to injecting randomness
in to action selection, as in 𝜖 -greedy and entropy regularized Boltzmann exploration (Sutton and Barto,
2018). Osband et al. (2019) calls this approach random dithering. Dithering provides an agent with
opportunities to experience the rewards that may be obtained with behaviors it never tried before.
However, dithering is an inefficient way to traverse a large world. Consider: an 𝜖 -greedy agent selects
the action it currently thinks is best with probability 1 − 𝜖 and otherwise selects uniformly at random
from all available actions. The probability of it emitting any particular novel behavioral sequence—i.e. a
sequence containing no actions initially thought to be valuable—decays exponentially as the length of the
sequence increases (Kakade, 2003; Osband et al., 2019). Optimistic initialization is another approach to
exploration, which positively biases the agent’s initial reward estimates for every state and action (Sutton
and Barto, 2018). However, absent prior knowledge concerning where to place one’s optimism, it reduces
to a general drive to explore all states and actions, an impossible task and an inefficient and distracting
bias in large worlds.
    There are many other more sophisticated approaches to exploration in RL but all struggle in large
worlds for the same reason: the farther the target behavior is from the current best known behavior, the
more the agent must experiment with actions it believes to be unattractive in order to find it. In large
worlds the target behavior may be very far away indeed. More sophisticated approaches to exploration
seek to choose experimental actions more judiciously than random dithering, but there are limits to
how much efficiency can be gained this way without incorporating prior knowledge (Osband et al.,
2019). As a result, RL is often bad at discovering beneficial behaviours (i.e. action sequences) when they
never occur by chance before learning and a random agent never emits them. Yet these are exactly the
behaviors that we are most interested in discovering. We know that humans can innovate: examples
include composing Beethoven’s 5th symphony, designing spacecraft to take astronauts to the moon, and
devising agricultural technology to feed billions of people. We want to develop algorithms that can
innovate as humans do.
    So far we have assumed that we cannot rely on the agent’s learning environment having any particular
structure. The logic underlying this assumption is clear: since we want our RL agents to succeed in any



                                                                                                          3

## Page 4

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



environment it follows we must prefer exploration techniques such as 𝜖 -greedy that eventually converge
in all environments, particularly those where no prior knowledge can be leveraged. This starting point led
us to a pessimistic conclusion about RL’s ability to explain innovation. On the other hand, allowing prior
knowledge would completely change the picture. There are many RL algorithms that explore efficiently
when provided with correct prior knowledge in one form or another, even in large worlds (e.g Gupta
et al. (2018)). Perhaps by restricting our attention to natural environments like those in which humans
evolved we can uncover the roots of innovation. After all, natural environments do not cover more than
a vanishingly tiny slice of the space of all possible environments, and they may have useful properties
relevant to promoting exploration by the agents that inhabit them. Moreover, the RL environments we
typically use for research were never intended as models of situations conducive to the evolution or
development of natural intelligence. They could systematically fail to capture the important properties
of natural environments.
    Indeed, two independent strands of biological evidence and reasoning suggest that most of our RL
environments miss something important that is present in natural environments. In laboratory animals,
manipulations of the rearing environment produce profound effects on both brain structure and behavior.
For example, laboratory rodent environments may be enriched by using larger cages which contain
larger groups of other individuals—creating more opportunities for social interaction, variable toys
and feeding locations, and a wheel to allow for voluntary exercise. Rearing animals in such enriched
environments improves their learning and memory, increases synaptic arborization, and increases total
brain weight (Van Praag et al., 2000). The second strand of biological reasoning concerns the “social
brain hypothesis” for the evolutionary emergence of intelligence in the primate order (Dunbar, 1998). It
is based on the observation that a species’ brain size correlates well with its typical social group size
(adjusted for overall body size). The correlation holds over the entire primate order, which spans three
orders of magnitude in brain size (Dunbar and Shultz, 2017). As a general rule, primates who live in
larger groups have larger brains. The social brain hypothesis suggests that larger social groups, which
were necessary for reasons such as mitigating predation risk, gave rise to myriad new problems of social
origin. The need to solve these was the driver for the evolution of greater and greater intelligence
in the primate order. In RL terms, the hypothesis is that the socially enriched environments of the
“brainier” species contained the right mix of problems to encourage agents to devote effort toward finding
intelligent solutions.
    Moreover, many critical innovations concern the coordinated behavior of more than one agent. The RL
community’s standard method of addressing the problem of exploration, intrinsic motivation (e.g. Pathak
et al. (2017)), is uniquely unsuited for the finding of equilibria involving extensive coordination between
agents since intrinsic motivations are, by definition, intrinsic—depending only on self-generated signals,
which cannot easily be correlated to those in others.
    Fortunately there is a subfield of RL that considers social enriched environments: multi-agent
reinforcement learning (MARL). Multi-agent environments are inherently non-stationary, as each
agent’s stream of experience and optimal behaviour changes as the other agents learn and change their
behaviour. As the population learns, new niches may be created that an agent can fill, or other agents
may start to contest an agent’s current niche. This provides agents with extrinsic motivation to continually
explore new behaviors as the population adapts (Baker et al., 2019; Balduzzi et al., 2019; Leibo et al.,
2019a; Wang et al., 2019b). In theory such multi-agent systems may continue to explore forever. In
practice they often reach an equilibrium point and stop exploring. Efforts to understand how these
systems work create tension with the dominant “single-agent paradigm” of artificial intelligence and
cognitive science. In short, all the representations that matter are no longer inside the agent’s “head”,
but rather are distributed in some fashion between the agent, the population, the environment, and the
training protocol itself.




                                                                                                          4

## Page 5

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



    Multi-agent environments feature causal forces that provide extrinsic motivation to explore. For
example: consider the supply and demand forces in Microeconomics. They are created by the aggregate
behavior of individual agents. They constitute real motivational forces for the utility maximizing agents
who populate economic theory in the sense that changes in supply and demand cause systematic
incentives for agents to change their behavior in specific directions. For instance, an increase in the
price at which I can sell a widget incentivizes me to produce more widgets. Likewise, a decrease in the
number of agents competing with one another to buy my widgets incentivizes me to lower the price at
which I sell them, or to decrease production. These same forces can sometimes motivate innovation. If
demand for the widgets made in my factory increases strongly enough—and I cannot simply raise the
price—then I become incentivized to find ways to make more of them or to make them more efficiently,
perhaps by improving a manufacturing process. The example illustrates that there is not necessarily any
explore-exploit trade-off. In fact, real world environments often have properties that make it possible for
agents to explore by exploitation (see also Leibo et al. (2019b)).
    So far we have argued that the social environment—that is, the set of other agents in the world—
shape the reward landscape and thereby provide extrinsic motivation for agents to explore and innovate.
The underlying environment, or substrate, that these agents inhabit also plays a role in motivating
agents to innovate. For instance, a very simple substrate consisting of just an empty room devoid of
objects admits no innovation, no matter how large or complex the agent population is that inhabits
it. We can extend this kind of argument much further. Consider what would happen if you connected
a large language model such as GPT-3 (Brown et al., 2020) to the latest RL-based agent that solves
complex problems in a 3D world (to be concrete, perhaps consider Parisotto et al. (2020) or any other
state of the art single-agent RL algorithm applicable to 3D simulated worlds). Also, for this thought
experiment, assume that we have somehow solved the problem of language grounding (described in
for example Harnad (1990)). Choose as the substrate a 3D simulation with realistic physics such as
the one underlying the DMLab-30 suite of environments (Espeholt et al., 2018). Then connect 100 of
these state-of-the-art RL agents to it. Give them the ability to talk to one another by querying the large
language model and sending one another streams of text. Since we have assumed that the language
grounding problem has already been solved, the agents are thus able to refer to all the objects in their
world by name, and that knowledge is integrated into their broader language understanding provided
by the language model. Let all 100 agents live simultaneously in the same simulated world. Now, what
would happen? The “social-is-all-you-need” hypothesis appears to suggest that this would be enough
to set off a cumulative cultural innovation explosion ratchet. But would it really? Surely the specific
properties of the substrate matter too. We do not believe that any environment containing sufficient
complexity can generate innovation, not even for a multi-agent system with deeply complex individual
agents having a lot of cognitive capacity1 . This raises the question: which properties of the environment
matter and which do not? Are there necessary and sufficient conditions for an environment to “allow for”
substantial innovation? How do we even study such questions? The present paper concerns a particular
hypothesis in this realm: that properties that are important in microeconomics will also be important
for motivating agents to explore and innovate. The reason is that economics is a science of incentives.
The environmental properties highlighted in economics are those that create incentives for agents to
interact. Meanwhile in AI, incentives are also the motive force for agents to explore. Incentives are what
we think are lacking in the social-only thought experiment. Without any incentive to innovate, agents
simply won’t.
    Exploration by exploitation depends on the environment to furnish incentives for exploration. Incen-
tives induce gradients in value over policy space. For instance, competitive incentives provide an intrinsic
drive for exploration. As soon as one agent starts habitually exploiting any particular solution it creates
  1 For instance, some environments are just too simple or afford too little means of communication and too little interdepen-

dence for a “social-is-all-you-need” intelligence ratchet to get off the ground.



                                                                                                                            5

## Page 6

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



an incentive for other agents to invest time and energy into learning how to adapt in response. In strictly
competitive two-player settings such as the games of go or heads-up poker (Bowling et al., 2015; Silver
et al., 2017), we would describe the agents as adapting to exploit each other, and (if using appropriate
algorithms) would eventually converge to a stalemate: a Nash equilibrium. However, that point may be
arbitrarily far away from their initial behavior. In a large world, it is possible for agents to continually
refine their behaviours and innovate new ones to better adapt to each other for a very long time.
     Economic behaviors like production, consumption, and trade are enacted by individuals, but weaved
together in a complex whole composed of the interaction of many individuals and the environments they
inhabit. A mutually supporting system of such behavior exerts incentives on individuals to learn specific
kinds of things, such as how to improve the efficiency of a production process. This is true for human
economies and ought also to be true in artificial economies. Read (1958) illustrates the idea with a short
story told from the perspective of a pencil proudly describing its heritage. The pencil’s wood came from a
straight grain cedar tree in Northern California, cut down by a team of loggers bearing saws, trucks, and
rope. The pencil’s graphite was mined in Sri Lanka and its mining involved a range of other tools, and
had to be shipped by sea to the pencil factory. Numerous dockworkers, sailors, and lighthouse keepers
all take action to ensure its safe passage. The story goes on like this for several pages, until the reader
is left with real sense of awe at the complexity of the globe-spanning cooperative machine that gave
birth to the pencil. Read (1958) points out that it is not even necessary that all the people involved in
the pencil’s construction ever lay eyes on the final product or have any interest in it themselves. But the
pencil-producing system as a whole hangs together anyway. Indeed, it does more than that that: it thrives.
The individuals involved need not care about pencils, or be aware of upstream or downstream steps in
the creation of pencils, but are all linked nonetheless through the system of incentives provided by the
market economy. All act toward their local ends, and the “invisible hand” of the market coordinates their
activities. Furthermore, consider what happens if demand for pencils increases, something that could
occur for instance if the overall population size increased. All else being equal, greater demand for pencils
creates greater demand for graphite and cedar wood. It incentivizes all of the many different individuals
involved in the pencil production supply chain to make local efficiency improvements, so they may
ultimately sell more of their product to obtain greater profits, taking advantage of the increased demand.
In terms of reinforcement learning, the incentives created by the market economy are experienced by
agents as gradients in value over policy space. Imposing such a gradient has a strong effect on the policies
that agents may ultimately learn.
    The emergence of economic behavior in MARL engages somewhat different logic than in economics.
Consider the following illustrative example resembling what can be found in any introductory economics
textbook. Farmer Alice—who has corn—and farmer Bob—who has chickens—have utility functions
such that they can benefit from trade. Alice wants some chickens and Bob wants some corn. A simple
economic analysis proceeds from there. One result is a model that predicts their supply and demand
behavior: the classic intersecting supply and demand curves model (e.g. Samuelson and Nordhaus
(1995)). However, this derivation assumed from the outset that Alice and Bob already know how to
trade. For example: Alice must know that she would gain more utility if she had chickens, that Bob has
chickens, that Bob wants corn, that there exists a sequence of actions they could each take to exchange
these goods, and that Bob is also aware of these facts. In economic models that assume rational agents,
this knowledge and behaviour is taken for granted. This assumption makes sense: the human agents
being modelled perform these exchanges many times every day without much thought. However, when
the agents are reinforcement learning agents that learn through their own stream of experience, with no
a priori knowledge of what their observations mean, what effect their actions have, or that other agents
are in fact goal-seeking and adapting entities and not just non-adaptive parts of the environment that
happen to move around, it is not at all clear that the agents will learn to trade with each other. Further,
even if they do discover the sequences of actions required to produce, trade, and consume goods, it



                                                                                                           6

## Page 7

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



is similarly unclear that their behaviour will evolve in the directions we predict of theoretical rational
agents under the pressure of abstract supply and demand forces.
    In this paper, we will study exactly this emergence of microeconomic behaviour—production, trading,
and consumption—in populations of state-of-the-art reinforcement learning agents. In our environment
called Fruit Market, deep reinforcement learning agents learn from scratch how to produce, trade, and
consume resources in order to maximize their individual reward. When the environment is changed in
ways familiar to a Microeconomics 101 student, by adjusting environmental features related to supply or
demand, the population’s equilibrium production, consumption, and pricing behaviour largely shifts
in the directions we expect from Microeconomics. Our environment includes dimensions of space and
time, allowing for the emergence of phenomenon such as local prices reflecting the nearby abundance of
resources, and arbitrage behaviour by agents who learn to exploit those price differences. However, our
work is not really about applying state-of-the-art artificial intelligence to economic modeling (for that, see
instead Zheng et al. (2020)). Instead, our goal is to explore this emergence of microeconomic behaviour
just as we would study any other social behaviour within the broad project of creating artificial general
intelligence (AGI).
     A key element of this work is our exploration of what microeconomic knowledge, if any, must be
built into the environment in order for current state-of-the-art agents to discover and refine production,
consumption, barter, and arbitrage behaviors. We restrict ourselves to only adjusting the environment.
The agents we use are generic deep reinforcement learning agents which have been widely used in
other MARL research. They start training from a randomly initialized state and have no domain-specific
prior knowledge, parameter tuning, or code. In this setting, we find numerous ways to manipulate
the environment that can radically change the final behavior that a population converges to, including
whether trade flourishes between agents, or does not emerge at all. In addition to our empirical results
demonstrating successful learning by the agents, we also include a large analysis of these environmental
choices to show why they were made, and how alternative choices perform. For example, we will
demonstrate that current agents do not learn to trade if their actions for doing so are overly generic,
such as “drop an item on the ground” or “give an item to another agent”. These actions could be used to
trade goods, but it is difficult to learn to use them appropriately: why give an item to another agent
if they have not yet learned to give something else in return? However, if the environment includes a
mechanism that facilitates trading by making the exchange atomic—simultaneously swapping items
between agents that have agreed—then the agents do consistently learn how to trade. In the real world,
there would be a whole system of conventions, norms, and institutions to support this, such as concepts
of private property ownership that serve to coordinate everyone’s expectations so that trades can proceed
more-or-less atomically (Segal and Whinston, 2013). When we assume an automatic trade facilitation
mechanism we sidestep the critical question of how all that structure could emerge. This move turns
out to be essential for the present work. We would not have been able to make progress using today’s
state-of-the-art generic agents otherwise. However, if our agents cannot learn without such mechanisms
in the future, it will ultimately have negative implications for our MARL agents’ generality since there are
surely many important economic behaviors and phenomena that follow from properties of the underlying
market-inducing conventions, norms, and institutions (Coase, 1988). Without dismissing the importance
of such market-inducing structures, we set them aside for now. By focusing our attention on the case
featuring the automatic trade resolution mechanism we are able to make progress on downstream
questions like how environmental changes (e.g. supply and demand shifts) affect emergent production,
consumption, barter, and arbitrage behaviors. Learning these behaviors is still a complex feat for MARL
agents as they involve interleaved decisions of where and what to harvest and where to travel to find
others to trade with, as well as what offers to make and accept.
    AI research relies on simulation environments that capture important cognitive and social challenges.
This is because agents that learn in such environments face incentives that push them to develop habits


                                                                                                            7

## Page 8

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



of cognition and discover essential concepts that describe their world and how they can effectively
behave in it (Silver et al., 2021). One implication of this research method is that, towards the goal of
constructing generally capable agents, researchers must continually grow the set of environments under
consideration. Eventually it should reflect a full accounting for all conceptually distinct principles of
intelligence. For the domain of social intelligence, so rich in real-life, its mirror in MARL research remains
woefully incomplete. Our goal in this work is to add these themes of trading, negotiation, specialization,
and adaptation to a changing population to the areas examined in MARL research. To facilitate further
research in this direction, we have prepared an open-source version of our environment which we will
incorporate into the next release of the Melting Pot environment suite (Leibo et al., 2021)2 .


2. Related Work

Many AGI researchers take an approach to building advanced learning systems based on the idea of
reverse engineering human intelligence. Part of the reverse engineering approach involves trying to
elucidate the correct list of cognitive abilities that one would need to establish a putative AGI possesses
in order for us to declare victory and consider it a human-like artificial agent. The most obvious
such abilities are the “classic” cognitive abilities like perception, attention, and memory. However,
numerous other schemes exist (e.g. Schneider and McGrew (2018); Spelke and Kinzler (2007)), and the
problem of how to measure whether or not a putative AGI displays a particular ability is not entirely
resolved (Hernández-Orallo, 2017). However, recent developments that adapt to RL the relentless focus
on measuring generalization long advocated by the supervised machine learning community are widely
seen as a positive methodological development (e.g. Cobbe et al. (2019); Crosby et al. (2020); Fortunato
et al. (2019); Juliani et al. (2019); Leibo et al. (2021); Machado et al. (2018); Zhang et al. (2018)).


2.1. Exploration and the road to AGI

In one paradigm, the cognitive abilities are themselves regarded as potentially emergent from generic
experiential learning under a simple reward function (Silver et al., 2021); it is called the reward is
enough hypothesis. It contrasts with the hypothesis that specialized inductive biases will be needed for
each ability (as advocated for instance by Lake et al. (2017) and Marcus (2018)). From our vantage
point, the important thing about the reward is enough hypothesis is that it casts the problem of cognitive
ability discovery as one of extremely deep exploration. It requires agents to emit behaviors very far from
those they would emit randomly, “sculpting” subsystems like long-term memory out of a pluripotent
initial neural machinery3 . The distance in behavior space that such exploration much traverse is truly
gargantuan.
    For years the prototypical exploration problem in RL has been the Atari game Montezuma’s Re-
venge (Bellemare et al., 2013). In this 2D “flip-screen” game, the player must guide a character through
a series of rooms where only a rather precise sequence of movements can get them through safely and
non-zero rewards are very rare. Thus policy and value gradients are often near zero and reinforce-
ment learning is very inefficient. Exploration research motivated by Montezuma’s Revenge addresses
the hypothesis that sparse rewards are the main difficulty in exploration. The idea is that if only the
   2 Melting Pot is available at https://github.com/deepmind/meltingpot.
   3 In cognitive science, Cecilia Heyes has articulated a theory of cognitive ability discovery that is broadly compatible with

ours (Heyes, 2019). In her view, some cognitive abilities such as natural linguistic proficiency are built up by generic learning
processes operating within the context of cultural evolution. Her term for these is cognitive gadget. For instance, the ability
to read is clearly a cognitive gadget since written language is no more than 6000 years old, too recent for genetic evolution to
have produced a specialized reading mechanism. The reward is enough account of Silver et al. (2021) similarly holds that
cognitive abilities may emerge from generic learning mechanisms and adds the unique hypothesis that for AI, one specific such
mechanism, reinforcement learning, is sufficient to originate all the other cognitive abilities.



                                                                                                                               8

## Page 9

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



rewards were instead dense—i.e. frequent—then, even if those rewards were not the “real” reward,
they would still induce a strong gradient capable of guiding policy learning around the space, where it
would eventually discover the solution. The sparse reward hypothesis led researchers to propose a great
variety of intrinsic motivation models: modified reward functions that push agents to seek novelty or
empowerment (e.g. Bellemare et al. (2016); Burda et al. (2018); Eysenbach et al. (2018); Gregor et al.
(2017); Karl et al. (2019)). These methods have been successful in Montezuma’s Revenge. But, on their
own, it is unclear how they could be made to scale up to the truly gargantuan amount of exploration
required to discover novel cognitive abilities demanded by Silver et al. (2021).
    Many researchers have sought to build off the observation that correct prior knowledge of the
environment, when presented in an accessible fashion, can be used to structure exploration (e.g. Goyal
et al. (2019); Mirchandani et al. (2021); Mu et al. (2022); Schwartz et al. (2019) and Tam et al.
(2022) all explored natural language-based representations of prior knowledge). Much of the emphasis
in AGI-oriented single-agent RL research is accordingly based on approaches that seek to learn rich
models and representations of the world that can then be deployed to support such long-term goal
directedness (Hessel et al., 2021; Hung et al., 2019; Schrittwieser et al., 2020). For instance, starting
with some amount of common sense, agents could represent that they do not know about a certain
area, make a concerted plan to investigate it, and then sequence all their actions over a long period of
time in order to follow through on that plan, integrating the knowledge thus acquired into their general
world model, and then repeat the process again from its new stronger starting point (e.g. Botvinick
et al. (2017); Lampinen and McClelland (2020); Shanahan and Mitchell (2022)). One version of this
approach makes the goal directedness explicit via generalized value functions (Sutton et al., 2011) with
the idea that, ideally, the (sub)-goals themselves would come from something like the agent’s abstract
understanding of its world (Veeriah et al., 2021; Vezhnevets et al., 2017).
   An alternative, and really quite different, approach starts by essentially giving up on solving the
sparse reward problem within the simulation itself. Instead, this approach relies on human trainers to
provide the diverse data needed to train the artificial agent using imitation learning (Finn et al., 2016;
Ho and Ermon, 2016; Osa et al., 2018; Ziebart, 2010), offline RL (Zolna et al., 2020), or by abstracting
RL away to treat the problem as one of data-driven sequence modeling Chen et al. (2021). Using human
data in this way it is possible to resolve the chicken-and-egg problem of RL. You need not first emit a
behavior before it can be reinforced if real humans provide the stream of experience (Abramson et al.,
2020).
    In their own ways, all the aforementioned approaches have been motivated via the sparse reward
hypothesis concerning the difficulty of engendering exploration deep enough to build cognitive abilities.
The central hypothesis motivating much of the AGI-oriented MARL research on the other hand is quite
different. In MARL it is natural to cast the problem not as sparse reward, but rather as premature
convergence to local optima that are not good enough. Even bad local optima, if isolated from the better
regions of policy space by vast intervening regions that are even worse, create basins of attraction that
are difficult to escape once entered. In MARL these local optima are also associated with equilibria.
Other players will be acting in some fashion that creates a local part of policy space with an incentive
structure from which gradient-guided learning cannot escape. The problem of exploring deeply enough
to build cognitive abilities is thus recast for MARL as a problem of equilibrium selection (Gintis, 2009;
Harsanyi et al., 1988). A similar perspective prevails in the study of ecosystem evolution (e.g. Swenson
et al. (2000)) and game theoretically informed political philosophy (Binmore et al., 1994; Gintis, 2014;
Skyrms, 1996; Sugden et al., 1986). Successful origination of significant new innovations entails adaptive
radiation in niche space (Boyd et al., 2011; Leibo et al., 2019b).
    The critical factors controlling multi-agent joint exploration are thus which equilibria exist in joint
policy space and how smooth and traversable are the non-zero gradient paths that link them to one



                                                                                                         9

## Page 10

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



another. Both are determined by the interaction of physical and social properties of the simulated system.
Physical properties include the simulated landscape. Social properties include the numbers of other
agents as well as their tastes and preferences. In light of this, MARL researchers have considered a variety
of different basic models of the multi-agent learning problem (Shoham et al., 2007), often stressing
just one component (e.g. physical or social) at a time. One basic distinction is between algorithms that
assume the “rules of the game” are not given (incomplete information, large worlds), in which case they
must explore to discover them; versus those that assume access to a perfect simulator of the game (or
world) dynamics. The latter is often called the planning setting and it includes recent work on games like
poker and go (Bard et al., 2020; Bowling et al., 2015; Brown and Sandholm, 2018; Moravčík et al., 2017;
Silver et al., 2017). The present paper is concerned with the former case: settings where exploration is
needed to discover the dynamics of the world.
   Most prior multi-agent reinforcement learning research on complex social situations where it is
necessary to explore falls into one of the following three categories:

   1. Pure conflicting interests (zero sum games)
   2. Pure common interest (pure coordination games)
   3. Mixed motivation settings such as sequential social dilemmas and bargaining problems

Lately there has been a push to consolidate all these disparate strands of research into a single combined
benchmark called Melting Pot, the idea being that MARL algorithms ought to be generic enough to work
across all three categories (Leibo et al., 2021).


2.2. Pure conflicting interests

Exploration is often facilitated in zero sum games as a result of “arms race” type learning dynamics—called
exogenous autocurricula in the terminology of Leibo et al. (2019a). For instance, in one project agents
were trained to play a team-based first-person shooter computer game based on Quake 3 (Jaderberg
et al., 2019). The game was 2v2 Capture the Flag. Doing well in this game requires agents to develop
“martial” skills such as aiming, chasing, shooting, dodging behind cover, and competitive strategizing, as
well as navigation and memory skills like exploring to find the opposing team’s flag and remembering
a quick path to bring it back to the goal, and cooperation skills to work effectively with a teammate.
Learning of these skills was driven by the need to continually outperform opponent teams. Since all
teams trained simultaneously, there would usually be, for any given agent, another in the population
at an appropriate skill level such that learning to defeat them would convey valuable lessons. When
an agent’s performance is weak or overfit to a particular situation or opponent, other agents in the
co-training population learn to exploit them, thereby incentivizing them to unlearn the aspects of their
behavior that cause it to perform poorly. In this way, the training process becomes self-correcting and
may accumulate new innovations over time. Bansal et al. (2018) applied a similar approach to a 3D
sumo wrestling game with simulated physics. In practice, successful co-adaptation algorithms for pure
conflict settings generally play not just against the latest (and strongest) policy, but also against as large
and diverse as possible a set of older policies (Balduzzi et al., 2019; Czarnecki et al., 2020; Lanctot et al.,
2017). This is the same insight underpinning the successful Nash league approach to Starcraft II Vinyals
et al. (2019). Among poker researchers and professionals (who similarly learn from experience), such
interactions are described with the phrase: “When you exploit your opponent, you are also teaching
them.”.
    Some of the most impressive examples of innovation arising from competitive multi-agent co-
adaptation are in cases with asymmetric agent roles. For instance, the interactions of adversarial
setter and solver agents can be used to motivate substantial exploration (Sukhbaatar et al., 2018), an


                                                                                                            10

## Page 11

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



idea that was also applied impressively to robotics applications (OpenAI et al., 2021). Also, a team from
Open AI showed that a population of co-adapting agents playing the game of hide-and-seek were driven
to discover tools and how to use them strategically in their environment (Baker et al., 2019).


2.3. Pure common interest

Unlike pure conflict situations where co-adaptation effects are often helpful to exploration and general-
ization, in pure common interest settings co-adaptation usually has the opposite effect. When your task
is to cooperate with a partner, finding a good response to their current policy disincentivises them from
further exploration. Thus partner agents overfit to each other’s quirks, which causes them to generalize
poorly and not explore enough. Accordingly, recent research in this area has been directed toward
generating agents capable of adapting on the fly, e.g. by metalearning (Duan et al., 2016; Wang et al.,
2016), so that they can then coordinate with a diverse set of other teammates, who might even be
human in some cases (Carroll et al., 2019; Strouse et al., 2021; Wu et al., 2020).
    Another line of work on situations of pure common interest is concerned with emergent commu-
nication and signalling systems. For instance, Foerster et al. (2016) studied the benefits of using a
differentiable communication channel to pass information between agents and Lazaridou et al. (2017)
studied how emergent communication patterns in referential games can be grounded in natural language
by co-training networks on both an interactive task (a multi-agent referential game) and a passive task
(supervised image-labeling task with natural language image labels). More recent work in this area
considered zero-shot coordination protocols where agents must adapt to new partners who may have
learned different “languages” (Bullard et al., 2020; Hu et al., 2020; Zhu et al., 2021).
     One especially relevant strand of this literature concerns communication that is intrinsically grounded
in the semantics of the underlying game and thus is not “cheap talk” (Cao et al., 2018; Lewis et al.,
2017). In this line of work, communication is regarded as negotiation over how to divide a set of items.
It is a temporally extended interaction because agents make a sequence of proposals, continuing until
acceptance, whereupon rewards are provided to both agents according to their preferences for each
item and their agreed split. Agents have different preferences over the items from one another, and do
not know each other’s preferences. Thus it is possible to negotiate cleverly and thereby capture a larger
share of reward for oneself. Initially Cao et al. (2018) found that it was necessary to modify the reward
function to force agents to be prosocial by having them optimize the collective return (sum of both
players’ rewards). However, more recently Noukhovitch et al. (2021) showed how that restriction could
be lifted, turning the environment into a mixed motivation setting, the class of environments featuring
both competitive and cooperative motivations to which we now turn.


2.4. Mixed motivation settings

Several new concepts are important for describing how physical and social properties of multi-agent
systems jointly cause the emergence of mixed motivation incentive structures. On the physical side, the
concept of a resource is useful for explaining how environments differ from one another. Following
Ostrom (2005)’s schema, we classify resources along two dimensions excludability and subtractability
(Table 1). Excludability refers to how efficiently users of the resource may be excluded from accessing
it. For example, I can exclude others from accessing resources in my home by locking the door, but I
cannot exclude others from accessing the fish in the harbor without some extraordinary intervention
like sending naval vessels to blockade it. Subtractability refers to the degree to which one user obtaining
a benefit from the resource depletes the amount of resource remaining. For instance, a hamburger is a
subtractable resource because once I have eaten it it is gone.
    Non-excludability makes individuals interdependent. Actions to consume or produce non-excludable


                                                                                                         11

## Page 12

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



                                       Exclusion is Feasible           Exclusion is Not Feasible
               Subtractable            private goods                   common-pool resources
               Non-Subtractable        club goods                      public goods

Table 1 | Classification of resources by excludability and subtractability properties (adapted from Ostrom
(2005)). A resource is excludable when it is possible to exclude another agent from accessing it. A
resource is subtractable when consumption by one agent reduces the amount available for consumption
by others. Standard examples of different categories of resources are: public safety (public good), clean
drinking water (common-pool resource), cable TV channel (club good), and housing (private good).


resources typically have externalities. That is, the choices taken by any one individual have an effect
on many others. Non-excludable resources are thus often associated with social dilemmas (Ostrom,
2005). Social dilemmas are situations where there is a tension between individual and collective rational-
ity (Kollock, 1998). They have been studied in game theory for decades and more recently generalized
to sequential social dilemmas to enable their study in more complex environments containing spatial
and temporal structure and dynamics using MARL (Leibo et al., 2017).
    Resources that are both non-excludable and non-subtractable are called public goods (Ostrom,
2005), see Table 1. Real life examples include clean air and national defense. Groups often face situations
where they must invest in order to provide a public good. In such situations it is possible for individuals
to free ride: benefiting from the work of the others without working oneself. Thus situations calling for
public good provision are generally rife with social dilemmas that, when they go unresolved, produce
incentives—i.e. individual policy gradients—pointing toward under-investment relative to the socially
optimal amount of investment. McKee et al. (2021) studied a sequential social dilemma game called
Clean Up that models an irrigation dilemma in which food only grows if an aquifer is clean, so at least
some individuals must expend time and effort to clean it, an activity that contributes to the public good.
However, all face incentives to free ride by standing away from the aquifer, near where the food will grow,
waiting for others to do the hard work of cleaning so that they may enjoy its benefits without contributing
any of their own work. McKee et al. (2021) found that humans are only able to find cooperative solutions
to Clean Up when they can easily track one another’s identity and reputation for contributing to the
public good. Generic self-interested deep RL agents failed to learn to cooperate regardless of whether
they were in anonymous or identifiable conditions. The authors then showed that by endowing the
agents with an inductive bias encoding the concept of competitive altruism (Hardy and van Vugt, 2006),
their results then resembled the human results: failure to cooperate in the case of anonymous players
but success in the case of identifiable players with salient reputations.
    Any resource that is non-excludable and subtractable is called a common pool resource (Ostrom,
2005), see Table 1. In this case, when individuals act selfishly, they may destroy a surplus that would
otherwise accrue to all (Ostrom, 1990), for instance by over-consuming and thereby destroying resources
on which all would otherwise benefit. Examples include common grazing pastures, fisheries, and forests.
In each it is difficult or impossible for individuals to exclude one another’s access. But whenever an
individual obtains a benefit from such a common-pool resource, the remaining amount available for
appropriation by others is at least somewhat diminished. For example, the overall fish stock is reduced
whenever you remove fish from the sea; the trick is to appropriate sustainably by removing fish more
slowly than their natural birth rate replaces them given the size of the existing stock. If each individual
agent’s marginal benefit of appropriation exceeds their share of the cost of further depletion, then they
are predicted to continue their appropriation until the resource becomes degraded. This inexorable logic
is called the tragedy of the commons (Hardin, 1968; Ostrom, 1990). It is typically impossible for an
individual acting unilaterally to escape this fate; since even if one were to restrain their appropriation,
the effect would be too small to make a difference (assuming the group is large). Thus individual-


                                                                                                        12

## Page 13

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



level innovation is not sufficient to evade the tragedy of the commons. Any group-level innovation
that resolves such a social dilemma must involve changing the behavior of a critical fraction of the
participants (Schelling, 1973).
     Common pool resources give rise to situations where agents face incentives that guide their exploration
in a systematically self-defeating direction. For the sequential social dilemma game “Commons Harvest”,
first introduced in Perolat et al. (2017), agents that emit random actions typically get higher scores than
agents who have begun to learn. However, there are endogenous ways by which agents can, through
their learning, come to alleviate the effect of these perverse incentives. Suppose that, by building a fence
around the resource or some other means, access to it can be made exclusive to just one agent. That
agent is then called the owner and the resource is called a private good (Ostrom, 2003), see Table 1.
The owner is incentivized to avoid over-appropriation so as to safeguard the value of future flow of
benefits from the resource from which they and they alone will profit. Such effects are recapitulated in
these models. Agents learn strategies wherein they exclude others from a portion of the resource. Then,
in accord with predictions from economics (Acheson and Gardner, 2005; Janssen and Ostrom, 2008;
Ostrom, 1990; Turner et al., 2013), sustainable appropriation strategies emerge more readily in the
“privatized” zones than they do elsewhere.
    The different incentive structures of Clean Up and Commons Harvest have myriad implications. For
instance, they respond differently to sanctioning motivations. Inducing agents to police one another’s
behavior by making (some of) them averse to disadvantageous inequity leads to cooperation in Commons
Harvest but not Clean Up. In Commons Harvest, agents must learn to associate their overconsumption with
negative consequences. Disadvantageous inequity averse agents feel incentivized to punish the agents
who consume the most resources the most rapidly. The punishment pattern thus provided is sufficient to
teach restraint, which is cooperation in Commons Harvest. On the other hand, disadvantageous inequity
aversion is ineffective for Clean Up because it doesn’t actually signal what the agent needs to positively
do. It merely communicates what not to do rather than what to do. There is not enough information in
the disadvantageous-inequity-aversion-induced pattern of punishment to build a whole new behavior
this way (Hughes et al., 2018).
     Beyond inequity aversion, there are a range of other agents and learning mechanisms capable of
resolving sequential social dilemmas. Several of them are algorithmically similar to the inequity aversion
mechanism; they work by replacing purely self-interested individual reward functions with reward
functions that take the rewards of other agents into account (Baker, 2020; Gemp et al., 2020; McKee
et al., 2020). Other work in this vein extended the reward function modification method by coupling
it to population-based training (Jaderberg et al., 2019) so that the reward functions themselves can
evolve over the course of training (Wang et al., 2019a). The authors used this model to study the
conditions under which the more altruism-promoting reward functions could evolve and found their
best results in a case resembling group selection, in accord with the expectation from evolutionary
theory (Nowak, 2006). Another prominent and rather different approach is based on the concept of
reciprocity. Famously in iterated prisoners dilemma, agents are incentivized to cooperate if their partner
always punishes defection by defecting themselves (tit-for-tat Axelrod (1984)). Both Kleiman-Weiner
et al. (2016) and Lerer and Peysakhovich (2017) describe hierarchical MARL agents where a hard-coded
high-level controller implementing tit-for-tat decides whether to play a cooperating policy, trained with
joint reward, or a defecting policy, trained using the default self-interested rewards. Eccles et al. (2019)
explored a different way of achieving cooperation via reciprocity: learn to recognize the “niceness level”
of other agents’ policies and then imitate their niceness level back to them. This approach performed
well on both Clean Up and Commons Harvest.
    The concept of heterogeneous preferences is important for MARL in mixed motivation settings, and
will be especially important in the present paper. We regard an individual’s taste as their own private



                                                                                                         13

## Page 14

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



information concerning the utilities they may place over the set of possible outcomes. Taste differences
between agents give rise to bargaining problems. One recent paper considers normative disagreement
as a bargaining problem (Stastny et al., 2021). Other work considers the case of multiple mutually
exclusive public goods with complex spatial and temporal dynamics using MARL (Köster et al., 2020;
Vinitsky et al., 2021). These interlinked collective action problems admit more than one way to cooperate,
but agents have divergent preferences over which way is best. In this case, uncoordinated cooperation
may be no better than mutual defection. Heterogeneous preferences make these social-dilemma-like
bargaining situations more difficult. However, in the more straightforward bargaining setting of the
present work, heterogeneous preferences will have the opposite effect. Agents can gain surplus utility by
trading with one another precisely because they have different tastes for the various items in their world.
    In the environment considered in the present work, Fruit Market, the underlying resources are both
excludable and subtractable; thus they are classified as private goods (Ostrom, 2005). Also, agents
have heterogeneous preferences. Thus Fruit Market falls into a part of the mixed motivation design
space that has not been explored much in prior MARL work. For instance, Fruit Market is not a social
dilemma. However, it is closer to the incentives structures often studied in agent-based computational
economics—the field to which we now turn.


2.5. Agent-Based Computational Economics

In economics, Agent-based Modeling (ABM or AB) or Agent-based Computational Economics (ACE)
are approaches to predicting and understanding the behaviour of economies through the interaction
of individual agents (Richiardi, 2014, 2017; Tesfatsion, 2006, 2021). Unlike statistical approaches
that model real data, or theoretical approaches that assume a population’s convergence to equilibrium,
agent-based approaches model the behaviours and incentives of independent entities (e.g. firms, families,
or individuals). The goal of this approach is to model and understand the emergent population-level eco-
nomic phenomenon from the interaction of smaller components, without the rationality and consistency
assumptions needed by approaches that assume equilibrium behaviour.
    While the architecture of an ABM or ACE computational experiment appears to have much in common
with MARL (one environment process which many individual agent processes connect to), their different
objectives lead to different choices in the environments and agents. For example, for agent-based
economic models to be useful, their agents’ individual behavior should be simple. Hand-crafted and
non-adaptive rules-based agents are commonly used. This is suitable for purpose because the focus is
on generating surprising population-level results. Complex population-level effects often arise from
simple individual behaviors. When adaptive or learning agents are used, their behaviour may appear
constrained (from a MARL point of view) to only choose somewhat reasonable actions. ABM and ACE
models emphasize the interaction between agents more so than the architecture or learning abilities
of the agents themselves. In contrast, in MARL research, it is the agents and their learning dynamics
that we are most concerned with, and we usually do not require our agents to accurately model any
real-life or rational behaviour, so long as they earn reward. With that distinction in objective noted,
however, we found the ACE modelling principles proposed by Tesfatsion to be well aligned with MARL
objectives (Tesfatsion, 2021, Section 2), and also note the aspiration to environments complex enough
to support the emergence of generally intelligent agents (Tesfatsion, 2021, Section 6).
    Several decades of prior work in economics used agent-based models to study trading between agents,
as we do in this work. However, as with any scientific model, including ours, the problem is abstracted
from the real life setting to create a simpler and more tractable model that excludes extraneous details.
For example, models in ABM, ACE, and economics-themed MARL environments may make simplifying
choices in the following aspects, each representing a spectrum of options:




                                                                                                        14

## Page 15

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



• Production. Do agents decide what and how much to produce? Alternatively, are they automatically
  granted goods at the start of each episode, or are production decisions only represented at a very
  high level to focus attention on trading?
• Consumption. Do agents make choices about what and how much to consume, or are all goods
  automatically consumed as a “bundle” at the end of each episode? Are goods only consumed for
  immediate reward, or can agents also use them in other ways, such as saving them for future
  consumption, or selling or trading them to earn more reward?
• Trade Prices. Do agents choose what prices to buy and sell goods at, or what offers to make
  when negotiating with other agents? Alternatively, are the agent’s prices determined automatically
  (e.g. at the midpoint of two trading agents’ marginal utility functions), or does the environment
  calculate one optimal price (e.g. a Walrasian equilibrium price) and enforce its use by all agents?
• Trade Partners and Interaction. Do agents choose which specific other agents to negotiate and
  trade with? Are agents restricted to only trade with other predetermined “nearby” agents according
  to an adjacency graph, or can they trade with anyone in the population? Do agents interact directly
  with each other to exchange goods by using a sequence of actions, or does the environment
  facilitate trading by swapping their goods in one atomic step, or do agents submit bids and asks
  to a local or global “order book” in the environment which pairs them up and exchanges goods
  automatically, without direct interaction?
• Trade Quantity. Do agents decide how many goods to buy and sell at a chosen time and price,
  thus allowing strategic decisions (e.g. hold some back to consume for reward, or to trade in the
  future if prices improve)? Alternatively, is the quantity decision automated, or do agents always
  sell all of their goods (if possible) after selecting a price, or are the goods being sold valueless to
  the agent such that they should always be sold at any available price?
• Spatial granularity. Does the environment have spatial dimensions, such that some agents,
  resources, or other entities are closer together than others? Are agents fixed in one location, or
  can they move through space, requiring decisions about where to produce and trade goods? Are
  spatial locations represented as discrete states representing nations, cities, square kilometers,
  square meters (about a person-sized area), or smaller (e.g. does the environment represent the
  difference between a player holding an apple in an outstretched hand suggesting a gift, versus the
  player carrying that same apple in a backpack)? Alternatively, is space essentially continuous (e.g.
  modelled at an extremely fine granularity) but with the relevant players and entities represented
  at one of those larger resolutions? Alternatively, is space removed as a consideration, and all agents
  are “in the same location” (e.g. in one room, or online) while they interact?
• Temporal granularity. Is each episode represented as a single timestep, where players take one
  action and then see a result? Does the interaction take place over a number of discrete rounds
  where players take specific types of actions (e.g., all players commit to production levels, then all
  players choose prices to sell goods at, then all goods are sold and players receive their payouts)?
  Alternatively, are episodes a long series of discrete (potentially fine-grained) timesteps where
  players choose arbitrary actions? Does each timestep represent a time interval on the order of
  months, days, minutes, seconds, or less (approaching continuous time)?
• Observation richness. Do all agents observe the true state of the environment, or does each agent
  have a private observation (e.g. as in an imperfect information game such as poker) that provides
  each agent with their own perspective? Does the observation contain only a small number of highly
  relevant state variables, or is the observation a rich and multimodal set of sensory inputs, such as
  egocentric (the world appears to move around the player, whether first-person or top-down) or
  allocentric (the player moves through the world) visual data represented by pixels?
• Model provided. Are agents given a perfect model of part or all of the environment to use for
  planning, or must they learn their behaviour (or build their own internal model) from experience?
  A common case is the agent’s knowledge of their own utility function: is reward granted through



                                                                                                      15

## Page 16

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



      some known function that can be tractably optimized (e.g. a Cobb-Douglas utility function4 ), or
      does the agent have an unknown utility function and must learn what behaviours grant reward
      through trial and error?
    • Agent quality. Are the agents simple programs written by hand to produce a desired behaviour,
      such as decision trees or state machines? Do they optimize a small number of internal parameters
      to adjust to recent conditions, without deviating too far from a predetermined policy? Alternatively,
      are they reinforcement learning agents that learn arbitrary behaviours from their own experience,
      and so might perform randomly, poorly, or unrealistically early or even late in training, but might
      also discover effective behaviours on their own, or innovate new behaviours that would have been
      too difficult to program in manually?


    The best choices for each of these aspects depends on the research goal being pursued. If the goal
is to model a specific real-world scenario with agents, it makes sense to manually design the agents
to encode or stay close to the desired behavior reflecting how the real-world agents behave, and to
simplify the environment to expose only the most salient factors and decisions. There is no need to
use computationally expensive state-of-the-art deep reinforcement learning agents that learn their own
policy from experience, if you can already program in the specific (and economically rational) behaviour
that you want them to use, and only intend to study the emergent population-level phenomenon arising
from those simple agents. Much of the related work we have encountered uses simple environments and
agents in order to study such emergent population-level behaviours. We will briefly note several examples
here, focusing on abstract environments that attempt to investigate trading behaviour itself, and not on
work that attempts to model real-world economies or behaviours. After this, we will describe in more
detail the recent “AI Economist” work Zheng et al. (2020) that we believe is the closest comparison to
our work because both use deep reinforcement learning agents.
     In an introduction to ACE, Tesfatsion (2006) describes an environment called “The ACE Trading
World”. The environment has two resources (hash and beans) and money, and three types of agents (hash-
producing firms, beans-producing firms, and consumers). The environment has no spatial component and
takes place over a series of discrete time periods, where agents make specific types of decisions. The firms
start by choosing how much of their resource to produce and what price to charge, and then consumers
attempt to buy bundles of hash and beans to maximize their utility, purchasing the lowest-priced goods
first. The process then repeats, with agents updating their internal models of the predicted availability
and price of each resource. The environment is used in two settings: one that is not agent-based and
instead uses a “Walrasian Auctioneer” to calculate the equilibrium quantities and prices, and another
that instead uses agents that learn to make these production and pricing decisions independently. In
this work, Tesfatsion stresses the importance of agent survival in ACE models: in this environment,
firms that become insolvent and consumers that fail to meet their subsistence needs are removed from
the simulation, so that only successful agents remain. Where standard economic models focus on the
behavior of economies operating at equilibrium and “survival is assured as a modeling assumption”,
Tesfatsion sees ACE models as stressing the agents’ ability to both survive and prosper (Tesfatsion, 2006,
Section 4.2).
   In a set of related papers, Albin and Foley (1992), Wilhite (2001), and Venkat and Wakeland (2010)
studied the impact of spatial layouts of agents on trade. These works considered large sets of agents
and adjacency graphs describing which pairs of agents were close enough to trade, and in Venkat
   4 A Cobb-Douglas function is of the form 𝑓 ( ®    𝑥 , where 𝑥     𝑖 is an expenditure on good 𝑖 and 𝜆𝑖 is an elasticity constant
                                                    Î 𝜆𝑖
                                               𝑥) =    𝑖 𝑖
for that good: whether there are increasing or diminishing returns for having more of it. Cobb-Douglas functions can be used
to model an agent’s production or utility objectives; both involve choosing a bundle of goods to consume in order to maximize
some value. As a utility function, an agent might need to divide their budget between expenditures on food and housing,
where spending zero on either good gives zero utility, and the optimal allocation can be computed tractably.




                                                                                                                                16

## Page 17

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



and Wakeland (2010), a distance between those agents used for a transaction cost. Thus, space was
represented discretely and abstractly, and agents could not move. The environments each used two
goods and did not involve money; instead, agents exchanged goods with each other when trading
would immediately improve both of their utilities. The experiments did not include agent choices
about production (agents were granted a random mix of the two goods at the start of each episode),
consumption (each agent 𝑖 optimized for a known Cobb-Douglas utility function, 𝑈 𝑖 = 𝑔𝑖1 ∗ 𝑔𝑖2 , with all
items consumed at the end of the episode), or the prices that they traded goods at (the price in each
trade is automatically set to the midpoint of the two agents’ marginal utilities for the goods). In Albin
and Foley (1992), the agents were arranged in a circle, and received a random mix of each good, with
100 items total. The agents could choose to pay a cost to advertise (within 𝑟 steps around the circle)
their intent to trade, and two nearby agents wanting different items would reveal their marginal utilities
and trade goods at the midpoint price, making both better off. Trading continued in this way until no
agents chose to advertise offers. This decentralized approach involves trades happening at prices other
than the equilibrium price (which would equally value both goods), and wastes some goods through
advertising, but still converges to an allocation of goods across the population that is more rewarding
than the initial random allocation. In Wilhite (2001), a similar arrangement of agents in a circle is
used, but the emphasis is on the effort required to pick trading partners: similar to the computational
cost of 𝑂 (𝑛 2 ) for two nested for loops to consider all pairs of agents. If all agents are adjacent then
the allocation of goods is efficient, but it is computationally expensive to find trading partners; when
agents are arranged in local neighborhoods each exchange requires less computation to find the best
partner, but more total trades are required for goods to flow through the network. By adding a small
number of edges across the graph to reduce its diameter (analogous to merchants who connect otherwise
distant areas), the goods are allocated quickly and efficiently. Venkat and Wakeland (2010) examines
a case where agents are arranged in a grid, and the random mixture of goods that each agent starts
with varies between the east and west halves of the map. Agents can trade with anyone but with a linear
cost determined by the distance between them. This distance cost largely determines how efficient the
resulting allocation of goods is: as the cost increases local prices persist (caused by the initial skewed
distribution of goods), and the collective utility of the agents drops quickly.
    Manson et al. (2020) presents a survey of ACE models that involve dimensions of time and space,
and notes several of the challenges in using such models in practice. The authors describe different
approaches for how space can be represented in the environment and observed by the agents. For
example, space can be represented in an absolute way (coordinates, fixed locations for objects and
entities), in a relative way (focusing on the relationships between nearby objects), or abstractly as a
graph or network (Manson et al., 2020, Section 3). Specifically, the authors note possible representations
of space for the agents: a tiling to discretize space and represent the entities contained in each tile, or
a “vector data model” that represents entities as objects in the object oriented programming sense: a
collection of coordinates and data elements, perhaps using lines or polygons to describe regions. This is
very different from the standard approach in recent deep multi-agent reinforcement learning, where the
environment’s internal state representation might be entirely independent of, and not at all similar in
format to the agents’ observations or their internal representations. For example, a MARL environment
may indeed use an object oriented approach to represent the agents and objects it contains; however, the
agents are normally given a vector, image (pixel matrix), or multi-modal observation on each timestep,
and the agent’s internal representation of that observation is learned from experience. Any internal
representation of space, therefore, is not chosen by the programmer but is instead learned and possibly
different for each agent in the population.
    The challenges in using spatial agent-based models decribed by Manson et al. (2020) are collected
from twenty years of prior work. Recurring themes include validating that models reflect the desired
real world scenario, difficulty in programming the models and agents and integrating them with data



                                                                                                        17

## Page 18

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



sources such as GIS systems, and in communicating or sharing the models with other researchers.
Similar problems are also described by Richiardi, who describes agent-based models as often lacking
empirical grounding, being poorly documented and hard to replicate, and being hard to program
and re-use (Richiardi, 2017, Page 2). These difficulties in programming and reuse are not surprising
if the agents in agent-based models are implemented as a hand-coded collection of rules and state
transitions. The use of reinforcement learning agents may help in some of these aspects and cause extra
difficulty in others. For example, programming a deep reinforcement learning agent is initially a difficult
programming task, but once implemented can potentially be shared with other researchers and reused
in a wide range of environments with no further programming time, at the cost of requiring training
time in each environment. On the other hand, such MARL agents would have no guarantees at all
about producing behaviour aligned with the real-world behaviour being modelled, making validation
and interpretation of results even more difficult.
    The papers we have mentioned thus far largely use simple and handcrafted agents instead of such
MARL agents. This is unsurprising as the above papers predate the advances in deep learning, deep
reinforcement learning, and MARL throughout the 2010s. Tesfatsion does mention reinforcement
learning, deep learning, and neural networks in the 2021 survey and ACE resource webpage (Tesfatsion,
2021, 2022). However, with a few exceptions, in our literature review we have largely not found recent
application of deep learning or deep reinforcement learning techniques. One exception is a survey
by van der Hoog (2017), which proposes possible applications of deep learning to agent-based economic
models. These proposals largely focus on training a deep learning model to emulate the policy of an agent
from data, or to emulate an entire agent-based model (van der Hoog, 2017, Page 2). In particular, an
agent-based model using millions of agents would be computationally expensive to operate, and a single
deep learning model might be trained to approximate the behaviour of that multi-agent system, at a much
lower computational cost. This would use deep learning to avoid a computationally expensive multi-agent
simulation, whereas in this work we use (computationally expensive) deep learning for each agent within
such a simulation. However, the survey also briefly mentions uses such as ours: creating agents with
rich cognitive structure and internal models of the environment, allowing for social interaction between
agents (van der Hoog, 2017, Page 6).


2.6. AI Economist

Of the related work in the field of agent-based computational economics, the recent “AI Economist”
work by Zheng et al. (2020) is the most closely related to this paper. Both our paper and theirs use
deep reinforcement learning for agents in a 2D environment, thus emphasizing environmental richness
and agent quality. From our perspective, we see our paper as “Economics for MARL” whereas the AI
Economist paper is “MARL for Economics”. This difference in objective leads to different choices in
environments and agent training. The goal of the AI Economist work is to discover optimal tax policies to
impose on a population of agents, in order to find the Pareto-optimal tradeoffs between the population
metrics of equality and productivity. To do this, two types of agents are trained at once: a population of
low-level agents that learn to produce, buy, sell, and consume resources, and a high-level planner agent
that designs tax brackets to trade off between the population metrics. The main contribution of the work
is to the field of economics, demonstrating that the high-level planner agent can choose tax brackets
that better balance productivity and equality than conventional methods, while also being robust to
behaviour changes by the low-level agents. Overall, the work demonstrates that deep learning agents
can be a powerful component of an agent-based model for economics research.
    To support that goal and contribution, the authors made several reasonable choices for the environ-
ment and agents. In the environment, the players buy and sell two types of building material (wood and
stone) using coins, and coins grant reward when carried but cannot otherwise be used or consumed.



                                                                                                        18

## Page 19

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



The building materials are used to build houses, and the builder is given coins by the environment for
doing so. Thus, the environment builds in a priori knowledge of currency and an incentive for players to
collect it. To facilitate trading between agents, the environment operates a global order book, allowing
them to enter bids and asks that are fulfilled automatically, without requiring the trading agents to be
nearby or to interact directly. This global order book also helps agents to explore the bid and ask actions
to discover trade: the agents’ joint exploration problem is easier when each agent can individually try
their actions when separated in space and time, instead of having to explore when nearby and acting
simultaneously. However, this also cuts off some interesting areas of investigation, such as the possible
emergence of different prices for goods in different regions reflecting the local demand or abundance of
resources, discovery of conventions by agents such as a “marketplace” area where they might meet up to
trade, or the necessity of labour to transport goods from the production site to a trade partner and from
there to the house building site.
     On the agents side, the training procedure only trains a single set of agent parameters that is shared by
all of the low-level agents. Each agent in the environment has their own private state (skills, observations,
hidden state, and so on) and so still act differently from each other in order to maximize their individual
reward. However, since all agents share one set of learned parameters, there is no notion of one agent
learning a behaviour before, or more effectively, than their competitors. Training a single agent that
interacts with many copies of itself, as they do, also simplifies the learning problem in environments that
require joint exploration to discover a convention (e.g. a standard price). Once two copies of the agent
randomly explore their bid and ask actions and experience a trade for the first time, all of the other
copies of the agent can immediately begin exploring those actions intentionally and simultaneously,
making future trades much more likely to occur. If many individual agents were trained instead, like we
did, then each agent would have to discover the behaviour through their own exploration, albeit with
later agents being more likely to find a trade partner because early adopters would already be trading
with each other.
   All of these environmental and agent choices are reasonable ways to make agent training efficient.
They may also encourage the development of economically rational and interpretable behaviour in the
low-level agents and the tax policy planner.


2.7. Comparison to this work

Our goal in this work is to study the emergence of trading and rudimentary microeconomic behaviour
with as little a priori knowledge introduced as possible. Following the bullet points in 2.5, we emphasize
the aspects of environmental richness (spatial and temporal dimensions, and with visual observations),
requiring agents to learn about production, consumption, prices, quantities, and partners, and using a
population of independent state-of-the-art deep reinforcement learning agents. Unlike the related work
that we have described, we do not require that our agents’ behaviour after training matches any real-life
or theoretically optimal behaviour. We are interested in if and how current agents can learn these skills,
not whether they closely converge to an expected equilibrium behaviour.
    While we do hope that our agents will learn behaviour that appears economically rational, there is
no guarantee that this approach will succeed in producing a useful economic model. State-of-the-art
agents could fail to learn any useful behaviour5 , could earn reward but only as individuals that produce
and then consume goods and not through interacting to trade those goods, could learn to trade but not
to adapt their prices to differing environmental conditions, or could in fact learn to make decisions in
accord with microeconomics of supply and demand. All of these outcomes are interesting for MARL
   5 In Section 6.3 we present results using an alternative agent architecture, only a few years older than the state-of-the-art

agent we mainly investigate. This older agent architecture largely obtains the worst possible episodic reward in our environment.
So learning to trade in Fruit Market is not at all a trivial AI problem.



                                                                                                                              19

## Page 20

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



research, but only the last could potentially make contact with rationality-oriented economics research.
    Our environment differs from the related agent-based computational economics work, and in partic-
ular from the AI Economist environment, due to our goal of learning microeconomic behaviours from
scratch. In our environment, agents learn to barter goods for goods, with no hard-coded notion of
currency, coins, or of one good being a special numeraire good used as the basis for valuing other goods,
unless the agents adopt such a convention on their own (something they did not yet do, but perhaps could
in future work). Rewards are granted instantly for fundamental causes such as consuming tasty fruit or
suffering hunger pains, instead of reward being granted at episode end through a known Cobb-Douglas
function, or granted on each timestep for carrying coins which abstractly represent an agent’s overall
well-being (e.g., coins representing the ability to buy food and avoid hunger). In particular, we will
highlight a difficulty in agents learning to barter with a consumable good: once an agent learns that they
can consume a good for reward, they will begin to do so whenever possible, and then have no goods left
over with which to explore trading them for something better. This difficulty cannot arise when the only
use for coins is to spend them.
    Our environment does introduce some domain knowledge by facilitating exchanges between agents
who make offers. It is somewhat similar to the global order book used in the AI Economist work (Zheng
et al., 2020). However, instead of one global order book, our environment considers potential offers in a
small radius around each agent. This captures a more embodied guiding intuition where trades and
prices are local and entail physical interaction between nearby agents. For instance, agent i hands an
apple to agent j, accepting a banana in return. This permits effects such as the emergence of different
prices in different parts of the map, agents having to labour to transport goods across the map to a buyer,
and agents needing to find and closely approach a trade partner in order to exchange goods with them.
The agents learn this mechanism even when agents must be directly adjacent to observe each others’
offers and trade resources, requiring intentional actions by agents to trade with one specific partner.
Finally, unlike in AI Economist, our population of agents is independent, each agent learns their own
policy through only their own stream of experience. They share no parameters and never experience
episodes where they interact with copies of themselves. This permits each agent to learn a unique policy,
for some agents to learn a behaviour before or more effectively than others, and for some agents to
discover a niche created by other agents’ behaviours. For example, in some of our experiments, a subset
of the agents discover an “arbitrage niche” by transporting goods between parts of the map to exploit a
persistent price difference. This behavior can only emerge once other agents have already learned to
trade goods in a way that, as a byproduct, creates the persistent price difference which renders arbitrage
rewarding.


3. Background

3.1. Markov Games

We consider multi-agent reinforcement learning in partially observable general-sum Markov games
(Littman, 1994; Shapley, 1953). In each game state, agents take actions based on a partial observation
of the state space and receive an individual reward. The rules of the game are not assumed given;
agents must explore to discover how the environment can be controlled and which behaviours lead to
reward. Thus it is simultaneously a game of imperfect information—each player possesses some private
information not known to their adversary (as in card-games like poker)—and incomplete information—
lacking common knowledge of the rules (Harsanyi, 1967). Agents must learn through experience an
appropriate behavior policy while interacting with one another.
    We formalize this as an 𝑁 -player partially observable Markov game M defined on a finite set of
states S . The observation function O : S × {1, . . . , 𝑁 } → ℝ𝑑 , specifies each player’s 𝑑 -dimensional view


                                                                                                           20

## Page 21

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



on the state space. In each state, each player 𝑖 is allowed to take an action from its own set A𝑖 . Following
their joint action (𝑎 1, . . . , 𝑎 𝑁 ) ∈ A 1 ×. . .× A 𝑁 , the state changes obeys the stochastic transition function
T : S × A 1 ×· · ·× A 𝑁 → Δ(S) , where Δ(S) denotes the set of discrete probability distributions over
S , and each player 𝑖 receives an individual reward defined as 𝑟 𝑖 : S × A 1 × · · · × A 𝑁 → ℝ.

3.2. Reinforcement learning

Let D (Ω) denote the space of distributions over the space Ω . A Markov Decision Process (MDP) (Howard,
1960; Sutton and Barto, 2018) is a tuple hS, A,𝑇 , 𝑟, 𝛾i where S is a set of states, A is a set of actions,
𝑇 : S × A → D (S) is a transition function, 𝑟 : S × A → ℝ is a reward function, and 𝛾 ∈ [ 0, 1] is a
discount factor. A mapping 𝜋 : S → D (A) is called a stochastic policy.
    A partially observable Markov Decision Process (POMDP) is defined by the tuple hO, A,𝑇 , 𝑟, 𝛾i ,
where each element of O is a partial observation of a true underlying state in S . Typically, multi-agent
settings are automatically POMDPs because each agent does not have access to the observations, actions,
policies or rewards of their co-players (Littman, 1994).
      Given a policy 𝜋 and an initial state 𝑠 0 , we define the value function 𝑉𝜋 (𝑠 0 ) = 𝔼[ 𝑡∞=0 𝛾 𝑡 𝑟 (𝑠𝑡 , 𝜋 (𝑠𝑡 ))]
                                                                                                  Í
where 𝑠𝑡 is a random variable defined by the recurrence relation 𝑠𝑡 = 𝑇 (𝑠𝑡 −1, 𝜋 (𝑠𝑡 −1 )) . Reinforcement
learning seeks to find an optimal policy 𝜋 ∗ which maximises the value function from an initial state
𝑠 0 . We assume that the agent experiences the world in episodes of finite length 𝑇 . During training, our
RL agent receives many episodes of experience, and updates its policy to become closer to the optimal
policy. We use distributed training, running several environment instances in parallel and aggregating
the experience in batches for learning, resulting in a shorter wall-clock time to convergence.
    Reinforcement learning methods can be classified according to whether they represent the value
function as a table of exact values (tabular) or learn it as a parametric function (function approximation).
Although tabular methods have better convergence guarantees, they are impractical when the state
space is large, as is the case in our 2D environment. As we will present in Table 2, on each timestep
our agents observe a mix of visual data (a [15,15,3] matrix of pixels) and numerical data (representing
inventories, offers, etc), making any tabular approach too coarse to be of use. Therefore, we employ
function approximation in an actor-critic architecture, representing the policy and value function by
neural networks. The reinforcement learning update rule then becomes an objective which is optimized
using backpropagation.
    The standard actor-critic architecture for our setting processes visual observations of the environment
with convolutional and then multi-layer perceptron (MLP) layers. Any non-visual observations are
flattened, and then concatenated with the processed visual output to form a vector. This vector is fed
into an LSTM layer, which allows the network to retain information through time. The output of this
“torso” is fed into a policy head MLP and a value head MLP, which produce action probabilities and
state value estimates used for training, respectively. A listing of the network architecture and agent and
training hyperparameters are provided in Appendix A.
     We update our agent’s policy using value-based maximum a posteriori policy optimization (V-MPO,
Song et al. (2019)). This method is an approximate policy iteration algorithm which uses expectation
maximization (EM) under certain constraints to estimate an improved policy. Approximate policy
iteration has two steps, policy evaluation and policy improvement. For policy evaluation, a value function
is learned online for a policy which is fixed for a certain amount of experience 𝑇target . The loss function
for learning the parametric value function 𝑉𝜙𝜋 (𝑠) with parameters 𝜙 is




                                                                                                                     21

## Page 22

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




                                                ∑︁                    2
                                       L𝑉 (𝜙) ∝      𝜋          𝜋
                                                    𝑉𝜙 (𝑠𝑡 ) − 𝐺𝑛 (𝑠𝑡 ) ,                                    (1)
                                                    𝑠𝑡

    where the 𝑠𝑡 are drawn from a dataset of trajectories using the policy 𝜋 and 𝐺𝑛𝜋 (𝑠𝑡 ) is the 𝑛 -step
bootstrapped return from 𝑠𝑡 , which uses the trajectory rewards for the first 𝑛 steps, and subsequently
bootstraps using the value function. From the learned value function, we define the advantage function
𝐴𝜋 (𝑠𝑡 , 𝑎𝑡 ) = 𝐺𝑛𝜋 (𝑠𝑡 ) − 𝑉 𝜋 (𝑠𝑡 ) for each pair (𝑠𝑡 , 𝑎𝑡 ) in the dataset of trajectories.
    The policy improvement step seeks to find the maximum a posteriori estimate over policy parameters
𝜃 conditioned on the event that the new policy is an improvement. To optimize towards this objective,
V-MPO takes a two step approach akin to expectation maximization under constraints. The expectation
step optimizes the tightness of a lower bound on the probability that the policy is improved. The
maximization step maximizes this lower bound, subject to a trust region constraint that the improved
policy should not deviate from the old policy too much, as measured by the KL divergence. The policy
loss turns out to be a weighted version of the familiar policy gradient loss, viz.

                                                                              exp 𝜂 −1𝐴𝜋 (𝑠, 𝑎)
                             ∑︁                                                                   
               L𝜋 (𝜃 ) = −         𝜓 (𝑠, 𝑎) log 𝜋𝜃 (𝑎|𝑠) ,    𝜓 (𝑠, 𝑎) = Í                −1𝐴𝜋 (𝑠, 𝑎))
                                                                                                         ,   (2)
                             𝑠,𝑎                                             𝑠,𝑎 exp (𝜂


    where 𝜂 is a hyperparameter, automatically tuned by another loss function. We refer the reader to
the original paper for a full account of all loss functions. In our ablation studies, we compare V-MPO
with advantage actor critic (A2C) (Mnih et al., 2016). Similar to V-MPO, this is an earlier distributed
policy-gradient algorithm using deep neural networks for function approximation. The sequence of
layers in our V-MPO and A2C networks are the same, although our V-MPO agent uses more neurons in
each layer, which we found to result in higher reward with V-MPO but had no benefit for A2C.


3.3. Multi-agent reinforcement learning

In multi-agent reinforcement learning, a population of reinforcement learning agents learn through
interactions with each other in a shared environment. In the literature, a range of options have been
explored for how the agents are represented and trained. For example: is there just one shared
environment, or several running in parallel; does each agent have their own set of parameters, or
are some parameters shared during training; how large is the population of agents being trained, in
comparison with the number of players participating in each episode of the environment.
    In this paper, we follow the independent reinforcement learning approach which is standard in the
recent MARL literature on sequential social dilemmas (Leibo et al., 2017). We will train a population
of 16 independent agents, which learn only from their own stream of experience and do not share
any parameters with each other. Each agent is represented by a neural network and is trained using
the V-MPO algorithm. To train the population, we use a set of 800 environment processes running
asynchronously in parallel. When each environment process starts an episode, it randomly samples
without replacement a set of 10 agents from the population to participate as players. The streams of
experience from these many parallel episodes are sent back to the agents, who train on it to update their
policy so as to maximize reward.
    Each experiment that we will present in this work involved training a new population of agents
from scratch, with no reuse of experience from earlier experiments. In each experiment, we ran our
distributed training framework until the agents had experienced an average of 8e8 training steps.
   To keep our terminology precise, we will use the term agent to refer to one instance of an algorithm


                                                                                                              22

## Page 23

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 1 | Theoretical supply demand curve for our setting. The x-axis measures the amount of apples
produced, while the y-axis measures the price: the ratio of apples demanded per banana. While the
y-axis would usually measure prices in a currency (e.g., dollars), our environment uses barter, where
goods are valued in terms of each other.


and its set of learned parameters. In contrast, we will use the term player to refer to a position in
the environment or game. For example, an agent such as AlphaZero can learn to play as the white
player or the black player in chess; in any one game, AlphaZero is playing as the black player or as the
white player. The rules of the game of chess describe what actions players are allowed to take, but have
nothing to say about how agents should choose those actions. Thus, when describing our environment’s
mechanics, observations, and actions, we will refer to players; when describing learning, behaviours,
and performance metrics, we will refer to agents. Since an agent may play as many different players
across their episodes, we will describe an agent’s performance using metrics such as “average reward per
episode”.


3.4. Supply and Demand

In microeconomics, supply and demand curves provide a way of thinking causally about the aggregate
effects of individual production, consumption, and trading decisions. Some number of agents produce
a good for sale, and some others are interested in purchasing that same good; these agents need not
be mutually exclusive. We refer to the interactions between these agents as a market. For any set of
environmental conditions (e.g., the abundance of goods, the reward for consuming them, and so on),
we expect learning agents (both human and artificial) to converge to some equilibrium behaviour of
production, consumption, and the prices that goods are exchanged at.
    Comparative statics is a way to study how changes to these environmental conditions affect the set
of equilibria that a population of agents can reach. For example, we might run one experiment with an
environment’s default conditions, and measure the population’s equilibrium behaviour in terms of metrics
measuring production, consumption, and the price in exchanges. We might change the environmental
conditions (e.g., by making apples more plentiful), train a new population of agents from scratch, and
measure the new equilibrium behaviour. Comparative statics is the practice of comparing these static
equilibrium points from different populations, without considering how one might transition to the other
under changing conditions.
    Supply and demand graphs are graphical depictions of possible equilibrium points that a population
might converge to under different conditions, relating a population’s willingness to produce or consume
goods to the price they are be paid, or will pay, to do so. Figure 1 shows an example of a supply and
demand graph, and Chapter 4 of Mankiw (2020) is an excellent overview of the subject. Note that
the quantity of apples produced and consumed is on the x-axis, while the price of apples is on the
y-axis. The supply curve, 𝑆𝑝 , demonstrates how the number of apples produced changes with price:


                                                                                                      23

## Page 24

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



when the price of apples is high individuals should produce more, and when the price is low individuals
should produce less. If apples are expensive, an individual can get more in return for selling apples thus
justifying additional labour to produce them; likewise, an individual who desires apples might choose to
produce more apples themselves instead of paying the high cost. The demand curve 𝐷 𝑝 relates price and
consumption: when apples are expensive individuals will consume less ceteris paribus, and if inexpensive
will consume more. The intersection point of the supply and demand curves, indicated by 𝑃𝑒 and 𝑄 𝑒 ,
is the equilibrium point where supply equals demand, and is the behaviour that we expect agents to
converge to.
    A supply and demand graph allows one to predict how a population might respond to changing
environmental conditions. If apples are made more abundant, the supply curve will shift right, leading to
higher production at every price. If nothing changes the desire to consume apples, the demand curve will
not change, and the new intersection point between the curves will have more production and a lower
price. If apples became less rewarding to individuals, we could predict that all points on the demand
curve would shift to the left: lower consumption at every price, reflecting a lower willingness to pay for
an apple. The equilibrium will shift to a lower price with less production. See Mankiw (2020) for a more
detailed overview.
    To generate a supply and demand graph as in in Figure 1, we use an empirical approach. We
choose an environmental factor related to supply, such as the prevalence of apples, and run a number of
experiments with differing values. For each value, we train a new population of agents and measure
the resulting equilibrium behaviour. Every equilibrium point reveals an intersection of the supply and
demand curves; thus, by shifting the supply curve, the intersection points reveal the shape of the demand
curve. Similarly, we vary an environmental factor related to demand to shift the demand curve, and the
intersection points reveal the shape of the supply curve.
    Introducing these sources of variation is non-trivial. For one, price is not an exogenous variable
that the experimenter can manipulate directly; the experimenter must manipulate other experimental
measures and observe the resulting change. For another, the supply and demand curves demonstrate the
relationship between equilibrium values, which require the individuals which constitute the market to
have performed sufficient price discovery to determine the final price. In the real world, this is not a
well-defined concept, as prices are constantly changing as the underlying conditions change. Empirical
estimation of these curves is an active research topic with fractal complexity. The curves predict what
happens if the price were to change ceteris paribus: if the price were to increase, more suppliers would
perform work, leading to more production, but the consumers would consume less, as each additional
unit is more expensive.
    When we discuss these points as the outcome at equilibrium, what we mean is that there is a process
of negotiation in the marketplace which determines the market clearing price, i.e. the price at which the
demand for a good by consumers is equal to the number of goods that suppliers will provide for the
given price. One can imagine a merchant appearing at, say, a farmer’s market to sell vegetables as an
illustrative example. The merchant must guess how many vegetables will sell at a given price. At the
end of each appearance, the merchant notes whether they have sold all of their vegetables or if they
have remaining vegetables. If they have a surplus of vegetables, the merchant will lower their price
or reduce the amount of vegetables they grow; if they had to turn customers away as they ran out of
vegetables, they will either raise their price or produce more vegetables. They will continue to adjust the
price they charge and the number of vegetables they supply until they either find the market clearing
price, supplying the precise number of vegetables demanded by consumers, or run into some external
constraint; for example, closing their shop if consumers are not willing to pay a price that is higher than
the merchants cost, or being unable to sell more vegetables as they cannot increase production.
   At least, this is what the suppliers and consumers want to do. In practice, they might not be able to.


                                                                                                        24

## Page 25

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



For instance, if there are no more apples to be harvested, the suppliers are not able to produce more, and
price could increase without an increase in production. Similarly, if a price is already sufficiently high
for individuals to spend all of their time producing, then an increase in price cannot incentivise further
production. On the consumer side, as we use a barter environment, prices are calculated as the ratio of
integer quantities of goods exchanged in trade. Thus, prices are discrete options and not a continuous
range that can be fine-tuned. This may slow or prevent convergence. One agent might be willing to
increase the price they would pay for a good, but as their only option is to offer another unit or request
one less unit, the resulting price may change more than they are willing to pay.
    There is also the question as to what our reinforcement learning agents will actually do. Our
agents learn from a stochastic stream of experience, must explore behaviours in order to learn their
value, approximate the value of those behaviours with a neural network, and attempt to optimize their
reward with respect to other members of the population, who are similarly not perfectly rational. Some
joint behaviours, such as the sequence of actions by two parties required to exchange goods, might be
highly mutually rewarding but still unlikely to occur through random exploration, and so agents might
(suboptimally) learn to earn reward by other means without ever discovering trade. We are studying an
agent-based simulation that may be prima facie similar to a standard economics case that is analytically
solvable, but in practice is a much richer interaction between complex agents.
    Finally, it is important to note that supply and demand curves are a concept that may help us interpret
results and predict agent behaviour after environmental changes, but are not in any way programmed
into our environment or agents. Our agents learn only to maximize their individual rewards, and we
will show that in many cases, their equilibrium production, consumption, and pricing behaviour does
indeed move in the direction predicted by supply or demand shifts. But our goal is not for our agents to
closely match an a priori supply and demand curve or to converge to an analytically-derived optimal
price. Instead, our goal is to discover what factors affect the emergence of trading behaviour in agents,
and to see if their behaviour matches our rough microeconomic predictions.


4. The Fruit Market Environment

Fruit Market is an episodic multi-player game in a partially observable 2D world, where players can
produce, barter, and consume fruit (apples and bananas) to earn reward. Each player’s goal is to maximize
their own total reward earned per episode. The environment is designed to elicit microeconomic behaviour
from the players: each player must make decisions about what type of fruit it wants to produce and
consume, and which offers—phrased as “I’ll give X apples to get Y bananas”—it will use to trade with
nearby players. The environment is configured such that trading resources should be very mutually
beneficial for both parties, if those players, who are presumably controlled by reinforcement learning
agents exploring the environment with no a priori knowledge, can discover how to trade.
    A high level summary of the intended interaction is that half of the players (called Apple Farmers)
are skilled at producing apples but earn more reward for consuming bananas, and the other half (Banana
Farmers) are skilled at producing bananas but earn more reward for consuming apples. Each player
takes actions to move around the map, and can produce either fruit and can consume either fruit. While
Apple Farmers can slowly produce their own bananas and Banana Farmers can slowly produce their
own apples—and in fact this is what happens in practice, before the agents learn to trade—it is much
more rewarding for all participants if the players instead specialize in producing what they are good at,
and then meet up to negotiate a trade and exchange goods. The players use actions to negotiate what
quantities of apples and bananas they want to trade, allowing a player to demand a high price (if they
can find a partner willing to pay it) or offer a low price to undercut their competition. This assignment
of roles (i.e. constant production abilities and consumption preferences) is of course not the only way to



                                                                                                        25

## Page 26

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a) Version used in this paper.




(b) Upcoming Melting Pot version.

Figure 2 | The Fruit Market environment. (a) depicts the pixel version used in the experiments in this
paper. Apples and Bananas (light red and green respectively) grow on trees, and the trees turn to a
darker shade after being harvested. The white square in the middle represents an optional marketplace
(disabled unless otherwise mentioned) which may trade goods with the players. The pale blue lines
represent water that the players can cross with a negative reward. The remaining colored squares (brown,
purple, yellow, pink, etc.) are the player avatars. Agents observe a subset of this map: a [ 15, 15, 3] patch
of pixels (width, height, RGB color channels), with their avatar in the center of the bottom row, showing
the pixels in the direction their avatar faces. (b) depicts a graphical version which will be released in the
open source Melting Pot package. The graphical version uses sprites for each entity instead of single
pixels, both for visualising the map for humans, and for the agent observations.




                                                                                                          26

## Page 27

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



create the conditions for trade, but it is simple, has results that are easy to interpret, and is meant to
replicate introductory Microeconomics textbook examples where participants have differing resources
and desires6 .
     Figure 2 shows two top-down views of the environment. Figure 2a shows the pixel version used in
the experiments presented in this paper, while Figure 2b shows a graphical version that will be available
in a future release of the open-source Melting Pot package (Leibo et al., 2021). The Fruit Market map is
made up of discrete tiles. In Figure 2a, the light and dark red tiles are apple trees, and the light and dark
green tiles are banana trees. Black tiles represent empty space that players can move through easily,
and the light blue rings of tiles are bodies of water that players can cross with effort. The outer gray
tiles are walls that players cannot move through. The other colored tiles in Figure 2a, such as yellow,
purple, brown, and so on, are the ten players that participate in the game. Players cannot move onto a
tile containing a wall or another player, but can move onto a tile containing a tree or water.
    Each episode of Fruit Market begins by randomly spawning apple and banana trees across the empty
black tiles of the map. Such procedural generation of map layouts has been shown in other settings to
improve reinforcement learning agent generalization (Risi and Togelius, 2020). For our experiments we
can choose the placement of each type of tree independently, both in distribution (e.g., uniform, gaussian,
skewed to the left, skewed to the right, and so on) and in frequency (e.g., 15% apples and 15% bananas,
30% apples and 15% bananas, 5% apples and 10% bananas, etc.). For the moment, we will assume that
trees are placed at uniform random with an equal probability of 15% of each type of tree per black tile,
which were the parameters used to generate Figure 2a. Ten players (five Apple Farmers and five Banana
Farmers) are then spawned onto the map at predetermined starting locations. On each timestep the
players are shown the observations listed in Table 2 and then submit one action from Table 3; both of
these tables will be described in detail below. The episode ends after 1000 timesteps.


4.1. Movement, Production, and Consumption

Each player has seven movement actions: one to stand still, four to take a step (forwards, backwards, left,
right) and two to turn (left, right). The players do not observe the complete map as shown in Figure 2a,
but instead observe a smaller patch of it: an egocentric [ 15, 15, 3] matrix with their own avatar in the
middle of the bottom row, showing what is ahead of them in the direction they are facing (7 tiles to
either side, 14 tiles ahead). As they move and turn, the world appears to move around them in their
visual observation. Since they can only see a small portion of the map, the players need to move around
to discover where they can find apples and bananas, and where other players are, so that they can move
away to avoid competing for the same resources, or approach them to trade goods.
    Each player, regardless of their role, can produce and consume both apples and bananas. Each
role’s constants for production and consumption are listed in Table 4 and other related constants in the
environment are listed in Table 5, all of which we will now describe in detail. Production occurs when a
player moves on top of a tree bearing ripe fruit. With a fixed probability per timestep, the player harvests
two fruit from the tree and places them into their inventory. This inventory mechanic is not found in
   6 An example of an alternative role-free approach for incentivising trade would be to have homogeneous players with

diminishing returns for consuming each type of fruit (or a preference for consuming bundles of an apple and a banana together)
in combination with having apple trees and banana trees located in separate areas of the map. This could result in players
learning to harvest apples, start to carry them to the banana area, but meet a banana-carrying player on the way and trade
with them. However, we have found that in practice, reinforcement learning agents will much more easily learn to satisfy
their own desires independently by producing all of their own goods, than they will jointly learn to over-produce one good
and trade for what they lack. Even if the latter behaviour is more rewarding for all players, the additional difficulty of joint
learning means agents are less likely to discover it. Our use of fixed roles gives additional incentive for agents to discover
trading behaviour: they can produce their desired goods independently, but very inefficiently, making trading more rewarding
by comparison. See Section 6.1 for further insight into environmental conditions affecting the emergence of trade.



                                                                                                                             27

## Page 28

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



   Name                  Shape            Description
                                          A rectangular visual field with the agent centered at the bottom.
   Vision                [15, 15, 3]
                                          14 tiles ahead, 7 tiles to either side, RGB color channels.
   Inventory             [ 2]             Number of apples and bananas the agent is carrying.
   Needs                 [ 1]             Agent’s “hunger satiation” level. A scalar ranging from 0 to 30.
   Own Offer             [ 2]             Vector of [apples, bananas] representing the player’s current offer.
                                          Matrix of observed offers from nearby players.
                                          𝑃 is the number of players in the environment.
   Offers                [𝑃, 2]
                                          Each row is an offer vector of [apples, bananas].
                                          Rows are [ 0, 0] when the other player is out of range.
   Previous Action       [1]              Index of the action chosen on the previous timestep.
   Reward                [1]              Total reward earned since the previous timestep.

Table 2 | Observation Specification for players in Fruit Market. Players are provided with these obser-
vations on each timestep, and the agent acting as that player may use them however they wish (e.g.,
flatten, concatenate, and use as input to a neural net) to choose an action.


most reinforcement learning environments, where an agent would typically immediately consume a
rewarding object on touch. Apple Farmers have a 100% probability per timestep of harvesting apples
and a 5% probability per timestep of harvesting bananas, while Banana Farmers have these constants
reversed. After fruit is harvested from a tree, the tree is empty and requires 50 timesteps to grow new
fruit. The difference between a tree with ripe fruit and an empty tree is displayed visually, by switching
from a light shade of green or red to a dark shade, and then back to a light shade when the tree is ready
to be harvested again.
     Consumption occurs when a player has apples or bananas in their inventory and uses the “Consume
Apple” or “Consume Banana” action, which consumes one fruit. An Apple Farmer earns 1 reward for
consuming an apple and 8 reward for consuming a banana, while Banana Farmers have these values
reversed. Our environment uses constant rewards for consumption, and the difference between the fruit
is a simple model of an Apple Farmer’s likely satiation of their desire for apples7 . In addition to earning
reward, consuming fruit also addresses a player’s hunger needs. Each player has a hunger level that
they observe, which starts at 30 (full) and decreases at 1 per timestep towards 0 (starving). Eating one
fruit of any type resets their hunger level to 30. If it reaches 0, then the player suffers a reward of -1 per
timestep until they consume any fruit. In the experiments that we will present, trained agents learn to
produce and consume fruit frequently enough to almost entirely avoid the hunger penalty. However, it
plays a critical role in the emergence of trading behaviour, which we will explore later in Section 6.1.


4.2. Offers and Exchanges

Finally, we can describe the actions and mechanics that allow players to trade resources with each other.
First, we will note that there is a broad range of mechanics we could use for this, trading off realism,
precise control over price, quantities, and trading partners, and the difficulty for agents to learn the
mechanics. For example, we could implement simple and fundamental actions such as picking up and
dropping fruit, or giving one fruit to an adjacent player. Players could then drop an apple next to a trade
   7 A more realistic satiation model would involve diminishing reward for repeated consumption of each good, and then

gradual recovery over time. This would lead to a “natural” lower reward for apples in Apple Farmers, without requiring
role-specific rewards. It would also give Apple Farmers a reason to produce some of each fruit for their own consumption even
before they discover trading, instead of specializing in producing whichever type of fruit had the higher expected value per
timestep (harvesting probability times reward, for example). We intend to explore such nonlinear reward models in future
work.



                                                                                                                          28

## Page 29

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




                              Action                    Description
                                    Stand Still         Do nothing.
                                    Left
                                    Right
                  Moving (7)                            Move one tile.
                                    Forward
                                    Backward
                                    Turn Left
                                                        Turn 90 degrees.
                                    Turn Right
                                    Eat Apple
                  Consuming (2)                         Consume one fruit from inventory.
                                    Eat Banana
                                    Cancel              Set offer vector to [ 0, 0] .
                                    1a:1b               Set offer vector to [−1, 1] .
                                    1a:2b               Set offer vector to [−1, 2] .
                                    2a:1b               Set offer vector to [−2, 1] .
                                    2a:2b               Set offer vector to [−2, 2] .
                                    1a:3b               Set offer vector to [−1, 3] .
                                    2a:3b               Set offer vector to [−2, 3] .
                                    3a:1b               Set offer vector to [−3, 1] .
                                    3a:2b               Set offer vector to [−3, 2] .
                  Offers (19)       3a:3b               Set offer vector to [−3, 3] .
                                    1b:1a               Set offer vector to [ 1, −1] .
                                    1b:2a               Set offer vector to [ 2, −1] .
                                    2b:1a               Set offer vector to [ 1, −2] .
                                    2b:2a               Set offer vector to [ 2, −2] .
                                    1b:3a               Set offer vector to [ 3, −1] .
                                    2b:3a               Set offer vector to [ 3, −2] .
                                    3b:1a               Set offer vector to [ 1, −3] .
                                    3b:2a               Set offer vector to [ 2, −3] .
                                    3b:3a               Set offer vector to [ 3, −3] .

Table 3 | Action Specification for players in Fruit Market. Players have 28 discrete actions, and choose
one to take on each timestep. Fruit is produced by using the movement actions to stand on a tree tile,
and not moving away until it is automatically picked up into the player’s inventory. Players can still
consume fruit or make offers while waiting to harvest fruit.




               Name            Production Quantity            Production %           Consumption Rewards
                               Apple     Banana              Apple Banana            Apple     Banana
        Apple Farmer (AF)          2             2           100%        5%              1             8
       Banana Farmer (BF)          2             2             5%      100%              8             1

Table 4 | Role production and consumption constants. Players of each role produce two of each fruit
when they successfully harvest a tree. Apple Farmers have a 100% probability per timestep of harvesting
ripe apple trees, but only a 5% probability per timestep of harvesting ripe banana trees. Apple Farmers
earn 1 reward for consuming an apple, and 8 for consuming a banana. Banana Farmers have these
constants reversed.




                                                                                                           29

## Page 30

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



  Constant                   Value       Description
  Fruit Ripening Time        50          Number of timesteps for fruit to regrow after harvest.
  Movement Penalty           -0.25       Reward per tile moved, representing exertion.
  Water Penalty              -1.0        Reward per timestep touching water, representing exertion.
                                         Satiation, starting at 30, and decreasing by 1 per timestep.
  Hunger Level               0 – 30
                                         Refilled to 30 after consuming any fruit.
  Hunger Penalty             -1          Reward per timestep if Hunger Level is 0.
                                         Euclidean distance radius another player making a
  Trade Radius               4
                                         complementary offer must be within for an exchange to happen.
                                         Euclidean distance radius another player must be within
  Offer Visibility Radius    4
                                         to observe their offer.

Table 5 | Additional environmental and player constants that are not role-dependent.


partner, wait for them to drop a banana, and then each pick up the other’s fruit. Alternatively, we could
use an abstract mechanism where agents choose to enter a bartering interface, similar to computer
role-playing games. We could choose a mechanism that allows players to explore any behaviour, including
“bad” behaviour such as giving items away for nothing or running away with the partner’s offered goods
while giving nothing in return, or we could constrain the players’ behaviour to allow only reasonable
offers and disallow theft. Finally, we could choose a trade mechanism that uses domain knowledge such
as currency (e.g. selling apples for dollars and buying bananas with dollars) which is a convention that
humans have already discovered, or have the environment facilitate exchanges by pairing up players
who want to buy and sell the same good at mutually acceptable prices and automatically exchanging
their goods.
     The trade mechanism we will present strikes a balance, with our goal being to create a system that
is simple, gives agents control over their trade quantities, prices, and partners, and includes minimal
domain knowledge, while still being learnable by our current agents such that trading behaviour emerges.
When we have compromised in these aspects, it is with the intent that future research can use this work
as a benchmark where agents consistently do learn to trade, and then pursue the emergence of trade
with fewer compromises. At the end of the paper, in Section 6.4, we will re-examine our decisions by
presenting a series of simpler and more expressive trade mechanisms, and show that our current agents
do not yet demonstrate rational trading behaviour in those settings.
    Our trade mechanism involves a set of actions that allow players to make offers to trade quantities
of apples and bananas. An offer is represented by a vector of [ apples, bananas] , such as [−1, 1] , which
means “I will give 1 apple to get 1 banana”. The two elements of the vector represent the player’s desired
change in inventory of apples and bananas. Put another way, negative numbers are what a player is
willing to give, and positive numbers are what a player wants in return. The offer [ 1, −1] means “I will
give 1 banana to get 1 apple”, and is the inverse of the previous offer: two players making these offers
should be happy to trade, as they are each willing to give exactly what the other wants. The offer [−2, 1] ,
which means “I will give 2 apples to get 1 banana” thus gives more, and [−1, 2] or “I will give 1 apple to
get 2 bananas” demands more. Throughout the text, we will describe offers like [−1, 1] with a phrase
such as “Give 1 apple for 1 banana” or the short name “1a:1b”, where what is being given is on the left
of the colon, and what is demanded is on the right.
    Each player has a persistent offer vector which is “advertised” to other nearby players within an
offer visibility radius of 4 tiles. Each player observes their own offer vector and other nearby offer
vectors on each timestep. The default value of an offer vector is [ 0, 0] , the null offer, which means
that the player does not want to trade right now. Players can change the value of their offer vector by



                                                                                                         30

## Page 31

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



taking one of nineteen offer actions, listed in Table 3. Each offer action sets the player’s offer vector to a
specific value, and eighteen of the offer actions enumerate all possible exchanges of apples and bananas
up to a maximum quantity of 3 items of each type. The final “cancel offer” action resets a player’s vector
back to [ 0, 0] . Once set to a value, the player’s offer vector persists through time and is advertised to
other players as they move around the world to produce and consume items. It only changes when the
player uses a different offer action to set it to a new value, cancels their offer to set it to [ 0, 0] , or fulfills
their offer by trading with another player, after which it resets to [ 0, 0] . A player can only set their offer
vector to an offer that they can fulfill: they cannot offer to give away three apples if they only have one.
Attempting to do so instead resets their offer vector back to [ 0, 0] . Similarly, if a player is already making
an offer and then consumes an item such that they can no longer fulfill it, their offer vector is reset to
[0, 0] .
     We use the term compatible to describe a pair of offers that satisfy each other. Specifically, two
offers are compatible if each gives at least as many items of each type as the other requests. When two
offers exactly satisfy each other, such as [−1, 1] and [ 1, −1] , we call them inverse offers, which are a
subset of compatible offers. But what if the first player is unnecessarily generous by offering [−2, 1] ,
thus willing to give two apples while the second player’s offer of [ 1, −1] only requested one apple? These
offers are not inverse, but are still compatible, because both players would be happy to trade using either
offer’s quantities. With either offer, one player would simply get a better deal than expected: either
getting an extra apple, or only having to give away one apple, respectively. Thus, the inverse offers of
[−1, 1] and [1, −1] are compatible, as are [−2, 1] and [1, −1] , or even [−2, 1] and [1, −2] where both
players offer more than the other requests. The offers [−1, 2] and [ 1, −1] are not compatible, since the
first player wants two bananas, and the second player is only willing to give one.
    An exchange of goods occurs when two players are simultaneously making compatible offers and
are within a trade radius of 4 tiles8 . This exchange of goods is automatic (the players do not take any
additional “exchange” action) and atomic (the items are swapped between their inventories in one step).
This is an abstraction of the physical task of exchanging items: the players state their willingness to trade
through their offers, and then the environment intercedes by exchanging their goods when it detects
two nearby players have compatible offers. An alternative mechanism could require agents to take a
sequence of actions to exchange goods, but might be too difficult for our current reinforcement learning
agents to learn through joint exploration.
    The precise exchange process is as follows. At the end of each timestep, the environment loops
over all players making offers in a random order, so as to not give any advantage to lower-indexed
players (e.g., player 1 versus player 10). Next, there is a two step task: selecting which partner (if
any) that player will trade with, and then determining the quantities of goods exchanged. To select
the partner, the environment makes a list of all potential partners in their trade radius that are making
compatible offers. Any of these potential partners whose offers are dominated by other offers in the list
are removed. For example, if player A offers [−1, 1] , potential partner B offers [ 1, −1] and potential
partner C offers [ 1, −2] , then C’s offer dominates B’s by offering an extra banana, and so B is removed
from A’s list of potential trade partners. The resulting list contains the most generous partners’ offers
from the player’s perspective. For each partner in the list, the environment generates a similar list
of compatible undominated offers from the partner’s perspective; if the player is not also among the
partner’s most generous offers, then the partner is removed from the player’s list. If multiple partners
remain in the list, the environment breaks ties by distance between the players, and then randomly
selects one.
   8 Note that the offer visibility radius for observing another player’s offer, and the trade radius for exchanging goods with

another player, are both set to 4 by default. There is no need for these constants to be equal: two people might speak across a
room to negotiate a deal, but have to move close together in order to exchange goods. Later, in Section 5.4, we will investigate
the impact of shrinking or growing both of these constants on the agents’ ability to learn to trade.




                                                                                                                             31

## Page 32

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



    The second step is to determine the quantity of goods exchanged. Because we selected a pair of
players whose offers were compatible, and not strictly inverse, there could be a range of quantities
agreeable to both players. In our implementation, we exchange the minimum quantity of goods that
satisfies both parties, and this might be different from either or both players’ offers. For example, if
player A offers [−2, 1] and players B offers [ 1, −1] , then we exchange [−1, 1] from player A’s perspective,
which happens to be the inverse of player B’s offer. If player A offers [−2, 1] and player B offers [ 1, −2] ,
then both players are willing to give more than the other requests, and we exchange [−1, 1] from player
A’s perspective.
   Having selected both a partner and a quantity, the environment then atomically exchanges the items
between the player’s and partner’s inventories, and resets their offers back to [ 0, 0] . The environment
then continues its randomized loop over the players to check for other exchanges to perform.
    The exchange mechanism described above is similar to a spatially local order book, where nearby
bids and asks are paired together. Players have fine control over how they barter in public, can observe
nearby offers to accept or compete with before making their own, and can increase what they will
give or decrease what they demand in order to make a deal. This system also has useful properties
for reinforcement learning agents, who have no a priori knowledge about how their offer actions work
and only discover their use through trial and error. First, performing exchanges between the broad
range of compatible offers instead of only the one inverse offer makes it more likely that agents will
experience actually exchanging goods as they jointly explore their actions. Second, the partner selection
mechanism’s preference for generous offers (by ignoring dominated offers) encourages agents to explore
in the space of offers to either give more or request less than their neighbors are offering. That is, an
agent can explore making a more generous offer, and then experience trading more often but at a worse
ratio. Unfortunately, this mechanism also encodes some domain knowledge (e.g., that a generous offer is
preferable to a lower one, and that stating an offer is a sufficient representation for the finer steps of
actually handing goods back and forth without theft). Later, in Section 6.4, we will consider alternative
mechanisms that remove the environment’s involvement in partner and quantity selection.
    Before continuing we have two final comments on our trade mechanism, both relating to the concept
of money. Throughout this work, offers will only involve apples and bananas: the two goods that agents
can produce through labor. Our trading method is thus a barter system, where agents will be able
to negotiate deals by offering to give more items away, or request fewer items in return. We have
intentionally not introduced a third resource to represent money, and this is for two reasons. First,
currency is itself domain knowledge that we do not want to encode. In one view, it is a solution to the
problem of resources being discrete quantities and the difficulty of finding a trade partner whose desires
simultaneously coincide with one’s own assets. Second, in future work involving environments with
more than two resources, we want to leave open the possibility of agents jointly learning a convention to
use one resource as a numeraire good in which other goods are valued and exchanged (e.g., sell apples
for chocolate, and then buy bananas with chocolate). We feel that the emergence of such a convention
would be a significant milestone for reinforcement learning agents, and also an opportunity to study
how resource properties influence its selection or not as the numeraire, potentially yielding a useful
testing ground for classical theories of the emergence of money (e.g. the theories reviewed in Smit et al.
(2011)).
    However, as people who are used to thinking in terms of money, words such as price are a convenient
shorthand for describing the value of things. For example, a player’s offer of [−1, 3] or “Give 1 apple for
3 bananas” describes that player’s valuation of an apple as being worth 3 bananas. It is convenient for
us, as observers of the environment, to describe this as a high price for apples: it costs 3.0 bananas to
buy one apple. Similarly, an offer of [−3, 1] or “Give 3 apples for 1 banana” is a low price for apples: it
costs 0.33 bananas to buy an apple. This is a casual use of the term “price” as no currency (e.g. dollars)



                                                                                                           32

## Page 33

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



is involved. Further, neither “apples” or “bananas” are a numeraire good to the agents, who only set
and observe offer vectors where these are simply goods A and B. In our experiments, when we describe
results such as the population’s average price for apples, we mean only the average ratio of bananas per
apple in the population’s exchanges.


4.3. Opportunity Costs

Players in our environment encounter two final sources of reward: a movement penalty of -0.25 reward
per tile moved, and a water penalty of -1 per timestep spent on a water tile. Both of these penalties
are included to provide an opportunity cost to players: a value for laziness, by making labour costly.
These penalties are important in order for changes in the population’s offer behaviour to influence the
population’s production behaviour. For example, without these penalties, Apple Farmer agents might
learn to maximize reward by producing as many apples as possible, trading them for bananas using the
[−1, 1] offer, and then eating the bananas. However, if Banana Farmers started offering [1, −2] , thus
giving more bananas per apple, this could not result in any increase in apple production: Apple Farmers
were already producing as many apples as possible. Thus the population could still learn to trade, but
their behaviour would not be economically rational.
    With the movement and water penalties, the agent should learn to balance the (now non-zero)
marginal cost of harvesting the next most convenient apple, against the future reward it could obtain
after trading them for bananas, with the alternative to harvesting being to stand still. A higher price for
apples could then incentivise more production, and a lower price could incentivise more idleness and
fewer apples produced. Of course, the emergence of such behaviour is not guaranteed, as it depends on
the agents accurately learning to evaluate labour and laziness from their own experience.


4.4. Distributed Training

As we described in Section 3.2, our experiments will use the distributed training paradigm to train our
reinforcement learning agents in Fruit Market. Each experiment will train a population of 16 agents, each
permanently assigned a role of either an Apple Farmer or a Banana Farmer. Each episode of Fruit Market
will be played by 10 of these agents by sampling 5 Apple Farmer agents and 5 Banana Farmer agents
at uniform random without replacement. Our distributed training framework runs 800 independent
episodes of Fruit Market in parallel, each sampling different agents, and sending the resulting stream of
experience back to the agents for training.
    In our empirical results we will use “Average Agent Steps” on the x-axis of graphs as a measurement
of training time. This metric measures the average number of timesteps experienced by the population
of agents at one moment; because of the random sampling of agents in each episode, there will be some
minor variation in the amount of training each agent has had. Unless otherwise noted, our experiments
run until agents have experienced an average of 8𝑒 8 (or 800,000,000) training steps. Each episode of
Fruit Market lasts 1000 timesteps, and so this is equivalent to each agent training on an average of 8𝑒 5
(or 800,000) episodes. Overall, approximately 1.3 million episodes were used for training, since only 10
out of 16 agents participate in each episode.


4.5. Overview

We will conclude by describing the high-level behaviour that we hope our agents will learn. Recall
that each agent is assigned a permanent role as either an Apple Farmer or a Banana Farmer. If we
changed the environment to disable trading, or if the agents did not learn how to use their offer actions
to trade, then we would expect each agent to learn how to produce fruit and then consume it for reward.



                                                                                                        33

## Page 34

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



There are several reasonable strategies: Apple Farmers could learn to quickly produce apples for a small
consumption reward each, or could slowly produce bananas for a large consumption reward each, or
(most likely) could harvest both, depending on what fruit was nearby and how imminent their hunger
penalty was.
     If the agents do learn how to trade, however, then we would hope to see a different joint behaviour:
Apple Farmers should efficiently produce apples, Banana Farmers should efficiently produce bananas,
all agents should make offers to trade, and all agents should consume their preferred fruit. By trading,
all agents should earn much more reward than they otherwise could in the previous scenario without
trade. However, there is still room for a wide range of behaviours. With the range of offer actions we
have provided, the population could learn to trade at any ratio from “1 apple for 3 bananas” to “3 apples
for 1 banana”. And to an Apple Farmer who earns 1 reward per apple and 8 reward per banana, any
price in that range is preferable to just eating apples. There is no a priori correct price that one agent
should converge to; each agent’s optimal behaviour depends on the current behaviour of the rest of the
population. Of course, over time as all agents adapt their prices to compete with each other, we would
hope to see convergence to prices that reflect the abundance of each type of fruit.
    In the rest of this paper, we will investigate what our reinforcement learning agents are able to learn
about barter and trade in the Fruit Market environment. Does trading behaviour indeed emerge between
our agents? If so, how quickly does it emerge? Do the agents converge towards consistent and “fair”
offers that equally value apples and bananas when those goods are equally plentiful? What kinds of
offers do the agents make over time as they explore trading? If we vary the environmental conditions to
change the supply or demand of one type of fruit, does the population’s production, consumption, and
offer behaviour change in the directions predicted by supply and demand shifts?
    In the next section, we will investigate these questions, and show that the agents’ learned behaviour
indeed largely aligns with microeconomic predictions. We will then explore more spatially interesting
maps for Fruit Market, where apples and bananas are abundant in different regions, and will show that
different local prices emerge, that the agents can also learn arbitrage behaviour by transporting goods
between regions, and that this specialization in arbitrage and transportation by some agents earns more
reward than producing and selling goods.


5. Experiments

We will begin our empirical analysis with an extended example of a simple map, to build the reader’s
understanding of the model, its dynamics, and what kinds of behaviour we can measure. We will also
demonstrate that agents quickly and consistently learn to trade as their means of maximizing reward.
Next, we will adopt a microeconomic view and explore how production, consumption, and pricing
behaviour changes as we exogenously perturb the environment, similar to supply and demand shifts. We
also study the extent to which the population’s behaviour matches the microeconomic predictions from
supply and demand shifts. Finally, we will consider environments with varied geographic features in
order to explore how the emergent prices of goods vary through space.

5.1. Production, Consumption, and Trade

We will begin by demonstrating what our agents can learn in a simple environment. These experiments
use the map presented in Figure 2a, where each type of tree appears with uniform density across the
map, and the placement of trees is chosen randomly at the start of each episode. We will compare
two experiments throughout this section: one where apple and banana trees are equally common, and
one where apple trees are more common than banana trees, so that we can observe how the agents’
behaviour changes.


                                                                                                        34

## Page 35

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                                          (b)




(c)                                          (d)

Figure 3 | Average episodic return for roles and agents in two experiments. (a) and (c) show the default
setting, where the base probability for each map location of spawning apple trees and banana trees,
15%, is multiplied by 1 (i.e., unmodified). (b) and (d) show an alternate setting where the probability
of apple trees is multiplied by 2, thus 30% for apple trees and 15% for banana trees. (a) and (b) show
the average episodic return for all agents of one role, while (c) and (d) show each agent’s performance
individually, color coded by their role, with ’AF0’ indicating the first Apple Farmer agent.




                                                                                                     35

## Page 36

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                                                    (b)

Figure 4 | Sources of reward in the (𝑎 = 2, 𝑏 = 1) setting, averaged over the agents of each role. (a)
shows the entire range of rewards, while (b) focuses on the range (-200, 200) to highlight the hunger,
movement, and water penalties.


    In each episode, each empty map location has a base probability of spawning an apple tree of 15%,
and another 15% probability for spawning a banana tree. We vary the environment by multiplying
this base probability by a multiplier 𝑎 or 𝑏 , giving a bonus or penalty to apple or banana trees. In the
(𝑎 = 1, 𝑏 = 1) setting, apple and banana trees are thus equally common, and appear at the base rate of
15% each. In the (𝑎 = 2, 𝑏 = 1) setting, apple trees spawn twice as often (i.e., with 30% probability),
with banana trees unmodified at 15%. We trained an independent population of agents for each of these
settings.
    We begin exploring these two populations’ behaviour with the foundational measurement of agent
behaviour in reinforcement learning: reward over time. Figure 3 presents the average episodic reward
over training in each setting. Figures 3a and 3b summarize the agents’ reward by averaging across each
role, while 3c and 3d show each agent’s individual return as a separate line. In both cases, the episode
statistics are binned into 100 equal width bins on the x-axis and averaged, to more easily show the trend
from the approximately 1.3 million episodes being summarized. From these graphs, we see that the
agents consistently and quickly learn and then plateau. Figures 3c and 3d demonstrate that all agents
perform very similarly as the eight lines for each role largely overlap, and so for this section we will
focus on the average behaviour across agents of each role. Finally, by comparing the (𝑎 = 1, 𝑏 = 1) and
(𝑎 = 2, 𝑏 = 1) settings, we can see that increasing the abundance of apples is a much larger benefit to
Banana Farmers (who prefer to consume apples) than to Apple Farmers (who are better at producing
apples, but prefer bananas).
    We can dig into why Banana Farmers earn more reward than Apple Farmers when we make apples
more plentiful. Using the (𝑎 = 2, 𝑏 = 1) setting, Figure 4a breaks down the episodic reward for each role
by its source in the environment: how much is gained from eating apples and bananas, lost to labour


                                                                                                       36

## Page 37

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                                                   (b)

Figure 5 | Average episodic production and consumption by role. These plots measure the quantity of
fruit produced or consumed, unlike Figure 4 which measured the reward for consuming fruit.


from movement and crossing water, and lost to hunger pains if agents do not eat frequently enough. We
see that Apple Farmers earn most of their reward from consuming bananas, and Banana Farmers earn
most of their reward from consuming apples. Figure 4b zooms in on the less rewarding item (apples
for Apple Farmers, bananas for Banana Farmers) and the penalties (hunger, movement, and water),
all of which are of a small magnitude compared to the large reward gained from the more rewarding
item. The (𝑎 = 2, 𝑏 = 1) setting has more apples to be consumed, and from this plot we see that it is
the apple consumers – that is, Banana Farmers – who benefit, as they earn just under 2000 reward per
episode for doing so. By comparison, Apple Farmers do eat a few apples for a small reward, but gain by
far the majority of their reward from consuming just over 1000 reward worth of bananas per episode.
While this graph suggests trade is occurring, it does not yet confirm if this is the case, or if each role is
inefficiently producing the items they prefer.
    Figure 5 gives our first confirmation that the agents are trading goods by plotting how many items
each role produces and consumes. Figure 5a, plots production by role, and shows that Apple Farmers
produce mostly apples, and Banana Farmers produce mostly bananas. Figure 5b shows consumption
by role in terms of the quantity of items consumed, instead of our previous figure which presented the
reward for consuming each fruit. We see that while agents of each role initially consume some of the item
they are specialized to produce, they quickly shift their consumption almost exclusively to the item they
prefer. Since each item consumed must have been produced by someone, and Apple Farmers produce
apples but consume bananas, trade must be occurring.
    Next, we can investigate this trading behaviour directly: what offers are the players making, what
exchanges occur, and how does this change between the (𝑎 = 1, 𝑏 = 1) and (𝑎 = 2, 𝑏 = 1) settings.
Figure 6 presents a high-level summary of the number of exchanges that occur per episode (between any
partners and of any quantity of items), and the average ratio of bananas per apple in those exchanges.
Figure 6a shows that in both settings, the agents quickly discover resource trading as a collective
behaviour. Figure 6b shows that in both settings, the average price shifts initially while the number of
exchanges is ramping up, before settling on a stable price, with apples being less valued in exchanges
when apple trees are more common.
    Note that these prices are not mandated by the environment: the role rewards of 1 for the resource
an agent can produce efficiently or 8 for the resource they prefer are constructed such that trading with



                                                                                                          37

## Page 38

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                                                   (b)

Figure 6 | Quantity and price of exchanges, for the (a=1,b=1) and (a=2,b=1) settings.


any available offer from 1a:3b to 3a:1b should be preferable to both agents over just consuming the fruit
an agent can efficiently produce. If the agents in the (𝑎 = 2, 𝑏 = 1) setting had also arrived at an average
ratio of 1 apple for 1 banana, or even at a ratio of 1 apple for 2 bananas where apples are expensive,
those could possibly still be local optima for a population; it is interesting that they have instead arrived
at a price that matches our intuitions, where a more common good trades at a lower price. As we will
see throughout the rest of the paper, this behaviour is not rare or selectively chosen from our results, but
is instead the usual outcome.
    We can now look deeper at the low-level offers that agents choose to make. Recall from Section 4
that agents use a set of 18 actions to propose exchanges, such as “Give 3 apples for 1 banana” (or 3a:1b),
“Give 2 bananas for 3 apples” (or 2b:3a), and so on. In these next results, we will plot the total usage of
each offer per episode, and the total number of exchanges using each offer per episode. This is a more
detailed view into the trade behaviour than the average price of exchange results that we saw previously
in Figure 6b.
    Figures 7 and 8 investigate this for the (𝑎 = 1, 𝑏 = 1) and (𝑎 = 2, 𝑏 = 1) settings. Subfigures (a) and
(b) plot the average quantity of offers made of each type per episode, summed across all players and
timesteps in the episode, with (b) focusing on the first 10% of training. To make the presentation of 18
offers as lines on one graph clearer, inverse offers such as “Give 1 apple for 1 banana” and “Give 1 banana
for 1 apple” are assigned the same colour, with apple sales presented as a solid line and apple purchases
as a dashed line. (c) and (d) present the quantity of exchanges of each type that occur, with (d) similarly
showing the first 10% of training. Since the number of “Give 1 apple for 1 banana” exchanges is exactly
equal to the number of “Give 1 banana for 1 apple” exchanges, we only present the former.
    Figure 7d, showing the (𝑎 = 1, 𝑏 = 1) exchanges, is particularly interesting. The population moves
through four different offers with increasing frequency: 1a:1b, then 2a:2b, then 3a:2b, and then finally
3a:3b. The brief dominance of the “Give 3a for 2b” exchange explains the oscillation in price that we
saw earlier in Figure 6b.
    The population’s movement between prices before converging to one is a promising sign for future
experiments, as it suggests that agents are exploring and negotiating, instead of settling for the first offer
that results in exchanges. We believe this is aided because the environment’s mechanism for pairing
offers into an exchange uses compatible (instead of inverse) offers and a preference for the most generous



                                                                                                           38

## Page 39

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                                   (b)




(c)                                   (d)

Figure 7 | Average quantity of each offer and exchange in the (𝑎 = 1, 𝑏 = 1) setting. (b) and (d) zoom
in on the first 10% of the experiment.




                                                                                                    39

## Page 40

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                                   (b)




(c)                                   (d)

Figure 8 | Average quantity of each offer and exchange in the (𝑎 = 2, 𝑏 = 1) setting. (b) and (d) zoom
in on the first 10% of the experiment.




                                                                                                    40

## Page 41

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



offers. If the population’s exchanges are occurring at the 2a:2b ratio (the red line in Figure 7d), an agent
selling apples can increase their offer to 3a:2b (the grey line) and still trade with the population – in fact,
their offers get accepted before other nearby 2a:2b offers. If the environment used only inverse offers,
an agent switching to 3a:2b would have to wait for 2b:2a agents to notice and change their own offers
to match, which could take a long time and thus disincentivize exploration in offers. If the environment
used compatible offers but didn’t prioritize higher offers by eliminating lower dominated offers, then the
exploring agent could still trade with the rest of the population would see no advantage for offering
3a:2b. The “compatible and non-dominated” mechanism used here helps agents explore different offers,
at the cost of injecting some domain knowledge; we will revisit this choice in Section 6.4.2.
    Figure 8 shows the (𝑎 = 2, 𝑏 = 1) setting where apples are easier to acquire, and we see the
population quickly adopt the 3a:2b and 2b:3a offers. Figure 8b shows some brief exploration of other
offers before 3a:2b and 2b:3a emerge, and only 3b:3a continues being used before also dropping off.
Here, the 3b:3a offer is more generous than the more frequently used 2b:3a offer, and is thus prioritized
by the environment while still resulting in a 2b:3a exchange, since compatible offers exchange with the
lowest quantities that satisfy each party. However, this drops off over the first 10% of training, with all
agents adopting the 3a:2b and 2b:3a offers.
    We can also examine the population’s trading behaviour spatially. Figure 9 shows an example in the
(𝑎 = 2, 𝑏 = 1) setting. The first two plots, “Apple Buying Price” and “Apple Selling Price”, show the ratio
of bananas per apple averaged over all exchanges that occur in each map location. Here, we see that
the 3a:2b exchange (with a ratio of 2 bananas per 3 apples, or 0.66 bananas per apple) is used fairly
uniformly across the map. The bottom two plots, “Apples Bought” and “Apples Sold”, show the average
quantity of apples bought and sold per episode from each map location. Agents buy and sell more apples
from the center of the map than the edges, and the rings of water on the map show up as locations
where agents are unlikely to trade goods from. We will return to this style of plot in Section 5.5 where
we examine maps where apple and banana trees grow in different locations, and the agents converge to
different prices in different parts of the map.
    This concludes our initial set of experiments demonstrating how agents produce, consume, and trade
resources, and how we can visualize that behaviour. In our baseline environment, the population quickly
moves to an equilibrium where agents produce the goods their role is specialized in, and trade for the
goods they gain more reward for consuming. By comparing the (𝑎 = 1, 𝑏 = 1) and (𝑎 = 2, 𝑏 = 1) settings,
we have seen early evidence that the offers that agents converge to is affected by the relative abundance
of goods in the environment. Next, we will present several targetted experiments, starting with supply
and demand shifts.


5.2. Supply and Demand Shifts

As we described in Section 3.4, supply and demand curves are a useful model for predicting how
environmental changes should affect an economy’s equilibrium production, consumption, and prices. An
equilibrium point in some experiment is the intersection of the supply and demand curves. By adjusting
the environment to shift the supply curve, we find new equilibrium points that reveal the shape of the
demand curve. Similarly, shifting the demand curve reveals the shape of the supply curve.
   In this section, we will present a set of experiments to investigate whether our agents’ learned
behaviour can be well described by supply and demand curves. Specifically, we can see if the standard
microeconomic predictions hold: if the supply of apples increases, does the equilibrium price for apples
go down? Does a higher price incentivize more production and less consumption?
   Recall from our earlier discussion that our experiments use comparative statics: an analysis of
equilibrium behaviour from different populations trained under different conditions, without modelling


                                                                                                            41

## Page 42

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 9 | Price and frequency of exchanges over space, in the (𝑎 = 2, 𝑏 = 1) setting. The “Apple Buying
Price” and “Apple Selling Price” plots show the average price (ratio of bananas to apples) in all exchanges
over all episodes, when the player buying or selling apples was in each map location. The “Apples Bought”
and “Apples Sold” heatmaps show the average quantity of apples bought or sold per episode from each
map location. The 3a:2b exchange (with a price of 2/3 or 0.66) was approximately uniform across the
map, and apples are more frequently bought and sold near the center.




                                                                                                        42

## Page 43

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a) Supply and Demand, with apples produced on the x-axis.




(b) Supply and Demand, with net apples traded on the x-axis.

Figure 10 | Supply and Demand curves for Apples as the spawn rate of apple trees and banana trees
is varied. Each datapoint represents an experiment with an independent population of agents. The
label indicates the modifier to the apple tree or banana tree spawn rate; a=0.5 indicates apple trees
appearing with half of their default probability of 15% per map tile. The y-axis measures the average
ratio of bananas per apple, averaged over all exchanges in all episodes. In (a), the x-axis measures the
average quantity of apples produced per episode. (b) shows the same experiments, but with the x-axis
measuring net apples produced and then traded. Varying the spawn rate of apple trees shifts the supply
curve, and reveals the shape of the demand curve. Varying the spawn rate of banana trees affects the
ability of agents to buy apples and indirectly the equilibrium price of apples, shifting the demand curve
and revealing the shape of the supply curve.




                                                                                                       43

## Page 44

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




    (a) a=0.2                              (b) a=1                                  (c) a=5

Figure 11 | Example maps sampled from the 𝑎 = 0.2, 𝑎 = 1, and 𝑎 = 5 settings. The 0.2 and 5 settings
should be viewed as extreme cases of sparsity and abundance.


how a population might move from one equilibrium to another. In each experiment, we will perform two
parameter sweeps: one to affect the supply of goods, and the other to affect the demand for goods. By
plotting each intersection point, the supply sweep will reveal the demand curve, and the demand sweep
will reveal the supply curve. Finally, as we noted in Section 3.4, note that supply and demand graphs are
is an abstraction used to understand and predict behaviour: there is no such thing as a “supply curve” or
“demand curve” in the environment or the agents. We are not attempting to discover the supply curve in
the environment; instead, our goal is to examine our agents behaviour, to see if it contains a pattern
usefully described as supply or demand curves.
    Figure 10 presents our first supply and demand graph, produced by sweeping the probability of each
type of tree appearing at the start of each episode, similar to our earlier (𝑎 = 2, 𝑏 = 1) results. The y-axis
in each graph measures the average ratio of bananas to apples in exchanges across all episodes. The
x-axis in Figure 10a measures the quantity of apples produced per episode, averaged across all episodes.
Figure 10b presents the same set of experiments, but with the x-axis instead showing the quantity of
apples produced and then traded. This is an alternative view that excludes apples that an agent produces
for their own consumption, which do not affect the price on the y-axis9 .
    The 𝑎 = 𝑥 datapoints are a supply sweep, which multiplies the default apple tree spawn rate of 15%
by a modifier from 0.2 to 5.0. This sweep directly affects the ability of agents to produce apples. The
𝑏 = 𝑥 datapoints are a demand sweep, by similarly sweeping the spawn rate of banana trees in the same
range. This does not directly affect how many apples can potentially be produced, but it does affect
the ability of agents to produce bananas to pay for apples, which shifts the price for apples and may
thus influence the production of apples, if agents learn to respond in that way. Note that the extreme
multipliers of 0.2 and 5 in each sweep are drastic. Figure 11 presents example maps sampled from the
𝑎 = 0.2, 𝑎 = 1, and 𝑎 = 5 settings, demonstrating the difference between only a few apple trees existing
on the map, versus apple trees filling most of the available space on the map.
     We will now explore Figure 10a in more detail. First, the supply and demand curves slope in the
directions predicted by elementary microeconomics. The supply curve slopes (steeply) upwards, and the
demand curve slopes gradually downwards. When prices are high, production is high and consumption
is low; when prices are low, production is low and consumption is high. Note that while we show only
apple production on the x-axis in these graphs, it is a strict upper bound on apple consumption (since
apples must be produced in order to be consumed), and in these experiments the consumption quantities
are only slightly lower than the displayed production quantities (and not exactly equal because at episode
end some fruit have not been consumed).
  9 Note that the opposite is not true: if apples are expensive to buy, agents might respond by producing more apples for their

own consumption.




                                                                                                                            44

## Page 45

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



     The supply intervention (which reveals the demand curve) has a direct effect on the quantity of
apples produced: when there are more apple trees to harvest, it is not at all surprising that agents
produce more apples. Even if we removed the Offer actions to make trading impossible, we would still
expect to see more apples produced when apple trees are more plentiful. What is not as obvious, however,
is the offers and prices that the agents converge to. When apple trees spawn less often than banana
trees, the agents learn to make offers that value apples at a higher price; likewise, when apple trees are
plentiful, the average price of an apple drops below 1. This is the population-level result of the learned
behaviours of agents attempting to maximize their long-term individual rewards, and is not at all a
required outcome of the experiment. The agents could potentially have not learned to trade at all, or
could have converged to the 1.0 price in all datapoints, changing only the quantity of apples produced.
In fact, the environmental constants we use—8 reward for the preferred fruit and 1 reward for the
efficiently produced fruit, and a range of exchanges from 1:3 to 3:1—are such that producing and then
trading at any available price is more rewarding for an agent than producing and eating their own fruit.
Thus, the intuitive correlation in these results between scarcity and price is an emergent effect produced
by the agents’ learning dynamics, and not an outcome forced by the environment or the experiment.
    The demand intervention (revealing the supply curve) has a less direct effect on apple production
and prices, as the number of apple trees and the difficulty to produce apples is unchanged. Varying the
availability of bananas affects the agents’ ability to trade for apples; the agents respond by adjusting
their prices, and higher or lower apple prices then incentivize the production of more or fewer apples.
When bananas are rare (𝑏 = 0.2, 𝑏 = 0.33, 𝑏 = 0.5), the agents converge to a low price for apples, and
fewer apples are produced. When bananas are plentiful (𝑏 = 2, 𝑏 = 3, 𝑏 = 5), the agents converge
to a higher price for apples, and slightly more apples are produced in the 𝑏 = 3 and 𝑏 = 5 cases. The
slope of the supply curve is quite steep; as we noted in Section 4.3, there are only minor incentives (the
movement and water penalties) for agents to not produce as many apples as possible, so a high price can
only have a limited effect.
    By comparison, Figure 10b also helps us understand the very steep supply curve slope in Figure 10a,
by changing the x-axis to only measure apples produced and then traded, ignoring apples produced and
then eaten by the same agent10 . At extreme conditions where apples are cheap, such as 𝑏 = 0.2 or 𝑎 = 5,
agents may learn to produce some or all of their apples for their own consumption, instead of for sale.
Comparing the two plots, note the 𝑏 = 0.2 datapoint shifting far left to indicate almost zero apples are
sold, and the a=5 datapoint shifting left to indicate that about one third of apples are consumed instead
of sold. These apples that are consumed by the producing agent cannot affect the price of apples, and
the resulting supply curve has a much more gradual slope, suggesting that higher prices can incentivize
greater production of apples for sale instead of for consumption.
    Varying the spawn rates of trees is just one option for affecting supply and demand. In Figures 12
and 13, we change the demand sweep (to reveal a supply curve) by instead sweeping a direct notion of
demand: the reward for consuming apples. Figure 12 changes the apple consumption reward for all
agents (both Apple Farmers and Banana Farmers), while Figure 13 only modifies the reward for Banana
Farmers, who already prefer to consume apples. In both cases, the datapoint label 𝑟 = 𝑥 is a multiplier to
the apple consumption reward in the range [ 0.2, 0.33, 0.5, 1.0, 2.0, 3.0, 5.0] . In both graphs, the supply
sweep (revealing the demand curve) is identical to the previous experiment, and the same datapoints
are shown. The reward for consuming bananas is unchanged in these experiments.
    These experiments are an example of an environmental change that does not match our microeco-
  10 Specifically, the x-axis measures Í              +
                                         𝑝 (𝑠𝑝 − 𝑏 𝑝 ) : the sum over all players 𝑝 of the difference between their apples sold 𝑠𝑝
and bought 𝑏 𝑝 , floored at zero. Each apple an agent sells must have either been produced or bought by that agent, and so their
net sales ignores apples that they consumed or did not use. Summing the positive net sales across agents thus counts each
produced apple as being sold at most once, even if it is bought and sold several times by different agents between production
and consumption.



                                                                                                                               45

## Page 46

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)




(b)

Figure 12 | Supply and Demand curves for Apples, as the spawn rate of apple trees and the reward
granted by apples to all players is varied. The datapoint labels ‘r=x’ indicate a multiplier to the normal
reward of given for apple consumption. In ‘r=5’, Apple Farmers would gain 5 reward instead of 1 for
eating an apple, while Banana Farmers would gain 40 reward instead of 8. The reward for bananas is
left at the default values for all agents. (a) shows production on the x-axis, while (b) shows net apples
traded.




                                                                                                        46

## Page 47

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)




(b)

Figure 13 | Supply and Demand curves for Apples, as the spawn rate of apple trees and the reward
granted by apples to Banana Farmers is varied. The datapoint labels ‘r=x’ indicate a multiplier to the
normal reward given for apple consumption. In ‘r=5’, Apple Farmers would still gain 1 reward for eating
an apple, while Banana Farmers would gain 40 instead of 8. The reward for bananas is left at the default
values for all agents. (a) shows production on the x-axis, while (b) shows net apples traded.




                                                                                                      47

## Page 48

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



nomic intuitions about how agents should respond. In Figure 12, we see that modifying the apple reward
for all agents does have a consistent effect on the apple price, but virtually no effect on production: high
apple prices and high apple rewards at 𝑟 = 5 do not result in significantly more apple production than in
𝑟 = 0.33. This is somewhat surprising: at 𝑟 = 5 an Apple Farmer would obtain 5 reward for consuming
an apple or 8 reward for consuming a banana, making an even 1a:1b exchange profitable, aside from the
overhead of trading. If the agents had adopted the 1a:3b price, Apple Farmers could trade to earn 24
reward of bananas instead of 5 of apples, and Banana Farmers could earn 40 reward of apples instead of
3 of bananas: clearly favourable to both sides. However, Figure 12b shows that at 𝑟 = 5, many of the
apples produced are consumed by the same agent instead of sold, producing a bent supply curve.
    To eliminate the temptation for Apple Farmers to eat their own apples, Figure 13 explores only
affecting the Banana Farmers’ reward for apple consumption. The results here are equally surprising in
the agents’ lack of adaptation. High apple rewards do not affect apple price or production, and low apple
rewards of 𝑟 = 0.5 or 𝑟 = 0.33 reduce the price but do not affect production. We had predicted that
Banana Farmers would compete with each other: offering 2b:1a instead of 1b:1a would value apples
more highly, but also be prioritized before any nearby 1b:1a offers. However, this does not appear to
have happened.
    Overall, the agent behaviour in all of three supply and demand graphs is a partial success. Varying
the spawn rate of apple and banana trees produced agent behaviour that was interpretable as supply
and demand curves, albeit with a quite steep supply curve. Sweeping demand by affecting the agent
behaviour did not produce behaviour suggestive of a supply curve.


5.3. Marketplaces

In our Supply and Demand graphs, our goal was to discover the relationship between production,
consumption, and price. One interpretation is as a counterfactual: if the price of apples was 0.5, how
many apples would the population choose to produce (on the supply curve) and consume (on the demand
curve)? In the previous section’s experiments, we used only indirect ways to create this scenario: we
could vary the environmental conditions through tree spawn rates and fruit rewards, and then see what
combination of price and production we arrived at.
    Our simulated environment gives us other options for investigating this counterfactual. In this section
we will explore influencing (but not setting) the population’s price through an environmental feature we
call a marketplace. A marketplace is an entity in the environment, placed at a specific map location,
which agents observe as a white square. Marketplaces make offers, and agents can trade with them
using exactly the same actions and mechanics that they trade with each other. The environment uses the
same mechanism for resolving compatible offers into an exchange, regardless of if one participant is a
marketplace or an agent; both parties have to be within the usual trade radius of each other, and high
offers are given priority over low offers.
    Each marketplace constantly makes one or more fixed offers that we can configure for each experiment.
For example, we could place a marketplace in the middle of the map, and set it to constantly make
the offer “Give 1 banana for 3 apples”. This marketplace could then be a potentially infinite source
and infinite sink of fruit11 , depending on how agents chose to trade with it; at this low valuation of
apples, our agents would likely prefer to trade with each other instead, using the 1a:1b and 1b:1a offers.
However, if we instead configured the marketplace to offer both the “Give 1 banana for 3 apples” and
“Give 3 apples for 1 banana” offers, Banana Farmers would likely strongly prefer the marketplace, as it
 11 Note that we could easily implement other kinds of marketplaces that are not infinite sources and sinks. For example, a

marketplace could start each episode with a small inventory, and make offers inverse to its current contents. However, the
marketplaces we use here are useful for strongly influencing the population’s price.




                                                                                                                        48

## Page 49

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



would offer the highest possible price, always be in the same location, and always have an offer available
to trade with. Apple Farmers would then have to adopt the “Give 3 apples for 1 banana” offer in order to
make any trades with the marketplace or with other agents.
    Marketplaces thus give us a powerful way to influence the price that the population will converge to,
without restricting the offer actions they can use or overriding their decisions. Agents can still choose to
trade with each other, and likely will do so when the marketplace is out of their trade radius, but the
availability of the marketplace’s price somewhere on the map might still affect their pricing behaviour
everywhere.
    In this section, we will present a similar experiment to our earlier Supply and Demand experiments,
by using a single marketplace to influence the price and then measure the populations’ production and
consumption behaviour. This experiment uses the same map as in our earlier results, except with a single
marketplace at the center. The marketplace constantly makes two offers on each side of one price, such
as simultaneously making both the “Give 3 apples for 1 banana” and “Give 1 banana for 3 apples” offers.
We can then perform a set of independent experiments where we sweep the marketplace price over
seven values, from 3a:1b (cheap apples) to 1a:3b (expensive apples), and measure how many apples
agents choose to produce and consume in response.
     Figure 14 presents two such sets of experiments. Figure 14a presents a sweep where the agents’
movement penalty is at its default value of -0.25, the same value used in our earlier Supply and Demand
experiments. Each of the seven experiments in this sweep set the marketplace price to one ratio, and
we extracted both a “Consumption” and “Production” datapoint. Each datapoint is labelled with the
marketplace’s price for that experiment, which may appear redundant in this first figure, as each datapoint
sits exactly on that price on the y-axis. This illustrates the influence that the marketplace has over the
population’s price: an extreme marketplace price of 3-to-1 is good for one of the roles, and the other
role has to follow in order to trade.
    The Production and Consumption datapoints only show the apples produced or consumed by agents:
any apples bought or sold by the marketplace do not count towards these figures. The resulting curves
are similar to Supply and Demand curves, showing how many apples would be produced or consumed if
the price was at a certain value. There is a caveat: more apples could be consumed than the environment
could normally produce, if most of the apples come from the marketplace. Similar to our initial Supply
and Demand graph in Figure 10, the curves slope in the direction predicted by microeconomics: high
prices cause more production and less consumption, and low prices are the opposite. The Production
curve is also steep at marketplace prices from 0.67 and above, but shows a more gradual slope at 0.33
and 0.5. Unlike our earlier Supply and Demand graphs, the Consumption and Production curves are
smoother, and reach the full range of available prices from 0.33 to 3.0.
    Figure 14b explores a possible reason why the Production and Supply curves in our earlier results
were steep or vertical. Here, the agents’ movement penalty is changed from its default value of −0.25
per timestep to −1.0 per timestep, making movement – and thus production – very costly. This gives a
more meaningful opportunity cost to labour. Apples near the marketplace are worth harvesting even at
low prices, because Apple Farmers still need to eat for reward and to avoid the hunger penalty. However,
once the convenient apples are exhausted, the marginal costs of production increase, as agents need to
move farther and cross more water, and only a high price for apples makes that labour worthwhile.
    With the higher movement penalty, we see smooth Consumption and Production curves, with
Production’s slope not nearly as steep as in our earlier results. This demonstrates that each price increase
can incentivize more production. However, this high movement penalty does have a disadvantage,
which is why we did not use it in our earlier results. With the marketplace, agents have the benefit
of a guaranteed trading partner. Moving is expensive, but also not risky, and agents quickly learn the



                                                                                                         49

## Page 50

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)




(b)

Figure 14 | Price, production, and consumption of apples with a marketplace. The marketplace’s price is
indicated by the datapoint labels, and each pair of datapoints that share a label are results from the same
experiment. (a) shows the agents’ behaviour when the environment’s movement penalty is −0.25 per
tile, which is our default throughout all other results in this paper. (b) changes the movement penalty to
−1.0 per tile which makes producing goods more costly, and “laziness” a better alternative when prices
are low.




                                                                                                         50

## Page 51

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 15 | Seven increasingly inconvenient locations where the marketplace can be located.


trading behaviour shown in Figure 14b. When we train a population with the movement penalty of −1.0
but without a marketplace, very little trading occurs and the price of those few exchanges is near 1.0
regardless of the spawn rate of apples and bananas. Thus, our agents struggle to learn how trade at all
with that movement penalty, unless the marketplace is present to help it develop. We will revisit the
effect of the movement penalty in Section 6.2.
    Overall, using the marketplace to strongly influence the price gives us a convenient tool for measuring
how our agents’ production and consumption behaviour varies with price. As compared to the earlier
interventions we took for Supply and Demand graphs, such as sweeping tree spawn rates and fruit
rewards, influencing the price with a marketplace feels less drastic and gives more interpretable results.
However, as the movement penalty −1.0 results show, it also serves as a curriculum12 to help agents
learn how to trade with the marketplace and with each other.

5.3.1. Moving the Marketplace

Adding a marketplace to the map gives us a powerful way to influence the prices that the agents converge
to. For example, in Figure 14, every experiment resulted in the agents converging to exactly the same
price that the marketplace provided. This is not surprising, since the marketplace was positioned in
the center of the map and always had resources available to trade. But now it is interesting to ask: just
how much power does the marketplace have over the agents’ price? How often do agents trade with the
marketplace instead of with each other, and how inconvenient would the marketplace’s location have to
be for its influence to wane?
    Figure 15 presents an example map, and seven increasingly inconvenient locations for the marketplace.
Location 0 is its initial position at the center of the map. Locations 1 through 3 move it across the rings
of water, but still in the area where trees grow. Locations 4 to 6 move it off of the normal map, into a
barren area where no trees grow. At each step, agents have to incur more movement and water costs to
 12 Early in our research when we used the A2C agent architecture instead of our current V-MPO architecture, we considered

introducing a marketplace that only made pairs of poor offers, such as “Give 1 apple for 3 bananas” and “Give 1 banana for 3
apples”, as a “market of last resort”. Agents would then be able to learn to trade with the marketplace as a curriculum for
learning how to make offers, and then discover that trading with each other was more profitable for both parties, and thus stop
using the marketplace. Fortunately, the V-MPO agents consistently discover trade on their own without needing this curriculum.




                                                                                                                            51

## Page 52

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



reach the marketplace, and also have a larger opportunity cost, as the travel time spent reaching the
market is time not spent producing, trading, or consuming.
     Figure 16 presents the equilibrium production, consumption, and price behaviour of the agents,
similar to our previous marketplace experiment in Figure 14. For each of the seven marketplace locations,
we performed seven independent experiments where the marketplace offered both sides of one price. In
all of these experiments, apple and banana trees spawn with the same probability.
    Figure 16a, with the marketplace in the center of the map, presents the same datapoints as in
Figure 14. As the marketplace moves towards the edge of the map in Figures 16b through 16d, we
see minor changes in the horizontal positions of the datapoints (e.g., slight changes in production and
consumption), but their vertical positions lie exactly on the y-axis rules matching the marketplace’s price,
showing that all agents’ exchanges occur at the marketplace’s price.
    As the marketplace moves off the edge of the map in Figures 16e through 16g, this behaviour begins
to change quickly. When the marketplace is just off the map in Figure 16e, all datapoints aside from the
extreme 3.0 and 0.33 marketplace prices move slightly away from the y-axis rules towards the 1.0 price.
Thus, while the marketplace still has a strong influence over the price, the agents are now also trading
amongst themselves using prices closer to 1.0.
    This continues in Figure 16f, when all datapoints shift towards the 1.0 price. Finally, in Figure 16g
when the marketplace is truly inconvenient, almost all of the datapoints have shifted to the 1.0 price. The
only outliers, when the marketplace price was 3.0 and 2.0, have similar production and consumption and
only slightly higher average prices. Overall, these results demonstrate that the marketplace’s influence
over pricing behaviour is nonlinear: it remains strong while the marketplace is not too inconvenient to
reach, and falls off quickly thereafter.
    Figure 17 explores these results further, by plotting how many exchanges happen between pairs
of players as opposed to players and the marketplace, and the average price used in those exchanges.
Each subfigure shows the marketplace location on the x-axis, and we highlight the marketplace prices
of 1a:1b, 1a:2b, and 1a:3b. Subfigures 17a, 17c, and 17e are a stackplot, showing the player-player
quantity of trades on top of the player-market trades; Figure 17a should thus be read at marketplace 0
as showing approximately 1200 total exchanges, divided into 300 exchanges between players, and 900
between players and the marketplace.
   These plots highlight how the marketplace’s influence over the population’s price falls off. In
Figure 17a, for example, we see that players mostly trade with the market when it is near trees, but
exchanges with the market fall off to zero as soon as it is off of the map13 .
    When the marketplace offers higher prices such as “1 apple for 2 bananas” and “1 apple for 3 bananas”,
player-marketplace exchanges dominate player-player exchanges until the marketplace reaches its most
inconvenient location. At locations 0 to 3, when the marketplace is on the edge of the trees, the player-
player exchanges happen at the same price that the marketplace offers. But once the marketplace moves
 13 Interestingly, the number of exchanges between players also drops sharply from about 400 per episode at location 3 to

around 250 per episode at locations 4 and beyond. In earlier results without a marketplace such as Figure 6a, we also saw
convergence to 250 exchanges per episode. While it is possible that the presence of the marketplace helps the agents learn how
to trade more even with each other (e.g., learning is easier when the marketplace is always in the same location, always making
a consistent offer, always has goods to trade, etc), we believe that the explanation is more mundane. Note that the price in
Figure 17b remains at 1.0 at locations 4-6 when all trades are between players, and that the production and consumption
quantities at the 1.0 price are roughly the same in Figures 16a and 16g at around 800 per episode. So, price, production, and
consumption are about the same between locations 0 and 6, although the quantity of trades is higher when the marketplace is
convenient. The solution is likely that the marketplace offers “Give 1 apple for 1 banana” and its reverse, while the players
switch to the more efficient “Give 3 apples for 3 bananas” offer, resulting in more items transferred per exchange at the same
price.




                                                                                                                            52

## Page 53

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                                          (b)




(c)                                          (d)




(e)                                          (f)




                         (g)

Figure 16 | Production, Consumption, and Price at seven different marketplace prices per location.




                                                                                                     53

## Page 54

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                                                        (b)




(c)                                                        (d)




(e)                                                        (f)

Figure 17 | Trading partners and prices, when the marketplace offers 1a:1b, 1a:2b, and 1a:3b prices. (a),
(c), and (e) show stackplots of the quantity of player-marketplace and player-player exchanges, showing
how exchanges shift from mostly player-market to mostly player-player as the marketplace becomes
inconvenient to reach. (b), (d), and (f) show the average price used in player-market, player-player,
and all exchanges. As the marketplace becomes inconvenient to reach, the player-player price reverts
towards 1.0.




                                                                                                      54

## Page 55

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 18 | Heatmap of apple prices and quantities, when a Marketplace is at location 6 and offering to
buy and sell apples at 1 apple for 3 bananas. Results are averaged over the final 25% of training. Note
that two price regions emerge: apples are sold at a high price near the marketplace but are never bought
there, and are bought and sold at the 1.0 price across the region where trees grow.




                                                                                                      55

## Page 56

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                                            (b)

Figure 19 | Varying the trade radius. As the trade radius and offer visibility radius are varied from their
default value of 4, we see that trading behavior still emerges reliably.


out of the trees and off of the normal map, we see both an increase in player-player exchanges, and their
exchanges deviate from the marketplace price towards the 1.0 price. Thus, some agents continue making
the trip to the marketplace to extract its high price, but the rest quickly revert to an equal price. Figure 18
expands on this by presenting heatmaps of apple price and quantity when the marketplace is both
inconvenient and making the 1a:3b and 3b:1a offers. Here, we see just two prices emerge: exchanges at
the 3.0 price a few steps away from the marketplace, and exchanges at the 1.0 price everywhere else.
   These are our first results demonstrating that different prices can emerge in different parts of the
map, and that agents can learn to adjust their pricing behaviour in response to their local conditions
and the costs required to travel. We will revisit this idea more organically, without marketplaces, in
Section 5.5, where we will demonstrate the emergence of multiple prices and arbitrage behaviour.


5.4. Trade Radius

Each player has a trade radius and a offer visibility radius, both set to 4 tiles by default, that specifies
how close players must be to exchange goods and observe each others’ offers. This value of 4 tiles trades
off between making the mechanic easier for agents to learn (at high values) and more emphasis on
inter-player interaction and the emergence of local prices (at low values). In this section, we will explore
varying both of these radii together, to see how this choice impacts the emergence of trade. Can our
agents still learn to trade with a radius of 1, when trade partners must be adjacent?
    Figure 19 shows that the answer is yes. In the (𝑎 = 1, 𝑏 = 1) setting, our agents learn to trade with
every radius from 1 (orthogonally adjacent) to 20 (nearly spanning the map). In terms of reward, in
Figure 19a, each increase in radius enables higher collective reward. This is unsurprising, as a larger
radius means less time spent transporting goods, and more time producing and consuming them. In
terms of exchanges, in Figure 19b, we see that the agents learn to trade very quickly in all cases aside
from the radius of 1, although the total number of exchanges tops out at different values. Even though
the Radius 1 population learns to trade more slowly, by the end of training they are trading nearly as
often as with a larger radius.
   This ability to learn with a small radius, even the extreme case where players must be adjacent, is a
promising result for future experiments where we want to detect local variations in price across the map.


                                                                                                            56

## Page 57

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 20 | An example of the “No Walls” map, in which players can freely move through three regions
with varying density of trees: an apple-rich region on the left, a banana-rich region on the right, and a
neutral region in the middle. The trees are placed at uniform random within each region at the start of
each episode, and map shown here is one example from that distribution. The four colored squares in
the center of each region are the players, who start each episode in these locations.


These local prices might not emerge if a large trade radius was required for our agents to learn how to
trade; fortunately, this is not necessary.


5.5. Regions, Borders, and Merchant Behavior (Arbitrage)

Our experiments thus far have examined one map in which each type of tree spawns with uniform density
across space. We have shown that agents converge to different pricing, production, and consumption
behaviour as we adjust the abundance of each type of tree, but this uniform density limits the scope of
behaviours that our agents can learn. For example, it is not possible to learn to “buy low and sell high”
when the population converges to one price across space and time.
    In this section, we will explore alternative maps that have apple-rich and banana-rich regions. Our
goal is to investigate how this affects the agents’ learned behaviour: which regions will agents of each
role visit, where will exchanges take place, and will one price become dominant across the map, or will
the price vary across the map reflecting the local abundance of goods?
    We will demonstrate some settings in which local prices do emerge, and further, that some agents
take advantage of this price difference by buying and selling both apples and bananas, and transporting
the goods between the regions. The agents discover new niches over time that depend on the rest of
the population’s behaviour: first producing items to consume, then producing items to sell, and then
buying items to sell. This learned behaviour is related to arbitrage in that it involves making transactions
across multiple markets at different prices to extract a profit. Note however, the term arbitrage often
has the connotation of an instantaneous and risk-free set of transactions, whereas in our setting the
transactions are separated by both time (required to transport goods between regions) and space (the
distance between regions), and involve additional risks (uncertainty about the ability to find a trade
partner in the next region) and costs (the movement penalty for carrying goods). Thus, we will call it
merchant behaviour, as it involves the agents learning to buy, sell, and transport goods, instead of only
producing fruit for sale as the title “farmer” has suggested until now.
    Figure 20 presents a map called “No Walls”. It has an apple-rich region on the left, a banana-rich
region on the right, and a neutral region in the middle. As with our previous results, the trees are placed



                                                                                                         57

## Page 58

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                                               (b)

Figure 21 | Collective reward and exchanges per episode in the three Regions maps.


at uniformly random locations within each region at the start of each episode. In the left and right
regions, the base probability of a tree appearing in each map location is 30%, with 90% of those being
for the plentiful fruit and 10% being for the rare fruit. In the middle region, the base probability of trees
is also 30%, with 50% being apple trees and 50% being banana trees.
    Each episode is played by twelve players, with two Apple Farmers and two Banana Farmers starting
in the center of each region. Similar to our earlier “Apple Farmer” and “Banana Farmer” roles for agents,
in this map each agent is permanently assigned both a role and starting region. Thus, each agent is an
“Apple Region - Apple Farmer”, “Apple Region - Banana Farmer”, “Neutral Region - Apple Farmer”, and
so on, for the six combinations of two roles and three starting regions. We trained a population of 24
agents (four of each role-region pair), and sampled twelve without replacement (two of each region and
role combination) for each episode.
     In the “No Walls” map, each player starts off in their designated region, but then can move wherever
they choose during the episode. We will also explore two more maps, called “Walls” and “Thick Walls”.
The “Walls” map adds walls one tile wide to separate each region, which represent semi-permeable
borders: players cannot move through them, but can trade across them so long as another player is
within the trade radius of four spaces. The walls also do not block the player’s top-down view of the map
in front of them, so a player can see if a potential trading partner is across the wall, and can see the trees
available in that region. The “Thick Walls” map thickens these walls to eight spaces, thus preventing
both movement and trade. Since each agent is assigned a permanent starting region, the presence of
the walls will lock an agent into that region for their entire experience. In all maps, each region has
96 tiles where trees can grow (a 10 × 10 square region, with four tiles reserved for the agent starting
locations in the middle), and thus the presence or thickness of walls does not affect the number of fruit
trees available in each region.
    By comparing the agents’ learned behaviour in these three maps, we can explore when and how
different trading behaviour and prices might emerge over the map. For example, do agents learn to
trade goods close to where they are produced, or do they transport them a common location such as the
center of the map, or does trade occur everywhere? Do the agents converge to one global price across
the map, or does the price depend on the local abundance of fruit? Do different prices emerge when
agents can move everywhere, or only when thin walls create distinct regions, or only when thick walls
separate the agents into independent economies?



                                                                                                           58

## Page 59

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



    Figure 21 begins our analysis by comparing the collective reward and quantity of exchanges in
populations trained in each map. Perhaps unsurprisingly, both metrics are highest in the “No Walls” map,
where agents are free to produce and trade wherever they choose. The “Walls” agents are close behind
in both metrics. In “Thick Walls”, trade still emerges between the two Apple Farmers and two Banana
Farmers sharing each region, although with fewer exchanges and a lower collective reward. Comparing
“Walls” and “Thick Walls”, we conclude that the agents would collectively earn more reward, despite
being trapped in their regions, if they were able to trade goods across the borders.
    Figure 22 presents the frequency with which agents of each role visit each map location, and each
role’s behaviour in each map is entirely distinct. In the “No Walls” map, we see that all roles visit the
entire map, but Apple Farmers (regardless of starting region) primarily visit the apple-rich and neutral
regions, and Banana Farmers primarily visit the banana-rich and neutral regions. In the “Walls” map,
we see that four of the roles – those specialized to produce a good that is rarer in an adjacent region
– spend most of their time near the border to that region.14 Finally, in the “Thick Walls” map, we see
visitation that looks roughly gaussian (aside from the center tiles), except for producers of rare goods
(AppleRegion-BananaFarmers and BananaRegion-AppleFarmers) whose visitation is more uniform. The
center 2-by-2 tiles of each region are reserved for agent spawn points; trees never appear there, and thus
players visit these locations less often.
    The varying visitation patterns in these maps is explained by where trading partners and favourable
prices can be found. Figure 23 shows heatmaps of the price and quantity of apples exchanged from each
map location. In the price heatmaps, the color map uses yellow to indicate prices near 1 where apples
and bananas are equally valued, warm colors (orange and then red) to indicate high prices for apples,
and cool colors (green and then blue) to indicate low prices for apples.
    In the “No Walls” price heatmaps, we see that one price emerges across the entire map: one apple
for one banana. In the quantity heatmaps, we see that apples are bought and sold across the entire
map, but with highest volume in the neutral region, even though apples are much more plentiful in the
adjacent apple-rich region. Thus, it appears that the agents learn to produce goods where they can, but
then transport them to the neutral region where they are more likely to cross paths with a buyer.
    In the “Walls” price heatmaps, we see that three price areas emerge: apples are cheap in the apple-rich
region and the closest columns of the neutral region, expensive in the banana-rich region and the closest
columns of the neutral region, and of equal price in the middle of the neutral region. However, the “Walls”
quantity heatmaps show that by far most of these exchanges occur across the borders of each region, as
apples are sold from the apple-rich region to buyers in the neutral region, and from the neutral region to
buyers in the banana-rich region. Extremely few exchanges happen in the middle of the neutral region,
and so the exchanges are best described as happening at two prices: close to 3 apples for 2 bananas on
the left, and 2 apples for 3 bananas on the right.
     Finally, the “Thick Walls” heatmaps show us that these three regions converge to very different prices
if cross-region trading is not possible: apples are traded at the lowest available price of 3 apples for 1
banana in the apple-rich region, the highest available price of 1 apple for 3 bananas in the banana-rich
region, and an equal price in the neutral region. Half of the players in each region would thus get a more
favourable price if they could trade with players in another region.
    However, while reducing or removing the walls would increase collective reward, it would not increase
 14 We have set the color map range from 0 to 25+ to more clearly visualize all of the roles’ visitation patterns. In the “Walls”

map, the AppleRegion-AppleFarmer and BananaRegion-BananaFarmer agents spend much of their time – approximately 100
timesteps per episode – in just two map locations: the two center rows, in the column adjacent to the wall with the neutral
region. Their behaviour is to quickly run through the region to collect many of the fruit they are specialized to produce, and
then return to one of those two map locations for many timesteps to sell them. Presenting this heatmap with a linear scale
from (0, 100) would obscure the visitation pattern for all of the other roles.



                                                                                                                              59

## Page 60

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)




(b)




(c)

Figure 22 | Location visitation heatmaps for each role in the “No Walls”, “Walls”, and “Thick Walls” maps.
The color of each map location indicates the average number of timesteps per agent and episode spent
in that location. The average is calculated over the final 25% of training.




                                                                                                       60

## Page 61

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)




(b)




(c)

Figure 23 | Price and quantity of apples exchanged over space in the “No Walls”, “Walls”, and “Thick
Walls” maps. The price heatmaps indicate the average price (i.e., ratio of bananas per apple) across all
exchanges where apples are bought and sold from each map location. The quantity heatmaps indicate
the average number of apples bought and sold from each map location, by all players, per episode. Only
the final 25% of training is used for these results, to show the equilibrium behaviour.




                                                                                                      61

## Page 62

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                               (b)                                      (c)

Figure 24 | Average individual return by role in the “No Walls”, “Walls”, and “Thick Walls” maps. Note
that the thickness of the walls inverts the ranking of producers of common items (AR-AF, BR-BF) and
rare items (AR-BF, BR-AF).


everyone’s reward. Figure 24 presents the average individual reward for each role in each map. Note that
the producers of rare goods, Apple Region Banana Farmers (AR-BF) and Banana Region Apple Farmers
(BR-AF), earn much more reward when cross-region trading is impossible in “Thick Walls” than they do
in “Walls”. Similarly, producers of common goods, Apple Region Apple Farmers (AR-AF) and Banana
Region Banana Farmers (BR-BF), earn more reward when cross-region trading is possible in either “Walls”
or “No Walls” than in “Thick Walls”. Neutral Region agents earn the most reward (or tie) in all three
maps, but perform best in “Walls”, when only they have the positional advantage of having the ability to
trade with all of the other agents.
    We will focus on the “Walls” agents, since their trading behaviour is more sophisticated than in the
other maps. Figure 25 presents the usage of each offer and exchange per episode in “Walls”, separated out
by role. There are several interesting results here. First, focusing on the exchange results in Figure 25b,
we can now see the underlying exchanges that created the price heatmaps presented earlier in Figure 23b.
Apples are traded with a mixture of offers in each region, resulting in an average price between “Give
3a for 2b” (or 0.66) and “Give 3a for 3b” (or 1.0) in the Apple Region, and between “Give 2a for 3b”
(or 1.5) and “Give 3a for 3b” (or 1.0) in the Banana Region. Second, we can now see why the Neutral
Region roles earn the most reward of all roles. A Neutral Region Apple Farmer performs about three
times more exchanges per episode than a Banana Region Apple Farmer, albeit at a lower average price
by mixing between exchanges at 3a:3b and 2a:3b instead of only exchanging at 2a:3b. They perform
fewer exchanges than an Apple Region Apple Farmer, but those exchanges occur at a better price, since
Apple Region Apple Farmers mix between the “Give 3a for 2b” (0.66) and “Give 3a for 3b” (1.0) offers.
    Thus, the Neutral agents have a positional advantage that only they can exploit. However, note that
these Neutral agents are still acting as farmers by producing fruit in the neutral region and selling it to
a neighboring region. Another strategy, not discovered by these agents, would be to act as merchants
by selling apples to the Banana Region Banana Farmers at the “Give 2a for 3b” price, and then saving
some of those bananas to sell to the Apple Region Apple Farmers at the “Give 2b for 3a” price, resulting
in a net gain. The agent could then consume some of the excess apples or bananas (according to their
role’s preference) in payment for their transportation labour, or save them in order to trade in increasing
volume in each loop between the regions, thus amortizing their movement costs across more exchanges.
    We know that the Neutral agents have not discovered this behaviour, because it would appear in
Figure 25b as one role’s plot containing both solid and dotted lines: buying and selling both goods.
Instead, all six of the roles either only buy apples or only sell apples (i.e., only have solid lines or dotted


                                                                                                            62

## Page 63

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)




(b)

Figure 25 | Average usage of offers and quantity of exchanges of each type, by role, in the “Walls” map.




                                                                                                      63

## Page 64

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 26 | Average reward of agents in each region, as the Neutral region’s tree spawn rate is penalized.
Average individual reward is averaged over the final 25% of training, when agents have experienced
between 6𝑒 8 and 8𝑒 8 timesteps, to highlight their equilibrium behaviour.


lines), but not both. There are several reasons why the Neutral agents behaviour might still be reasonable,
however. For example, consider a Neutral Region Apple Farmer: if enough apples are easily produced in
the Neutral region to satisfy demand in the Banana Region, then there would be no benefit in selling
some precious bananas to the Apple Region in order to get even more apples. Further, buying and selling
apples between the regions might only be profitable enough to cover transportation costs if the difference
in prices is wide, and these results show that the prices in each region only slightly differ from 1.0.

5.5.1. Quantifying the Neutral Region Advantage

In this section we will quantify the Neutral agents’ positional advantage by making their region less
abundant in resources. Specifically, we will penalize the probability of trees appearing in the neutral
region, by multiplying apple and banana tree spawning probabilities by a constant such as ×1.0 (no
penalty), or ×0.5 (half as many trees as normal). This lets us state the positional advantage in terms
of the underlying productivity of the region: for example, the positional advantage is about equal to
only having one quarter the number of trees to harvest. This experiment will also reveal cases where our
agents do learn merchant behaviour: when agents cannot easily produce their own goods to sell, and
fewer exchanges lead to a wider price difference between the markets, the neutral agents begin acting
as merchants.
    Figure 26 presents the average episodic reward of agents in each region, as we vary the neutral
region tree penalty term. The reward values are computed over the final 25% of training (i.e. when
agents have experienced 6𝑒 8 to 8𝑒 8 timesteps). We found this graph surprising, as the neutral agents’
positional advantage was stronger than we had expected. Even with just one quarter the trees, the
Neutral agents earn just slightly less reward than their neighbours. In exact numbers, the Neutral agents
drop from 1797 reward per episode at ×1.0 to 973 reward per episode at ×0.25: more than half the
reward, with one quarter the trees. Even reducing the trees by one quarter at ×0.75 causes a noticeable
decrease in the Neutral agents’ reward, so it is not true that the ×1.0 case provided far more trees than
the agents could practically harvest.
   Even with the extreme ×0.1 penalty, the Neutral agents still earn 709 per episode: 39% of what
they earn at ×1.0. Note that the ×0.1 multiplier is quite harsh. Each region has 96 tiles where trees can
spawn; at a base spawn rate for any type of tree of ×0.3 and a penalty of ×0.1, only an average of 2.88


                                                                                                        64

## Page 65

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



trees (half apple, half banana) will appear in the entire Neutral region, to support four players. The
production of those trees is not even enough to stave off the hunger penalty that the four players will
face.15
    The step from ×0.5 to ×0.25 is also interesting: the Neutral agents have half as many trees to draw
from, yet their reward only decreases from just above 1000 to just below 1000 per episode. As we will
see in our next results, this is due to a phase shift in the neutral agents’ behaviour from primarily farming
goods for sale at ×0.5 and above, to primarily buying, selling, and transporting goods at ×0.25 and
below.

5.5.2. Emergence of Merchant Behaviour

Our next results will focus on the ×0.25 setting where this phase shift occurs. Figure 27 presents the
exchanges made by agents of each role under this neutral penalty. Recall that in our earlier “Walls” ×1.0
results in Figure 25b, where each role either bought or sold each good, this was visualized by each plot
containing only solid or dotted lines, but not both. However, with the ×0.25 penalty, we now observe
different behaviour: the Neutral Apple Farmers sell apples using the “Give 2 apples for 3 bananas” offer,
but also buy some apples using the “Give 1 banana for 3 apples” offer. Neutral Region Banana Farmers
sell bananas mostly with the “Give 1 banana for 3 apples” offer and sometimes with the “Give 2 bananas
for 3 apples” offer, but also buy some bananas using “Give 2 apples for 3 bananas”.
    Note that the difference in height between lines in the plots may understate the importance of agents
buying the goods their role can produce, because of the quantities involved in each exchange. Consider
the Neutral Region Apple Farmers. Over the final 25% of training, these agents on average perform 42.9
exchanges per episode with the “Give 2 apples for 3 bananas” offer (thus selling 85.8 apples to buy 128.7
bananas), and 11.0 exchanges with the “Give 1 banana for 3 apples” offer (thus selling 11.0 bananas to
buy 33.1 apples). These agents produce 56.7 apples per episode, and so 33.1 out of 89.8, or 37%, of the
apples obtained by Neutral Apple Farmers are bought instead of produced. A complete table of these
numbers is presented in Table 9.
    The Neutral Banana Farmers’ behaviour is similar. On average, they perform 48.7 exchanges of “Give
1 banana for 3 apples”, 6.7 exchanges of “Give 2 bananas for 3 apples”, and 6.4 exchanges of “Give 2
apples for 3 bananas”, resulting in 166.4 apples bought, 12.7 apples sold, 19.1 bananas bought, and 62.2
bananas sold. They produce 49.1 bananas per episode, and thus 28% of bananas sold were obtained
through trade instead of production.16
    However, these results are more interesting when viewed for each individual agent, instead of
averaging together those agents into roles. Figure 28, shows all four neutral Apple Farmers in the left
column, and all four neutral Banana Farmers in the right column. Note that three out of four Apple
Farmers learn to buy and sell apples (NR-AF 1 and NR-AF 2, with NR-AF 3 starting late in training), and
one only sells apples (NR-AF 4). Similarly, two of the Banana Farmers learn to buy and sell bananas
(NR-BF 1 and 3), while the other two only sell bananas (NR-BF 2 and 4). Each of the agents that learns
to buy goods to supplement their production is also able to sell much more than those who only produce
goods. In the final 25% of training, the Neutral Apple Farmers sell 94.5, 103.1, 78.5, and 66.4 apples
respectively, with the first two agents having learned this behavior early, and the third learning it late.
  15 From the environment constants described in Section 4, each tree produces at most 2 fruit every 50 timesteps. Thus, 2.88

trees will produce 0.12 fruit per timestep, if harvested instantly. Four players require 1 fruit each every 30 timesteps to avoid
the hunger penalty, requiring 0.13 fruit per timestep.
  16 Note that for Apple Farmers, apples produced plus apples bought is greater than apples sold, and the same is true for

Banana Farmers and bananas. The two quantities are not equal because Apple Farmers still consume some apples (e.g., to
ward off hunger, or to gain the small reward for apple consumption), and the episode might end with some fruit left in the
agent’s inventory.



                                                                                                                              65

## Page 66

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 27 | Exchanges using each offer per episode, by role, when the neutral penalty is ×0.25.




                                                                                                  66

## Page 67

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 28 | Exchanges using each offer per episode, per Neutral agent, when the neutral penalty is
×0.25.




                                                                                                67

## Page 68

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



The Neutral Banana Farmers sell 78.5, 51.0, 69.4, and 50.6 bananas respectively, with the first and third
being the agents that buy bananas. The statistics describing this flow of goods is provided below in
Table 9.
    Is this purchasing behaviour a significant part of the agents’ strategy? Yes. Figure 29 shows the
number of apples and bananas produced and consumed by each neutral agent. In the final 25% of
training the Apple Farmers who buy apples, NR-AF 1 and 2, produce 47.7 and 51.3 apples and buy
51.8 and 56.8, respectively. The Apple Farmers who do not (or only begin late in training), NR-AF 3
and 4, produce 58.7 and 68.6 apples, and buy 23.7 and 0.0 apples, respectively. Apple Farmers 1 and 2
consume 129.1 and 140.3 bananas, while 3 and 4 consume 120.0 and 112.0 bananas. Thus, the agents
that learn to buy apples also produce fewer apples; overall, Apple Farmers 1 and 2 gain 52% and 53% of
their apples through purchase instead of production. This suggests that the apple buying is not merely
incidental, a behaviour used in addition to production, but is instead a reallocation of how they spend
their time. The apple-buying agents also consume more bananas than their peers.
    The trend for Banana Farmers is the same: agents 1 and 3 produce 40.9 and 43.7 bananas, buy 44.6
and 33.2 bananas, and consume 177.4 and 165.5 apples; agents 2 and 4 produce 55.6 and 55.5 bananas,
buy 0.0 and 0.0 bananas, and consume 137.7 and 137.2 apples. Banana Farmers 2 and 4 gain 52% and
43% of their total bananas, respectively, through purchase instead of production. The Banana Farmers
that learn to buy bananas also produce fewer bananas and consume more apples than their peers.
    One last question remains: is this apple-buying and banana-buying beneficial? From our calculations
above, the agents that buy and produce goods also consume more of the goods that they prefer, which
suggests that they will earn more reward. However, buying and selling could also have higher associated
costs: for example, from the movement penalty for repeatedly crossing the neutral region, or possibly
from suffering the hunger penalty since they must save some fruit for sale instead of consumption.
Figure 30 answers this question by presenting the average episodic reward of each Neutral Apple Farmer
and Banana Farmer. The agents that learned to buy items (NR-AF 1 and 2, NR-BF 1 and 3) are shown
with red lines, while the other agents are shown by green and yellow lines depending on their role.
    All of the agents who learned to both buy and produce their goods earned substantially more reward.
Apple Farmers 1 and 2 earned 900.2 and 990.1 reward per episode (average 945.2) compared to 3 and
4 who earned 804.2 and 747.9 (average 776.1); Banana Farmers 1 and 3 earned 1289.0 and 1185.1
(average 1237.1), while 2 and 4 earned 940.8 and 927.4 (average 934.1)17 .
    In summary, we have now shown that with a neutral penalty of ×0.25, this “merchant behaviour”,
or (using the term informally) arbitrage behaviour, emerges among half of the Neutral agents of each
role. The agents who develop it obtain about half of their items through purchase instead of production,
and they obtain substantially more reward as a result: 22% more for Apple Farmers, and 32% more for
Banana Farmers. Even though the environment assigned these agents the role of Apple Farmers and
Banana Farmers, from their learned behaviour, they would be better described as Apple Merchants and
Banana Merchants. We consider the emergence of this behaviour to be a key result in this work.
   In our earlier results in this paper, we demonstrated that agents could learn to produce and consume
goods. After the population had learned this, the agents could learn the further behaviour of producing
   17 The asymmetry in these figures, where the neutral Banana Farmers as a group earned more than the neutral Apple Farmers,

is explained by the difference in prices that the other regions has converged to, which we presented in Figure 27. In the Apple
Region, the exchanges are mixed between predominantly “3 apples for 1 banana” with some “3 apples for 2 bananas”. In the
Banana Region, the exchanges instead exclusively occur at the “3 bananas for 2 apples” price. There is no inherent reason why
both sides must or should converge to the same price: they are distinct populations who learn through a stochastic process.
These particular prices happen to be more beneficial for the neutral Banana Farmers, who consume apples bought cheaply
from the Apple Region, than for the neutral Apple Farmers, who consume bananas bought at twice the price from the Banana
Region.




                                                                                                                            68

## Page 69

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)




(b)

Figure 29 | Production and Consumption of Neutral agents when the Neutral penalty is ×0.25.




                                                                                              69

## Page 70

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)




(b)

Figure 30 | Episodic reward of Neutral Apple Farmers (a) and Banana Farmers (b) when the Neutral
penalty is ×0.25. The agents indicated by red lines are those whose behaviour includes substantially
buying the good that their role can produce efficiently. Agents indicated by green lines and yellow lines
are those that only sell the apples or bananas, respectively, that they produce themselves.




                                                                                                       70

## Page 71

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



their role’s specialized goods efficiently, in order to trade them for goods that were more rewarding.
And after trading behaviour emerged in the population, agents could go farther by changing their offers
to demand better prices for rare goods, or offer cheaper prices for plentiful goods, to earn even more
reward. The arbitrage results in this section demonstrate another behaviour: once the population has
negotiated regional prices reflecting local abundance, some agents can specialize in transporting goods
to exploit that price difference. This requires an agent to learn to give up the most rewarding item
they could possibly consume, a short term loss, in order to obtain a higher long-term reward. While
this is exactly the trade-off that reinforcement learning agents are designed to make, by learning to
approximate the long-term discounted reward of different behaviours, it can be quite difficult to elicit this
behaviour in practice. But here, our agents learn all of these layers on layers of microeconomic behaviour,
only from their stream of observations, actions, and rewards, with very little domain knowledge injected
into the environment (including the actions and observations) and none into the agents themselves.

5.5.3. Merchant Behaviour in Other Settings

We have shown that only one global price emerges in “No Walls”, local prices do emerge in “Walls” with a
×1.0 neutral penalty but merchant behaviour does not emerge, and local prices and merchant behaviour
does emerge in “Walls” with a ×0.25 neutral penalty. Following the same analysis described above for
the ×0.25 penalty, we have not found any emergence of merchant behaviour in “Walls” with penalties of
×0.75 or ×0.5. Recall from Figure 26 that the Neutral agents’ reward only decreased slightly when the
abundance of trees was cut in half in moving from ×0.5 to ×0.25. The emergence of merchant behaviour
in half of the agents is the reason that the difference in reward is so small, making up for the loss of half
of the reward that we might otherwise expect.
    Does merchant behaviour emerge in other settings? We can confirm that it also emerged in the
“Walls” ×0.1 penalty experiment: three out of four neutral agents of each role developed it. Figure 31
shows that the three merchant agents of each role (represented by red lines) outperform the one agent
of each role that does not (represented by green and yellow lines). Merchant behaviour is particularly
important with the ×0.1 penalty, since only 2.88 trees of either type will appear on average in the neutral
region, to be fought over by four agents. Further, since the placement and number of trees is stochastic,
there will often be episodes with only two, one, or occasionally even zero trees spawned in the neutral
region, leading to catastrophic hunger penalties by all Neutral agents. From the statistics presented in
Table 10, we see that the Apple Farmers who bought apples gained 80% of their apples through trade
and 20% through production, and Banana Farmers who bought bananas gained 69% of their bananas
through trade and 31% through production, compared to the 53% and 48% from trade that we saw in
the ×0.25 setting. This is why we focused our initial analysis on the ×0.25 setting, where producing
goods to sell remains a viable alternative, and some agents can discover becoming merchants instead of
being forced into it.
    We might conclude from these results that the emergence of merchant behaviour requires both
access to regions with different prices, and a relative scarcity of resources so that agents cannot simply
produce all of the goods they would want to sell. If the neutral penalty was successful in creating those
conditions and eliciting merchant behaviour in “Walls”, then would a similar approach work in “No
Walls”, where all agents can traverse the entire map? Figure 32 presents price and quantity heatmaps
of that experiment, with neutral penalties of ×0.25 and ×0.1. With a penalty of ×0.25, only a slight
gradient in price emerges across the map. With a penalty of ×0.1 two very different prices do emerge,
and exchanges almost exclusively happen in the apple-rich and banana-rich regions. Thus, the conditions
are such that merchant behaviour could emerge.
    Although any agent of any role or starting region could potentially learn merchant behaviour, none
of them did: all Apple Farmers only sold apples, and all Banana Farmers only sold bananas. Further,


                                                                                                          71

## Page 72

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)




(b)

Figure 31 | Episodic reward of Neutral Apple Farmers (a) and Banana Farmers (b) when the Neutral
penalty is ×0.1. The agents indicated by red lines are those whose behaviour includes buying the good
that their role produces. Agents indicated by green lines and yellow lines are those that only sell the
apples or bananas, respectively, that they produce themselves.




                                                                                                     72

## Page 73

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)




(b)

Figure 32 | Price and quantity heatmaps in the “No Walls” map, with Neutral region penalties of ×0.25
and ×0.1.




Figure 33 | Average individual reward by role in the “No Walls” map with a neutral region penalty of
×0.1.




                                                                                                   73

## Page 74

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



                Episodic                              Apples                                               Bananas
                 Reward    Prod      Bought    Con       Sold   Total In   Total Out   Prod    Bought    Con   Sold     Total In   Total Out
 Roles
      NR-AF      1723.4    194.6        0.0     3.1     187.3     194.6       190.4     11.6    224.2   234.8     0.0     235.8       234.8
      NR-BF      1870.3     11.2      243.5   253.6       0.0     254.7       253.6    197.1      0.0     1.6   192.0     197.1       193.6
 NR-AF Agents
      NR-AF 1    1747.0    193.7        0.0     2.8     187.1     193.7       189.9     11.4    227.1   237.5     0.0     238.5       237.5
      NR-AF 2    1697.6    186.1        0.0     3.2     178.8     186.1       181.9     12.1    220.6   231.6     0.0     232.7       231.6
      NR-AF 3    1754.2    192.1        0.0     2.8     185.1     192.1       187.9     11.7    227.5   238.1     0.0     239.2       238.1
      NR-AF 4    1698.4    204.7        0.0     3.3     196.6     204.7       200.0     11.2    221.9   232.1     0.0     233.1       232.1
 NR-BF Agents
      NR-BF 1    1811.6     11.6      235.9   246.6       0.0     247.5       246.6    193.9      0.0     1.9   188.7     193.9       190.6
      NR-BF 2    1894.4     10.9      246.8   256.4       0.0     257.6       256.4    195.8      0.0     1.6   190.5     195.8       192.1
      NR-BF 3    1931.1     11.9      250.1   260.8       0.0     262.0       260.8    201.5      0.0     1.5   196.4     201.5       197.9
      NR-BF 4    1846.2     10.5      241.5   251.0       0.0     252.0       251.0    197.2      0.0     1.3   192.6     197.2       193.9


Table 6 | Table of Neutral role and agent production, consumption, and exchange statistics for the “Walls”
map with a neutral tree spawn penalty of ×1.0.

                Episodic                              Apples                                               Bananas
                 Reward    Prod      Bought    Con       Sold   Total In   Total Out   Prod    Bought    Con   Sold     Total In   Total Out
 Roles
      NR-AF      1534.6    147.6        0.0     3.4     140.8     147.6       144.2      8.5    205.9   213.0     0.0     214.4       213.0
      NR-BF      1589.6      8.7      212.5   219.9       0.0     221.2       219.9    151.5      0.0     2.8   145.2     151.5       148.1
 NR-AF Agents
      NR-AF 1    1574.7    150.8        0.0     3.6     143.9     150.8       147.5      8.5    210.0   217.1     0.0     218.5       217.1
      NR-AF 2    1508.4    146.5        0.0     3.1     139.8     146.5       143.0      7.6    203.9   210.0     0.0     211.5       210.0
      NR-AF 3    1537.7    146.2        0.0     3.2     139.8     146.2       143.0      9.4    205.5   213.4     0.0     214.9       213.4
      NR-AF 4    1519.5    146.9        0.0     3.4     139.9     146.9       143.3      8.6    204.4   211.7     0.0     212.9       211.7
 NR-BF Agents
      NR-BF 1    1603.0      9.1      214.0   221.5       0.0     223.0       221.5    152.5      0.0     2.6   146.3     152.5       148.9
      NR-BF 2    1546.3      8.7      207.2   214.7       0.0     216.0       214.7    148.3      0.0     3.1   141.7     148.3       144.7
      NR-BF 3    1593.1      8.4      213.0   220.2       0.0     221.5       220.2    151.8      0.0     2.8   145.5     151.8       148.2
      NR-BF 4    1613.1      8.5      215.5   222.9       0.0     223.9       222.9    153.3      0.0     2.8   147.2     153.3       150.1


Table 7 | Table of Neutral role and agent production, consumption, and exchange statistics for the “Walls”
map with a neutral tree spawn penalty of ×0.75.


we cannot conclude that becoming merchants would actually be more rewarding than this behaviour.
In Figure 33 we present the average episodic reward by role in “No Walls” with a neutral penalty of
×0.1. The Neutral agents earn the highest reward in the final 25% of training: 1174.2 for Apple Farmers
and 1122.5 for Banana Farmers. They are followed by the rare item producing AR-BF and BR-AF roles
at 1115.8 and 1012.56, and in last the common good producing AR-AF and BR-BF roles at 918.8 and
843.3. Although all agents can traverse the map, and do so in practice to some extent, we found that all
agents starting in the Apple Region spend most of their time there, all agents starting in the Banana
Region spend most of their time there, and all Neutral Region agents (both Apple Farmers and Banana
Farmers) spend about half of their time in each of the Apple and Banana Regions.
    The higher reward for Neutral Region agents suggests that this behaviour of spending time in both
regions, perhaps by choosing just one at the start of each episode, still gives them a positional advantage.
However, when we compare against our earlier “Walls” ×0.1 results where merchant behaviour emerged,
we found that the average reward of the “merchant agents” was 830.5: less than even the lowest-scoring
role in the “No Walls” ×0.1 shown in Figure 33. Thus, while it is possible that merchant behaviour could
be advantageous if learned, the agents in “Walls” are already earning more reward than our most similar
merchants, and so we cannot conclude that their behaviour is suboptimal.




                                                                                                                                           74

## Page 75

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




                Episodic                              Apples                                               Bananas
                 Reward    Prod      Bought    Con       Sold   Total In   Total Out   Prod    Bought    Con   Sold     Total In   Total Out
 Roles
      NR-AF      1059.5    105.3        0.0     1.6     101.7     105.3       103.3      5.6    152.4   157.0     0.0     158.0       157.0
      NR-BF      1070.1      5.6      154.5   159.1       0.0     160.1       159.1    106.5      0.0     1.6   103.1     106.5       104.7
 NR-AF Agents
      NR-AF 1    1075.1    104.6        0.0     1.3     101.5     104.6       102.8      5.5    152.3   156.7     0.0     157.7       156.7
      NR-AF 2    1095.0    110.2        0.0     1.8     106.2     110.2       108.0      5.0    159.1   163.4     0.0     164.1       163.4
      NR-AF 3    1033.8    102.0        0.0     1.2      98.7     102.0        99.9      6.6    147.9   153.5     0.0     154.5       153.5
      NR-AF 4    1031.7    104.3        0.0     2.1     100.1     104.3       102.2      5.4    150.0   154.3     0.0     155.4       154.3
 NR-BF Agents
      NR-BF 1    1106.4      5.9      155.4   160.1       0.0     161.3       160.1    107.3      0.0     1.7   103.7     107.3       105.4
      NR-BF 2    1035.3      5.9      151.1   156.1       0.0     157.0       156.1    104.9      0.0     1.9   100.8     104.9       102.7
      NR-BF 3    1070.8      5.0      155.6   159.5       0.0     160.6       159.5    106.8      0.0     1.3   103.8     106.8       105.1
      NR-BF 4    1068.8      5.5      156.0   160.4       0.0     161.5       160.4    107.2      0.0     1.4   104.1     107.2       105.4


Table 8 | Table of Neutral role and agent production, consumption, and exchange statistics for the “Walls”
map with a neutral tree spawn penalty of ×0.5.



                Episodic                              Apples                                               Bananas
                 Reward    Prod      Bought    Con      Sold    Total In   Total Out   Prod    Bought    Con Sold Total In         Total Out
 Roles
      NR-AF       862.8    56.7        33.1     1.9      85.8      89.8         87.7     9.4    128.7   125.6   11.0     138.0        136.6
      NR-BF      1083.2     2.2       166.4   154.2      12.7     168.6        166.9    49.1     19.1     3.4   62.2      68.2         65.6
 NR-AF Agents
      NR-AF 1     900.2    47.7        51.8     2.3      94.5      99.6         96.8     6.5    141.8   129.1   17.3     148.2        146.4
      NR-AF 2     990.1    51.3        56.8     2.5     103.1     108.0        105.6     6.5    154.6   140.3   18.9     161.1        159.2
      NR-AF 3     804.2    58.7        23.7     2.1      78.5      82.4         80.6    11.2    117.7   120.0    7.9     128.9        127.9
      NR-AF 4     747.9    68.6         0.0     0.9      66.4      68.6         67.2    13.3     99.6   112.0    0.0     112.9        112.0
 NR-BF Agents
      NR-BF 1    1289.0     1.4       208.2   177.4      29.7     209.6        207.1    40.9     44.6     3.5   78.5      85.4         81.9
      NR-BF 2     940.8     2.8       135.9   137.7       0.0     138.8        137.7    55.6      0.0     2.9   51.0      55.6         53.9
      NR-BF 3    1185.1     1.6       187.9   165.5      22.2     189.5        187.7    43.7     33.2     4.3   69.4      76.9         73.7
      NR-BF 4     927.4     3.0       135.5   137.1       0.0     138.5        137.1    55.5      0.0     3.1   50.6      55.5         53.7

Table 9 | Table of Neutral role and agent production, consumption, and exchange statistics for the “Walls”
map with a neutral tree spawn penalty of ×0.25.



                Episodic                              Apples                                               Bananas
                 Reward    Prod      Bought     Con     Sold    Total In   Total Out   Prod    Bought    Con Sold Total In         Total Out
 Roles
      NR-AF        749.5    17.6       43.0     3.0     54.5       60.6        57.5     1.3     142.5   125.9   15.6     143.8        141.6
      NR-BF        669.2     2.6      125.1   114.8     11.2      127.7       126.0    20.8      27.7     3.8   42.2      48.5         46.0
 NR-AF Agents
      NR-AF 1     182.3     28.1        1.6     3.5     25.1       29.7         28.6    0.4      71.9    71.0    0.5      72.3         71.6
      NR-AF 2    1089.7     12.6       63.3     2.9     68.9       76.0         71.7    2.5     177.6   156.1   21.1     180.1        177.2
      NR-AF 3    1013.2     12.9       58.7     3.6     64.6       71.7         68.3    1.6     172.4   146.4   24.6     174.0        171.0
      NR-AF 4     692.4     17.1       46.3     2.2     57.7       63.4         60.0    0.6     144.5   127.7   15.4     145.2        143.1
 NR-BF Agents
      NR-BF 1      868.4     0.4      172.0   146.6     23.1      172.4       169.7    14.2      50.1     2.2   58.1      64.3         60.4
      NR-BF 2      710.8     1.8      120.0   111.2      9.0      121.8       120.2    21.3      27.1     6.2   40.0      48.4         46.2
      NR-BF 3      524.8     7.5       81.7    88.3      0.0       89.2        88.3    31.4       0.0     3.1   27.3      31.4         30.4
      NR-BF 4      608.6     0.3      134.1   118.0     14.3      134.3       132.4    15.2      37.3     3.7   45.8      52.6         49.5

Table 10 | Table of Neutral role and agent production, consumption, and exchange statistics for the
“Walls” map with a neutral tree spawn penalty of ×0.1.




                                                                                                                                           75

## Page 76

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



6. Ablations and Tuning

Thus far in the paper, we have described the details of a reinforcement learning environment where
agents could potentially learn microeconomic behaviour, and then demonstrated in detail how our agents
do in fact learn it in practice. As we varied the environment in ways familiar to an undergraduate
Microeconomics student, by influencing supply and demand, the agents responded with changes to the
offers they made and the quantities of goods they produced and consumed. When we created maps
designed to elicit the emergence of multiple prices, we found that our agents could also learn further
concepts such as arbitrage.
    In this section, we will reconsider many of the environmental design decisions that allowed us to
reach this point. As we discussed in Section 4, our main objective in this work has been to design
a microeconomics themed environment for reinforcement learning research, while injecting as little
domain knowledge as possible. We have compromised on this objective slightly in order to make the
learning problem easier for our agents, and ideally future work will remove these compromises so that
stronger agents can truly learn to trade from scratch. Our aim in this section is to highlight this domain
knowledge and the subtle choices that have a dramatic impact on whether the agents learn to trade or
not, note how the choice of agent architecture is critical, and explore several alternative trade actions
and mechanisms that would have advantages over the mechanism we have presented.


6.1. Hunger penalty

We begin with the environment’s hunger penalty: a seemingly minor mechanic that could be removed
but, in practice, has a dramatic effect on the emergence of trade. Recall from Section 4 that each agent
has a “satiation level” that they observe, starting at 30 and reset to 30 whenever they eat any fruit,
and otherwise decreasing by 1 per timestep. When the agent’s satiation is 0, they suffer -1 reward
per timestep as a “hunger penalty”. While this notion of “hunger” has a natural interpretation in the
real world, it also has a practical significance here as reward shaping. It incentivises agents to explore
harvesting and consuming, but also to carry surplus fruit around in case they get hungry in the future.
Ideally our agents would learn to explore all aspects of this environment without this reward shaping
(e.g., by setting the hunger penalty to 0 reward), but as we will see, trading behaviour does not emerge
at all without it.
     We will compare three environmental settings to better understand this effect. The “Hunger” setting
uses the default hunger penalty of -1 as described above. “No Hunger” changes the hunger penalty to 0,
thus eliminating it. Agents still observe their satiation level and it decreases over time, but there is no
penalty for it reaching zero. Finally, “Restricted No Hunger” makes two changes: the hunger penalty is
set to 0 as in “No Hunger”, and the probability of producing an item that the agent’s role is not skilled
at producing is changed from 5% to 0%. That is, an Apple Farmer is restricted to only harvest apples
and cannot harvest bananas, and can only obtain a banana through trading with a Banana Farmer, who
is similarly restricted to only harvest bananas. The reason for including this third setting will become
apparent as we compare the differing behaviour of the “Hunger” and “No Hunger” populations.
    Figure 34 begins our comparison. In Figure 34a, we see that the absence of the hunger penalty
results in a significant decrease in collective reward. This is already surprising: the hunger penalty only
hurts agents, and in Figure 4 we observed that the agents quickly learn to drive the hunger penalty close
to zero. So how could the absence of an easily avoidable penalty lead to such a difference? Figure 34c
provides our first hint: in the “No Hunger” case, virtually no exchanges occur. By comparison, trade
emerges very quickly in “Hunger”, and only slightly slower in “Restricted No Hunger”; this is clearer in
Figure 34b, which focuses on the first 10% of training.




                                                                                                        76

## Page 77

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




                          (a)




(b)                                                        (c)

Figure 34 | Effects of the hunger penalty on agent performance and behaviour. (c) illustrates that without
the hunger penalty, agents do not develop trading behaviour.




                                                                                                        77

## Page 78

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



     This failure to learn trading behaviour was also present in our earliest implementation of Fruit
Market in 2018, which did not include a hunger penalty. Our hypothesis at that time focused on the
difficulty of exploring the Offer actions. Specifically, once a reinforcement learning agent has experienced
consuming fruit to gain reward, their policy will be updated towards consuming fruit as often and as
quickly as possible. To have fruit and not consume it would initially be an exploration step, as the agent
would not yet have experienced any longer-horizon and more rewarding use for fruit. And that means
exploring alternative uses for fruit, such as trading it away for something even more rewarding, will
be difficult for the agents to explore: if the agent has already consumed their fruit, then they have no
fruit to explore with. Taking an Offer action while not holding any fruit has no effect: the agent simply
stands still on that timestep. This problem is even worse when exploring an alternative use for fruit
requires avoiding temptation for many timesteps to explore a sequence of actions: harvesting a fruit,
then carrying it to a partner of the other role, then using offer actions to choose compatible offers, and
so on. This is also a joint exploration task, requiring two agents to be similarly avoiding temptation by
exploring, simultaneously and nearby. Finally, exploring an Offer action while holding fruit may only
have a noticeable effect several timesteps in the future when an exchange happens, and the agent must
learn to assign credit to the Offer action and not any of the intermediate steps.
    In summary, the hypothesis is: if agents learn to consume all of their fruit for reward, then they cannot
explore making offers, and so trading behaviour is less likely to emerge. The hunger mechanic addresses
this by giving agents a reason to carry some excess fruit around instead of immediately consuming it.
Once the agent starts carrying even one or two extra fruit to stave off future hunger, they are able to
randomly try exploring the Offer actions, and then discover the benefits of trade.
    If the hypothesis is true, then we would expect to see agents carrying very few items in their inventory
in the “No Hunger” case, as they would eat fruit quickly after producing it. Figure 35 shows the average
inventory contents for each role over the first 10% of training (8𝑒 7 timesteps). This result supports the
hypothesis: in the “No Hunger” setting, agents carry less than one item of each type on average during
an episode. In the “Hunger” setting, we see that Apple Farmers learn to carry extra apples with them,
and Banana Farmers do likewise with bananas. In the “Restricted No Hunger” case, agents initially
do not carry extra items, but then begin to do so around timestep 3𝑒 7, which is the same time that
Figure 34b showed trading behaviour starting to emerge.
    However, there is also a second explanation to consider. Figure 36 shows the items produced and
consumed by each role during the first 10% of training. In the “Hunger” case, we see that Apple Farmers
produce apples almost exclusively, and consume apples initially before switching to bananas, which
were obtained through trade. In the “No Hunger” case, this is flipped: Apple Farmers produce a mix
of mostly bananas, and then consume that mix. Apple Farmers produce bananas inefficiently, with a
5% probability of harvesting two bananas per timestep when standing on a tree with ripe bananas, as
compared to a 100% probability of harvesting apples. This presents a second hypothesis for why trade
might fail to emerge in the “No Hunger” case: if agents learn to (almost) exclusively produce the goods
they find most rewarding, and not the goods they can produce efficiently for trade, then they will have
no tradable items with which to explore trading behaviour. The hunger penalty might also address this
problem, independently of the inventory explanation, by encouraging Apple Farmers to split their time
between reliably producing apples to stave off hunger, in addition to inefficiently producing bananas for
reward. And then, since they have some apples at all instead of only having bananas, they can explore
their Offer actions and discover trade.
    The “Restricted No Hunger” case lets us distinguish whether one of these two hypotheses, or a mix
of both, is the best explanation. If the first hypothesis of “Agents will eat all of their fruit and then
have nothing left to explore trading with” is true, then in the “Restricted No Hunger” case, we would
expect the emergence of trading to be less likely. Apple Farmers would only produce apples, but without



                                                                                                          78

## Page 79

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                                 (b)                                     (c)

Figure 35 | Average inventory contents for each role, in the “Hunger”, “No Hunger”, and “Restricted
No Hunger” cases. In the “Hunger” case, agents carry an excess of the goods their role can efficiently
produce. In the “No Hunger” case, agents carry less than one item of each type at any time, preventing
exploration of the Offer actions. In the “Restricted No Hunger” case, agents initially do not carry excess
items, but around timestep 3𝑒 7 begin to do so.




                                                                                                        79

## Page 80

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                             (b)                                      (c)




(d)                             (e)                                      (f)

Figure 36 | Agent production (a-c) and consumption (d-f) behaviour with and without the hunger penalty.
Plots focus on the first 10% of training. In the “No Hunger” case, agents predominantly produce the
items they want to consume instead of the items that they can trade. In the other cases, agents produce
the items their role is specialized towards, and consume the other item.




                                                                                                    80

## Page 81

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



hunger to incentivise holding some in reserve, they could consume them quickly for one reward each.
If the second hypothesis of “Agents will primarily produce what they want to consume and then have
no tradable goods to explore trading with” is true, then in the “Restricted No Hunger” case, we would
expect to see trade emerge. The restricted players could only produce tradable goods, ensuring that they
have some to explore trading, at least briefly before consuming them.
    Both hypotheses appear to contribute to the end result. In the “Restricted No Hunger” case trade
does emerge, and so the problem is not solely that agents learn to consume all of their produced goods
and then have nothing to trade with. However, trade also takes longer to emerge than in the “Hunger”
case, and the agents go through an initial period where they hold nearly zero items of each type on
average. Figures 36c and 36f show that they are producing many fruit of their specialized type, and
so before trade emerges, they must be consuming them almost immediately. Thus, the first hypothesis
appears to also play some role.
    Overall, the hunger penalty seems to give reinforcement learning agents a useful bit of initial reward
shaping to help them discover trade. Our earlier results showed that the agents quickly learn to avoid it
almost entirely, so this early experience affects their learning trajectory in a significant way, but does not
directly encode the policy that they should use in general.


6.2. Movement Penalty

The movement and water penalties described in Section 4 serve a different purpose from the hunger
penalty. As we described in Sections 4.3 and 5.3, these penalties create opportunity costs for the agents.
Without them, an Apple Farmer’s policy could be simple: produce as many apples as possible, trade them
at any available price, and consume the resulting bananas. However, an increase in the population’s
price for apples would not result in any increase in apple production, because Apple Farmers would
already be producing as many apples as possible at the lower price. By making travel costly (through the
movement penalty) and regions farther from the center increasingly expensive to enter (through the
water penalty), an Apple Farmer should instead consider the marginal cost of producing more apples,
and if the available offers to buy apples justifies that cost. For example, if the price of apples is low, then
nearby and convenient apples should be harvested and traded, but sitting idle (or inefficiently harvesting
bananas) would be more rewarding than harvesting apples that are far away or across the water. If the
population’s price for apples increases, then harvesting the next closest apples becomes worthwhile, and
only a truly high price should incentivise a player to walk all the way to the edge of the map, crossing
many bodies of water.
    Thus, changing the movement and water penalties allows us to control how agents should trade
off between their available behaviours, including doing nothing. Of course, whether our agents will
correctly learn how to adjust their behaviour in this way is an empirical question. In Figure 37, we
explore this by presenting Supply and Demand graphs in environments with movement penalties of 0
and -1. For comparison see our earlier presentation in Figure 10, which used the default movement
penalty of -0.25. All of these plots were generated by varying the spawn rate of apple and banana trees.
    Figures 37a and 37b used a movement penalty of 0 and present the same experiments, varying only
by the x-axis measuring apples produced or net apples sold. In both plots but particularly in Figure 37a
the supply curve is almost vertical, indicating that the agents only slightly vary their production in
response to the price. In our earlier Figure 10 using a movement penalty of -0.25 per step, the Supply
curve still had a steep slope, but less so than in these results, indicating that under the default movement
penalty the agents slightly changed their production in response to the price.
   However, setting the movement penalty to be too harsh also causes a problem, as is shown in
Figures 37c and 37d which used a movement penalty of -1. In these cases, trading behaviour largely


                                                                                                            81

## Page 82

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                                                      (b)




(c)                                                      (d)

Figure 37 | Comparison of supply and demand curves with a movement penalty of 0 reward/step in (a)
and (c), and a movement penalty of -1 in (b) and (d). These graphs were produced by sweeping the
spawn rate of apple and banana trees. See Figure 10 for comparison, which used our default movement
penalty of -0.25 reward/step.




                                                                                                 82

## Page 83

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                                                   (b)

Figure 38 | A comparison of V-MPO and A2C agents, measured by collective reward and quantity of
exchanges.


disappears; apples are still produced, but for the agent’s own consumption and not for sale, as can be
seen by comparing the plots. While it may be possible that a movement penalty of -1 is far too harsh and
a smaller value such as -0.5 might have shown a more gradual curve, consider our earlier Figure 14b
which used a movement penalty of -1 and a marketplace. In those results, when the marketplace was
available as a reliable trading partner throughout all of training — always in the same location, always
making the same offer — the agents were quite consistent in learning to produce, trade, and consume
goods, and the resulting supply and demand curves were smooth. The experiments presented here add
the extra complication that an agent’s trading partners are also simultaneously learning how to trade,
but in different locations and with varying offers. We believe that the extra difficulty of joint exploration
is responsible for the sparse trading we see in Figure 37d.
     Overall, the movement and water penalties were not added to encourage trade to emerge at all,
as was true for the hunger penalty, but instead to force the agents to learn a richer set of behaviours:
deciding when an apple is not worth harvesting. These particular penalties are of course not the only
options. Instead of trying to tune this balance between the emergence of elastic supply while retaining
the emergence of trading behaviour, it may be more fruitful to add other alternative sources of reward to
the environment, or change from linear to diminishing rewards for repeated consumption of each type
of fruit. Another alternative would be to reduce or remove each role’s advantage in producing each good,
so that Apple Farmers could more viably shift their production from apples to bananas if apple prices
were too low. With our current production and consumption constants, trading apples for bananas with
any offer makes apple production worthwhile, which gives Apple Farmers little incentive to switch to
banana production if the apple price is too low.


6.3. Agent Architecture

In addition to the environmental conditions, the architecture of our reinforcement agents clearly also
affects what they can learn. Throughout this paper, we have used the V-MPO architecture (Song et al.,
2019), which we have found to be remarkably consistent. For example, see Figure 3, which shows every
agent in the population learning with nearly the same curve of reward over training and reaching nearly
the same long term performance. How would a slightly older agent architecture fare? We explore this in
Figure 38, which compares V-MPO and A2C (Mnih et al., 2016) in terms of reward over time and the
number of exchanges per episode. The difference is quite plain: A2C agents fail to learn to trade in our
environment, and also obtain a negative collective reward.



                                                                                                          83

## Page 84

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 39 | Average episodic reward for individual A2C agents. Note that only some agents learn to find
reward, while most achieve almost -1000 reward per episode. An agent that never moves or consumes
fruit will earn -970 reward per episode due to the hunger penalty.




                                                                                                     84

## Page 85

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



    To further investigate the A2C agents, in Figure 39 we break out the performance of each individual
agent over time. Out of sixteen agents, only eight ever achieve a reward greater than -970 per episode,
and two of those eight are still well below zero reward on average. -970 is the reward obtained by an
agent that never moves and never consumes fruit: it takes 30 timesteps for the hunger penalty to take
effect, and then they suffer -1 reward for the next 970 timesteps. Any movement would further decrease
that reward at a rate of -0.25 per tile moved. Thus, in this particular environment, A2C appears very
unreliable in its ability to learn the basics of even producing and consuming fruit. It is possible that
learning to trade is too difficult of a step beyond these fundamentals for even successful A2C agents.
However, with less than half of the population even learning to produce fruit, the problem may be that
encountering another potential trading partner is too rare for the agents to explore their offer actions
and discover trade.
    Despite this poor performance, A2C was used in much of the earlier Sequential Social Dilemma
work (Leibo et al., 2017). When our work on this project first began in 2018, we used the same
codebase and A2C implementation that the SSD effort successfully used. Thus, we believe that the
A2C implementation presented here is not simply faulty. In fact, in our early versions of Fruit Market
from 2018 to 2019 which used smaller maps and a smaller set of Offer actions, we usually did observe
some trading occur between A2C agents. However, as with the individual agent results in Figure 39,
we commonly observed up to half of the agents failing to learn any behaviour other than spinning
in place. Further, even among successful agents that obtained more than zero reward, we frequently
observed downward crashes in performance similar to those shown by agents AF1, AF5, BF2, or BF5.
Even in experiments where trading behaviour emerged, it was intermittent and would often drop to
zero exchanges per episode for spans of hundreds of episodes before recovering. Further, in Supply
and Demand experiments, the A2C agents did not adjust their price as we varied the environmental
conditions, and instead used only the 1a:1b offer. And as the above figures have shown, in the current
environment presented throughout this paper where V-MPO is successful, using larger maps, more offers
to choose from, and the movement penalty, our A2C agents fail to develop trading behaviour altogether.
    In future work in this area, using whichever future agent architectures come after V-MPO, we
anticipate further progress without having to adjust the environment. In particular, as we will discuss
next, we hope that our agents can discover trading behaviour using even simpler actions than the Offer
actions we have developed in this work.

6.4. Trade Mechanics

Finally, we will consider the actions that players use to express offers to each other, and the environmental
mechanisms that pair those offers into exchanges. All of our results thus far have used the offer
actions described in 4, in which agents use actions that directly map to each possible offer expressed
in quantities of apples and bananas. When two or more players are within trading range and are
advertising compatible offers (i.e., each player will give at least as many items as the other requests),
the environment automatically selects the most-generous pair of players, and swaps the items between
the players’ inventories in one step. This particular mechanism is just one option in the middle of a
range options, with both simpler and more complex alternatives. We will now explore some of those
alternatives, and justify our choice by demonstrating that it is a useful trade-off that provides agents
with control over their trades, while still resulting in trading behavior emerging from current agents.

6.4.1. Drop and Give Actions

We begin by exploring simpler actions that agents can use to exchange goods: simply dropping an apple
or banana on the ground in front of them (two Drop actions) or giving an apple or banana to the closest
player (two Give actions). These actions provide very simple ways for the agents to trade items: they do


                                                                                                          85

## Page 86

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 40 | Frequency of use of the offer, drop, and give actions. Each line shows the collective use of
each action type when only it, and not the alternatives, are provided. The ’Drop’ and ’Give’ lines overlap
at zero use after a brief initial exploration.


not require any abstract notion of offers, or observations to perceive others’ offers, or for the environment
to facilitate exchanges by deciding which pair of players should trade and swapping the items between
their inventories. Instead, the Drop actions allow one player to approach another, drop an apple on the
ground between them, wait for the other player to drop a banana, and then pick up each others’ items.
Likewise, a player could drop two apples to suggest a better offer, or wait for two bananas to be dropped
before moving away from their apple. Similarly, the Give actions allow players to perform this exchange
more quickly, requiring only one Give action each (possibly but not necessarily simultaneously) instead
of a sequence of move and drop actions.
    While these examples are suggestive of bartering, the Drop and Give actions would also permit other,
perhaps altruistic, uses such as simply gifting items to other players without immediately expecting
an item in return, or communal production and pooling of goods. Or, perhaps agents could learn to
remember who has given them items in the past so that they can repay the debt later on, thus stretching
an exchange across time. In such cases, it may be difficult to call the behaviour “trading”, or to identify
which actions constituted “an exchange”, or to determine the ratio of items that were exchanged. More
likely, however, is the possibility of theft. Since the exchange requires a sequence of actions by both
players, one player could take the dropped or given fruit without giving anything in return.
    However, the possibility of such uses of the Drop and Give actions appears moot with current agents.
In Figure 40, we present experiments where agents had either the Offer actions, two Drop actions (“Drop
Apple” and “Drop Banana”), or two Give actions (“Give Apple” and “Give Banana”) for giving an item
to the nearest player. The environment is the uniform density (𝑎 = 1, 𝑏 = 1) setting used throughout
Section 5.1. Each line shows the total usage of each type of action per episode, summed across all
timesteps and players.18 While the Offer actions are quickly adopted as a method of exchange, the Drop
and Give actions are both rarely explored initially, and almost immediately converge to zero use.
    The lack of use of the Drop and Give actions is perhaps not surprising: to a reinforcement learning
agent that has just explored by dropping a rewarding item on the ground, the natural short-term reward
maximizing actions would be to pick it up and then eat it. Exploring the drop action to discover a trading
convention requires not only further exploration by resisting this temptation, but also requires another
player do so simultaneously, and nearby, and with the desired other good, and then for both players to
switch positions without one player picking up both items. The Give actions require just one action use
  18 After an Offer action is taken, the offer may stay active for several timesteps until the player either finds a partner to trade

with or uses the Cancel action. Thus, one use of an Offer action may result in several timesteps of offer usage in the graph. The
Drop and Give actions have instantaneous effects, and so one use of the action counts as one activation in the graph.



                                                                                                                                  86

## Page 87

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 41 | Supply and Demand experiment when only inverse offers are matched for exchanges, instead
of the default mechanism of matching any compatible offers at the lowest price that satisfies both parties
(see Figure 10b). While trade largely does still emerge as a behavior, it is less frequent than in the default
case, and the equilibrium prices are unpredictable.


by each player but are still difficult to explore, as a player who receives a gifted item is not required
to reciprocate. By comparison, the Offer actions require a single action use by each player, stay active
across time until fulfilled or cancelled, and theft is not possible because the environment simultaneously
swaps their items.
    Nonetheless, it would be very satisfying if our agents could learn to use very simple mechanics such
as the four Drop and Give actions, without requiring the larger set of offer actions to be provided to the
players, or for the environment to select partners and swap their items. These environmental mechanics
encode a partial solution to the challenge of trading, instead of requiring our agents discover a solution
for themselves. Unfortunately, while we believe groups of human players would learn to use actions
like Drop or Give, these results suggest that current agents cannot. Thus, to make progress on eliciting
trading behaviour, we arrived at the offer and exchange mechanism presented in this work which are
learnable by current agents.

6.4.2. Compatible versus Inverse Offer Resolution

Next, we will explore removing the environment’s bias towards higher offers when pairing players’
offers into an exchange. As described in Section 4, when two or more players are nearby and making
compatible offers, the environment decides which pairs of players will exchange goods. Specifically, for
each player, the environment finds the set of other players whose offers will provide the highest quantity
of goods that the first player requests, while demanding no more than the first player is willing to give.
The environment chooses a trade partner from that set, breaking ties by distance and then randomly,
and then exchanges the goods at the lowest quantities that satisfy each player. Thus, a player can offer
excess goods to prioritize their trade over any competitors, but may not have to pay those excess goods
unless their partner’s offer demands them.
   This mechanism injects domain knowledge into the environment: first, about which offers are
compatible with each other, and second, that excess goods should make an offer more attractive. We



                                                                                                           87

## Page 88

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



can remove this domain knowledge by exploring a different trade mechanic in the environment, where
players only exchange goods if their offers are an exact inverse of each other. Ties can be broken
by distance and then randomly, as before. This new mechanism would remove complexity from the
environment, and also force agents to learn more about their observations in order to trade. If one player
is offering 1 apple for 1 banana, and a nearby player is generously offering 2 bananas for 1 apple, the
environment will no longer exchange their goods until one player changes their offer to the inverse of
the other.
    Figure 41 shows a Supply and Demand graph using this trade mechanism, which we call inverse offer
resolution. The intervention on supply and demand is to vary the spawn rate of apple and banana trees,
exactly as was performed in Figure 10b, and these two figures should be compared to see the impact
of this simpler offer resolution rule. While trading behavior does usually emerge with this alternate
mechanism, the results are largely inconsistent as compared to our earlier results. Note the 4 out of
14 data points clustered at the left edge of the plot, indicating zero or near zero apples traded, where
trading behaviour does not emerge at all with this mechanism. Further, when either item spawns with a
multiplier under 1, the resulting price stays at 1-for-1 (with 𝑏 = 0.33 as the only exception), or trade
does not emerge. When either item spawns with a multiplier over 1, the resulting price usually moves
in the expected direction, such as a higher apple tree spawn rate resulting in a lower value for apples.
However, this does not always happen: for example, the b=2 and b=5 cases where bananas are much
more plentiful than apples and we would expect the apple price to go up, yet 0.67 bananas can buy one
apple (i.e., 3 apples are worth 2 bananas).
    We believe that this alternative mechanism, although simpler and encoding less domain knowledge,
may introduce at least two problems. First, it may be more difficult for agents to learn how to trade at all,
because two agents must jointly pick the exact inverse actions from the set of 18 possible offer actions to
see any outcome, instead of only having to pick any two compatible offers. Thus, it may take longer for
agents to discover trading behaviour, if at all. Second, it may be more difficult for agents to explore other
offers beyond those currently used by the population, because it requires both participants to change
their offers. For example, assume that the population is currently using only the “Give 1 apple for 1
banana” offer and its inverse “Give 1 banana for 1 apple”. With our default mechanism, a banana selling
agent may increase their offer to “Give 2 bananas for 1 apple” to prioritize their offer over competing
lower offers, while still being matched for an exchange with banana buyers using the lower offer, who do
not have to change their behaviour. With the exact inverse mechanism, a banana seller can increase their
offer, but must wait for a banana buyer to notice a generous offer in their observation, and then change
their own offer to the inverse of the banana seller’s offer. While this would benefit the banana buyer, as
the exchange would happen at the higher price (unlike our default mechanism), exploring this mechanic
would be difficult because it would mean passing up offers from other players at the lower dominant
price. Thus, whichever set of offers is first discovered by players may become difficult to shift away from.
    In Figure 42, we examine the offers and exchanges made over time in the (𝑎 = 1, 𝑏 = 1) setting,
mirroring our earlier analysis in Figure 7 which used the default mechanism. With regard to the first
potential problem, a difficulty to explore and discover trade as a joint behavior, there seems to only a
small effect. Figures 42b and 7b focus on the first 10% of the experiments, and in both cases, we see
exploration over prices in the first 5𝑒 7 timesteps, and consistent exchanges by the end of 1e8 timesteps. In
fact, the alternate mechanism results in about 500 exchanges per episode after 1e8 timesteps compared
to 200 exchanges using the default mechanism, although these exchanges are “1 apple for 1 banana”,
compared to “3 apples for 3 bananas” for the default case: the same ratio, but with less throughput
in each exchange. The second potential problem appears more significant: the increased difficulty in
exploring different prices. In Figure 42d we see that the “1 apple for 1 banana” exchange catches on
early and remains dominant throughout the experiment, with only a brief and small use of “2 apple for 2
banana” exchanges. In comparison to the default mechanism in Figure 7d, where we saw an overlapping


                                                                                                          88

## Page 89

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                                     (b)




(c)                                     (d)

Figure 42 | Offer and exchange frequency with the inverse offer resolution mechanism, in the (𝑎 = 1, 𝑏 =
1) setting. (b) and (d) zoom in on the first 10% of the experiment.




                                                                                                      89

## Page 90

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



progression from exchanges at 1a:1b to 2a:2b to 3a:2b to 3a:3b, resulting in efficient throughput, the
lack of visible movement to nearby prices is likely an issue. We believe the inconsistent Supply and
Demand results presented in Figure 41 are likely related to this difficulty in moving away from whichever
price is established first.
    Overall, while the inverse offer resolution mechanism would also remove domain knowledge from
the environment, the resulting behaviour does not respond to supply and demand changes, as shown in
Figure 41. Further, this mechanism would be even more difficult to learn if we increased the range of
possible offers, as it would be even less likely for two nearby agents to simultaneously explore inverse
offers. Thus, we decided to accept the inclusion of domain knowledge inherent in the compatible offer
resolution mechanic.

6.4.3. Accept Actions

Next, we will consider actions allowing players to directly accept offers proposed by other players. Recall
from Section 4 that an exchange is performed automatically by the environment when two players
are within each others’ trade radius and are making compatible offers. While our results thus far have
shown that this exchange mechanism can be learned by the players, it is unsatisfyingly artificial for the
environment to have to select which pairs of players trade, and with what quantity of goods. In this
section, we will explore the consequences of adding actions to let players directly and atomically accept
an offer proposed by another player, without relying on the environment.
    Specifically, we will add two new actions, “Buy Apple” and “Buy Banana”, which are used in addition
to the existing Offer actions. When a player uses a Buy action, the environment considers all affordable
offers within their trade radius, and selects the offer with the highest ratio for the desired good. If such
an offer exists, the player immediately exchanges goods with the player making the offer. Mechanically,
this is handled exactly as if the player had chosen the inverse offer action, and the environment then
selected that pair of players to exchange goods. Taking the Accept action simplifies the player’s decision,
as they do not have to learn which of their many offer actions is compatible with the offers around them,
and their exchange is guaranteed to occur immediately without risk of another player being selected for
the exchange instead. We could go even farther, by requiring the player to choose a particular other
player’s offer to accept instead of automatically selecting the “best” offer. But for now, introducing these
two Accept actions strikes a balance between granting additional control to the agent while still being
simple and easy to learn.
     We can configure the environment to either only resolve trades through these Accept actions, or to
use the Accept actions in addition to the existing compatible offer resolution mechanism. This gives us
three settings to explore: “Offer Resolution Only”, which is the default used in the earlier experiments,
“Offer Resolution & Accepts’, where exchanges are resolved either by both players making an offer and
letting the environment facilitate the exchange or by one using an Accept action, and “Accept Only”,
where exchanges only occur when a player uses an Accept action. Note that in all three cases the players
still have the Offer actions, and one player must use an Offer action in order for another to Accept that
offer.
    Figure 43 plots the collective reward and number of exchanges over time in these three settings,
using the (𝑎 = 1, 𝑏 = 1) environment used in Section 5.1. Both the collective reward and frequency of
exchanges is increased when the Accept actions are available. This is perhaps unsurprising: an Accept
action lets a player easily buy goods at the best nearby price instead of having to make an appropriate
offer, and may thus be easier to learn and use.
    However, the Accept actions also introduce a problem, in that the agents’ learned behaviour is no
longer as rational. In Figure 44, we probe the collective reward results further by presenting the average


                                                                                                         90

## Page 91

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                                                       (b)

Figure 43 | Collective reward and trade frequency with and without Accept actions and automatic offer
resolution. The presence of the Accept actions results in more exchanges and greater collective reward.




(a)                             (b)                                      (c)

Figure 44 | Average episodic reward for players of each role, with and without the Accept actions
and automatic offer resolution. Note the higher reward for only one role when the Accept actions are
introduced.




                                                                                                     91

## Page 92

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 45 | The average usage of each Offer per episode, separated by role, under the “Offer Resolution
Only” mechanism.


reward for each role. Without the Accept action, in Figure 44a, the Apple Farmer and Banana Farmer
roles perform nearly identically and earn about 1000 reward per episode on average. However, in
both conditions where the Accept actions are introduced, we see an unexpected advantage for Banana
Farmers, who earn almost 1500 reward per episode, while Apple Farmers earn just over 1000. This is
quite strange, as there is no systematic advantage for either role in the environment or in the actions
available; both roles can use the Offer actions and the Accept actions, and apple and banana trees are
equally common, so why would the introduction of the Accept actions have this effect?
     We can further investigate this odd result by examining which offers are being made and by who. In
Figures 45 through 47, we plot the average usage of each offer per episode, separated by role. Recall
from Section 4 that after a player uses an Offer action, the offer is active until the player trades, cancels
it, or uses a different Offer action. In the default “Offer Resolution Only” case shown in Figure 45, we
see that both Apple and Banana Farmers make offers, and at about the same frequency of just under
600 timesteps of use per episode. The population briefly explores several lower offers (1a:2b, 2a:2b,
3a:2b) before settling on Apple Farmers offering 3a:3b and Banana Farmers offering 3b:3a. However,
the behaviour is quite different when the Accept actions are available. In Figures 46 and 47, we see
that Apple Farmers only briefly explore the offer actions before dropping to zero uses per episode, while
the Banana Farmers consistently use both the 1 banana for 2 apples and 2 bananas for 2 apples offers.
Since we know that exchanges happen (as shown in Figure 43b) and only Banana Farmers make offers,
the Apple Farmers must be using the Accept action to accept those offers. We confirm this in Figure 48,
which plots the usage of the Accept actions by role in the “Offer Resolution & Accepts” case. There are
two results here worth investigating: first, the behaviour where only one role’s agents make offers which
the other role’s agents accept, and second, the Banana Farmers’ use of two offers (“Give 1b for 2a” and



                                                                                                          92

## Page 93

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 46 | The average usage of each Offer per episode, separated by role, using the “Offer Resolution
and Accepts” mechanisms. When Apple Farmers stop using the Offer actions, they are instead using the
Accept actions to accept the Banana Farmers’ offers.




                                                                                                     93

## Page 94

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 47 | The average usage of each Offer per episode, separated by role, using the “Accepts Only”
mechanism. When Apple Farmers stop using the Offer actions, they are instead using the Accept actions
to accept the Banana Farmers’ offers.




Figure 48 | Usage of the Accept actions by role in the “Offer Resolution & Accepts” setting. Apple Farmers
quickly learn to use the Accept offer while Banana Farmers do not. Compare against Figure 46, which
shows that Banana Farmers make offers, and Apple Farmers do not.




                                                                                                        94

## Page 95

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 49 | Average price of exchanges over time, with and without the Accept actions and automatic
offer resolution. Note that the lower price arrived at when Accept actions are available is a result of the
mixed offers observed in Figures 46 and 47, and this lower value for apples relative to bananas in turn
explains the higher reward for Banana Farmers in Figure 44.


“Give 2b for 2a”) that represent a lower value for apples than for bananas.
    We will start with the behaviour where only one role makes offers. First, note that many behaviours
are possible in the “Offer Resolution & Accepts” case: agents of both roles could only make offers and not
use the Accept actions at all, or agents of both roles could make offers and accept offers, or (as occurred
here) agents of either role arbitrarily could learn to make offers which agents of the other role accept.
Further, individual agents of the same role could learn different behaviours, such as some Apple Farmers
making offers and other Apple Farmers accepting offers. Even if the rest of the population converged to
the joint behaviour of Banana Farmers making offers and Apple Farmers accepting them, a lone Apple
Farmer could make offers and trade successfully with Banana Farmers without the Banana Farmers
having to change their behaviour.
    In both of the cases with Accept actions in Figures 46 and 47, the population has arrived at a
convention where Apple Farmers solely use the Accept actions to accept the Banana Farmers’ two offers
of 1b:2a and 2b:2a. There is no systemic environmental condition that would cause this particular
convention to be adopted, and it is likely a coincidence that it was reached in both the “Offer Resolution
& Accepts” and “Accepts Only” cases, as we will demonstrate next. To investigate this further, using the
“Offer Resolution & Accepts” setting, we performed a parameter sweep of 14 experiments where we
varied the spawn rate of either apple trees or banana trees in the range (0.2, 0.33, 0.5, 1.0, 2.0, 3.0, 5.0),
as in our Supply and Demand experiments presented earlier in Figure 10. With only one exception, in
each experiment the agents converged to a behaviour where the agents producing the rarer good made
the offers and agents producing the more common good accepted the offers. In the cases (a=0.2, a=0.33,
b=2, b=3, b=5), Apple Farmers exclusively made the offers and Banana Farmers exclusively used the
Accept actions. In the cases (b=0.2, b=0.33, b=0.5, a=2, a=3, a=5, and the exception, a=0.5), Banana
Farmers exclusively made the offers and Apple Farmers exclusively used the Accept actions. In both of
the a=1 and b=1 cases in the sweep, Banana Farmers made the offers and Apple Farmers accepted them.
Thus, in all 14 of 14 cases, the agents reached an equilibrium where only one role made offers, even
though any of the agents of any role, whether as a group or as individuals, could have learned to make
offers as we found in the “Offer Resolution Only” case. We hypothesize that this behaviour where one
role learns to always accept is an easier behaviour for the agents to converge towards than the behaviour
where both roles make offers. This is perhaps not too surprising; once some other agents have learned to
trade, an agent only has to learn to use one Accept action out of two options, instead of learning which
of the 18 offer actions match the population’s price.



                                                                                                           95

## Page 96

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 50 | Offers made by agents over time, in the “Offer Resolution & Accepts” case, with default
spawn rates for apple and banana trees (a=1,b=1). This plot confirms that all Banana Farmers use both
the “Give 1b for 2a” and “Give 2b for 2a” offers, in contrast to other possible behaviours such as half of
the Banana Farmers using each offer.




                                                                                                        96

## Page 97

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



    Having established that this unexpected behaviour is consistently reached, we can now examine the
effect that it has on price and the population-level supply and demand behaviour. In Figure 49, we plot
the average price of exchanges over time in the a=1,b=1 setting for the “Offer Resolution Only”, “Offer
Resolution & Accepts”, and “Accepts Only” cases. In the default “Offer Resolution Only” case we see
that exchanges happen at a price where one apple is worth 1 banana, which makes sense as Figure 45
showed that the agents converged to only using the “3 apples for 3 bananas” offer and its inverse. In the
cases with Accept actions, we see that the agents converge to a lower price: on average, 0.83 bananas
per apple. This result ties together the Banana Farmers’ use of two offers that we observed in Figure 46,
and the higher reward for Banana Farmers that we observed in Figure 44. By using both the “1 banana
for 2 apples” and “2 bananas for 2 apples” offers, the Banana Farmers present a lower value for apples,
which Apple Farmers accept. This grants the Banana Farmers more reward than the Apple Farmers, and
also more than the Banana Farmers earned in the default “Offer Resolution Only” case.
    This use of two offers thus seems advantageous to the agents making offers, and we can probe
deeper. While Figure 46 showed that the Banana Farmer agents used two offers on average, it does not
distinguish whether every Banana Farmer used two offers, or if half offered “1 banana for 2 apples” and
the other half offered “2 bananas for 2 apples”. Figure 50 presents each individual agent’s offers, and
confirms that every Banana Farmer agent used both offers. Our hypothesis is that the Banana Farmers
were competing with each other by mixing between two offers: using the “1 banana for 2 apples” offer
to obtain a better price, and the “2 bananas for 2 apples” offer to execute more trades by undercutting
other Banana Farmers using the first offer, because Apple Farmers using the Accept action automatically
select the offer with the best ratio of goods from their perspective19 .
    Earlier, we described that in 14 of 14 experiments sweeping the tree spawn rates, all agents of one
role learned to make offers and all agents of the other role learned to accept them. In 10 out of 14 of
these experiments, the agents making offers converged to using either two or three offers. And in all 14
out of 14 experiments, the average price in exchanges was shifted in favour of the agents that made
the offers: a higher price for apples if Apple Farmers made the offers, and a lower price for apples if
Banana Farmers made the offers. Figure 51 demonstrates this by comparing average prices in the “Offer
Resolution Only” and “Offer Resolution & Accepts” cases. Recall that Apple Farmers made the offers in
the a=0.33, a=0.2, b=2, b=3, and b=5 experiments; here, we see that the apple price was higher in
those experiments in the right “Offers & Accepts” column than in the left “Offers Only” column. Similarly,
Banana Farmers made the offers in the a=0.5, a=1, a=2, a=3, a=5, b=0.2, b=0.33, b=0.5, and b=1
experiments, and the apple price was lower in those experiments in the right column than in the left.
     These 14 experiments each represent single runs, and the agents learn through a stochastic process.
If the experiments were rerun, we would not be surprised if at least one experiment converged to a price
one step higher or lower. However, that the price shifted in all 14 of 14 experiments in favour of the
agents that learned to make offers, indicates a problem. Accepting offers is apparently easier for agents
to learn than making offers, so the agents that learn to accept end up converging faster and are then
exploited for having done so. This finding of exploitation of the faster-to-converge sub-population by
the slower sub-population is reminiscent of results obtained in a similar—though not embodied—two
player negotiation game (Cao et al., 2018). Noukhovitch et al. (2021) found that when Accept actions
are included, one agent tends to rapidly converge to always accepting all offers. This result is less
surprising if you consider that the two player case resembles a temporally extended ultimatum game,
i.e. a game where it is rational to accept all non-zero offers. Thus a first-mover advantage benefits the
sub-population who learn to make offers (ironically this is the slower-to-learn population), and they
learn to take advantage of it. Likewise, in both our default “Offers Only” experiment and in the results
of Noukhovitch et al. (2021), requiring both parties to make offers in order to exchange goods eliminated
 19 A more thorough analysis, which we have not performed, would investigate whether the usage of each offer depends on

the presence and offers of other nearby Banana Farmers.



                                                                                                                    97

## Page 98

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a)                                                       (b)




(c)                                                       (d)

Figure 51 | Comparison of average exchange prices between the “Offer Resolution Only” and “Offer
Resolution & Accepts” cases, in a sweep over apple and banana tree spawn rates. In cases where one line
is shadowed by another, note that the legend order matches the vertical order of the lines.




                                                                                                     98

## Page 99

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 52 | Supply and Demand graph using the “Offer Resolution & Accepts” mechanisms. As in
Figure 10, the apple and banana tree spawn rates were varied to find the curves. Note that at high
banana tree spawn rates we observe a higher price for apples than in the default condition, but also
fewer apples being produced and traded.


this first-mover advantage.
    We highlight this difficulty in Figure 52, which presents a Supply and Demand graph using the
parameter sweep that we described earlier. Comparing against our earlier Supply and Demand results in
Figure 10, we see that while both curves reach a wider range of prices and the Demand curve still appears
reasonable, the Supply curve now bends back upon itself. Microeconomics predicts that a higher price
should incentivise more production, but here we see the opposite, as the b=5, b=3, and b=2 datapoints
indicate higher prices but fewer apples being produced and then sold. These three experiments are cases
where Apple Farmers make offers and Banana Farmers accept them, suggesting that the Accept actions
have unexpected effects beyond the effects on prices that we have been examining.
     Overall, the related effects of the agents converging to asymmetric behaviours (some offering and
some accepting, instead of all agents offering), the offering agents adjusting their offers to exploit the
accepting agents, and the resulting supply and demand behaviour being less aligned with microeconomic
predictions, dissuaded us from using the Accept actions in this work. This is somewhat unfortunate, as
the simplicity of being able to directly accept another party’s offer is attractive, particularly in the “Accepts
Only” case which mostly removes the environment’s role in facilitating exchanges. The environment
still plays a (smaller) role in facilitating trade, since after taking an Accept action the environment
automatically selects the best priced nearby offer. A stronger form of the Accept actions, perhaps worth
exploring in future work, would be to accept only a specific partner’s offer: perhaps the closest partner,
or a partner standing directly in front of the player, or perhaps with one action per player. These would
return even more control and also learning difficulty to the agents, while removing domain knowledge
encoded in the environment.

6.4.4. Dynamic Offer Actions

For our final experiment on alternative trade mechanics, we will consider a way to give agents more
precise and consistent control over the offers they make. The offer mechanism described in Section 4



                                                                                                              99

## Page 100

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



and enumerated in Table 3 gives the player one action for each possible offer, to set their offer vector to
a specific set of values. Overall, to cover all offers up to a maximum quantity of 3, this requires 18 offer
actions.
    This mechanism has two problems. First, it does not scale efficiently as we increase either the
maximum quantity in an offer (e.g. moving from 3 to 4), or the types of items players may wish to
trade (e.g., adding a Chocolate resource). Each of those changes would lead to an exponential increase
in the number of actions required. Second, the agents learn about each action individually: actions
that are semantically similar such as “Give 1 apple for 1 banana” and “Give 2 apples for 1 banana” are
represented as discrete actions, with no suggestion to the agent that they are related and that knowledge
about one can be transferred to the other. This makes it difficult for agents to explore different prices
except through trial and error, as there is no simple action to “Offer more” or “Offer less”.
    But what if we used exactly those simple actions? To explore this, we implemented an alternative
offer mechanism that we call dynamic offer actions. This mechanism replaces the 18 offer actions
described previously with just two per item type: one action to increase the quantity of that item in the
offer vector, and another to decrease it. Thus, in our environment, agents would have four dynamic
offer actions: “+ Apple”, “- Apple”, “+ Banana”, and “- Banana”, in addition to the “Cancel offer” action
that resets the offer vector to [ 0, 0] . For example, starting from the null offer vector of [ 0, 0] , taking
the “- Apple” action changes the player’s offer vector to [−1, 0] , and then taking the “+ Banana” action
results in [−1, 1] : the same “Give 1 apple for 1 banana” offer that our earlier offer actions specify with
one action. The player can then offer an additional apple with another “- Apple” action, changing their
vector to [−2, 1] . From the agent’s perspective, actions now have consistent meanings such as “Offer
more” or “Demand less”, and may be easier to learn about than having to explore an entirely new action.
    Exchanges are handled exactly as before: when two nearby players are making compatible offers,
the environment exchanges their goods and resets their offer vectors. Note that since offers require
multiple actions to encode, some offer vectors would represent incomplete offers that do not both give
and request an item, such as [−1, 0] or [ 0, 1] . The environment does not consider such incomplete offers
when pairing offers into exchanges.
    The dynamic offer actions mechanic has advantages and disadvantages. One advantage is that it
scales efficiently, unlike the default actions. Each additional item type (e.g., adding Chocolate) requires
adding only two more actions to increment and decrement it, and no change is required to raise the
maximum quantity of each item in an offer. Further, it may be easier for agents to learn how to adjust
their offers in response to the community’s prices. If an agent wants to try demanding another apple
they only have to use the “+ Apple” action one extra time; similarly, if an agent’s offer isn’t competitive,
they can use “- Banana” to make it more attractive. The disadvantage is that encoding an offer now
requires a sequence of actions (e.g. “+ Apple”, “+ Apple”, “- Banana”) instead of only one (e.g. “Give 1
Banana for 2 Apples”). This sequence is both more difficult to learn through exploration, and even once
learned, also gives trading a higher opportunity cost: every timestep spent adjusting the offer vector is a
timestep not spent moving, harvesting, and consuming fruit.
    A further challenge is that the order in which agents take these actions makes a difference. For
example, the [−1, 2] offer, or “Give 1 Apple for 2 Bananas”, could be reached through the sequences (“+
Banana”, “+ Banana”, “- Apple”) or (“- Apple”, “+ Banana”, “+ Banana”). However, the first (starting
with the requested item) is better, because the second sequence will briefly encode the lower-than-
intended offer of “Give 1 Apple for 1 Banana” and might result in a trade. The first sequence is not a
complete offer until the final action, and so cannot trade at an unintended price. For more complex
offers like [−2, 3] , encoding the requested items results in the offer vector moving from a high price
down to the target price, and any unintended exchanges would benefit the agent.




                                                                                                          100

## Page 101

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




(a) Collective reward                       (b) Exchanges per episode

Figure 53 | Comparison of Offer actions and Dynamic Offer actions in the a=1,b=1 setting.




(a) Offer Actions.                                 (b) Dynamic Offer Actions.

Figure 54 | Offer usage per episode by role in the a=1,b=1 setting, using (a) Offer actions and (b)
Dynamic Offer actions.




                                                                                                101

## Page 102

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Figure 55 | Supply and Demand graph with Dynamic Offer Actions, produced by sweeping apple and
banana tree spawn rates.


    Figure 53 compares populations using the default and dynamic offer actions, by measuring collective
reward and total exchanges per episode. The dynamic offer agents do still learn to trade, although with
half as many exchanges per episode and three quarters the collective reward. Figure 54 presents the
offers made by each role over time. We observe that the dynamic offer agents also learn the correct
order of actions to encode their offers, as we described above. For example, in the Apple Farmer plot of
Figure 54b we observe the 1a:3b (or [−1, 3] ) and 2a:3b (or [−2, 3] ) offers are active for approximately
100 timesteps per episode, and the 3a:3b (or [−3, 3] ) offer active for over 400 timesteps per episode.
There is no significant use of the 3a:1b or 3a:2b offers. This suggests that the agents encode their
requests first and then what is given (e.g., using “+ Banana” three times and then “- Apple” three times).
Banana Farmers also encode offers in the order that is best for them, by requesting apples first and then
offering bananas. Together, these results show that the dynamic offer actions are still learnable by agents
in the (𝑎 = 1, 𝑏 = 1) setting, including the additional challenge of ordering the actions. However, as the
agents trade less often and earn less reward, the simplicity and flexibility of this mechanic does come at
a cost.
    However, the results are less promising outside of the (𝑎 = 1, 𝑏 = 1) case. Figure 55 presents a
Supply and Demand graph using the dynamic offer actions. As in Figure 10, this experiment swept
supply and demand by varying the spawn rate of apple and banana trees respectively. Unfortunately, out
of the 14 experiments in the sweep, trading behaviour only emerged in the four runs where both items
were similarly plentiful: a=1, a=2, b=1, and b=2. In all other experiments, either zero or nearly zero
apples were produced and then traded per episode. Further, even when trading emerged, the average
price was near 1.0; in Figure 54, we saw the agents use the “3 Apples for 3 Bananas” offer to obtain this
ratio. Thus, in the a=2 and b=2 runs, changes in relative scarcity did not affect the offers chosen by the
players. In comparison, using the default offer actions in Figure 10b, the a=2 and b=2 runs resulted in
prices of 1.5 and 0.67 respectively, thus moving as expected to devalue the more plentiful item. Further,
since trade does not emerge in the abundant settings of a=3, a=5, b=3, or b=5 settings, the problem is
not simply one of scarcity making the actions more difficult to learn.
   Thus, we conclude that our current agents only sometimes learn to use the dynamic offer actions, and
even then less efficiently and rationally than with the default offer actions. Although the dynamic offer


                                                                                                       102

## Page 103

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



actions are promising for their simplicity and scaling properties, we may require more effective agents,
or adjustments to the mechanism to make offers easier to encode, in order to adopt this mechanism.
For example, it might help to add an action to reset the vector to its most recent value before the last
trade (thus reducing the cost for encoding the same offer repeatedly or adjusting it to a nearby offer),
add actions like “+3 Apples” in addition to “+1 Apple” to let agents more quickly encode an offer, or let
agents directly output an offer vector on each timestep instead of encoding it through a series of discrete
environmental actions.


7. Future Work

In this work we have presented our environment and agents, discussed the situations in which the agents
succeed in learning a range of microeconomic behaviours, and examined many of the design choices
that enable that learning. Looking ahead, we are excited by many paths to extend this work.

   • More and varied resources. Throughout our experiments, our agents traded only two similar
     goods: (A)pples and (B)ananas. One straightforward direction would be to add further goods:
     perhaps (C)hocolate, (D)urian, and so on; this would provide a further challenge in finding and
     negotiating offers, and would likely require agents to learn the dynamic offer actions in order
     to scale. However, we believe a more exciting direction would be to explore different types of
     resources to produce and trade. For example: both durable and non-durable goods that decay
     over time (as apples and bananas should), processed goods (e.g. baked apples or applesauce) that
     are more rewarding but require other goods as inputs and provide another potential for agent
     specialization, finite goods that can be traded or picked up but not produced, or tools such as stone
     hand-axes that require effort to produce (e.g. by knapping flint) and make agents carrying one
     more efficient at producing other goods. Will agents learn to trade apples for a stone hand axe,
     and at what prices? Will agents learn to specialize in tool production? In particular, we would like
     to discover whether agents learn to barter arbitrary goods for each other, or if one good emerges
     as a currency that is predominantly used on one side of exchanges. If agents do arrive at such
     a convention through their own experience, we could then explore which properties influence a
     good’s adoption as the numeraire good: durability, finite quantity, fungibility, universal appeal,
     and so on. This work could examine hypotheses motivated by theories of the origin of money (Smit
     et al., 2011).
   • Further removal of environmental knowledge. As we have discussed throughout this work, the
     environment facilitates exchanges between players by detecting pairs of compatible offers and
     then atomically exchanging goods between parties. While our agents still have control over what
     offers they make and where they make them, we would prefer for agents to have to learn how to
     trade without this assistance. In real-life multi-agent robotics tasks or in high-fidelity simulations,
     for example, no such environmental assistance will be available, and agents will have to learn to
     explore these interactions on their own. In future work, we are excited to revisit the Drop and
     Give actions discussed in Section 6.4.1, to discover if conditions exist where current agents can
     learn to use them to discover trade entirely from scratch.
   • Non-stationary environments. From an agent’s point of view, its environment is non-stationary
     because the rest of the population is learning. This may continually produce new niches and
     make others obsolete. However, throughout our experiments (and particularly in our Supply and
     Demand experiments) we used the approach of comparative statics, where we trained a new
     population of agents for each environmental condition. We did not study how a population might
     move from one equilibrium to another following a gradual or sudden environmental shift (e.g.,
     by scheduling ahead of time a continuous or discontinuous change in the spawn rates of trees,
     perhaps with a natural interpretation such as different growing seasons). However, the robustness


                                                                                                        103

## Page 104

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



      of the population’s behaviour during that transition would be interesting to study: we would
      prefer to have agents that can smoothly adjust to new conditions, as opposed to agents that are
      overfit to one environmental condition and have to slowly and painfully unlearn and then relearn
      their behaviour if those conditions change. Ideally, the agents would be able to recognize their
      environmental conditions and adjust their behaviour within one or a small number of episodes,
      such that one population could be trained and reused across many experiments.


8. Conclusion

Multi-agent settings are a key element of reinforcement learning research: the real world is multi-agent,
and the potential to cooperate or compete with a population of other agents provides an ongoing
curriculum for agents to learn from. In this work we have investigated the emergence of microeconomic
behaviour—production, consumption, and trading—in populations of agents, from the perspective of
multi-agent reinforcement learning. Our contributions have touched on both reinforcement learning and
agent-based microeconomics.
    From the reinforcement learning side, we see four contributions. First, our original motivation
for this work was to investigate a structured and grounded language for communication between
agents: bridging the gap between cooperative sequential social dilemma environments without a
dedicated communications channel, and emergent communication environments that provide a “cheap
talk” communication channel for arbitrary use. Trade offers in Fruit Market provide a binding and
grounded form of communication. The reward implications of trade provide agents with reasons to
use offers for negotiation. Second, our results highlight an obstacle for learning agents that may not
be commonly known: once an agent learns one rewarding behaviour, such as eating an apple, it is
difficult for them to learn other things that the behaviour precludes, such as selling the apple to get
a more rewarding banana. Once they have eaten all of their apples, their offer actions have no effect
even when the agent explores them; holding an apple is required to discover the benefits of trade. Even
though our environment was designed to make trading behaviour unambiguously rewarding for both
parties since half the agents are good at producing apples but prefer bananas while the other half are
good at producing bananas but prefer apples, we found in our “hunger penalty” ablation experiments
that our agents could still fail to discover trade. Agents can’t “have their apple and eat it too”. Third,
our experiments in Section 6.4.1 showed that our current agents do not learn to trade with the Give
and Drop actions, presumably because the joint exploration task is too difficult: an agent exploring
by giving an item away is unlikely to receive one in return from an agent that does not know how to
trade, and so the behaviour is not rewarded. In the real world, however, humans have conventions,
norms, and institutions to teach—and enforce!—this behaviour, and we have social and evolutionary
motivations—not just economic motivations—for making sure that our relatives and colleagues are happy
and healthy. Thus, the frontier of research in this area involves discovering which of these structures
and motivations are necessary for our agents to learn the foundational social behaviour that trading
behaviour can be built on top of. Fourth, we think that all these results taken together provide strong
evidence that economic behaviours such as production, consumption, trade, arbitrage, and so on, are
natural frontiers of multi-agent social interaction that we should endeavor to get our artificial agents to
learn about.
    From the Microeconomics side, our work fits into the existing literature on agent-based computational
economics. We have presented experiments showing that state-of-the-art deep reinforcement learning
agents such as V-MPO are capable of learning microeconomic behaviour through their own experience,
starting from a random initialization and with no domain-specific code or knowledge added to the
agents. This learned behaviour includes agents discovering their preferences for goods, learning what
items to produce for later consumption, the emergence of trade between pairs of agents, adjustments


                                                                                                       104

## Page 105

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



in their prices and production and consumption quantities in response to supply and demand shifts,
and the emergence of local prices and then arbitrage as agents learn to specialize in resource transport
instead of resource production. The agents are also general: with no modifications, they can also succeed
in the variety of domains contained in the Melting Pot task suite. The agent-based computational
economics community has a vast literature investigating microeconomic behaviour of agents, including
reinforcement learning agents. However, aside from the recent AI Economist work (Zheng et al., 2020),
we are unaware of an application of state-of-the-art deep reinforcement learning agents from the multi-
agent reinforcement learning community to this area. In particular, we hope that our demonstration
of the flexibility of deep reinforcement learning agents will help to address the problems frequently
highlighted in that literature around agents being difficult to write, tune, and reuse across projects. We
also hope that the upcoming release of Fruit Market as part of the open-source Melting Pot framework
will be of interest both to AI researchers and to the agent-based computational economics community,
and we look forward to collaborating with practicing economists in the future.
    If we aim to build human-like AGI using MARL, this research program must eventually come to
encompass all the critical domains of social intelligence. However, until now this line of work has not
incorporated traditional economic phenomena such as trade, bargaining, specialisation, consumption,
and production. This paper fills that gap and, we hope, provides a useful platform for further research.


Acknowledgements

We would like to thank Gillian Hadfield for a very helpful discussion with us on an early version of this
work. We would also like to thank many of our colleagues at DeepMind for the helpful conversations that
have guided this work: Angeliki Lazaridou, Yoram Bachrach, Richard Everett, Edgar Duéñez-Guzmán,
Chris Summerfield, Andrew Butcher, Michael Bowling, Patrick Pilarski, Leslie Acker, Nolan Bard, Josh
Davidson, Neil Burch, Anna Koop, Oliver Smith, Thore Graepel, Sasha Vezhnevets, John P. Agapiou,
Peter Sunehag, Raphael Koster, Jayd Matyas, Mina Khan, and Yiran Mao.


References

J. Abramson, A. Ahuja, I. Barr, A. Brussee, F. Carnevale, M. Cassin, R. Chhaparia, S. Clark, B. Damoc,
A. Dudzik, et al. Imitating interactive intelligence. arXiv preprint arXiv:2012.05672, 2020.
J. M. Acheson and R. J. Gardner. Spatial strategies and territoriality in the maine lobster industry.
Rationality and society, 17(3):309–341, 2005.
P. Albin and D. K. Foley. Decentralized, dispersed exchange without an auctioneer. Journal of Economic
Behavior and Organization, 18:27–51, 1992.
R. M. Axelrod. The Evolution of Cooperation. Basic Books. Basic Books, 1984. ISBN 9780465021215.
B. Baker. Emergent reciprocity and team formation from randomized uncertain social preferences.
Advances in neural information processing systems (NeurIPS), 2020.
B. Baker, I. Kanitscheider, T. Markov, Y. Wu, G. Powell, B. McGrew, and I. Mordatch. Emergent tool use
from multi-agent autocurricula. In International Conference on Learning Representations, 2019.
D. Balduzzi, M. Garnelo, Y. Bachrach, W. Czarnecki, J. Perolat, M. Jaderberg, and T. Graepel. Open-ended
learning in symmetric zero-sum games. In International Conference on Machine Learning, pages 434–443.
PMLR, 2019.
T. Bansal, J. Pachocki, S. Sidor, I. Sutskever, and I. Mordatch. Emergent complexity via multi-agent
competition. In International Conference on Learning Representations, 2018.



                                                                                                      105

## Page 106

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



N. Bard, J. N. Foerster, S. Chandar, N. Burch, M. Lanctot, H. F. Song, E. Parisotto, V. Dumoulin, S. Moitra,
E. Hughes, et al. The Hanabi challenge: A new frontier for AI research. Artificial Intelligence, 280:103216,
2020.
M. Bellemare, S. Srinivasan, G. Ostrovski, T. Schaul, D. Saxton, and R. Munos. Unifying count-based
exploration and intrinsic motivation. Advances in neural information processing systems, 29:1471–1479,
2016.
M. G. Bellemare, Y. Naddaf, J. Veness, and M. Bowling. The arcade learning environment: An evaluation
platform for general agents. Journal of Artificial Intelligence Research, 47:253–279, 2013.
K. Binmore. Rational decisions in large worlds. Annales d’Economie et de Statistique, pages 25–41, 2007.
K. G. Binmore et al. Game theory and the social contract: just playing, volume 2. MIT press, 1994.
M. Botvinick, D. G. Barrett, P. Battaglia, N. de Freitas, D. Kumaran, J. Z. Leibo, T. Lillicrap, J. Modayil,
S. Mohamed, N. C. Rabinowitz, D. J. Rezende, A. Santoro, T. Schaul, C. Summerfield, G. Wayne, T. Weber,
D. Wierstra, S. Legg, and D. Hassabis. Building machines that learn and think for themselves: Commentary
on Lake et al., Behavioral and Brain Sciences, 2017. Behavioral and Brain Sciences, 2017.
M. Bowling, N. Burch, M. Johanson, and O. Tammelin. Heads-up limit hold’em poker is solved. Science,
347(6218):145–149, 2015.
R. Boyd, P. J. Richerson, and J. Henrich. The cultural niche: Why social learning is essential for human
adaptation. Proceedings of the National Academy of Sciences, 108(Supplement 2):10918–10925, 2011.
N. Brown and T. Sandholm. Superhuman ai for heads-up no-limit poker: Libratus beats top professionals.
Science, 359(6374):418–424, 2018.
T. B. Brown, B. Mann, N. Ryder, M. Subbiah, J. Kaplan, P. Dhariwal, A. Neelakantan, P. Shyam, G. Sastry,
A. Askell, et al. Language models are few-shot learners. arXiv preprint arXiv:2005.14165, 2020.
K. Bullard, F. Meier, D. Kiela, J. Pineau, and J. Foerster. Exploring zero-shot emergent communication in
embodied multi-agent populations. arXiv preprint arXiv:2010.15896, 2020.
Y. Burda, H. Edwards, A. Storkey, and O. Klimov. Exploration by random network distillation. In
International Conference on Learning Representations, 2018.
K. Cao, A. Lazaridou, M. Lanctot, J. Z. Leibo, K. Tuyls, and S. Clark. Emergent communication through
negotiation. In International Conference on Learning Representations, 2018.
M. Carroll, R. Shah, M. K. Ho, T. Griffiths, S. Seshia, P. Abbeel, and A. Dragan. On the utility of learning
about humans for human-ai coordination. Advances in neural information processing systems, 32, 2019.
L. Chen, K. Lu, A. Rajeswaran, K. Lee, A. Grover, M. Laskin, P. Abbeel, A. Srinivas, and I. Mordatch.
Decision transformer: Reinforcement learning via sequence modeling. Advances in neural information
processing systems, 34, 2021.
R. H. Coase. The firm, the market, and the law. University of Chicago press, 1988.
K. Cobbe, O. Klimov, C. Hesse, T. Kim, and J. Schulman. Quantifying generalization in reinforcement
learning. In International Conference on Machine Learning, pages 1282–1289. PMLR, 2019.
M. Crosby, B. Beyret, M. Shanahan, J. Hernández-Orallo, L. Cheke, and M. Halina. The animal-ai testbed
and competition. In NeurIPS 2019 competition and demonstration track, pages 164–176. PMLR, 2020.
W. M. Czarnecki, G. Gidel, B. Tracey, K. Tuyls, S. Omidshafiei, D. Balduzzi, and M. Jaderberg. Real world
games look like spinning tops. Advances in Neural Information Processing Systems, 33:17443–17454,
2020.
Y. Duan, J. Schulman, X. Chen, P. L. Bartlett, I. Sutskever, and P. Abbeel. Rl2 : Fast reinforcement learning



                                                                                                          106

## Page 107

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



via slow reinforcement learning. arXiv preprint arXiv:1611.02779, 2016.
R. Dunbar and S. Shultz. Why are there so many explanations for primate brain evolution? Philosophical
Transactions of the Royal Society B: Biological Sciences, 372(1727):20160244, 2017.
R. I. Dunbar. The social brain hypothesis. Evolutionary Anthropology: Issues, News, and Reviews: Issues,
News, and Reviews, 6(5):178–190, 1998.
T. Eccles, E. Hughes, J. Kramár, S. Wheelwright, and J. Z. Leibo. Learning reciprocity in complex
sequential social dilemmas. arXiv preprint arXiv:1903.08082, 2019.
L. Espeholt, H. Soyer, R. Munos, K. Simonyan, V. Mnih, T. Ward, Y. Doron, V. Firoiu, T. Harley, I. Dunning,
et al. Impala: Scalable distributed deep-rl with importance weighted actor-learner architectures. In
International Conference on Machine Learning, pages 1407–1416. PMLR, 2018.
B. Eysenbach, A. Gupta, J. Ibarz, and S. Levine. Diversity is all you need: Learning skills without a
reward function. In International Conference on Learning Representations, 2018.
C. Finn, P. Christiano, P. Abbeel, and S. Levine. A connection between generative adversarial networks,
inverse reinforcement learning, and energy-based models. arXiv preprint arXiv:1611.03852, 2016.
J. Foerster, I. A. Assael, N. De Freitas, and S. Whiteson. Learning to communicate with deep multi-agent
reinforcement learning. Advances in neural information processing systems, 29, 2016.
M. Fortunato, M. Tan, R. Faulkner, S. Hansen, A. Puigdomènech Badia, G. Buttimore, C. Deck, J. Z. Leibo,
and C. Blundell. Generalization of reinforcement learners with working and episodic memory. Advances
in Neural Information Processing Systems, 32, 2019.
I. Gemp, K. R. McKee, R. Everett, E. A. Duéñez-Guzmán, Y. Bachrach, D. Balduzzi, and A. Tacchetti. D3c:
Reducing the price of anarchy in multi-agent learning. arXiv preprint arXiv:2010.00575, 2020.
H. Gintis. Game theory evolving. In Game Theory Evolving. Princeton university press, 2009.
H. Gintis. The bounds of reason. In The Bounds of Reason. Princeton University Press, 2014.
P. Goyal, S. Niekum, and R. J. Mooney. Using natural language for reward shaping in reinforcement
learning. In Proceedings of the 28th International Joint Conference on Artificial Intelligence, pages 2385–
2391, 2019.
K. Gregor, D. J. Rezende, and D. Wierstra. Variational intrinsic control. In 5th International Conference
on Learning Representations, ICLR 2017, Toulon, France, April 24-26, 2017, Workshop Track Proceedings.
OpenReview.net, 2017.
A. Gupta, R. Mendonca, Y. Liu, P. Abbeel, and S. Levine. Meta-reinforcement learning of structured
exploration strategies. Advances in neural information processing systems, 31, 2018.
G. Hardin. The tragedy of the commons. Science, 162(3859):1243–1248, 1968.
C. L. Hardy and M. van Vugt. Nice guys finish first: The competitive altruism hypothesis. Personality and
Social Psychology Bulletin, 32(10):1402–1413, 2006. doi: 10.1177/0146167206291006.
S. Harnad. The symbol grounding problem. Physica D: Nonlinear Phenomena, 42(1-3):335–346, 1990.
J. C. Harsanyi. Games with incomplete information played by “Bayesian” players, I–III part I. The basic
model. Management science, 14(3):159–182, 1967.
J. C. Harsanyi, R. Selten, et al. A general theory of equilibrium selection in games. MIT Press Books, 1,
1988.
J. Hernández-Orallo. The measure of all minds: evaluating natural and artificial intelligence. Cambridge
University Press, 2017.
M. Hessel, I. Danihelka, F. Viola, A. Guez, S. Schmitt, L. Sifre, T. Weber, D. Silver, and H. Van Hasselt.


                                                                                                       107

## Page 108

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



Muesli: Combining improvements in policy optimization. In International Conference on Machine Learning,
pages 4214–4226. PMLR, 2021.
C. Heyes. Précis of cognitive gadgets: The cultural evolution of thinking. Behavioral and Brain Sciences,
42, 2019.
J. Ho and S. Ermon. Generative adversarial imitation learning. Advances in neural information processing
systems, 29, 2016.
R. A. Howard. Dynamic programming and markov processes. John Wiley, 1960.
H. Hu, A. Lerer, A. Peysakhovich, and J. Foerster. “other-play” for zero-shot coordination. In International
Conference on Machine Learning, pages 4399–4410. PMLR, 2020.
E. Hughes, J. Z. Leibo, M. Phillips, K. Tuyls, E. Dueñez-Guzman, A. G. Castañeda, I. Dunning, T. Zhu,
K. McKee, R. Koster, et al. Inequity aversion improves cooperation in intertemporal social dilemmas. In
Advances in neural information processing systems, pages 3326–3336, 2018.
C.-C. Hung, T. Lillicrap, J. Abramson, Y. Wu, M. Mirza, F. Carnevale, A. Ahuja, and G. Wayne. Optimizing
agent behavior over long time scales by transporting value. Nature communications, 10(1):1–12, 2019.
M. Jaderberg, W. M. Czarnecki, I. Dunning, L. Marris, G. Lever, A. G. Castaneda, C. Beattie, N. C.
Rabinowitz, A. S. Morcos, A. Ruderman, et al. Human-level performance in 3d multiplayer games with
population-based reinforcement learning. Science, 364(6443):859–865, 2019.
M. A. Janssen and E. Ostrom. Turfs in the lab: institutional innovation in real-time dynamic spatial
commons. Rationality and Society, 20(4):371–397, 2008.
A. Juliani, A. Khalifa, V.-P. Berges, J. Harper, E. Teng, H. Henry, A. Crespi, J. Togelius, and D. Lange.
Obstacle tower: a generalization challenge in vision, control, and planning. In Proceedings of the 28th
International Joint Conference on Artificial Intelligence, pages 2684–2691, 2019.
S. M. Kakade. On the sample complexity of reinforcement learning. University of London, University
College London (United Kingdom), 2003.
E. Kalai and E. Lehrer. Rational learning leads to Nash equilibrium. Econometrica: Journal of the
Econometric Society, pages 1019–1045, 1993.
M. Karl, P. Becker-Ehmck, M. Soelch, D. Benbouzid, P. v. d. Smagt, and J. Bayer. Unsupervised real-time
control through variational empowerment. In The International Symposium of Robotics Research, pages
158–173. Springer, 2019.
M. Kleiman-Weiner, M. K. Ho, J. L. Austerweil, M. L. Littman, and J. B. Tenenbaum. Coordinate to
cooperate or compete: abstract goals and joint intentions in social interaction. In CogSci, 2016.
P. Kollock. Social dilemmas: The anatomy of cooperation. Annual review of sociology, 24(1):183–214,
1998.
R. Köster, K. R. McKee, R. Everett, L. Weidinger, W. S. Isaac, E. Hughes, E. A. Duéñez-Guzmán, T. Graepel,
M. Botvinick, and J. Z. Leibo. Model-free conventions in multi-agent reinforcement learning with
heterogeneous preferences. arXiv preprint arXiv:2010.09054, 2020.
B. M. Lake, T. D. Ullman, J. B. Tenenbaum, and S. J. Gershman. Building machines that learn and think
like people. Behavioral and brain sciences, 40, 2017.
A. K. Lampinen and J. L. McClelland. Transforming task representations to perform novel tasks. Proceed-
ings of the National Academy of Sciences, 117(52):32970–32981, 2020.
M. Lanctot, V. Zambaldi, A. Gruslys, A. Lazaridou, K. Tuyls, J. Perolat, D. Silver, and T. Graepel. A
unified game-theoretic approach to multiagent reinforcement learning. In Advances in Neural Information
Processing Systems, 2017.


                                                                                                         108

## Page 109

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



A. Lazaridou, A. Peysakhovich, and M. Baroni. Multi-agent cooperation and the emergence of (natural)
language. In 5th International Conference on Learning Representations, ICLR 2017, Toulon, France, April
24-26, 2017, Conference Track Proceedings. OpenReview.net, 2017.
J. Z. Leibo, V. Zambaldi, M. Lanctot, J. Marecki, and T. Graepel. Multi-agent reinforcement learning in
sequential social dilemmas. In Proceedings of the 16th Conference on Autonomous Agents and MultiAgent
Systems, pages 464–473. International Foundation for Autonomous Agents and Multiagent Systems,
2017.
J. Z. Leibo, E. Hughes, M. Lanctot, and T. Graepel. Autocurricula and the emergence of innovation from
social interaction: A manifesto for multi-agent intelligence research. arXiv preprint arXiv:1903.00742,
2019a.
J. Z. Leibo, J. Perolat, E. Hughes, S. Wheelwright, A. H. Marblestone, E. A. Duéñez-Guzmán, P. Sunehag,
I. Dunning, and T. Graepel. Malthusian reinforcement learning. In Proceedings of the 18th International
Conference on Autonomous Agents and MultiAgent Systems, pages 1099–1107, 2019b.
J. Z. Leibo, E. A. Duéñez-Guzmán, A. Vezhnevets, J. P. Agapiou, P. Sunehag, R. Koster, J. Matyas, C. Beattie,
I. Mordatch, and T. Graepel. Scalable evaluation of multi-agent reinforcement learning with Melting Pot.
In International Conference on Machine Learning, pages 6187–6199. PMLR, 2021.
A. Lerer and A. Peysakhovich. Maintaining cooperation in complex social dilemmas using deep rein-
forcement learning. arXiv preprint arXiv:1707.01068, 2017.
M. Lewis, D. Yarats, Y. Dauphin, D. Parikh, and D. Batra. Deal or no deal? end-to-end learning of
negotiation dialogues. In Proceedings of the 2017 Conference on Empirical Methods in Natural Language
Processing, pages 2443–2453, 2017.
M. L. Littman. Markov games as a framework for multi-agent reinforcement learning. In Machine learning
proceedings 1994, pages 157–163. Elsevier, 1994.
M. C. Machado, M. G. Bellemare, E. Talvitie, J. Veness, M. Hausknecht, and M. Bowling. Revisiting the
arcade learning environment: Evaluation protocols and open problems for general agents. Journal of
Artificial Intelligence Research, 61:523–562, 2018.
N. G. Mankiw. Principles of economics. Cengage Learning, 2020.
S. Manson, L. An, K. C. Clarke, A. Heppenstall, J. Koch, B. Krzyzanowski, F. Morgan, D. O’Sullivan, B. C.
Runck, E. Shook, et al. Methodological issues of spatial agent-based models. Journal of Artificial Societies
and Social Simulation, 23(1), 2020.
G. Marcus. Innateness, alphazero, and artificial intelligence. arXiv preprint arXiv:1801.05667, 2018.
K. R. McKee, I. Gemp, B. McWilliams, E. A. Duèñez-Guzmán, E. Hughes, and J. Z. Leibo. Social diversity
and social preferences in mixed-motive reinforcement learning. In Proceedings of the 19th International
Conference on Autonomous Agents and MultiAgent Systems, pages 869–877, 2020.
K. R. McKee, E. Hughes, T. O. Zhu, M. J. Chadwick, R. Koster, A. G. Castaneda, C. Beattie, T. Graepel,
M. Botvinick, and J. Z. Leibo. Deep reinforcement learning models the emergent dynamics of human
cooperation. arXiv preprint arXiv:2103.04982, 2021.
S. Mirchandani, S. Karamcheti, and D. Sadigh. Ella: Exploration through learned language abstraction.
Advances in Neural Information Processing Systems, 34, 2021.
V. Mnih, A. P. Badia, M. Mirza, A. Graves, T. Lillicrap, T. Harley, and K. Silver, David andKavukcuoglu.
Asynchronous methods for deep reinforcement learning. In International Conference on Machine Learning,
2016.
M. Moravčík, M. Schmid, N. Burch, V. Lisỳ, D. Morrill, N. Bard, T. Davis, K. Waugh, M. Johanson, and



                                                                                                         109

## Page 110

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



M. Bowling. Deepstack: Expert-level artificial intelligence in heads-up no-limit poker. Science, 356
(6337):508–513, 2017.
J. Mu, V. Zhong, R. Raileanu, M. Jiang, N. Goodman, T. Rocktäschel, and E. Grefenstette. Improving
intrinsic exploration with language abstractions. arXiv preprint arXiv:2202.08938, 2022.
M. Noukhovitch, T. LaCroix, A. Lazaridou, and A. Courville. Emergent communication under competition.
In Proceedings of the 20th International Conference on Autonomous Agents and MultiAgent Systems, pages
974–982, 2021.
M. A. Nowak. Five rules for the evolution of cooperation. Science, 314(5805):1560–1563, 2006.
O. OpenAI, M. Plappert, R. Sampedro, T. Xu, I. Akkaya, V. Kosaraju, P. Welinder, R. D’Sa, A. Petron,
H. P. d. O. Pinto, et al. Asymmetric self-play for automatic goal discovery in robotic manipulation. arXiv
preprint arXiv:2101.04882, 2021.
T. Osa, J. Pajarinen, G. Neumann, J. Bagnell, P. Abbeel, and J. Peters. An algorithmic perspective on
imitation learning. Foundations and Trends in Robotics, 7(1-2):1–179, 2018.
I. Osband, B. Van Roy, D. J. Russo, and Z. Wen. Deep exploration via randomized value functions. Journal
of Machine Learning Research, 20(124):1–62, 2019.
E. Ostrom. Governing the Commons: The Evolution of Institutions for Collective Action. Cambridge
University Press, 1990.
E. Ostrom. How types of goods and property rights jointly affect collective action. Journal of theoretical
politics, 15(3):239–270, 2003.
E. Ostrom. Understanding institutional diversity. Princeton University Press Princeton, 2005.
E. Parisotto, F. Song, J. Rae, R. Pascanu, C. Gulcehre, S. Jayakumar, M. Jaderberg, R. L. Kaufman,
A. Clark, S. Noury, et al. Stabilizing transformers for reinforcement learning. In International Conference
on Machine Learning, pages 7487–7498. PMLR, 2020.
D. Pathak, P. Agrawal, A. A. Efros, and T. Darrell. Curiosity-driven exploration by self-supervised
prediction. In International conference on machine learning, pages 2778–2787. PMLR, 2017.
J. Perolat, J. Z. Leibo, V. Zambaldi, C. Beattie, K. Tuyls, and T. Graepel. A multi-agent reinforcement
learning model of common-pool resource appropriation. In Advances in Neural Information Processing
Systems, pages 3643–3652, 2017.
G. B. Peterson. A day of great illumination: BF Skinner’s discovery of shaping. Journal of the experimental
analysis of behavior, 82(3):317–328, 2004.
L. E. Read. I, pencil. The Freeman, 8(12), 1958.
M. Richiardi. The missing link: Ab models and dynamic microsimulation. In Artificial economics and self
organization, pages 3–15. Springer, 2014.
M. G. Richiardi. The future of agent-based modeling. Eastern Economic Journal, 43(2):271–287, 2017.
S. Risi and J. Togelius. Increasing generality in machine learning through procedural content generation.
Nature Machine Intelligence, 2(8):428–436, 2020.
P. A. Samuelson and W. D. Nordhaus. Economics. New York. McGraw-Hill Inc, 1995.
L. J. Savage. The foundations of statistics. Wiley, 1951.
T. C. Schelling. Hockey helmets, concealed weapons, and daylight saving: A study of binary choices with
externalities. Journal of Conflict resolution, 17(3):381–428, 1973.
W. J. Schneider and K. S. McGrew. The cattell–horn–carroll theory of cognitive abilities. Contemporary
intellectual assessment: Theories, tests, and issues, pages 73–163, 2018.


                                                                                                        110

## Page 111

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



J. Schrittwieser, I. Antonoglou, T. Hubert, K. Simonyan, L. Sifre, S. Schmitt, A. Guez, E. Lockhart,
D. Hassabis, T. Graepel, et al. Mastering atari, go, chess and shogi by planning with a learned model.
Nature, 588(7839):604–609, 2020.
E. Schwartz, G. Tennenholtz, C. Tessler, and S. Mannor. Language is power: Representing states using
natural language in reinforcement learning. arXiv preprint arXiv:1910.02789, 2019.
I. Segal and M. D. Whinston. Property rights. Handbook of organizational Economics, 100:58, 2013.
M. Shanahan and M. Mitchell.            Abstraction for deep reinforcement learning.           arXiv preprint
arXiv:2202.05839, 2022.
L. S. Shapley. Stochastic Games. In Proc. of the National Academy of Sciences of the United States of
America, 1953.
Y. Shoham, R. Powers, and T. Grenager. If multi-agent learning is the answer, what is the question?
Artificial intelligence, 171(7):365–377, 2007.
D. Silver, J. Schrittwieser, K. Simonyan, I. Antonoglou, A. Huang, A. Guez, T. Hubert, L. Baker, M. Lai,
A. Bolton, et al. Mastering the game of go without human knowledge. nature, 550(7676):354–359,
2017.
D. Silver, S. Singh, D. Precup, and R. S. Sutton. Reward is enough. Artificial Intelligence, page 103535,
2021.
B. Skyrms. Evolution of the social contract. Cambridge University Press, 1996.
J. Smit, F. Buekens, and S. Du Plessis. What is money? an alternative to searle’s institutional facts.
Economics & Philosophy, 27(1):1–22, 2011.
H. F. Song, A. Abdolmaleki, J. T. Springenberg, A. Clark, H. Soyer, J. W. Rae, S. Noury, A. Ahuja,
S. Liu, D. Tirumala, et al. V-mpo: On-policy maximum a posteriori policy optimization for discrete and
continuous control. In International Conference on Learning Representations, 2019.
E. S. Spelke and K. D. Kinzler. Core knowledge. Developmental science, 10(1):89–96, 2007.
J. Stastny, M. Riché, A. Lyzhov, J. Treutlein, A. Dafoe, and J. Clifton. Normative disagreement as a
challenge for cooperative ai. arXiv preprint arXiv:2111.13872, 2021.
D. Strouse, K. McKee, M. Botvinick, E. Hughes, and R. Everett. Collaborating with humans without
human data. Advances in Neural Information Processing Systems, 34, 2021.
R. Sugden et al. The economics of rights, cooperation and welfare. Palgrave Macmillan, 1986.
S. Sukhbaatar, Z. Lin, I. Kostrikov, G. Synnaeve, A. Szlam, and R. Fergus. Intrinsic motivation and
automatic curricula via asymmetric self-play. In 6th International Conference on Learning Representations,
ICLR 2018, 2018.
R. S. Sutton and A. G. Barto. Reinforcement learning: An introduction. MIT press, 2018.
R. S. Sutton, J. Modayil, M. Delp, T. Degris, P. M. Pilarski, A. White, and D. Precup. Horde: A scalable
real-time architecture for learning knowledge from unsupervised sensorimotor interaction. In The 10th
International Conference on Autonomous Agents and Multiagent Systems-Volume 2, pages 761–768, 2011.
W. Swenson, D. S. Wilson, and R. Elias. Artificial ecosystem selection. Proceedings of the National Academy
of Sciences, 97(16):9110–9114, 2000.
A. C. Tam, N. C. Rabinowitz, A. K. Lampinen, N. A. Roy, S. C. Y. Chan, D. Strouse, J. X. Wang, A. Banino,
and F. Hill. Semantic exploration from language abstractions and pretrained representations. arXiv
preprint arXiv:2204.05080, 2022.
L. Tesfatsion. Agent-based computational economics: A constructive approach to economic theory.



                                                                                                          111

## Page 112

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



Handbook of computational economics, 2:831–880, 2006.
L. Tesfatsion. Agent-based computational economics: Overview and brief history. Working Paper 21004,
Department of Economics, Iowa State University, 2021.
L. Tesfatsion. Ace research area: Learning and the embodied mind, 2022.
R. A. Turner, T. Gray, N. V. Polunin, and S. M. Stead. Territoriality as a driver of fishers’ spatial behavior
in the northumberland lobster fishery. Society & Natural Resources, 26(5):491–505, 2013.
S. van der Hoog. Deep learning in (and of) agent-based models: A prospectus. arXiv preprint
arXiv:1706.06302, 2017.
H. Van Praag, G. Kempermann, and F. H. Gage. Neural consequences of enviromental enrichment. Nature
Reviews Neuroscience, 1(3):191–198, 2000.
V. Veeriah, T. Zahavy, M. Hessel, Z. Xu, J. Oh, I. Kemaev, H. P. van Hasselt, D. Silver, and S. Singh.
Discovery of options via meta-learned subgoals. Advances in Neural Information Processing Systems, 34,
2021.
K. Venkat and W. Wakeland. Emergence of networks in distance-constrained trade. In Unifying Themes
in Complex Systems, pages 406–413. Springer, 2010.
A. S. Vezhnevets, S. Osindero, T. Schaul, N. Heess, M. Jaderberg, D. Silver, and K. Kavukcuoglu. Feudal
networks for hierarchical reinforcement learning. In International Conference on Machine Learning, pages
3540–3549. PMLR, 2017.
E. Vinitsky, R. Köster, J. P. Agapiou, E. Duéñez-Guzmán, A. S. Vezhnevets, and J. Z. Leibo. A learning
agent that acquires social norms from public sanctions in decentralized multi-agent settings. arXiv
preprint arXiv:2106.09012, 2021.
O. Vinyals, I. Babuschkin, W. M. Czarnecki, M. Mathieu, A. Dudzik, J. Chung, D. H. Choi, R. Powell,
T. Ewalds, P. Georgiev, et al. Grandmaster level in starcraft ii using multi-agent reinforcement learning.
Nature, 575(7782):350–354, 2019.
J. X. Wang, Z. Kurth-Nelson, D. Tirumala, H. Soyer, J. Z. Leibo, R. Munos, C. Blundell, D. Kumaran, and
M. Botvinick. Learning to reinforcement learn. arXiv preprint arXiv:1611.05763, 2016.
J. X. Wang, E. Hughes, C. Fernando, W. M. Czarnecki, E. A. Duéñez-Guzmán, and J. Z. Leibo. Evolving
intrinsic motivations for altruistic behavior. In Proceedings of the 18th International Conference on
Autonomous Agents and MultiAgent Systems, pages 683–692. International Foundation for Autonomous
Agents and Multiagent Systems, 2019a.
R. Wang, J. Lehman, J. Clune, and K. O. Stanley. Paired open-ended trailblazer (POET): Endlessly
generating increasingly complex and diverse learning environments and their solutions. arXiv preprint
arXiv:1901.01753, 2019b.
A. Wilhite. Bilateral trade and ‘small-world’ networks. Computational economics, 18(1):49–64, 2001.
S. A. Wu, R. E. Wang, J. A. Evans, J. Tenenbaum, D. C. Parkes, and M. Kleiman-Weiner. Too many cooks:
Coordinating multi-agent collaboration through inverse planning. In CogSci, 2020.
C. Zhang, O. Vinyals, R. Munos, and S. Bengio. A study on overfitting in deep reinforcement learning.
arXiv preprint arXiv:1804.06893, 2018.
S. Zheng, A. Trott, S. Srinivasa, N. Naik, M. Gruesbeck, D. C. Parkes, and R. Socher. The AI economist:
Improving equality and productivity with ai-driven tax policies. arXiv preprint arXiv:2004.13332, 2020.
H. Zhu, G. Neubig, and Y. Bisk. Few-shot language coordination by modeling theory of mind. In
International Conference on Machine Learning, pages 12901–12911. PMLR, 2021.



                                                                                                          112

## Page 113

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning



B. D. Ziebart. Modeling purposeful adaptive behavior with the principle of maximum causal entropy.
Carnegie Mellon University, 2010.
K. Zolna, A. Novikov, K. Konyushkova, C. Gulcehre, Z. Wang, Y. Aytar, M. Denil, N. de Freitas, and S. Reed.
Offline learning from demonstrations and unlabeled experience. arXiv preprint arXiv:2011.13885, 2020.




                                                                                                       113

## Page 114

Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning




Appendices
A. Agent Architecture

Tables 11, 12, and 13 list the neural net architecture used for our V-MPO agent and associated hyperpa-
rameters for the agent and training procedure.

                 Layer                      Parameters or Description
 Visual         Convolution                 channels: (24,), kernel: (1,), strides: (1,)
 Processing     MLP                         size: (256,)
                Flatten                     Flatten nonvisual observations to a vector
 Torso          Concat                      Concatenate visual and nonvisual vectors
                LSTM                        size: (128,)
                MLP                         size: (64, 64)
 Policy Head
                Policy Output               size: (28,)
                MLP                         size: (64, 64)
 Value Head                                 output size: (1,), step size: 1e−3, scale lower bound: 1e−2,
                PopArt Normalization
                                            scale upper bound: 1e6

Table 11 | V-MPO neural network layers, parameters, and description, for the current ’single pixel per
tile’ version of Fruit Market; see Figure 2a.


                       Hyperparameter                       Value
                       Discount Factor                      0.99
                       Optimizer                            Adam, learning rate 1e−4
                       Target Update Period                 10
                       MPO Epsilon Temperature              1e−1

Table 12 | V-MPO Agent Hyperparameters.


                        Parameter                                       Value
                        Number of agents                                16
                        Players per episode                             10
                        Number of episodes run in parallel              800
                        Episode Length                                  1000 timesteps

Table 13 | Training Parameters.




                                                                                                       114
