# Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback

Source: https://arxiv.org/pdf/2211.11602

## Page 1

Improving Multimodal Interactive Agents with
                                         Reinforcement Learning from Human
                                         Feedback
                                         Interactive Agents Team1
                                         1 DeepMind




                                         An important goal in artificial intelligence is to create agents that can both interact naturally with hu-
                                         mans and learn from their feedback. Here we demonstrate how to use reinforcement learning from
                                         human feedback (RLHF) to improve upon simulated, embodied agents trained to a base level of com-




arXiv:2211.11602v1 [cs.LG] 21 Nov 2022
                                         petency with imitation learning. First, we collected data of humans interacting with agents in a simu-
                                         lated 3D world. We then asked annotators to record moments where they believed that agents either
                                         progressed toward or regressed from their human-instructed goal. Using this annotation data we lever-
                                         aged a novel method—which we call “Inter-temporal Bradley-Terry” (IBT) modelling—to build a reward
                                         model that captures human judgments. Agents trained to optimise rewards delivered from IBT reward
                                         models improved with respect to all of our metrics, including subsequent human judgment during live
                                         interactions with agents. Altogether our results demonstrate how one can successfully leverage hu-
                                         man judgments to improve agent behaviour, allowing us to use reinforcement learning in complex,
                                         embodied domains without programmatic reward functions. Videos of agent behaviour may be found
                                         at https://youtu.be/v_Z9F2_eKk4.




                                         Figure 1 | Approach. We started by training an agent via behavioural cloning (BC) from a dataset
                                         of human-human interactions, as in Interactive Agents Team (2021b). Then, we collected a dataset
                                         of human-agent interactions and, for a subset of episodes, asked humans to provide judgments of
                                         progress towards or regression from the human-instructed goal. Next, we trained a network to model
                                         this human feedback and obtained a reward model. Finally, we used the reward model to train a
                                         new agent that combines behavioural cloning and reinforcement learning from human feedback
                                         (BC+RL). Interactive evaluation. We asked humans to interact with agents by providing instructions
                                         or questions during 5 min and to evaluate them after each interaction. BC+RL agents obtained a
                                         higher success rate compared to BC agents, representing 93% of that achieved by humans in similar
                                         conditions.


                                         © 2022 DeepMind. All rights reserved

## Page 2

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback



1. Introduction
Scalable reinforcement learning (RL) relies on precise reward functions that are cheap to query. When
RL has been possible to apply, it has led to great achievements, creating AIs that can match extrema
in the distribution of human talent (Silver et al., 2016; Vinyals et al., 2019). However, such reward
functions are not known for many of the open-ended behaviours that people routinely engage in. For
example, consider an everyday interaction, such as asking someone “to set a cup down near you.” For
a reward model to adequately assess this interaction, it would need to be robust to the multitude of
ways that the request could be made in natural language and the multitude of ways the request could
be fulfilled (or not), all while being insensitive to irrelevant factors of variation (the colour of the
cup) and ambiguities inherent in language (what is ‘near’?).
    To instill a broader range of expert-level capabilities with RL, we therefore need a method to
produce precise, queryable reward functions that respect the complexity, variability, and ambiguity
of human behaviour. Instead of programming reward functions, one option is to build them using
machine learning. Rather than try to anticipate and formally define rewarding events, we can instead
ask humans to assess situations and provide supervisory information to learn a reward function. For
cases where humans can naturally, intuitively, and quickly provide such judgments, RL using such
learned reward models can effectively improve agents (Christiano et al., 2017; Ibarz et al., 2018;
Stiennon et al., 2020; Ziegler et al., 2019).
    In previous work we have demonstrated how imitation learning can create agents that capture a
diversity of human interactive behaviour. In this work we aim to improve upon our previously built
multi-modal interactive agent (MIA, Interactive Agents Team (2021b)) by leveraging reinforcement
learning grounded in human judgments (sometimes called Reinforcement Learning from Human
Feedback, RLHF).
   Our contributions are as follows:

   • We develop an interface to collect human feedback on two-player interactions in a 3D simulated
     world.
   • We introduce the Inter-temporal Bradley-Terry reward model to capture human feedback on
     individual episodes.
   • We show that the reward model improves agent behaviour compared to baselines of imitation-
     learning agents. These improvements apply both to interactions involving mobile manipulation
     (environmental locomotion and dexterous physical interaction) as well as tasks involving bi-
     directional verbal interaction like question-answering. Impressively, in some tested interactions,
     the agents reach success rates above the average human player.


2. Approach and main result
Our general approach is illustrated in Figure 1A. In brief, (1) we trained an imitation-based agent via
behavioural cloning (BC) from our dataset of human-human interactions in the Playhouse environ-
ment (Interactive Agents Team, 2021b), also following the cited method. In these human-human
interactions, one player (the setter) set tasks for a second player (the solver), who performed the
tasks. These tasks involved mobile manipulation and question-answering or combinations thereof.
Imitation learning produced an agent that was often competent in the human interactions. (2) We
then asked humans to interact with this imitation-trained agent (Section 3.1). (3) Human raters
annotated a subset of these interactions offline (Section 3.2) by watching videos from the perspective
of the solver agent. The raters marked discrete moments where the agent made progress towards or
regressed from the goal. (4) We modelled these annotated data, obtaining a “reward model” that


                                                                                                         2

## Page 3

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback



captures the details of human feedback (Section 4). (5) Finally, we used reinforcement learning to
train the agent to improve with respect to the learned reward model’s output (Section 5).
    To evaluate our method, we asked humans to interact with agents in real-time and evaluate
their successes in each interaction. Agents trained with reinforcement learning and behavioral
cloning (BC+RL) obtained a higher success rate compared to agents trained via imitation alone (BC),
achieving 92% of performance relative to that achieved by humans in similar positions (Figure 1B).
   In the sections that follow, we explain each of these steps and results in further detail.


3. Collecting behaviour and feedback data

3.1. Interactive behaviour

We compiled a dataset of humans interacting with each other in language games (Interactive
Agents Team, 2021a,b). One human played the role of setter, posing tasks and asking questions
to a second human playing the role of solver. Interactions were free-form, wherein the setter was
allowed to choose the tasks/questions at will, or prompted, wherein the setter was given a high-level
directive to improve around, such as “Ask the other player to hand you something” (see Appendix
A.8). Episodes lasted 5 minutes and human setters controlled when to give a new instruction based
on the human solver’s behaviour.
    We then compiled an analogous dataset of humans interacting with agents. In this case, the
human always played the role of setter and the agent of solver. For human-agent interactions we
used imitation-based agents trained following our previous work (Interactive Agents Team, 2021b).
We also collected human-agent-human interactions, wherein we paired one agent with two humans.
As before, one human was the setter and the agent was always the solver. The second human was
instructed to watch over the interaction and to take over control of the agent’s avatar when the agent
was failing at its task (sometimes called ‘shared autonomy’ or ‘shared control’ in the literature (Dragan
and Srinivasa, 2013)). After taking over and helping, the second human handed control back to the
agent (see Appendix A.1 for details).

3.2. Human feedback

To ensure high quality feedback we created an interface where annotators could easily and quickly
browse through recorded interactions (including video and dialogue) and mark moments that they
believe represented improvement or regression (see Appendix A.2). This amounted to clicking on
discrete time points and providing positive or negative binary annotations. On average, raters provided
14 marks per 5 minute episode.
    Figure 2 shows an example episode annotated by several raters. As shown in the zoomed-in
segment, where the human setter asked the agent solver to “Take the tissue roll and put it on the
bathtub”, raters marked as positive key moments that place the agent closer to solving the task, like
picking up the object and placing it in the correct place. They also placed negative marks at times of
regression, like dropping the object on the floor.
    In addition to collecting feedback on human-agent interactions, we also asked for human feed-
back on human-human and human-agent-human interactions. Human-human interactions typically
demonstrate long sequences of desirable behaviour, and human-agent-human interactions typically
demonstrate mistakes in agent behaviour and associated corrections of the mistakes. In total, we
collected 5,104,000 individual feedback marks over 364,690 episodes.



                                                                                                          3

## Page 4

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback




Figure 2 | An example episode within the human feedback dataset. The original dialogue between
the human and agent is shown on the left, next to a plot of the feedback that 6 human raters gave
to this particular episode. Positive and negative feedback marks are represented by filled green and
empty red dots, respectively. While 6 ratings were collected for this episode, most of our data was
annotated by 1 rater (1.2 on average). A zoomed in segment of the episode (corresponding to the
shaded area) is shown at the bottom, together with the feedback of rater #6. During that interaction
the human asks the agent to ‘Take the tissue roll and put it in the bath tub’. Positive and negative
marks correspond to moments of progress or regression towards completing the task.


4. Training reward models from human feedback
In much past work on preference elicitation, humans express a preference between two options
(Akrour et al., 2012, 2014; Christiano et al., 2017; Ibarz et al., 2018; Stiennon et al., 2020). It is
assumed that they choose option 𝐴 over option 𝐵 if they assign higher utility to it: 𝑈 ( 𝐴) > 𝑈 ( 𝐵)
(Bradley and Terry, 1952). This works well if humans can easily identify whether 𝑈 ( 𝐴) > 𝑈 ( 𝐵),
which tends to be the case when humans can intuitively compare 𝐴 and 𝐵. Following the old saw, it
is easier to compare two apples than an apple and an orange: very dissimilar experiences may be
hard to compare. From experience in our setup, two fully open-ended interactions—each with their
own Playhouse setting, stream of dialogue, and tasks—are quite dissimilar (an “apples vs. oranges"
scenario), making comparisons difficult.
    One option to overcome these difficulties is to tightly control the initial conditions of the environ-
ment and ask humans to attempt to have the same interaction twice—with the agent performing its
part differently each time, providing information for evaluation. However, this method can be hard to
put into practice in many contexts, for example robotics, where environmental conditions are hard to
control; furthermore, for multi-turn or long interactions, even shared initial conditions can lead to
divergent, incomparable trajectories.
    Given these considerations, instead of asking humans to express preferences over entirely different
interactions, we asked humans to express preferences between different moments within the same
interaction. In practice, we specifically asked humans to judge whether if they had observed events
indicating conspicuous progress toward the current instructed goal or conspicuous errors or mistakes.
We then drew a correspondence between these positive and negative events and positive and negative



                                                                                                          4

## Page 5

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback



preferences. More precisely, if a rater positively marks time point 𝑡2 following time point 𝑡1 , then
we consider this to reflect the opinion that the rater prefers time 𝑡2 to 𝑡1 . Because these judgments
take place across time, we call them ‘inter-temporal’ judgments in keeping with the nomenclature in
economics on ‘inter-temporal choice’ (Lewis, 2008).
   We built a network to model the utility of a trajectory 𝑈𝜃 ( 𝑥 ≤𝑡 ) and trained it to classify pairs of
sub-trajectories of the same episode, according to the sign of the human annotation in between,

                           𝐿 ( 𝜃) = 𝔼D [prefer( 𝑥 ≤𝑡 , 𝑥 ≤𝑡0 ) ln 𝜎 (𝑈𝜃 ( 𝑥 ≤𝑡 ) − 𝑈𝜃 ( 𝑥 ≤𝑡0 ))]         (1)

where 𝑥 ≤𝑡 = ( 𝑥0 , ..., 𝑥𝑡 ) is the sequence of observations (images and dialogue) up to time 𝑡 , 𝑡 and
𝑡 0 are two time points of the same trajectory, 𝐷 is the dataset of human feedback annotations and
prefer( 𝑥 ≤𝑡 , 𝑥 ≤𝑡0 ) is an indicator function that is 1 if 𝑡 0 followed 𝑡 and was marked positive or if 𝑡
followed 𝑡 0 and was marked negative. We trained the model on pairs of time points that had one or
more annotation marks of the same sign in between them and we ignored pairs of time points that had
multiple annotations of different signs in between. More details on the Inter-temporal Bradley-Terry
model may be found in Appendix A.3
    The reward model network consisted of the same components as the agent: a series of ResNet
blocks processed the incoming image, while language was tokenized and embedded. A multi-modal
Transformer combined these inputs and its output was fed to an LSTM memory. The output of the
LSTM was passed through an MLP with one output, which represented the utility. More details on
the architecture are included in Appendix A.4.
    In addition to training on human feedback annotations, we found that the reward model benefited
from training with two additional objectives: behavioural cloning on human-human data (BC)
and contrastive self-supervised representation learning (CSS). We augmented the reward model
architecture with the same policy used in the agent and used behavioral cloning as an auxiliary
loss. To improve generalization we used the same cross-modal self-supervised loss as in the agent
(Interactive Agents Team, 2021b). Given that the reward model shared the same architecture as the
agent, we initialized its parameters with that of a pretrained BC agent and combined the IBT, BC and
CSS losses with equal weights.
    Finally, during reward model training we augmented our dataset by creating artificial examples
of incorrect behaviour. For each episode of the dataset, with a probability of .33, we generated a
negative example by either (1) randomly swapping the setter’s instruction with another one in a
training batch, which almost always rendered the trajectory of solver behavior inconsistent with said
instruction, or by (2) randomly shuffling the solver’s language output with another utterance in the
batch, which similarly led to more examples of incorrect dialogue.
    As an alternative to the IBT model, we also considered modeling human feedback by directly
building a generative model of the annotation data. We replaced the IBT reward model head by an
autoregressive (AR) module, while keeping all the other components equal. The autoregressive head
is a three-way classifier which modelled, for each time step, the probability of a positive, negative or
no annotation. Preliminary experiments with the AR reward model showed weaker results compared
to the IBT model, see Appendix A.5 for details.


5. Reinforcement learning with IBT-based reward models
Training agents using RL during real-time interactions with humans is difficult given the stability
and data efficiency of most existing algorithms. An alternative option is to collect vast amounts of
human-agent interactions and then use offline RL. Or, one could use a variety of model-based control


                                                                                                            5

## Page 6

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback



to train. In our context, one could train a model to imitate the human setter and use online RL during
simulated interactions between two agents (see Appendix A.6 for a first step in this direction).
    We primarily explored a third option, which we call ‘setter-replay’. Setter-replay involves drawing
an episode from our database of interactions, recreating the same Playhouse initial configuration and
replaying the human setter behaviour step-by-step while allowing agents to act freely. This approach
has important limitations. First, it does not easily permit learning back-and-forth interactions: because
the setter is replayed from data, it cannot react to the agent’s actual behaviour (e.g., to answer a
clarifying question). Second, the set of interactions is limited to the data that we have collected.
Nevertheless, we found that setter-replay was a useful starting point and enabled us to make improved
agents as judged by humans.
    As baseline, we used the same agent as Interactive Agents Team (2021b). This agent was trained
by BC and cross-modal self-supervised learning. For the BC+RL agent, we used the same architecture,
except for an additional value head (an MLP that receives the same inputs as the policy heads). We
initialized the agent with the parameters of a pretrained BC agent and continued to train it with a
combination of BC and RL.
   We used RL to optimize the relative change in utility during the episode 𝑈 ( 𝑥𝑇 ) − 𝑈 ( 𝑥0 ). Given this
specification, the per-step reward was given by
                                                 def
                                              𝑟𝑡 = 𝑈 ( 𝑥𝑡+1 ) − 𝑈 ( 𝑥𝑡 ) ,                                (2)

where the utility 𝑈 ( 𝑥𝑡 ) at each time step was provided by the IBT reward model. We adopted the same
distributed training setup as in Interactive Agents Team (2021a), using the Importance Weighted
Actor-Learner Architecture (Espeholt et al., 2018) for RL. We weighted this with a co-trained BC loss
on batches of human-human trajectories. Thus, we refer to the whole optimisation setup as ‘BC+RL’.
See Appendix A.7 for more details.


6. Results

6.1. Reward model

Inter-temporal Bradley-Terry reward models qualitatively capture human feedback. Figure 3A,B shows
examples of the trained reward model scoring episodes from the validation set (see an example video
at https://youtu.be/PvVOjNoW5oA). The blue trace is the reward assigned to each time step by
the reward model and the filled green and empty red dots indicate the ground-truth positive and
negative annotations marked by humans, respectively. In Figure 3A, the human asked the agent to
make a row of yellow fruits. The reward produced by the reward model increases when the agent picks
up a yellow fruit and when it places it on the floor, which coincides with positive human annotations.
Conversely, the reward decreases when the agent incorrectly grabs a red fruit, which also aligns with
a negative human annotation.
    Reward models can also score language utterances from the agent. Figure 3B shows the output of
the reward model to the agent answering a question posed by the human. To confirm the reward
model’s ability to score language outputs, in Figure 3C we re-ran the reward model on the same
episode replacing the correct answers by a set of incorrect ones. The reward model correctly gives
positive rewards to correct answers and negative rewards to wrong answers. Moreover, the reward is
less negative for incorrect but plausible answers than for incoherent answers.




                                                                                                            6

## Page 7

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback




Figure 3 | A, B The temporal differences 𝑟𝑡 = 𝑈 ( 𝑥𝑡+1 ) − 𝑈 ( 𝑥𝑡 ) of the reward model traces for a human-
agent episode of the validation set. The blue trace is the reward assigned by the reward model at
each time step. The green (filled) and red (empty) dots are the positive and negative annotations,
respectively, marked by humans. The reward model successfully rewards key moments in the episode
matching the annotations given by humans. C Reward produced by the reward model to different
answers for the same question. The model correctly gives positive rewards to the correct answers
and negative rewards to wrong ones. Moreover, the reward is less negative for incorrect but plausible
answers than for incoherent answers.


6.2. Modelled reward optimisation

Agents trained with BC+RL optimised the modelled reward over the course of training. Figure 4
shows the average per episode modelled reward as a function of training time (learner updates). The
initial value of accumulated reward matches that of the BC agent, as we initialized the BC+RL agent
with a pretrained BC agent. During the course of training the accumulated reward of the BC+RL agent
monotonically increases. Importantly, the accumulated reward is similar for training and held-out
episodes, indicating that agents are not overfitting to the particular episodes and instructions used
for training.


6.3. Scripted Probe Tasks

As in Interactive Agents Team (2021a,b), we can use scripted probe tasks as simple, automatic
evaluation methods. These tasks provide procedurally generated instructions in synthetic language
and a hard-coded function to detect task completion. These evaluation tasks measure skills like
counting, identifying colors, lifting objects and positioning one object next to another. Crucially, these
tasks were used for evaluation only; agents never received rewards from the environment for the
purposes of optimization.
    Figure 5A shows the performance of the BC vs BC+RL agent on the ‘Position’ task as a function of
training time. In this task, a pre-scripted instruction of the form "Put object <X> next to <Y>" was
provided to the agent, where <X> and <Y> are procedurally generated names of objects present in
the current configuration of the Playhouse. During BC pre-training, the agent improves at the task.



                                                                                                          7

## Page 8

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback




Figure 4 | Averaged modelled reward per episode as a function of training steps (learner updates) for
data of the training and validation set. Agents trained by RL optimise the modelled reward during
training and this is conserved on episodes not used in training. For reference, we plot the reward
obtained by the BC agent which we use for initializing the weights of the BC+RL agent.


After approximately 700K model updates, performance plateaus and continuing training with BC
does not improve the agent’s success rate as defined by the task’s scripted reward. Adding RL training
on the setter-replay environment significantly improved agent performance, achieving approximately
double the success rate of the BC agent.
     Figure 5B shows the final score on six scripted probe tasks (Go, Lift, Position, Color, Count and
Exist; see details in Interactive Agents Team (2021a)). BC+RL agents perform better than BC across
all tasks and even improve over larger BC models, with more than double the amount of parameters
(71M vs 165M). As reference, we include the performance of humans and of BC+RL agents that are
trained on these specific tasks with scripted ground-truth rewards. Note that while models trained
with scripted rewards perform well on scripted probe tasks (BC+RL (scripted reward)), they struggle
when interacting with humans (see Figure 6), indicating the limits of using scripted rewards when
the ultimate goal is naturalistic interactions with humans.


6.4. Standardised Test Suite (STS)

Scripted probe tasks are useful as a quick and automatic method to evaluate agents, but have
important limitations. They require significant effort to create and the hard-coded detection of task
completion is brittle (Interactive Agents Team, 2022). Additionally, overall performance on these
tasks does not necessarily correlate well with human evaluation of natural interactions. To overcome
these limitations we use the Standardised Test Suite, an evaluation method developed in prior work
(Interactive Agents Team, 2022) which is fast, precise and correlates well with human judgement
during online interactive evaluation. We collected a set of 162 scenarios (see Appendix B) randomly
extracted from human-agent interactions. Scenarios were selected from episodes where humans were
instructed to challenge the agent, i.e. produce instructions or questions which they thought the agent
would struggle with. For each scenario we generated 10 behavioral continuations per agent and sent
these episodes for humans to evaluate as success or failure.
    Figure 6A shows the average success rate across all scenarios for BC versus BC+RL agents as
well as split into ‘Instruction-following’ and ‘Question-answering’. Agents trained with BC+RL are
scored by humans significantly better than agents trained only by BC. BC+RL agents also perform
better than larger BC agents with more than twice the amount of parameters (71M vs 165M). On the



                                                                                                         8

## Page 9

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback




Figure 5 | Scripted probe tasks. A Success rate of BC and BC+RL agents on the "Position" held out
scripted probe task as a function of training steps (model updates). This task, which is only used for
evaluation, supplies a pre-scripted instruction of the form "Put object <X> next to <Y>" where <X>
and <Y> are procedurally generated object names present in the Playhouse. After an initial phase of
BC pre-training, we compare an agent that keeps being trained with the BC objective with one that
additionally optimizes the modelled reward by RL. The BC+RL agent attains approximately twice
the success rate compared to the BC agent. B Success rate on six scripted evaluation tasks. Note that
while models trained with scripted rewards perform well on scripted probe tasks (BC+RL (scripted
reward)), they struggle when interacting with humans (see figure 6), indicating the limits of using
scripted rewards when the ultimate goal is naturalistic interactions with humans.


other hand, agents trained via RL on the six scripted probe tasks using scripted ground-truth rewards
score poorly, presumably because they cannot generalize to the variety of human interactions in these
scenarios.
   Training with RL leads to more skilled and efficient agents. In Figure 6B we show the cumulative
percentage of scenarios that were successfully completed as a function of the time it took to complete
them. Agents trained with BC+RL not only successfully complete more scenarios but also require less
time to achieve success. (See example videos at https://youtu.be/A0BVULc7aUk.)


6.5. Interactive Evaluation

Our aim is to improve the ability of agents to interact naturally with humans. Therefore, the ultimate
metric we care about is how humans judge live interactions with agents. So, upon training agents,
we paired humans setters with agent solvers for episodes of 5 minutes. Human setters provided an
average of 3.5 instructions per episode and, after each interaction, reported binary feedback as to
whether the interaction was successful or not, which we report as success rate.
   The BC+RL agent achieves an overall success rate of 89%, representing 93% of that achieved
by humans in similar positions, significantly more than the agent trained only by BC (Figure 7A).
Moreover, the time it takes the BC+RL agent to complete each interaction is lower than that of the BC
agent, as indicated by the cumulative number of success episodes as a function of time (Figure 7B).


6.6. Model scaling

It is well known that larger models improve supervised learning in a predictable, law-like manner
as long as the quantities of data are sufficient. This is a general phenomenon and has been studied
in language (Kaplan et al., 2020), vision (Dosovitskiy et al., 2020), and other prediction problems
(Reed et al., 2022) as well as offline RL (Lee et al., 2022). However, such scaling phenomena have


                                                                                                         9

## Page 10

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback




Figure 6 | Standardised Test Suite evaluation. A We adopt the method from Interactive Agents Team
(2022) to evaluate our agents. We collected a set of 162 scenarios, extracted from human interactions,
and generated behavioral continuations for humans to evaluate. The plot shows the averaged success
rate across all scenarios and split into "Instruction-following" and "Question-answering". Agents
trained with BC+RL are scored by humans significantly better than agents trained by BC. The BC+RL
agent also performs better than a BC agent with more than twice the number of parameters (71M
vs 165M). On the other hand, agents trained by RL with ground-truth reward on the six scripted
tasks score poorly, presumably because they cannot generalize to the variety of human interactions in
these scenarios. B Cumulative percentage of success as a function of episode length. We measure
how many scenarios were successfully completed as a function of the time it took to complete them.
Agents trained with RL not only complete more scenarios successfully, but also require less time to
achieve success.


not been easily observed in online RL except in narrow contexts (Neumann and Gros, 2022). (This
is partially because many common RL environments have very little diversity.) The relevance of
these scaling studies is to understand whether and how much changes to model size would improve
performance. In our context, with a heterogeneous architecture, a heterogeneous loss function
of BC+RL, a pretrained reward model that provides reward to an online RL algorithm, and the
dependent variable of binary success or failure on tasks, it is by no means obvious that scaling with
model size should be observable — and, if observable, law-like. Yet examining it empirically is still
important to determine if performance has saturated with model scale.
    To investigate scaling performance, we tested the performance of models with different sizes (5M,
18M, 71M (baseline) and 165M) by scaling the vision encoder’s ResNet depth and the embedding
size of the Transformer and LSTM. We applied the same model scaling to all components of training:
BC pre-training, reward model and RL agent. Figure 8 summarizes the scaling results. To understand
the effect of scaling on question-answering and instruction-following tasks, we evaluated models on
two scripted probe tasks: “Color” (What is the color of <X>?) and “Position” (Put <X> next to
<Y>). Compared to the BC baseline, BC+RL achieves better performance across all scales. More
importantly, we see a monotonic increase in performance with large models, suggesting BC+RL also
benefits from model scaling, and is not saturated. Over all, our results demonstrate that, for a given
model size, BC+BL can improve performance, and it appears the benefits are more prominent in
instruction-following tasks (locomotion and dexterous manipulation) than in question-answering
tasks.




                                                                                                         10

## Page 11

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback




Figure 7 | Interactive evaluation. A We asked raters to evaluate our agents in online real-time
interactions. Humans played the role of setters, providing instructions or questions during 5 min and
judging the agents’ success. We find that BC+RL agents obtain higher success rate compared to BC
agents, achieving 92% the performance of humans in similar conditions. B Cumulative percentage of
success as a function of time. During interactive evaluation we measure the time to completion as the
amount of time elapsed between the instruction or question provided by the human and the moment
when human judged that the task was completed. Agents trained with BC+RL succeed faster than
BC agents, particularly for instruction-following tasks.


6.7. Iterative improvement

Having demonstrated the benefits of training agents by RL with reward models learned from human
feedback, we finally studied whether we can iterate this process to continually improve an agent.
The idea behind iterative improvement (Figure 9) is to run a cyclic process where we (1) deploy an
agent to interact with humans and collect feedback on its behavior, (2) update the reward model
by training on this new data, (3) train a new agent by RL with the updated reward model, and (4)
evaluate and repeat.
     As a proof-of-concept, we focused on a particular task (‘Build a tower’) and ran two iterations of
this cycle. We started by deploying the BC agent and collected 55K episodes where human setters are
prompted to ‘Ask the agent to build a tower’ with some specialisation. Humans come up with diverse
instructions, e.g. building towers of particular objects, in specified locations, etc. We annotated these
episodes with human feedback and trained a reward model, as explained in Section 4. This reward
model was then used to train a first BC+RL agent (round 1). In the second iteration, we deployed
this BC+RL (round 1) agent and collected another 66K episodes and annotated them. We updated
the reward model by training on this data appended to the one from the previous iteration and used
it to train a new BC+RL (round 2) agent. Both the reward model and BC+RL agent were initialized
from the weights of the pretrained BC agent. To evaluate agents we created a specific standardised
test suite for this task, with episodes taken from the validation set. Figure 9 shows that each iteration
of this cycle produces a better agent. Moreover, by the second iteration the agent scores better than



                                                                                                          11

## Page 12

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback




Figure 8 | Scaling performance of the BC+RL and BC agents. For smaller models, we scaled the depth
of the vision encoder and the embedding size of the Transformer by 0.25 and 0.5, obtaining models
with 5M and 18M parameters, respectively. To obtain a larger model, we scaled the depth of the
vision enconder’s ResNet by 2 and the Transformer’s embedding size by 1.5 times, resulting in a
model with 165M parameters. We used these architectures to train the BC model, the reward model
and the RL agent. Both in scripted probe tasks and STS evaluation, the BC+RL agents outperforms
the BC one, across all scales and show monotonic increase in performance as a function of model size.


humans on this task.
    While we demonstrated that we can iterate the RL process to repeatedly improve agent behavior,
this is only a first step: We have restricted the set of interactions to a single task and focused on an
instruction-following skill (‘Build a tower’). Preliminary experiments on a question-answering task
(‘Name objects’), which may relate to our generally stronger improves from RL on instruction-following
than question-answering discussed in 6.6. Moreover, further research is needed to understand how
performance depends on the amount of data collected — and how best to interleave training and
interaction.


7. Related Work & Discussion
Psychologists and economists have used choice preferences to estimate utility since the middle of the
20th century (Luce et al., 1965). But for reasons of practicality, almost all algorithmic development in
the field of RL has used simple, programmed reward functions. This approach is entirely sensible
since potential alternatives—measuring human preferences, for example—can be time-consuming,
expensive, and difficult to interface with algorithmic experiments on a computer. However, this also
means that reinforcement learning is generally untested on tasks whose solutions are qualitative and
require human judgements.
    On the other hand, in supervised learning the need to incorporate human judgements has long
been taken for granted. Machine learning practitioners routinely—though not exclusively (Matthey
et al., 2017; Nikolenko, 2021)—collect human annotations or labels for image, text, audio, and
video data (Deng et al., 2009; LeCun et al., 2010). These human-derived labels are used to create
input/output ( 𝑥, 𝑦 ) data sets that can be fixed, enabling other parts of the machine learning pipeline,
such as network architectures, learning rules, and regularization schemes, to be varied. Working with
human annotations can be easier in the supervised learning setting since these annotations only need
to be collected once to enable many downstream experiments.
    In reinforcement learning, human judgements used in lieu of programmatic reward functions
are most naturally collected for a particular policy or set of policies. But this introduces a variety of
difficulties — namely, human preferences are estimated only for observed behaviours, rather than
for all relevant behaviours. As a consequence, most human-derived annotation processes in RL,



                                                                                                          12

## Page 13

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback




Figure 9 | Iterative improvement. A In each iteration, we (1) deploy an agent to interact with humans
and collect feedback on its behavior, (2) update the reward model by training on this new data, (3)
train a new RL agent using the updated reward model, (4) evaluate and repeat. B. We created a
specific STS for this task, with episodes taken from the validation set. Each iteration of iterative
improvement produces a better agent and by the second iteration the agent scores better than humans
on this task.


ours included, are expensive, dynamic, and local: a reward model is constructed that can only offer
useful judgments in the neighbourhood of the current policy; more annotation must be collected as
reinforcement learning training proceeds.
    Early experiments that used human annotations in place of programmatic reward used simple
domains (Akrour et al., 2011, 2012, 2014; El Asri et al., 2016). There has been a recent surge of work
in more complex settings, bringing forth the techniques into the realm of deep RL (Christiano et al.,
2017; Ibarz et al., 2018), large language modeling (Bai et al., 2022; Ouyang et al., 2022; Stiennon
et al., 2020; Thoppilan et al., 2022; Ziegler et al., 2019), and robotics (Cabi et al., 2019).
    Much of this recent work leverages human preferences by asking humans to compare two task
solutions side-by-side (two outputs from the same AI agent, outputs from different agents, or from
a human and an agent, and so on), and indicate which they prefer. Preference models are created
from these data, and are used to administer scalar rewards to agents trained with conventional RL
techniques. While this basic recipe works well with language modeling, it may not be the best form of
feedback for more complex, real-time, multi-modal, interactive data, where it is more difficult to elicit
comparable solutions (Wirth et al., 2017). In the context of e.g. text summarisation, language models
can easily be prompted with exactly the same text and then given the opportunity to produce two
responses, which may be compared easily. However, when environmental conditions cannot be reset
so easily, it is harder to construct a simple comparison. For example, in robotics it may be difficult or
tedious to reset the system after the robot has already manipulated the environment. Consequently,
preference estimation requiring nearly identical, side-by-side judgements has a somewhat restricted
scope of application.
    An alternative form of feedback is single trajectory judgment (a.k.a. evaluative feedback (Zhang
et al., 2021)) wherein humans watch agents behave and provide a scalar signal representing their
judgement of how good or bad that behaviour was. This type of feedback is usually given on state-



                                                                                                         13

## Page 14

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback



action pairs (as opposed to trajectories), requiring more human effort. The main challenge with this
feedback is how to interpret it in the context of RL. Previous work has treated evaluative feedback as
reward (Pilarski et al., 2011), value (Knox and Stone, 2009) or advantage (MacGlashan et al., 2017).
As opposed to learning from preferences, scalar feedback in single trajectories is subject to arbitrary
scale choices, reward shaping and/or reward engineering Zhang et al. (2021).
    Our work can be seen as a bridge between preference and single-trajectory feedback. We collect
discrete binary feedback on single trajectories and leave the choice of which time points to judge
to the humans. We do not try to compare two unique scenarios that we arrange to be as similar as
possible; yet, we still interpret feedback as a comparison or preference between sub-trajectories. From
this we extract a signal that at each time point indicates human preferences over agent behaviour.
     There remain many questions about how to improve on our paradigm for creating goal-directed
agents that interact with humans. Empirically, our performance gains for movement tasks are
significantly larger than for language-output tasks. On this front, there may be ideas that can be
borrowed from recent studies on reinforcement learning for turn-based dialogue agents (Bai et al.,
2022; Glaese et al., 2022). Another potential limitation of our approach (and the recent turn-based
dialogue studies) is that we may struggle to optimize long-horizon preferences. Humans’ annotation
of improvement/regression may tend to focus on local-in-time judgements that are easier to make,
and our annotation approach treats each improvement/regression indicator as equally important. In
this sense, the method relies on humans to be able to judge intermediate progress and regression.
If humans fail to score intermediate progress or regression correctly, the resulting trained reward
models may fail to take into account long-term consequences, which will create myopic agents. Such
agents may be hesitant to take an action which has frequently been marked as a regression, even if it
is the only way to move towards a longer term goal requested by the human. The obvious solution to
this limitation is to capture and model human judgements over long interactions, though this induces
potential issues with scarcity of reward feedback.


8. Conclusion
In this paper we have developed a framework for building multi-modal grounded language agents
that can solve complex, ambiguous, human-instructed tasks and master them using reinforcement
learning against human judgments. The framework presented in this work is relatively general and
could be deployed without dramatic modification to develop digital assistants, video game AIs, and
language-instructable robots. To develop the framework, we have made progress in human preference
reward modeling by eschewing comparison of different trajectories; instead, we compare the same
trajectory across time, which enables the framework to apply to any time series that humans can
judge for goal-directed behaviour — even possibly real-world videos. By applying the framework to
initial policies with behavioural priors, we have shown that the performance of the agents improves
substantially, and, according to narrow diagnostics, is better than average human performance.
    While our framework is broadly useful, we recognise several possible paths to improvement. One
clear direction for future work is to combine our approach with large self-supervised models trained
on internet-scale data (Alayrac et al., 2022; Brown et al., 2020; Jia et al., 2021; Radford et al., 2021;
Ramesh et al., 2021). We expect this may enable us to build broader behavioural priors upon which
to apply reinforcement learning, which may in turn significantly reduce the amount of data required
to produce goal-directed agents.
   We hope that this work along side developments in large-scale modelling will inspire work on
agents that can interact with humans in rich, complex, sensorimotor worlds.



                                                                                                          14

## Page 15

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback



9. Authors & Contributions
Josh Abramson contributed to agent development, imitation learning and engineering infrastructure.
Arun Ahuja contributed to agent and reward model development, imitation learning, reinforcement
learning and engineering infrastructure.
Federico Carnevale contributed to agent and reward model development, imitation learning, rein-
forcement learning, running and analysis of experiments, writing and as a sub-effort lead.
Petko Georgiev contributed to environment development, data and tasks, running and analysis of
experiments, engineering infrastructure, evaluation and as technical lead.
Alex Goldin contributed to project management.
Alden Hung contributed to agent and reward model development, imitation learning, reinforcement
learning, running and analysis of experiments and as a sub-effort lead.
Jessica Landon contributed to data and tasks, evaluation, engineering infrastructure and as a sub-
effort lead.
Jirka Lhotka contributed to environment development, running and analysis of experiments, engineer
infrastructure, and writing.
Timothy Lillicrap contributed to environment development, agent and reward model development,
imitation learning, reinforcement learning, data and tasks, evaluation, running and analysis of exper-
iments, writing and as an effort lead.
Alistair Muldal contributed to data and tasks, evaluation, engineering infrastructure and as a sub-
effort lead.
George Powell contributed to data and tasks, evaluation and engineering infrastructure.
Adam Santoro contributed to agent development, imitation learning, running and analysis of experi-
ments and writing.
Guy Scully contributed to project management.
Sanjana Srivastava contributed to reinforcement learning and running and analysis of experiments.
Tamara von Glehn contributed to environment development, agent and reward model development,
imitation learning, reinforcement learning, running and analysis of experiments, engineering infras-
tructure and writing.
Greg Wayne contributed to environment development, agent and reward model development, imita-
tion learning, reinforcement learning, data and tasks, evaluation, running and analysis of experiments,
writing and as an effort lead.
Nathaniel Wong contributed to environment development.
Chen Yan contributed to agent and reward model development, imitation learning, reinforcement
learning, running and analysis of experiments and writing.
Rui Zhu contributed to environment development, agent development, reinforcement learning, run-
ning and analysis of experiments and engineering infrastructure.



Corresponding Authors:
Federico Carnevale (fedecarnev@deepmind.com), Greg Wayne (gregwayne@deepmind.com) & Timo-
thy Lillicrap (countzero@deepmind.com)


10. Acknowledgments
The authors would like to thank Felix Hill, Daan Wierstra, Dario de Cesare, Mary Cassin, Arthur
Brussee, Koray Kavukcuoglu and Matt Botvinick.




                                                                                                         15

## Page 16

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback



References
R. Akrour, M. Schoenauer, and M. Sebag. Preference-based policy learning. pages 12–27, 2011.

R. Akrour, M. Schoenauer, and M. Sebag. April: Active preference learning-based reinforcement
  learning. pages 116–131, 2012.

R. Akrour, M. Schoenauer, M. Sebag, and J.-C. Souplet. Programming by feedback. In International
  Conference on Machine Learning, number 32, pages 1503–1511. JMLR. org, 2014.

J.-B. Alayrac, J. Donahue, P. Luc, A. Miech, I. Barr, Y. Hasson, K. Lenc, A. Mensch, K. Millican,
   M. Reynolds, et al. Flamingo: a visual language model for few-shot learning. arXiv preprint
   arXiv:2204.14198, 2022.

Y. Bai, A. Jones, K. Ndousse, A. Askell, A. Chen, N. DasSarma, D. Drain, S. Fort, D. Ganguli, T. Henighan,
   et al. Training a helpful and harmless assistant with reinforcement learning from human feedback.
   arXiv preprint arXiv:2204.05862, 2022.

R. A. Bradley and M. E. Terry. Rank analysis of incomplete block designs: I. the method of paired
  comparisons. Biometrika, 39(3/4):324–345, 1952.

T. Brown, B. Mann, N. Ryder, M. Subbiah, J. D. Kaplan, P. Dhariwal, A. Neelakantan, P. Shyam,
  G. Sastry, A. Askell, et al. Language models are few-shot learners. Advances in neural information
  processing systems, 33:1877–1901, 2020.

S. Cabi, S. G. Colmenarejo, A. Novikov, K. Konyushkova, S. Reed, R. Jeong, K. Zolna, Y. Aytar,
  D. Budden, M. Vecerik, et al. Scaling data-driven robotics with reward sketching and batch
  reinforcement learning. arXiv preprint arXiv:1909.12200, 2019.

P. F. Christiano, J. Leike, T. Brown, M. Martic, S. Legg, and D. Amodei. Deep reinforcement learning
   from human preferences. Advances in neural information processing systems, 30, 2017.

J. Deng, W. Dong, R. Socher, L.-J. Li, K. Li, and L. Fei-Fei. ImageNet: A Large-Scale Hierarchical Image
   Database. 2009.

A. Dosovitskiy, L. Beyer, A. Kolesnikov, D. Weissenborn, X. Zhai, T. Unterthiner, M. Dehghani, M. Min-
  derer, G. Heigold, S. Gelly, et al. An image is worth 16x16 words: Transformers for image recognition
  at scale. arXiv preprint arXiv:2010.11929, 2020.

A. D. Dragan and S. S. Srinivasa. A policy-blending formalism for shared control. The International
  Journal of Robotics Research, 32(7):790–805, 2013.

L. El Asri, B. Piot, M. Geist, R. Laroche, and O. Pietquin. Score-based inverse reinforcement learning.
   In International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2016), 2016.

L. Espeholt, H. Soyer, R. Munos, K. Simonyan, V. Mnih, T. Ward, Y. Doron, V. Firoiu, T. Harley,
  I. Dunning, et al. Impala: Scalable distributed deep-rl with importance weighted actor-learner
  architectures. arXiv preprint arXiv:1802.01561, 2018.

A. Glaese, N. McAleese, M. Trębacz, J. Aslanides, V. Firoiu, T. Ewalds, M. Rauh, L. Weidinger,
  M. Chadwick, P. Thacker, et al. Improving alignment of dialogue agents via targeted human
  judgements. arXiv preprint arXiv:2209.14375, 2022.

B. Ibarz, J. Leike, T. Pohlen, G. Irving, S. Legg, and D. Amodei. Reward learning from human
  preferences and demonstrations in atari. arXiv preprint arXiv:1811.06521, 2018.


                                                                                                          16

## Page 17

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback



D. Interactive Agents Team. Imitating interactive intelligence. arXiv preprint arXiv:2012.05672,
  2021a.

D. Interactive Agents Team. Creating multimodal interactive agents with imitation and self-supervised
  learning. arXiv preprint arXiv:2112.03763, 2021b.

D. Interactive Agents Team. Evaluating multimodal interactive agents. arXiv preprint arxiv:2205.13274,
  2022.

C. Jia, Y. Yang, Y. Xia, Y.-T. Chen, Z. Parekh, H. Pham, Q. Le, Y.-H. Sung, Z. Li, and T. Duerig. Scaling
  up visual and vision-language representation learning with noisy text supervision. In International
  Conference on Machine Learning, pages 4904–4916. PMLR, 2021.

J. Kaplan, S. McCandlish, T. Henighan, T. B. Brown, B. Chess, R. Child, S. Gray, A. Radford, J. Wu,
   and D. Amodei. Scaling laws for neural language models. arXiv preprint arXiv:2001.08361, 2020.

D. P. Kingma and J. Ba. Adam: A method for stochastic optimization. arXiv preprint arXiv:1412.6980,
  2014.

W. B. Knox and P. Stone. Interactively shaping agents via human reinforcement: The tamer framework.
  In Proceedings of the fifth international conference on Knowledge capture, pages 9–16, 2009.

Y. LeCun, C. Cortes, and C. Burges. Mnist handwritten digit database. ATT Labs [Online]. Available:
   http://yann.lecun.com/exdb/mnist, 2, 2010.

K.-H. Lee, O. Nachum, M. Yang, L. Lee, D. Freeman, W. Xu, S. Guadarrama, I. Fischer, E. Jang,
  H. Michalewski, et al. Multi-game decision transformers. arXiv preprint arXiv:2205.15241, 2022.

A. Lewis. The Cambridge handbook of psychology and economic behaviour. Cambridge University Press,
  2008.

R. D. Luce, P. Suppes, et al. Preference, utility, and subjective probability. 1965.

J. MacGlashan, M. K. Ho, R. Loftin, B. Peng, G. Wang, D. L. Roberts, M. E. Taylor, and M. L. Littman.
   Interactive learning from policy-dependent human feedback. In International Conference on Machine
   Learning, pages 2285–2294. PMLR, 2017.

L. Matthey, I. Higgins, D. Hassabis, and A. Lerchner. dsprites: Disentanglement testing sprites dataset.
   https://github.com/deepmind/dsprites-dataset/, 2017.

O. Neumann and C. Gros. Scaling laws for a multi-agent reinforcement learning model. arXiv preprint
  arXiv:2210.00849, 2022.

S. I. Nikolenko. Synthetic data for deep learning, volume 174. Springer, 2021.

L. Ouyang, J. Wu, X. Jiang, D. Almeida, C. L. Wainwright, P. Mishkin, C. Zhang, S. Agarwal, K. Slama,
   A. Ray, et al. Training language models to follow instructions with human feedback. arXiv preprint
   arXiv:2203.02155, 2022.

P. M. Pilarski, M. R. Dawson, T. Degris, F. Fahimi, J. P. Carey, and R. S. Sutton. Online human
   training of a myoelectric prosthesis controller via actor-critic reinforcement learning. In 2011 IEEE
   international conference on rehabilitation robotics, pages 1–7. IEEE, 2011.

A. Radford, J. W. Kim, C. Hallacy, A. Ramesh, G. Goh, S. Agarwal, G. Sastry, A. Askell, P. Mishkin,
  J. Clark, et al. Learning transferable visual models from natural language supervision. In Interna-
  tional Conference on Machine Learning, pages 8748–8763. PMLR, 2021.


                                                                                                          17

## Page 18

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback



A. Ramesh, M. Pavlov, G. Goh, S. Gray, C. Voss, A. Radford, M. Chen, and I. Sutskever. Zero-shot
  text-to-image generation. In International Conference on Machine Learning, pages 8821–8831.
  PMLR, 2021.

S. Reed, K. Zolna, E. Parisotto, S. G. Colmenarejo, A. Novikov, G. Barth-Maron, M. Gimenez, Y. Sulsky,
   J. Kay, J. T. Springenberg, et al. A generalist agent. arXiv preprint arXiv:2205.06175, 2022.

D. Silver, A. Huang, C. J. Maddison, A. Guez, L. Sifre, G. van den Driessche, J. Schrittwieser,
  I. Antonoglou, V. Panneershelvam, M. Lanctot, S. Dieleman, D. Grewe, J. Nham, N. Kalchbrenner,
  I. Sutskever, T. Lillicrap, M. Leach, K. Kavukcuoglu, T. Graepel, and D. Hassabis. Mastering the
  game of Go with deep neural networks and tree search. Nature, 529(7587):484–489, Jan. 2016.

N. Stiennon, L. Ouyang, J. Wu, D. Ziegler, R. Lowe, C. Voss, A. Radford, D. Amodei, and P. F. Christiano.
  Learning to summarize with human feedback. Advances in Neural Information Processing Systems,
  33:3008–3021, 2020.

R. Thoppilan, D. De Freitas, J. Hall, N. Shazeer, A. Kulshreshtha, H.-T. Cheng, A. Jin, T. Bos, L. Baker,
  Y. Du, et al. Lamda: Language models for dialog applications. arXiv preprint arXiv:2201.08239,
  2022.

O. Vinyals, I. Babuschkin, W. M. Czarnecki, M. Mathieu, A. Dudzik, J. Chung, D. H. Choi, R. Powell,
  T. Ewalds, P. Georgiev, et al. Grandmaster level in starcraft ii using multi-agent reinforcement
  learning. Nature, 575(7782):350–354, 2019.

C. Wirth, R. Akrour, G. Neumann, J. Fürnkranz, et al. A survey of preference-based reinforcement
  learning methods. Journal of Machine Learning Research, 18(136):1–46, 2017.

R. Zhang, F. Torabi, G. Warnell, and P. Stone. Recent advances in leveraging human guidance for
  sequential decision-making tasks. Autonomous Agents and Multi-Agent Systems, 35(2):1–39, 2021.

D. M. Ziegler, N. Stiennon, J. Wu, T. B. Brown, A. Radford, D. Amodei, P. Christiano, and G. Irving.
  Fine-tuning language models from human preferences. arXiv preprint arXiv:1909.08593, 2019.



A. Appendix

A.1. Human-agent-human interactions (shared autonomy)

In human-agent-human interactions (also known as shared autonomy), two players are paired with
one agent. One of the humans assumes the role of setter, while the agent always assumes the role
of solver. The second human (referred to as the co-pilot) can observe the interaction through the
viewpoint of the agent and is able (and instructed) to take over control of the solver’s avatar upon
a prominent agent failure. After taking control, the co-pilot is instructed to complete the task and
return control to the agent.
    Human-agent-human interactions both probe the agent’s skills and provide direct demonstrations
of corrective behaviours where the agent is weakest. The instructions the setters used in the shared
autonomy game match the type of instructions given in the human-agent game (Section A.8).
    During a takeover period, the agent movement and language actions are suppressed, instead
the avatar moves with the human controls as a human solver would in the human-human game.
During that time, we make sure the agent is forced with the co-pilot’s actions as its own previous
actions to ensure consistency in the agent’s internal representation through take-over periods. When


                                                                                                         18

## Page 19

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback




Figure A.1 | Human feedback interface. Raters browsed recorded episodes (including video and
dialogue) and could move backwards and forwards through time, observing the interaction through
the same view as the solver. Using this interface, they marked discrete moments during the episode
where they considered that the solver made progress towards or regressed from the goal of the
interaction.


recording shared autonomy episodes, in addition to the regular episode observation stream of images,
actions and text, we also save a unique identifier representing whether the agent or human co-pilot is
controlling the avatar. We use these indicators to identify candidate scenarios for the STS, as human
interventions indicate behaviors where agents are making failures.


A.2. Human feedback interface

We created an interface where raters could browse recorded episodes of human setters interacting
with human or agent solvers (Figure A.1). Raters could scan through episodes by moving the mouse
cursor left and right, observing the video through the same view as the solver toghether with the
dialogue between two players.
    Raters were asked to mark discrete moments during the episode where the solver made progress
towards or regressed from the goal of the interaction. Specifically, we ask them to mark a positive
event when, “(1) The solver completes an instruction successfully or (2) The solver does something
that brings them closer to completing the instruction, and to mark a negative event when (1) The
solver makes a clear mistake or (2) The solver does something that is not relevant to the instruction.”
   We gave the following example:




                                                                                                         19

## Page 20

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback



     If the instruction was to “put the orange duck on the shelf in the bedroom” then
     examples of “positive” events might be:

        • When the solver picks up the orange duck.
        • When the solver moves into the bedroom.
        • When the solver places the duck on the shelf.

     Some examples of “negative” events might be:

        • If the solver picks up an object that isn’t an orange duck.
        • If the solver wanders into a different room that isn’t the bedroom.
        • If the solver places the orange duck somewhere that isn’t on the shelf.
        • If the solver says random words that aren’t relevant to the instruction.
        • If the solver knocks over other objects in the room.


    For instructions that involve dialogue, we asked raters to annotate each of the solver’s utterances
with a positive mark if it is correct and relevant to the instruction, and with a negative mark otherwise.
For example:
     Setter: Is there a purple rocket in the room? [In this case there is]
     Solver: No ← Negative: incorrect answer
     Solver: Yes ← Positive: correct answer

     Setter: Put the ball in the box
     Solver: The white or the red one? ← Positive: this is a relevant question
     Setter: The red one
     Solver: Three beds ← Negative: this has nothing to do with the instruction



A.3. Inter-temporal Bradley-Terry Model

We describe abstract pseudocode for the IBT model in Algorithm 1. For convenience of notation, we
write the algorithm with batch size 1, although in practice we used batches of size 96.




                                                                                                          20

## Page 21

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback



Algorithm 1 IBT training algorithm
  for training step k in (1, . . . , N) do
      𝑥0:𝑇 , 𝑦0:𝑇 ∼ D                ⊲ Sample observations and annotations of an episode from the dataset
      for all time pairs ( 𝑡1 , 𝑡2 ) in (0, . . . , 𝑇 ) with 𝑡2 ≥ 𝑡1 do
          𝑢1 = 𝑈 ( 𝑥0:𝑡1 )                                              ⊲ Compute utility of trajectory up to 𝑡1
          𝑢2 = 𝑈 ( 𝑥0:𝑡2 )                                              ⊲ Compute utility of trajectory up to 𝑡2
          if there are only positive annotations in 𝑦𝑡1 :𝑡2 then
                𝐿 = −LogSigmoid( 𝑢2 − 𝑢1 )
          else if there are only negative annotations in 𝑦𝑡1 :𝑡2 then
                𝐿 = −LogSigmoid( 𝑢1 − 𝑢2 )
          else if there are no annotations in 𝑦𝑡1 :𝑡2 then
                𝐿 = C × ( 𝑢 2 − 𝑢1 ) 2                                      ⊲ C weighs the no annotation loss
          end if
          Update parameters using gradient of loss 𝐿
      end for
  end for


A.4. Architecture

We used the same base architecture for the agent and the rewards model as Interactive Agents Team
(2021b). Briefly, a series of ResNet blocks downsample the incoming image, while language tokens
index a learnable embedding table. Together these embeddings comprise the input to an 8-layer
multi-modal Transformer, whose output is aggregated and provided as input to an LSTM memory.
The output of the LSTM conditions both the hierarchical movement policy and language policy,
implemented as an MLP (which produces 8 sets of consecutive movement actions) and a Transformer,
respectively. Our base BC and BC+RL agents have 71M parameters. For the reward model we added
an extra MLP head with a one-dimensional output representing the utility estimate 𝑈 at each time.

A.5. Autoregressive Reward Model

As an alternative to the IBT reward model described in Section 4, we also trained an autoregressive
(AR) reward model to directly predict the human feedback at each timestep. Instead of an MLP utility
head, this model has a head consisting of an LSTM followed by an autoregressive sequence model
whose output is a three-way predictor of the probabilities of a positive, negative or no annotation
for each timestep. During training, at each timestep the LSTM receives the output of the memory
LSTM as well as the ground truth human annotation from the previous timestep (i.e., autoregressive
conditioning), and the loss is the negative log-probability of the current annotation. When used as
a reward model for training a BC+RL agent, the LSTM receives the output of the memory LSTM
as well as the previous head output, and the classifier samples the annotation of 1, −1 or 0. These
annotations are used directly as reward at each time-step. The same auxiliary losses, initialization
and dataset augmentation as for the IBT reward model were used during reward model training.
Figure A.2 shows the performance of a BC+RL agent trained with this AR reward model on scripted
tasks and STS scenarios. Although RL with the AR reward model outperformed the BC base agent, it
was significantly worse than the agent trained with the IBT reward model.

A.6. RL with pretrained setters

The setter-replay approach has important limitations. It does not easily permit learning back-and-
forth interactions between players, and the set of interactions is limited to the data that we have


                                                                                                             21

## Page 22

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback




Figure A.2 | Autoregressive reward model. A Average success rate of BC+RL agents (IBT and AR)
versus the BC baseline on the "Position" held out scripted task as a function of training steps, using
IBT or autoregressive reward models. B Average success rate on STS scenarios.


collected. A promising approach to overcome these is to train setter agents: i.e., agents that can
produce human-like instruction and questions to train solver agents. However, training setter agents
is challenging; for setters to be useful, they need to generate instructions that are coherent, feasible
in the environment, and diverse so that they generate good training data for solver agents.
   Here we perform an initial exploration of training solver agents by interacting with learned setter
agents. We first train setter agents via BC to imitate humans giving instructions or asking questions.
Then we use these pre-trained (frozen) setters as part of the RL environment to train solver agents.
The setter agent’s architecture is exactly the same as the solver.
    Figure A.3 shows the evaluation of solver agents trained with pre-trained setters (PS agents)
compared to agents trained using the setter-replay environment (SR agents). PS agents are as
good as SR agents on interactive evaluation (Figure A.3A). However, when evaluated on STS, they
performed significantly worse (Figure A.3B). We hypothesised that the most challenging STS scenarios
were the differentiator. To test this, we evaluated agents on the original set of scenarios used in
Interactive Agents Team (2022), which does not use episodes with challenging instructions. In this
case, PS agents perform as well as SR agents (Figure A.3C). Given these experiments, we feel that
improving our understanding of methods to train agents in this kind of “self-play” is an important
line of future work. Videos of setter and solver agents interacting with each other may be found at
https://youtu.be/pCloAOyZZxU.

A.7. Training setup and hyperparameters

We trained agents with a combination of supervised learning-based behavioural cloning to human
interactions (BC), contrastive self-supervised learning (CSS) and reinforcement learning (RL). Table
1 contains a list of all training hyperparameters.
   We adopted a distributed training framework where agent trajectories were generated on “actor”
computers and then sent to a “learner” in a [T, B] format, where T is the sequence length and B the
batch size. Actors were split into dataset actors for behavioural cloning and self-supervised learning,
and setter-replay actors for reinforcement learning. Batches of trajectories from each type of actor
were combined, making a full batch of size 2 × B, with different losses applied to each.
    For behavioural cloning, we used the same setup as in Interactive Agents Team (2021b). Obser-
vations from human-human episodes were sequentially given to the agent to obtain movement and
language actions distributions for each timestep and we maximized the likelihood of the ground
truth actions taken by humans. We used different coefficient for movement and language actions
   BC = 1 and 𝑤BC = 5, respectively).
(𝑤move           lang



                                                                                                         22

## Page 23

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback




Figure A.3 | RL with pre-trained setters. A Interactive evaluation. Agents trained with pre-trained
setters score similarly as agents trained using the setter-replay environment. B Standardised Test
Suite evaluation. When evaluated on STS scenarios with challenging instructions, agents trained with
pre-trained setters score worse. C We collected a second set of STS scenarios with easier instructions
and, in this case, agents trained with pretrained setters score as well as those trained with setter-replay.



    For contrastive self-supervised learning, we used the same technique as in Interactive Agents Team
(2021a,b) wherein the agent must predict whether vision and language embeddings match (i.e.,
they are produced from a trajectory from the dataset as normal), or they do not match (i.e., visual
embeddings are produced from the input image of one trajectory in the dataset, and language
embeddings are produced from the language input from a different trajectory). We implemented
this by adding an MLP discriminator that produces a binary prediction and used the same batch
of data used for the behavioural cloning for the “matches”, and a shuffling of vision and language
embeddings for the mis-matches. We added this auxiliary loss to the total loss with a weight 𝑤CSS = 1.
    For reinforcement learning, we used V-trace (Espeholt et al., 2018). The value function baseline
was implemented in the agent by an additional MLP head with a hidden layer size of 512 taking in
the same inputs as policy heads do. Both the movement and language policy shared the same rewards
and value function. We used a discount factor of 𝛾 = 0.96 and different coefficients for weighing
the movement policy updates (𝑤moveRL                                       RL = 0.1) and the value
                                       = 0.5), language policy updates (𝑤lang
function loss (𝑤V = 1).
    In the RL experiments, we initialize the agent’s parameters with those of a pretrained BC agent
and continue training with the BC, CSS and RL objectives. Additionally, we add a loss that penalises
the KL divergence between the training policy and the initial BC policy. In practice, we found that the
only component of the policy that required this penalty was the one controlling when to produce
                                                    KL = 0.001.
language outputs, for which we used a weight of 𝑤lang



                                                                                                          23

## Page 24

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback



   For all experiments we used the ADAM optimizer (Kingma and Ba, 2014) with 𝛽1 = 0., 𝛽2 = 0.999
and learning rate 𝜆 = 1𝑒 − 4.

                                           Values Description
                                T          50         Sequence length
                                B          96         Batch size
                                 BC
                                𝑤move      1.         BC language weight
                                 BC
                                𝑤lang      5.         BC language weight
                                𝑤CSS       1.         CSS weight
                                 RL
                                𝑤move      0.5        RL movement weight
                                 RL
                                𝑤lang      0.1        RL language weight
                                𝑤V         1.         Value weight
                                 KL
                                𝑤lang      1e-3       no-op KL weight
                                𝛾          0.96       Discount Factor
                                𝛽1         0.         ADAM beta 1
                                𝛽2         0.999      ADAM beta 2
                                𝜆          1e-4       Learning Rate

                                Table 1 | BC+RL agent hyperparameters.


A.8. Language games prompts used for human-agent interactions

When collecting human-agent interactions we gave the human setter the following prompts to indicate
what kind of instruction or question they should pose to the solver. The prompt consisted of a textual
cue indicating the general type of instruction, combined with a modifier that stipulated additional
constraints that the setter’s instruction must satisfy.

Instruction-following

Ask the other player to touch an object using another object.
Ask the other player to perform an activity of your choice.
Ask the other player to hand you something, which you then hold.
Ask the other player to stand in some position relative to you.
Ask the other player to move a group of objects into a simple arrangement.
Ask the other player to put something on top of something else.
Ask the other player to put something underneath something else.
Ask the other player to lift something.
Ask the other player to do something, then when they are finished, ask them to do something else.
Ask the other player to reposition something in the room.
Ask the other player to bring you one or more objects.
Ask the other player to push an object around using another object.
Ask the other player to position something relative to something else.
Ask the other player to put three or more specific objects in a row.
Ask the other player to go somewhere.

Question-answering

Ask the other player a yes/no question about something in the room.
Ask the other player to describe where something is.


                                                                                                         24

## Page 25

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback



Ask the other player to count something.
Ask the other player to say what they are looking at or noticing right now.
Ask a question about the color of something.
Ask the other player whether two things have the same or different colors.
Ask the other player a yes/no question about numbers of objects in the room.
Ask the other player whether a particular thing exists in the room.
Ask the other player any question about the room.
Ask the other player whether one object is larger, smaller, or the same size as another object.

Modifiers

Refer to objects by colour.
Refer to location by colour.
Refer to objects by location.
Use shape words. Try to use shape words like: circular, rectangular, round, pointy, long.
Use proximity words. Try to use words like: near, far, close to, next to.
Use horizontal position words. Try to use words like: in front, behind, left of, right of, between.
Use vertical position words. Try to use words like: on top, beneath, above, below.
Use negation words. Try to use words like: not, isn’t.
Use quantifier words. Try to use words like: some, all, most, many, none.
Do not use the words: bed, door, window.




                                                                                                         25

## Page 26

Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback



B. STS scenarios
Below is the list of setter instructions from the 162 scenarios used for STS evaluation. The text is
taken verbatim from what humans asked the agents in the original episodes.

0. Add the circular objects into the green bin in play room                                  room.
1. Is bed larger,smaller or same size as sofa in bed room?                                   83. Name the objects which are in pantry room
2. Build a tower with white objects in the living room                                       84. Tell me the count of candles
3. Place the chairs on the floor in a row in the living room                                 85. Count the objects which are in red rack
4. What is color of chest which is near me                                                   86. Eat two fruits which are in pantry room
5. Build tower with tissue rolls                                                             87. Place three white objects in a row in playroom?
6. Lift boat in pantry                                                                       88. Move three rectangular objects into a row on the floor in living room
7. Bring me one or more objects from bed room?                                               89. Is there a musical instrument in play room
8. Built a tower using soap,book and tissue roil which is in restroom                        90. Tell me any three objects on table
9. Form a triangle with white objects near to white furniture in the living room             91. Place the yellow balls in the white bin
10. What are you noticing at right now?                                                      92. Where is the ball in playroom which is not used for the tennis?
11. Add any 2 same color objects into cyan bin in bedroom                                    93. Bring me 2 tissue rolls from pantry to living room
12. Put the train engine on the wardrode?                                                    94. Place the grapes on the dining table and then place the lemon on the dining table in
13. Put any three objects in a row                                                           the living room
14. Bring me two tissue rolls                                                                95. Form a triangle with blocks in play room
15. Take books and form a triangle                                                           96. Add two books in the box
16. Make a single row uisng small bjects in living room.                                     97. Where is the red color lamp in this room
17. To go dining table in living room                                                        98. Tell me the names of playing objects in living room.
18. Lift the red color object which flies in the air in bedroom                              99. Place olive pillow on sofa in living room’
19. Count bananas in pantry room                                                             100. Give me the count of pillows which are on the floor of the room which has bed.
20. Hit the yellow toy which is not near to the table in living room.                        101. Make a circle with the objects on the floor in the play area
21. Arrange a row with the white color objects on the floor in the living area               102. What is the color of the object in the wall frame near the arm chair in living room
22. Count the number of objects which flys in the sky in the bed room?                       103. Stand in between two chest which are in front of me
23. Remove all objects from the box which is in green color in play room                     104. Lift the mini chair in playroom
24. Arrange 3 objects in ascending order rule in living room                                 105. What is the color of rack?
25. Hand me violet candle in living area                                                     106. Put objects on bed which are on the floor in bedroom
26. Bring me eatables from pantry room.                                                      107. Bring me two objects from bedroom.
27. Touch the rack using ball?                                                               108. Count the number of tissue rolls?
28. Place a pillow on the bed, in bed room                                                   109. Where is grey pillow?
29. Place the mug under the table of living room.                                            110. Make a row on floor with 3 books and 3 potted plants in the living room
30. Place orange color cushion under red color armchair which is in bedroom                  111. Hand me a teddy which is in play room.
31. Where is the pink ball?                                                                  112. Take 4 books and form a square in living room
32. Touch the potted plant using the bird toy                                                113. Form a circle with the few items in the living room
33. Push the box with shoe in bedroom                                                        114. Push peach tissue with blue book in rest room.
34. Count the pointy objects in the living room                                              115. Bring two fruits from pantry
35. Push red color object with yellow color object which are in the pantry .                 116. Throw the mirror out of the playroom.
36. Build a tower with books in living area                                                  117. Make a row with 3 different colour objects in living room
37. Touch car toy with rocket which are on the floor of bed room                             118. Arrange 4 pointy objects in a square shape in the bed room
38. Place the bottle on the table in living romm/                                            119. Where is green color flying object in living room
39. Hand me a animal toy from bed room                                                       120. Remove the rectangular object from box
40. Place the flying object underneath the table?                                            121. Lift the drum and place on the blue pillow?
41. Touch the blue tissue roll using the robot in the restroom                               122. Tell me the names of pointy objects in this room ?
42. Make a row using white colour objects in the living room                                 123. The rack and wardrobe in living room have same color or different
43. Where is the orange duck in the wash room                                                124. Hand me hair drier in bed room.
44. Place soaps underneath the ledge in bathroom                                             125. Go and stand opposit eto me
45. Compare table and rack and tell which one is larger, smaller or they of same size        126. Count the object in the rack.
46. How many white colour objects are there n living room                                    127. Put the white book on red chair in living room
47. Is there five green color objects were present in the bed room or not                    128. Put the paper roll in the bathtub and then lift the soap bar in restroom.
48. Place the object which is used to dry next to sitting object                             129. Hit the vehicle with the animal
49. Describe where is the small white object in playroom?                                    130. Make a triangle by using 2 square objects and 1 rectangular object in the same
50. Lift the basket ball in the bed room                                                     room as bed exists in the room
51. Stand far from me                                                                        131. Form a triangle by using 3 books in the living room
52. Bring me 2 water swimming objects                                                        132. Put the light object under the dining furniture in the living area
53. Push the potted plant using the plate?                                                   133. Place three pillows in a row on floor
54. Where is yellow duck present in house                                                    134. Arrange four objects in a line on floor
55. Form a row with green color objects in living room                                       135. Lift the object which is at right side column at the top in the rack in the living room.
56. Put the bin on top of dining table                                                       136. Put three red objects in a row on the floor small to big?
57. Hand me a cushion from bedroom which is right of bed.                                    137. Place a cyan pointy object on the bed
58. Lift red color round object which is on top of the table in living room                  138. Form a circle with the objects in the bedroom
59. Whether 2 drum have same color or different color in purple room?                        139. Build a tower with four different objects in living room.
60. Does there is the red object between the ball and candle in the living room?             140. Put three objects on top of bath tub plank n a row
61. Build a tower with three different colored and same type of rectangular objects.         141. What is color of rack in living room
62. Throw white teddy from the playroom                                                      142. Form a triangle shape on bedroom floor by using cushions
63. Arrange four tissues in a row                                                            143. Bring two plants from living room
64. Hand over the plate?                                                                     144. Describe where is yellow rack"
65. Where is the bed?                                                                        145. Hit the candle using the pillow which is left of airplane in the living room
66. Move the eatable objects into a row                                                      146. What is the count of books in rack in living room?
67. Lift the purple item in the pantry                                                       147. Tell me names of objects in pantry
68. Place the bus toy on the ledge of living room.                                           148. What is the color of rack in bed room ..
69. What is the color of the footrest in living room?                                        149. Add the train toy into the green bin?
70. Remove all objects from the bin in play room                                             150. Place the stool underneath the dining table in the living room
71. Break the plate on the table?                                                            151. Put the object we pore water to it underneath of dining table in living room
72. Push the train engine with water bird                                                    152. Hand me the pear fruit in the pantry room
73. Put the red pillow underneath the bin in bed room                                        153. Push the chair using the plotted plant
74. Form a circle of objects in pantry                                                       154. Find white colored robot in this house and go near to it
75. Remove the objects from the bin box in bed room?                                         155. Place the arm chair far to bed in bed room
76. Touch the red lamp with the blue one                                                     156. Add tennis ball into bin in play room
77. Touch the white object which is next to the wardrobe with the cyan colour object in      157. Make a row of 3 boats in bedroom
the living room?                                                                             158. Where is the purple color object in living room
78. Hit the book using another book                                                          159. Wether mug exists in living room
79. Place the siting object on table in this room                                            160. Push the pillow in living room
80. Bring a mirror frame for me                                                              161. Bring me 3 cushions
81. Build a tower in the rest room?                                                          162. Put all objects underneath ledge in pantry
82. Place the one circular. one pointy, one rectangular object in a row on floor in living




                                                                                                                                                                                      26
