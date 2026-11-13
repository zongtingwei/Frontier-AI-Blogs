# Emergence of Grounded Compositional Language in Multi-Agent Populations

Source: https://arxiv.org/pdf/1703.04908

## Page 1

Emergence of Grounded Compositional Language in Multi-Agent Populations

                                                                       Igor Mordatch                                          Pieter Abbeel
                                                                          OpenAI                                               UC Berkeley
                                                               San Francisco, California, USA                            Berkeley, California, USA




                                                                     Abstract                                    Recently there has been a surge of renewed interest in the




arXiv:1703.04908v2 [cs.AI] 24 Jul 2018
                                                                                                              pragmatic aspects of language use and it is also the focus
                                           By capturing statistical patterns in large corpora, machine        of our work. We adopt a view of (Gauthier and Mordatch
                                           learning has enabled significant advances in natural language      2016) that an agent possesses an understanding of language
                                           processing, including in machine translation, question an-
                                                                                                              when it can use language (along with other tools such as
                                           swering, and sentiment analysis. However, for agents to in-
                                           telligently interact with humans, simply capturing the statis-     non-verbal communication or physical acts) to accomplish
                                           tical patterns is insufficient. In this paper we investigate if,   goals in its environment. This leads to evaluation criteria that
                                           and how, grounded compositional language can emerge as a           can be measured precisely and without human involvement.
                                           means to achieve goals in multi-agent populations. Towards            In this paper, we propose a physically-situated multi-
                                           this end, we propose a multi-agent learning environment and        agent learning environment and learning methods that bring
                                           learning methods that bring about emergence of a basic com-        about emergence of a basic compositional language. This
                                           positional language. This language is represented as streams       language is represented as streams of abstract discrete sym-
                                           of abstract discrete symbols uttered by agents over time, but      bols uttered by agents over time, but nonetheless has a co-
                                           nonetheless has a coherent structure that possesses a defined
                                           vocabulary and syntax. We also observe emergence of non-
                                                                                                              herent structure that possesses a defined vocabulary and syn-
                                           verbal communication such as pointing and guiding when             tax. The agents utter communication symbols alongside per-
                                           language communication is unavailable.                             forming actions in the physical environment to cooperatively
                                                                                                              accomplish goals defined by a joint reward function shared
                                                                                                              between all agents. There are no pre-designed meanings as-
                                                                 Introduction                                 sociated with the uttered symbols - the agents form concepts
                                                                                                              relevant to the task and environment and assign arbitrary
                                         Development of agents that are capable of communication              symbols to communicate them.
                                         and flexible language use is one of the long-standing chal-
                                                                                                                 There are similarly no explicit language usage goals, such
                                         lenges facing the field of artificial intelligence. Agents need
                                                                                                              as making correct utterances, and no explicit roles agents
                                         to develop communication if they are to successfully coor-
                                                                                                              are assigned, such as speaker or listener, or explicit turn-
                                         dinate as a collective. Furthermore, agents will need some
                                                                                                              taking dialogue structure as in traditional language games.
                                         language capacity if they are to interact and productively
                                                                                                              There may be an arbitrary number of agents in a popula-
                                         collaborate with humans or make decisions that are inter-
                                                                                                              tion communicating at the same time and part of the dif-
                                         pretable by humans. If such a capacity were to arise artifi-
                                                                                                              ficulty is learning to refer specific agents. A population
                                         cially, it could also offer important insights into questions
                                                                                                              of agents is situated as moving particles in a continuous
                                         surrounding development of human language and cognition.
                                                                                                              two-dimensional environment, possessing properties such as
                                            But if we wish to arrive at formation of communication            color and shape. The goals of the population are based on
                                         from first principles, it must form out of necessity. The ap-        non-linguistic objectives, such as moving to a location and
                                         proaches that learn to plausibly imitate language from ex-           language arises from the need to coordinate on those goals.
                                         amples of human language, while tremendously useful, do              We do not rely on any supervision such as human demon-
                                         not learn why language exists. Such supervised approaches            strations or text corpora.
                                         can capture structural and statistical relationships in lan-
                                         guage, but they do not capture its functional aspects, or               Similar to recent work,we formulate the discovery the ac-
                                         that language happens for purposes of successful coordina-           tion and communication protocols for our agents jointly as
                                         tion between humans. Evaluating success of such imitation-           a reinforcement learning problem. Agents perform physical
                                         based approaches on the basis of linguistic plausibility also        actions and communication utterances according to an iden-
                                         presents challenges of ambiguity and requirement of human            tical policy that is instantiated for all agents and fully de-
                                         involvement.                                                         termines the action and communication protocols. The poli-
                                                                                                              cies are based on neural network models with an architec-
                                         Copyright c 2018, Association for the Advancement of Artificial      ture composed of dynamically-instantiated recurrent mod-
                                         Intelligence (www.aaai.org). All rights reserved.                    ules. This allows decentralized execution with a variable

## Page 2

number of agents and communication streams. The joint               has recently argued for in (Gauthier and Mordatch 2016;
dynamics of all agents and environment, including discrete          Lake et al. 2016; Lazaridou, Pham, and Baroni 2016). Prag-
communication streams are fully-differentiable, the agents’         matic language use has been proposed in the context of two-
policy is trained end-to-end with backpropagation through           player reference games (Golland, Liang, and Klein 2010;
time.                                                               Vogel et al. 2014; Andreas and Klein 2016) focusing on
   The languages formed exhibit interpretable compositional         the task of identifying object references through a learned
structure that in general assigns symbols to separately refer       language. (Winograd 1973; Wang, Liang, and Manning
to environment landmarks, action verbs, and agents. How-            2016) ground language in a physical environment and fo-
ever, environment variation leads to a number of specialized        cusing on language interaction with humans for comple-
languages, omitting words that are clear from context. For          tion of tasks in the physical environment. In such a prag-
example, when there is only one type of action to take or           matic setting, language use for communication of spatial
one landmark to go to, words for those concepts do not form         concepts has received particular attention in (Steels 1995;
in the language. Considerations of the physical environment         Ullman, Xu, and Goodman 2016).
also have an impact on language structure. For example, a              Aside from producing agents that can interact with hu-
symbol denoting go action is typically uttered first because        mans through language, research in pragmatic language un-
the listener can start moving before even hearing the desti-        derstanding can be informative to the fields of linguistics and
nation. This effect only arises when linguistic and physical        cognitive science. Of particular interest in these fields has
behaviors are treated jointly and not in isolation.                 been the question of how syntax and compositional structure
   The presence of a physical environment also allows for           in language emerged, and why it is largely unique to human
alternative strategies aside from language use to accom-            languages (Kirby 1999; Nowak, Plotkin, and Jansen 2000;
plish goals. A visual sensory modality provides an alterna-         Steels 2005). Models such as Rational Speech Acts (Frank
tive medium for communication and we observe emergence              and Goodman 2012) and Iterated Learning (Kirby, Griffiths,
of non-verbal communication such as pointing and guiding            and Smith 2014) have been popular in cognitive science and
when language communication is unavailable. When even               evolutionary linguistics, but such approaches tend to rely on
non-verbal communication is unavailable, strategies such as         pre-specified procedures or models that limit their general-
direct pushing may be employed to succeed at the task. It is        ity.
important to us to build an environment with a diverse set of
                                                                       The recent work that is most similar to ours is the applica-
capabilities which language use develops alongside with.
                                                                    tion of reinforcement learning approaches towards the pur-
   By compositionality we mean the combination of mul-
                                                                    poses of learning a communication protocol, as exemplified
tiple words to create meaning, as opposed to holistic lan-
                                                                    by (Bratman et al. 2010; Foerster et al. 2016; Sukhbaatar,
guages that have a unique word for every possible meaning
                                                                    Szlam, and Fergus 2016; Lazaridou, Peysakhovich, and Ba-
(Kirby 2001). Our work offers insights into why such com-
                                                                    roni 2016).
positional structure emerges. In part, we find it to emerge
when we explicitly encourage active vocabulary sizes to be
small through a soft penalty. This is consistent with analy-                        Problem Formulation
sis in evolutionary linguistics (Nowak, Plotkin, and Jansen
2000) that finds composition to emerge only when number             The setting we are considering is a cooperative partially ob-
of concepts to be expressed becomes greater than a factor           servable Markov game (Littman 1994), which is a multi-
of agent’s symbol vocabulary capacity. Another important            agent extension of a Markov decision process. A Markov
component leading to composition is training on a variety of        game for N agents is defined by set of states S describ-
tasks and environment configurations simultaneously. Train-         ing the possible configurations of all agents, a set of ac-
ing on cases where most information is clear from context           tions A1 , ..., AN and a set of observations O1 , ..., ON for
(such as when there is only one landmark) leads to forma-           each agent. Initial states are determined by a distribution
tion of atomic concepts that are reused compositionally in          ρ : S 7→ [0, 1]. State transitions are determined by a function
more complicated cases.                                             T : S × A1 × ... × AN 7→ S. For each agent i, rewards are
                                                                    given by function ri : S × Ai 7→ R, observations are given
                      Related Work                                  by function oi : S 7→ Oi . To choose actions, each agent i
Recent years have seen substantial progress in practical            uses a stochastic policy π i : Oi × Ai 7→ [0, 1].
natural language applications such as machine translation              In this work, we assume all agents have identical action
(Sutskever, Vinyals, and Le 2014; Bahdanau, Cho, and Ben-           and observation spaces, and all agents act according to the
gio 2014), sentiment analysis (Socher et al. 2013), document        same policy π and receive a shared reward. We consider a fi-
summarization (Durrett, Berg-Kirkpatrick, and Klein 2016),          nite horizon setting, with episode length T . In a cooperative
and domain-specific dialogue (Dhingra et al. 2016). Much            setting, the problem is to find a policy that maximizes the
of this success is a result of intelligently designed statistical   expected shared return for all agents, which can be solved as
models trained on large static datasets. However, such ap-          a joint minimization problem:
proaches do not produce an understanding of language that
can lead to productive cooperation with humans.                                                      T X
                                                                                                    X N              
   An interest in pragmatic view of language understand-               max R(π),      where R(π) = E     r(sti , ati )
ing has been longstanding (Austin 1962; Grice 1975) and                  π
                                                                                                            t=0 i=0

## Page 3

To aid in accomplishing goals, each agent has internal re-
                                                                   current memory bank m that is also private and not observed
                                                                   by other agents. This memory bank has no pre-designed be-
                                                                   havior and it is up to the agents to learn to utilize it appro-
                                                                     ..
                                                                   priately.    ..
                                                                    The full state of the environment  is given by s =
                                                                     x1,...,(N +M ) c1,...,N m1,...,N g1,...,N ∈ S. Each agent
                                                                   observes physical states of all entities in the environment,
                                                                   verbal utterances of all agents, and its own private mem-
                                                                   ory
                                                                    l and goal vector. The observation
                                                                                                             for agent i is oi (s) =
                                                                     i x1,...,(N +M ) c1,...,N mi gi . Where i xj is the observa-
                                                                     ..         ..
                                                                   tion of entity j’s physical state in agent i’s reference frame
                                                                   (see
                                                                      l Appendix for details). More intricate observation mod-
                                                                   els are possible, such as physical observations solely from
                                                                   pixels or verbal observations from a single input channel.
                                                                   These models would require agents learning to perform vi-
    Figure 1: An example of environments we consider.              sual processing and source separation, which are orthogo-
                                                                   nal to this work. Despite the dimensionality of observations
                                                                   varying with the number of physical entities and communi-
    Grounded Communication Environment                             cation streams, our policy architecture as described in Sec-
                                                                   tion allows a single policy parameterization across these
                                                                                 ..                                       ..
As argued in the introduction, grounding multi-agent com-          variations.
munication in a physical environment is crucial for interest-
ing communication behaviors to emerge. In this work, we
consider a physically-simulated two-dimensional environ-                                               π
ment in continuous space and discrete time. This environ-
ment consists of N agents and M landmarks. Both agent and                    ..              ..        ..     ..       ..
landmark entities inhabit a physical location in space p and
                                                                               ..                      π
                                                                                                                         ..             ..
posses descriptive physical characteristics, such as color and
shape type. In addition, agents can direct their gaze to a loca-                                       θ
tion v.Agents can act to move in the environment and direct
                                                                                                  π
their gaze, but may also be affected by physical interactions                ..                                        ..
with other agents. We denote the physical state of an entity                   ..         ..      ..        ..           ..
(including descriptive characteristics) by x and describe its                                     π
precise details and transition dynamics in the Appendix.                                                                                ..
   In addition to performing physical actions, agents utter                                        θ
verbal communication symbols c at every timestep. These
utterances are discrete elements of an abstract symbol vo-                   ..                                        ..
cabulary C of size K. We do not assign any significance or
meaning to these symbols. They are treated as abstract cate-
gorical variables that are emitted by each agent and observed
by all other agents. It is up to agents at training time to as-
                                                                   Figure 2: The transition dynamics of N agents from time
sign meaning to these symbols. As shown in Section , these
                                                                   t − 1 to t. Dashed lines indicate one-to-one dependencies
symbols become assigned to interpretable concepts. Agents
                                                                   between agents and solid lines indicate all-to-all dependen-
may also choose not to utter anything at a given timestep,
                                                                   cies.
and there is a cost to making an utterance, loosely represent-
ing the metabolic effort of vocalization. We denote a vector
representing one-hot encoding of symbol c with boldface c.
   Each agent has internal goals specified by vector g that             Policy Learning with Backpropagation
are private and not observed by other agents. These goals          Each agent acts by sampling actions from a stochastic pol-
are grounded in the physical environment and include tasks         icy π, which is identical for all agents and defined by pa-
such as moving to or gazing at a location. These goals may         rameters θ. There are several common options for finding
involve other agents (requiring the other agent to move to         optimal policy parameters. The model-free framework of Q-
a location, for example) but are not observed by them and          learning can be used to find the optimal state-action value
thus necessitate coordination and communication between            function, and employ a policy that acts greedily to accord-
agents. Verbal utterances are one tool which the agents can        ing to the value function. Unfortunately, Q function dimen-
use to cooperatively accomplish all goals, but we also ob-         sionality scales quadratically with communication vocabu-
serve emergent use of non-verbal signals and altogether non-       lary size, which can quickly become intractably large. Alter-
communicative strategies.                                          natively it is possible to directly learn a policy function using

## Page 4

a




model-free policy gradient methods, which use sampling to
                                                               a           o          m 1
estimate the gradient of policy return dRdθ . The gradient es-
timates from these methods can exhibit very high variance                  c          FCC
                                                                               1
and credit assignment becomes an especially difficult prob- C
lem in the presence of sequential communication actions.                  ..          ..        pool
                                                                                                             c
   Instead of using model-free reinforcement learning meth-                c          FCC                                a
                                                                               N
ods, we build an end-to-end differentiable model of all agent                                                    m 0
and environment state dynamics over time and calculate dR  dθ                         m N                                u
with backpropagation. At every optimization iteration, we                  g                                     FCa
sample a new batch of 1024 random environment instan-                                                                    c
tiations and backpropagate their dynamics through time to
calculate the total return gradient. Figure 2 shows the de-                x   1
                                                                                      FCX
pendency chain between two timesteps. A similar approach
was employed by (Foerster et al. 2016; Sukhbaatar, Szlam,
                                                                          ..          ..        pool
                                                                                                             x
and Fergus 2016) to compute gradients for communication                    x   N+M
                                                                                      FCX
actions, although the latter still employed model-free meth-
ods for physical action computation.
   The physical state dynamics, including discontinuous            Figure 3: Overview of our policy architecture, mapping ob-
contact events can be made differentiable with smoothing.          servations to actions at every point time time. FC indicates a
However, communication actions require emission of dis-            fully-connected processing module that shares weights with
crete symbols, which present difficulties for backpropaga-         all others of its label. pool indicates a softmax pooling layer.
tion.

Discrete Communication and Gumbel-Softmax
                                                                   number of communication streams) and number of physi-
Estimator                                                          cal entities can vary between environment instantiations. To
In order to use categorical communication emissions c in           support this, the policy instantiates a collection of identi-
our setting, it must be possible to differentiate through          cal processing modules for each communication stream and
them. There has been a wealth of work in machine learn-            each observed physical entity. Each processing module is
ing on differentiable models with discrete variables, but          a fully-connected multi-layer perceptron. The weights be-
we found recent approach in (Jang, Gu, and Poole 2016;             tween all communication processing and physical observa-
Maddison, Mnih, and Teh 2016) to be particularly effective         tion modules are shared. The outputs of individual process-
in our setting. The approach proposes a Gumbel-Softmax             ing modules are pooled with a softmax operation into feature
distribution, which is a continuous relaxation of a discrete       vectors φc and φx for communication and physical observa-
categorical distribution. Given K-categorical distribution         tion streams, respectively. Such weight sharing and pooling
parameters p, a differentiable K-dimensional one-hot en-           makes it possible to apply the same policy parameters to any
coding sample G from the Gumbel-Softmax distribution can           number of communication and physical observations.
be calculated as:
                                                                      The pooled features and agent’s private goal vector are
                           exp((logpk + ε)/τ )                     passed to the final processing module that outputs distribu-
          G(logp)k = PK
                          j=0 exp((logpj + ε)/τ )
                                                                   tion parameters [ ψ u ψ c ] from which action samples are
                                                                   generated as u = ψ u + ε and c ∼ G(ψ c ), where ε is a
Where ε are i.i.d. samples from Gumbel(0, 1) distribution,         zero-mean Gaussian noise.
ε = −log(−log(u)), u ∼ U[0, 1] and τ is a softmax tem-                Unlike communication games where agents only emit a
perature parameter. We did not find it necessary to anneal the     single utterance, our agents continually emit a stream of
temperature and set it to 1 in all our experiments for train-      symbols over time. Thus processing modules that read and
ing and sample directly from the categorical distribution at       write communication utterance streams benefit greatly from
test time. To emit a communication symbol, our policy is           recurrent memory that can capture meaning of a stream over
trained to directly output logp ∈ RK , which is transformed        time. To this end, we augment each communication process-
to a symbol emission sample c ∼ G(logp). The resulting             ing and output module with an independent internal mem-
                                    dG dp
gradient can be estimated as dc
                              dθ = dp dθ .                         ory state m, and each module outputs memory state updates
                                                                   ∆m. In this work we use simple additive memory updates
Policy Architecture                                                mt = tanh(mt−1 + ∆mt−1 + ε) for simplicity and in-
The policy class we consider in this work are stochastic neu-      terpretability, but other memory architectures such LSTMs
ral networks. The policy outputs samples of an agent’s phys-       can be used. We build all fully-connected modules with 256
ical actions u, communication symbol utterance c, and in-          hidden units and 2 layers each in all our experiments, us-
ternal memory updates ∆m. The policy must consolidate              ing exponential-linear units and dropout with a rate of 0.1
multiple incoming communication symbol streams emitted             between all hidden layers. Size is feature vectors φ is 256
by other agents, as well as incoming observations of physi-        and size of each memory module is 32. The overall policy
cal entities. Importantly, the number of agents (and thus the      architecture is shown in Figure 3.

## Page 5

Auxiliary Prediction Reward                                       Where nk is the number of times symbol ck has been uttered
To help policy training avoid local minima in more com-           and n is the total number of symbols uttered. These counts
plex environments, we found it helpful to include auxiliary       are accumulated over agents, timesteps, and batch entries. α
goal prediction tasks, similar to recent work in reinforce-       is a Dirichlet Process hyperparameter corresponding to the
ment learning (Dosovitskiy and Koltun 2016; Silver et al.         probability of observing an out-of-vocabulary word. The re-
2016). In agent i’s policy, each communication processing         sulting reward across all agents is the log-likelihood of all
module j additionally outputs a prediction ĝi,j of agent j’s     communication utterances to independently have been gen-
goals. We do not use ĝ as an input in calculating actions. It    erated by a Dirichlet Process:
is only used for the purposes of auxiliary prediction task. At
                                                                                                1[cti = ck ]logp(ck )
                                                                                        X
the end of the episode, we add a reward for predicting other                     rc =
agent’s goals, which in turn encourages communication ut-                               i,t,k
terances that convey the agent’s goals clearly to other agents.
Across all agents this reward has the form:                       Maximizing this reward leads to consolidation of symbols
                          X                                       and the formation of compositionality. This approach is sim-
                                   T
                rg = −          kĝi,j − gjT k2                   ilar to encouraging code population sparsity in autoencoders
                        {i,j|i6=j}                                (Ng 2011), which was shown to give rise to compositional
                                                                  representations for images.
     Compositionality and Vocabulary Size
What leads to compositional syntax formation? One known                                  Experiments
constructive hypothesis requires modeling the process of
language transmission and acquisition from one generation         We experimentally investigate how variation in goals, envi-
of agents to the next iteratively as in (Kirby, Griffiths, and    ronment configuration, and agents physical capabilities lead
Smith 2014). In such iterated learning setting, composition-      to different communication strategies. In this work, we con-
ality emerges due to poverty of stimulus - one generation         sider three types of actions an agent needs to perform: go
will only observe a limited number of symbol utterances           to location, look at location, and do nothing. Goal for agent
from the previous generation and must infer meaning of un-        i consists of an action to perform, a location to perform it
seen symbols. This approach requires modeling language            on r̄, and an agent r that should perform that action. These
acquisition between agents, but when implemented with pre-        goal properties are accumulated into goal description vector
designed rules was shown over multiple iterations between         g. These goals are private to each agent, but may involve
generations to lead to formation of a compositional vocabu-       other agents. For example, agent i may want agent r to go
lary.                                                             to location r̄. This goal is not observed by agent r, and re-
   Alternatively, (Nowak, Plotkin, and Jansen 2000) ob-           quires communication between agents i and r. The goals are
served that emergence of compositionality requires the num-       assigned to agents such that no agent receives conflicting
ber of concepts describable by a language to be above a fac-      goals. We do however show generalization in the presence
tor of vocabulary size. In our preliminary environments the       of conflicting goals in Section .
number of concepts to communicate is still fairly small and          Agents can only communicate in discrete symbols and
is within the capacity of a non-compositional language. We        have individual reference frames without a shared global po-
use a maximum vocabulary size K = 20 in all our exper-            sitioning reference (see Appendix), so cannot directly send
iments. We tested a smaller maximum vocabulary size, but          goal position vector. What makes the task possible is that we
found that policy optimization became stuck in a poor lo-         place goal locations r̄ on landmark locations of which are
cal minima where concepts became conflated. Instead, we           observed by all agents (in their invidiaul reference frames).
propose to use a large vocabulary size limit but use a soft       The strategy then is for agent i to unambiguously commu-
penalty function to prevent the formation of unnecessarily        nicate landmark reference to agent r. Importantly, we do
large vocabularies. This allows the intermediate stages of        not provide explicit association between goal positions and
policy optimization to explore large vocabularies, but then       landmark reference. It is up to the agents to learn to asso-
converge on an appropriate active vocabulary size. As shown       ciate a position vector with a set of landmark properties and
in Figure 6, this is indeed what happens.                         communicate them with discrete symbols.
   How do we penalize large vocabulary sizes? (Nowak,                In the results that follow, agents do not observe other
Plotkin, and Jansen 2000) proposed a word population dy-          agents. This disallows capacity for non-verbal communica-
namics model that defines reproductive ratios of words to         tion, necessitating the use of language. In section we report
be proportional to their frequency, making already popu-          what happens when agents are able to observe each other
lar words more likely to survive. Inspired by these rich-get-     and capacity for non-verbal communication is available.
richer dynamics, we model the communication symbols as
                                                                     Despite training with continuous relaxation of the cate-
being generated from a Dirichlet Process (Teh 2011). Each
                                                                  gorical distribution, we observe very similar reward perfor-
communication symbol has a probability of being symbol ck
                                                                  mance at test time. No communication is provided as a base-
as
                                                                  line (again, non-verbal communication is not possible). The
                                  nk                              no-communication strategy is for all agents go towards the
                      p(ck ) =
                               α+n−1                              centroid of all landmarks.

## Page 6

Condition           Train Reward       Test Reward         environment. When the agent receives GOTO symbol it
  No Communication            -0.919            -0.920           starts moving toward the centroid of all the landmarks (to
   Communication              -0.332            -0.392           be equidistant from all of them) and then moves towards the
                                                                 specific landmark when it receives its color identity.
Table 1: Training and test physical reward for setting with         When the environment configuration can contain more
and without communication.                                       than three agents, agents need to form symbols for referring
                                                                 to each other. Three new symbols form to refer to agent col-
                                                                 ors that are separate in meaning from landmark colors. The
                                                                 typical conversations are shown in second and third rows of
                                                                 Figure 4.
                                                                   Red Agent: GOTO, RED, BLUE-AGENT, ...
                                                                   Green Agent: ..., ..., ..., ...
                                                                   Blue Agent: RED-AGENT, GREEN, LOOKAT, ...
                                                                    Agents may not omit any utterances when they are the
                                                                 subject of their private goal, in which case they have access
                                                                 to that information and have no need to announce it. In this
                                                                 language, there is no set ordering to word utterances. Each
                                                                 symbol contributes to sentence meaning independently, sim-
                                                                 ilar to case marking grammatical strategies used in many hu-
                                                                 man languages (Beuls and Steels 2013).
                                                                    The agents largely settle on using a consistent set of sym-
                                                                 bols for each meaning, due to vocabulary size penalties and
                                                                 that discourage synonyms. We show the aggregate streams
                                                                 of communication utterances in Figure 5.




Figure 4: A collection of typical sequences of events in our
environments shown over time. Each row is an independent         Figure 5: Communication symbol streams emitted by agents
trial. Large circles represent agents and small circles repre-   over time before and after training accumulated over 10
sent landmarks. Communication symbols are shown next to          thousand test trials.
the agent making the utterance. The labels for abstract com-
munication symbols are chosen purely for visualization and          In simplified environment configurations when there is
... represents silence symbol.                                   only one landmark or one type of action to take, no sym-
                                                                 bols are formed to refer to those concepts because they are
                                                                 clear from context.
Syntactic Structure
We observe a compositional syntactic structure emerging in       Symbol Vocabulary Usage
the stream of symbol uttered by agents. When trained on          We find word activation counts to settle on the appropriate
environments with only two agents, but multiple landmarks        compositional word counts. That early during training large
and actions, we observe symbols forming for each of the
landmark colors and each of the action types. A typical con-     vocabulary sizes are being taken advantage of to explore the
versation and physical agent configuration is shown in first     space of communication possibilities before settling on the
row of Figure 4 and is as follows:                               appropriate effective vocabulary sizes as shown in Figure
  Green Agent: GOTO, GREEN, ...                                  6. In this figure, 1x1x3 case refers to environment with two
  Blue Agent: GOTO, BLUE, ...                                    agents and a single action, which requires only communi-
   The labels for abstract symbols are chosen by us purely       cating one of three landmark identities. 1x2x3 contains two
for interpretability and visualization and carry no mean-        types of actions, and 3x3x3 case contains three agents that
ing for training. While there is recent work on interpreting     require explicit referencing.
continuous machine languages (Andreas, Dragan, and Klein
2017), the discrete nature and small size of our symbol vo-      Generalization to Unseen Configurations
cabulary makes it possible to manually labels to the sym-        One of the advantages of decentralised execution policies
bols. See results in supplementary video for consistency of      is that trained agents can be placed into arbitrarily-sized
the vocabulary usage.                                            groups and still function reasonably. When there are addi-
   Physical environment considerations play a part in the        tional agents in the environment with the same color iden-
syntactic structure. The action type verb GOTO is uttered        tity, all agents of the same color will perform the same task
first because actions take time to accomplish in the grounded    if they are being referred to. Additionally, when agents of a

## Page 7

20                                                           capabilities which language use develops alongside with.
                                                                           1x1x3
                                                                           1x2x3
                                                                           3x3x3
                          15




 active vocabulary size
                          10


                                                                                       Figure 7: Examples of non-verbal communication strategies,
                          5                                                            such as pointing, guiding, and pushing.


                          0
                               0   1000   2000               3000   4000       5000
                                                                                                             Conclusion
                                                 iteration                             We have presented a multi-agent environment and learning
                                                                                       methods that brings about emergence of an abstract compo-
Figure 6: Word activations counts for different environment                            sitional language from grounded experience. This abstract
configurations over training iterations.                                               language is formed without any exposure to human language
                                                                                       use. We investigated how variation in environment configu-
                                                                                       ration and physical capabilities of agents affect the commu-
particular color are asked to perform two conflicting tasks                            nication strategies that arise.
(such as being asked go to two different landmarks by two                                 In the future, we would like experiment with larger num-
different agents), they will perform the average of the con-                           ber of actions that necessitate more complex syntax and
flicting goals assigned to them. Such cases occur despite                              larger vocabularies. We would also like integrate exposure
never having been seen during training.                                                to human language to form communication strategies that
   Due to the modularized observation architecture, the num-                           are compatible with human use.
ber of landmarks in the environment can also vary between
training and execution. The agents perform sensible behav-
iors with different numbers of landmarks, despite not being                                             Acknowledgements
trained in such environments. For example, when there are                              We thank OpenAI team for helpful comments and fruitful
distractor landmarks of novel colors, the agents never go to-                          discussions. This work was funded in part by ONR PECASE
wards them. When there are multiple landmarks of the same                              N000141612723.
color, the agent communicating the goal still utters landmark
color (because the goal is the position of one of the land-                                                   References
marks). However, the agents receiving the landmark color
utterance go towards the centroid of all landmark of the same                         [Andreas and Klein 2016] Andreas, J., and Klein, D. 2016.
color, showing a very sensible generalization strategy. An                             Reasoning about pragmatics with neural listeners and speak-
example of such case is shown in fourth row of Figure 4.                               ers. In Proceedings of the 2016 Conference on Empirical
                                                                                       Methods in Natural Language Processing, EMNLP 2016,
Non-verbal Communication and Other Strategies                                          Austin, Texas, USA, November 1-4, 2016, 1173–1182.
The presence of a physical environment also allows for al-                            [Andreas, Dragan, and Klein 2017] Andreas, J.; Dragan, A.;
ternative strategies aside from language use to accomplish                             and Klein, D. 2017. Translating neuralese.
goals. In this set of experiments we enable agents to observe                         [Austin 1962] Austin, J. 1962. How to Do Things with
other agents’ position and gaze location, and in turn dis-                             Words. Oxford.
able communication capability via symbol utterances. When                             [Bahdanau, Cho, and Bengio 2014] Bahdanau, D.; Cho, K.;
agents can observe each other’s gaze, a pointing strategy                              and Bengio, Y. 2014. Neural machine translation by
forms where the agent can communicate a landmark location                              jointly learning to align and translate. arXiv preprint
by gazing in its direction, which the recipient correctly inter-                       arXiv:1409.0473.
prets and moves towards. When gazes of other agents cannot
be observed, we see behavior of goal sender agent moving                              [Beuls and Steels 2013] Beuls, K., and Steels, L. 2013.
towards the location assigned to goal recipient agent (despite                         Agent-based models of strategies for the emergence and evo-
receiving no explicit reward for doing so), in order to guide                          lution of grammatical agreement. PloS one 8(3):e58960.
the goal recipient to that location. Lastly, when neither visual                      [Bratman et al. 2010] Bratman, J.; Shvartsman, M.; Lewis,
not verbal observation is available on part of the goal recipi-                        R. L.; and Singh, S. 2010. A new approach to exploring lan-
ent, we observe the behavior of goal sender directly pushing                           guage emergence as boundedly optimal control in the face of
the recipient to the target location. Examples of such strate-                         environmental and cognitive constraints. In Proceedings of
gies are shown in Figure 7 and supplementary video. It is                              the 10th International Conference on Cognitive Modeling,
important to us to build an environment with a diverse set of                          7–12. Citeseer.

## Page 8

[Dhingra et al. 2016] Dhingra, B.; Li, L.; Li, X.; Gao, J.;       ceedings of the eleventh international conference on ma-
 Chen, Y.-N.; Ahmed, F.; and Deng, L. 2016. End-to-End            chine learning, volume 157, 157–163.
 Reinforcement Learning of Dialogue Agents for Informa-          [Maddison, Mnih, and Teh 2016] Maddison, C. J.; Mnih, A.;
 tion Access. arXiv:1609.00777 [cs]. arXiv: 1609.00777.           and Teh, Y. W. 2016. The concrete distribution: A con-
[Dosovitskiy and Koltun 2016] Dosovitskiy, A., and Koltun,        tinuous relaxation of discrete random variables. CoRR
 V. 2016. Learning to act by predicting the future. arXiv         abs/1611.00712.
 preprint arXiv:1611.01779.                                      [Ng 2011] Ng, A. 2011. Sparse autoencoder. CS294A Lec-
[Durrett, Berg-Kirkpatrick, and Klein 2016] Durrett,       G.;    ture notes 72(2011):1–19.
 Berg-Kirkpatrick, T.; and Klein, D. 2016. Learning-based        [Nowak, Plotkin, and Jansen 2000] Nowak, M. A.; Plotkin,
 single-document summarization with compression and               J. B.; and Jansen, V. A. A. 2000. The evolution of syntactic
 anaphoricity constraints. arXiv preprint arXiv:1603.08887.       communication. Nature 404(6777):495–498.
[Foerster et al. 2016] Foerster, J. N.; Assael, Y. M.; de Fre-   [Silver et al. 2016] Silver, D.; van Hasselt, H.; Hessel, M.;
 itas, N.; and Whiteson, S. 2016. Learning to Communicate         Schaul, T.; Guez, A.; Harley, T.; Dulac-Arnold, G.; Reichert,
 with Deep Multi-Agent Reinforcement Learning.                    D.; Rabinowitz, N.; Barreto, A.; et al. 2016. The pre-
[Frank and Goodman 2012] Frank, M. C., and Goodman,               dictron: End-to-end learning and planning. arXiv preprint
 N. D. 2012. Predicting Pragmatic Reasoning in Language           arXiv:1612.08810.
 Games. Science 336(6084):998.
                                                                 [Socher et al. 2013] Socher, R.; Perelygin, A.; Wu, J. Y.;
[Gauthier and Mordatch 2016] Gauthier, J., and Mordatch, I.       Chuang, J.; Manning, C. D.; Ng, A. Y.; Potts, C.; et al. 2013.
 2016. A paradigm for situated and goal-driven language           Recursive deep models for semantic compositionality over a
 learning. CoRR abs/1610.03585.                                   sentiment treebank. In Proceedings of the conference on em-
[Golland, Liang, and Klein 2010] Golland, D.; Liang, P.; and      pirical methods in natural language processing (EMNLP),
 Klein, D. 2010. A game-theoretic approach to generating          volume 1631, 1642. Citeseer.
 spatial descriptions. In Proceedings of the 2010 Confer-        [Steels 1995] Steels, L. 1995. A self-organizing spatial vo-
 ence on Empirical Methods in Natural Language Process-           cabulary. Artif. Life 2(3):319–332.
 ing, EMNLP ’10, 410–419. Stroudsburg, PA, USA: Associ-
 ation for Computational Linguistics.                            [Steels 2005] Steels, L. 2005. What triggers the emergence
                                                                  of grammar? In AISB’05: Proceedings of the Second In-
[Grice 1975] Grice, H. P. 1975. Logic and conversation. In        ternational Symposium on the Emergence and Evolution of
 Cole, P., and Morgan, J. L., eds., Syntax and Semantics: Vol.    Linguistic Communication (EELC’05), 143–150. University
 3: Speech Acts, 41–58. San Diego, CA: Academic Press.            of Hertfordshire.
[Jang, Gu, and Poole 2016] Jang, E.; Gu, S.; and Poole,          [Sukhbaatar, Szlam, and Fergus 2016] Sukhbaatar,            S.;
 B. 2016. Categorical Reparameterization with Gumbel-             Szlam, A.; and Fergus, R. 2016. Learning multiagent com-
 Softmax. ArXiv e-prints.                                         munication with backpropagation. In Advances in Neural
[Kirby, Griffiths, and Smith 2014] Kirby, S.; Griffiths, T.;      Information Processing Systems 29: Annual Conference on
 and Smith, K. 2014. Iterated learning and the evolution          Neural Information Processing Systems 2016, December
 of language. Current opinion in neurobiology 28:108–114.         5-10, 2016, Barcelona, Spain, 2244–2252.
[Kirby 1999] Kirby, S. 1999. Syntax out of Learning: the         [Sutskever, Vinyals, and Le 2014] Sutskever, I.; Vinyals, O.;
 cultural evolution of structured communication in a popula-      and Le, Q. V. 2014. Sequence to sequence learning with
 tion of induction algorithms.                                    neural networks. In Ghahramani, Z.; Welling, M.; Cortes,
[Kirby 2001] Kirby, S. 2001. Spontaneous evolution of lin-        C.; Lawrence, N. D.; and Weinberger, K. Q., eds., Advances
 guistic structure-an iterated learning model of the emergence    in Neural Information Processing Systems 27. Curran Asso-
 of regularity and irregularity. IEEE Transactions on Evolu-      ciates, Inc. 3104–3112.
 tionary Computation 5(2):102–110.                               [Teh 2011] Teh, Y. W. 2011. Dirichlet process. In Encyclo-
[Lake et al. 2016] Lake, B. M.; Ullman, T. D.; Tenenbaum,         pedia of machine learning. Springer. 280–287.
 J. B.; and Gershman, S. J. 2016. Building machines that         [Ullman, Xu, and Goodman 2016] Ullman, T.; Xu, Y.; and
 learn and think like people. CoRR abs/1604.00289.                Goodman, N. 2016. The pragmatics of spatial language.
[Lazaridou, Peysakhovich, and Baroni 2016] Lazaridou, A.;         In Proceedings of the Cognitive Science Society.
 Peysakhovich, A.; and Baroni, M. 2016. Multi-agent co-          [Vogel et al. 2014] Vogel, A.; Gómez Emilsson, A.; Frank,
 operation and the emergence of (natural) language. arXiv         M. C.; Jurafsky, D.; and Potts, C. 2014. Learning to reason
 preprint arXiv:1612.07182.                                       pragmatically with cognitive limitations. In Proceedings of
[Lazaridou, Pham, and Baroni 2016] Lazaridou, A.; Pham,           the 36th Annual Meeting of the Cognitive Science Society,
 N. T.; and Baroni, M.              2016.     Towards Multi-      3055–3060. Wheat Ridge, CO: Cognitive Science Society.
 Agent Communication-Based Language Learning. arXiv:             [Wang, Liang, and Manning 2016] Wang, S. I.; Liang, P.;
 1605.07133.                                                      and Manning, C. 2016. Learning language games through
[Littman 1994] Littman, M. L. 1994. Markov games as a             interaction. In Association for Computational Linguistics
 framework for multi-agent reinforcement learning. In Pro-        (ACL).

## Page 9

[Winograd 1973] Winograd, T. 1973. A procedural model of
 language understanding.

     Appendix: Physical State and Dynamics
 The physical state of the agent is specified by x =
 [ p ṗ v d ] where ṗ is the velocity of p. d ∈ R3 is the color
 associted with the agent. Landmarks have similar state, but
 without gaze and velocity components. The physical state
 transition dynamics for a single agent i are given by:
            " #t "                                    #t−1
              p                   p + ṗ∆t
        t
      xi = ṗ = γ ṗ + (up + f (x1 , ..., xN ))∆t
              v i                     uv                i

    Where f (x1 , ..., xN ) are the physical interaction forces
 (such as collision) between all agents in the environment
 and any obstacles, ∆t is the simulation timestep (we use
 0.1), and (1 − γ) is a damping coefficient (we use 0.5).
 The action space of the agent is a = [ up uv c ]. The ob-
 servation of any location pj in reference frame of agent i is
 i pj = Ri (pj − pi ), where Ri is the random rotation matrix
 of agent i. Giving each agent a private random orientation
 prevents identifying landmarks in a shared coordinate frame
 (using words such as top-most or left-most).
