# Neuroscience-Inspired Artificial Intelligence

Source: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/ai-and-neuroscience-a-virtuous-circle/Neuron.pdf

## Page 1

Neuron

Review

Neuroscience-Inspired Artificial Intelligence
Demis Hassabis,1,2,* Dharshan Kumaran,1,3 Christopher Summerfield,1,4 and Matthew Botvinick1,2
1DeepMind, 5 New Street Square, London, UK
2Gatsby Computational Neuroscience Unit, 25 Howland Street, London, UK
3Institute of Cognitive Neuroscience, University College London, 17 Queen Square, London, UK
4Department of Experimental Psychology, University of Oxford, Oxford, UK

*Correspondence: dhcontact@google.com
http://dx.doi.org/10.1016/j.neuron.2017.06.011


The fields of neuroscience and artificial intelligence (AI) have a long and intertwined history. In more recent
times, however, communication and collaboration between the two fields has become less commonplace.
In this article, we argue that better understanding biological brains could play a vital role in building intelligent
machines. We survey historical interactions between the AI and neuroscience fields and emphasize current
advances in AI that have been inspired by the study of neural computation in humans and other animals. We
conclude by highlighting shared themes that may be key for advancing future research in both fields.

In recent years, rapid progress has been made in the related            tively. For example, if an algorithm is not quite attaining the level
fields of neuroscience and artificial intelligence (AI). At the         of performance required or expected, but we observe it is core to
dawn of the computer age, work on AI was inextricably inter-            the functioning of the brain, then we can surmise that redoubled
twined with neuroscience and psychology, and many of the early          engineering efforts geared to making it work in artificial systems
pioneers straddled both fields, with collaborations between             are likely to pay off.
these disciplines proving highly productive (Churchland and                Of course from a practical standpoint of building an AI
Sejnowski, 1988; Hebb, 1949; Hinton et al., 1986; Hopfield,             system, we need not slavishly enforce adherence to biological
1982; McCulloch and Pitts, 1943; Turing, 1950). However,                plausibility. From an engineering perspective, what works is
more recently, the interaction has become much less common-             ultimately all that matters. For our purposes then, biological
place, as both subjects have grown enormously in complexity             plausibility is a guide, not a strict requirement. What we are
and disciplinary boundaries have solidified. In this review, we         interested in is a systems neuroscience-level understanding
argue for the critical and ongoing importance of neuroscience           of the brain, namely the algorithms, architectures, functions,
in generating ideas that will accelerate and guide AI research          and representations it utilizes. This roughly corresponds to
(see Hassabis commentary in Brooks et al., 2012).                       the top two levels of the three levels of analysis that Marr
   We begin with the premise that building human-level general          famously stated are required to understand any complex bio-
AI (or ‘‘Turing-powerful’’ intelligent systems; Turing, 1936) is a      logical system (Marr and Poggio, 1976): the goals of the sys-
daunting task, because the search space of possible solutions           tem (the computational level) and the process and computa-
is vast and likely only very sparsely populated. We argue that          tions that realize this goal (the algorithmic level). The precise
this therefore underscores the utility of scrutinizing the inner        mechanisms by which this is physically realized in a biological
workings of the human brain— the only existing proof that               substrate are less relevant here (the implementation level).
such an intelligence is even possible. Studying animal cognition        Note this is where our approach to neuroscience-inspired AI
and its neural implementation also has a vital role to play, as it      differs from other initiatives, such as the Blue Brain Project
can provide a window into various important aspects of higher-          (Markram, 2006) or the field of neuromorphic computing sys-
level general intelligence.                                             tems (Esser et al., 2016), which attempt to closely mimic or
   The benefits to developing AI of closely examining biological        directly reverse engineer the specifics of neural circuits (albeit
intelligence are two-fold. First, neuroscience provides a rich          with different goals in mind). By focusing on the computational
source of inspiration for new types of algorithms and architec-         and algorithmic levels, we gain transferrable insights into gen-
tures, independent of and complementary to the mathematical             eral mechanisms of brain function, while leaving room to
and logic-based methods and ideas that have largely dominated           accommodate the distinctive opportunities and challenges
traditional approaches to AI. For example, were a new facet of          that arise when building intelligent machines in silico.
biological computation found to be critical to supporting a cogni-         The following sections unpack these points by considering the
tive function, then we would consider it an excellent candidate         past, present, and future of the AI-neuroscience interface.
for incorporation into artificial systems. Second, neuroscience         Before beginning, we offer a clarification. Throughout this article,
can provide validation of AI techniques that already exist. If a        we employ the terms ‘‘neuroscience’’ and ‘‘AI.’’ We use these
known algorithm is subsequently found to be implemented in              terms in the widest possible sense. When we say neuroscience,
the brain, then that is strong support for its plausibility as an in-   we mean to include all fields that are involved with the study of
tegral component of an overall general intelligence system.             the brain, the behaviors that it generates, and the mechanisms
Such clues can be critical to a long-term research program              by which it does so, including cognitive neuroscience, systems
when determining where to allocate resources most produc-               neuroscience and psychology. When we say AI, we mean work


                                                                          Neuron 95, July 19, 2017 ª 2017 Published by Elsevier Inc. 245

## Page 2

Neuron

                                                                                                                Review

in machine learning, statistics, and AI research that aims to build   from dynamic, distributed interactions within networks of simple
intelligent machines (Legg and Hutter, 2007).                         neuron-like processing units, interactions tuned by learning pro-
   We begin by considering the origins of two fields that are         cedures that adjust system parameters in order to minimize error
pivotal for current AI research, deep learning and reinforcement      or maximize reward.
learning, both of which took root in ideas from neuroscience. We         Although the PDP approach was at first applied to relatively
then turn to the current state of play in AI research, noting many    small-scale problems, it showed striking success in accounting
cases where inspiration has been drawn (sometimes without             for a wide range of human behaviors (Hinton et al., 1986). Along
explicit acknowledgment) from concepts and findings in neuro-         the way, PDP research introduced a diverse collection of ideas
science. In this section, we particularly emphasize instances         that have had a sustained influence on AI research. For example,
where we have combined deep learning with other approaches            current machine translation research exploits the notion that
from across machine learning, such as reinforcement learning          words and sentences can be represented in a distributed
(Mnih et al., 2015), Monte Carlo tree search (Silver et al., 2016),   fashion (i.e., as vectors) (LeCun et al., 2015), a principle that
or techniques involving an external content-addressable mem-          was already ingrained in early PDP-inspired models of sentence
ory (Graves et al., 2016). Next, we consider the potential for        processing (St. John and McClelland, 1990). Building on the PDP
neuroscience to support future AI research, looking at both the       movement’s appeal to biological computation, current state-
most likely research challenges and some emerging neurosci-           of-the-art convolutional neural networks (CNNs) incorporate
ence-inspired AI techniques. While our main focus will be on          several canonical hallmarks of neural computation, including
the potential for neuroscience to benefit AI, our final section       nonlinear transduction, divisive normalization, and maximum-
will briefly consider ways in which AI may be helpful to neuro-       based pooling of inputs (Yamins and DiCarlo, 2016). These oper-
science and the broader potential for synergistic interactions        ations were directly inspired by single-cell recordings from the
between these two fields.                                             mammalian visual cortex that revealed how visual input is filtered
                                                                      and pooled in simple and complex cells in area V1 (Hubel and
The Past                                                              Wiesel, 1959). Moreover, current network architectures replicate
Deep Learning                                                         the hierarchical organization of mammalian cortical systems,
As detailed in a number of recent reviews, AI has been revolu-        with both convergent and divergent information flow in succes-
tionized over the past few years by dramatic advances in neural       sive, nested processing layers (Krizhevsky et al., 2012; LeCun
network, or ‘‘deep learning,’’ methods (LeCun et al., 2015;           et al., 1989; Riesenhuber and Poggio, 1999; Serre et al., 2007),
Schmidhuber, 2014). As the moniker ‘‘neural network’’ might           following ideas first advanced in early neural network models
suggest, the origins of these AI methods lie directly in neuro-       of visual processing (Fukushima, 1980). In both biological and
science. In the 1940s, investigations of neural computation           artificial systems, successive non-linear computations transform
began with the construction of artificial neural networks that        raw visual input into an increasingly complex set of features,
could compute logical functions (McCulloch and Pitts, 1943).          permitting object recognition that is invariant to transformations
Not long after, others proposed mechanisms by which networks          of pose, illumination, or scale.
of neurons might learn incrementally via supervisory feedback            As the field of deep learning evolved out of PDP research into a
(Rosenblatt, 1958) or efficiently encode environmental statistics     core area within AI, it was bolstered by new ideas, such as the
in an unsupervised fashion (Hebb, 1949). These mechanisms             development of deep belief networks (Hinton et al., 2006) and
opened up the field of artificial neural network research, and        the introduction of large datasets inspired by research on human
they continue to provide the foundation for contemporary              language (Deng et al., 2009). During this period, it continued to
research on deep learning (Schmidhuber, 2014).                        draw key ideas from neuroscience. For example, biological con-
   Not long after this pioneering work, the development of            siderations informed the development of successful regulariza-
the backpropagation algorithm allowed learning to occur in            tion schemes that support generalization beyond training data.
networks composed of multiple layers (Rumelhart et al., 1985;         One such scheme, in which only a subset of units participate in
Werbos, 1974). Notably, the implications of this method for           the processing of a given training example (‘‘dropout’’), was
understanding intelligence, including AI, were first appreciated      motivated by the stochasticity that is inherent in biological sys-
by a group of neuroscientists and cognitive scientists, working       tems populated by neurons that fire with Poisson-like statistics
under the banner of parallel distributed processing (PDP)             (Hinton et al., 2012). Here and elsewhere, neuroscience has
(Rumelhart et al., 1986). At the time, most AI research was           provided initial guidance toward architectural and algorithmic
focused on building logical processing systems based on serial        constraints that lead to successful neural network applications
computation, an approach inspired in part by the notion that          for AI.
human intelligence involves manipulation of symbolic represen-        Reinforcement Learning
tations (Haugeland, 1985). However, there was a growing sense         Alongside its important role in the development of deep learning,
in some quarters that purely symbolic approaches might be too         neuroscience was also instrumental in erecting a second pillar of
brittle and inflexible to solve complex real-world problems of the    contemporary AI, stimulating the emergence of the field of rein-
kind that humans routinely handle. Instead, a growing foundation      forcement learning (RL). RL methods address the problem of
of knowledge about the brain seemed to point in a very different      how to maximize future reward by mapping states in the environ-
direction, highlighting the role of stochastic and highly parallel-   ment to actions and are among the most widely used tools in AI
ized information processing. Building on this, the PDP move-          research (Sutton and Barto, 1998). Although it is not widely
ment proposed that human cognition and behavior emerge                appreciated among AI researchers, RL methods were originally


246 Neuron 95, July 19, 2017

## Page 3

Neuron

Review

inspired by research into animal learning. In particular, the           scene, allowing it to perform well in challenging object classifica-
development of temporal-difference (TD) methods, a critical             tion tasks in the presence of clutter (Mnih et al., 2014). Further,
component of many RL models, was inextricably intertwined               the attentional mechanism allowed the computational cost
with research into animal behavior in conditioning experiments.         (e.g., number of network parameters) to scale favorably with
TD methods are real-time models that learn from differences             the size of the input image. Extensions of this approach were
between temporally successive predictions, rather than having           subsequently shown to produce impressive performance at diffi-
to wait until the actual reward is delivered. Of particular relevance   cult multi-object recognition tasks, outperforming conventional
was an effect called second-order conditioning, where affective         CNNs that process the entirety of the image, both in terms of
significance is conferred on a conditioned stimulus (CS) through        accuracy and computational efficiency (Ba et al., 2015), as well
association with another CS rather than directly via association        as enhancing image-to-caption generation (Xu et al., 2015).
with the unconditioned stimulus (Sutton and Barto, 1981). TD               While attention is typically thought of as an orienting mecha-
learning provides a natural explanation for second-order condi-         nism for perception, its ‘‘spotlight’’ can also be focused inter-
tioning and indeed has gone on to explain a much wider range            nally, toward the contents of memory. This idea, a recent focus
of findings from neuroscience, as we discuss below.                     in neuroscience studies (Summerfield et al., 2006), has also
   Here, as in the case of deep learning, investigations initially      inspired work in AI. In some architectures, attentional mecha-
inspired by observations from neuroscience led to further devel-        nisms have been used to select information to be read out
opments that have strongly shaped the direction of AI research.         from the internal memory of the network. This has helped provide
From their neuroscience-informed origins, TD methods and                recent successes in machine translation (Bahdanau et al., 2014)
related techniques have gone on to supply the core technology           and led to important advances on memory and reasoning tasks
for recent advances in AI, ranging from robotic control (Hafner         (Graves et al., 2016). These architectures offer a novel imple-
and Riedmiller, 2011) to expert play in backgammon (Tesauro,            mentation of content-addressable retrieval, which was itself a
1995) and Go (Silver et al., 2016).                                     concept originally introduced to AI from neuroscience (Hopfield,
                                                                        1982).
The Present                                                                One further area of AI where attention mechanisms have
Reading the contemporary AI literature, one gains the impres-           recently proven useful focuses on generative models, systems
sion that the earlier engagement with neuroscience has dimin-           that learn to synthesize or ‘‘imagine’’ images (or other kinds of
ished. However, if one scratches the surface, one can uncover           data) that mimic the structure of examples presented during
many cases in which recent developments have been inspired              training. Deep generative models (i.e., generative models imple-
and guided by neuroscientific considerations. Here, we look at          mented as multi-layered neural networks) have recently shown
four specific examples.                                                 striking successes in producing synthetic outputs that capture
Attention                                                               the form and structure of real visual scenes via the incorporation
The brain does not learn by implementing a single, global optimi-       of attention-like mechanisms (Hong et al., 2015; Reed et al.,
zation principle within a uniform and undifferentiated neural           2016). For example, in one state-of-the-art generative model
network (Marblestone et al., 2016). Rather, biological brains           known as DRAW, attention allows the system to build up an im-
are modular, with distinct but interacting subsystems underpin-         age incrementally, attending to one portion of a ‘‘mental canvas’’
ning key functions such as memory, language, and cognitive              at a time (Gregor et al., 2015).
control (Anderson et al., 2004; Shallice, 1988). This insight from      Episodic Memory
neuroscience has been imported, often in an unspoken way,               A canonical theme in neuroscience is that that intelligent
into many areas of current AI.                                          behavior relies on multiple memory systems (Tulving, 1985).
   One illustrative example is recent AI work on attention. Up until    These will include not only reinforcement-based mechanisms,
quite lately, most CNN models worked directly on entire images          which allow the value of stimuli and actions to be learned incre-
or video frames, with equal priority given to all image pixels at the   mentally and through repeated experience, but also instance-
earliest stage of processing. The primate visual system works           based mechanisms, which allow experiences to be encoded
differently. Rather than processing all input in parallel, visual       rapidly (in ‘‘one shot’’) in a content-addressable store (Gallistel
attention shifts strategically among locations and objects,             and King, 2009). The latter form of memory, known as episodic
centering processing resources and representational coordi-             memory (Tulving, 2002), is most often associated with circuits
nates on a series of regions in turn (Koch and Ullman, 1985;            in the medial temporal lobe, prominently including the hippo-
Moore and Zirnsak, 2017; Posner and Petersen, 1990). Detailed           campus (Squire et al., 2004).
neurocomputational models have shown how this piecemeal                    One recent breakthrough in AI has been the successful inte-
approach benefits behavior, by prioritizing and isolating the in-       gration of RL with deep learning (Mnih et al., 2015; Silver et al.,
formation that is relevant at any given moment (Olshausen               2016). For example, the deep Q-network (DQN) exhibits expert
et al., 1993; Salinas and Abbott, 1997). As such, attentional           play on Atari 2600 video games by learning to transform a vector
mechanisms have been a source of inspiration for AI architec-           of image pixels into a policy for selecting actions (e.g., joystick
tures that take ‘‘glimpses’’ of the input image at each step,           movements). One key ingredient in DQN is ‘‘experience replay,’’
update internal state representations, and then select the next         whereby the network stores a subset of the training data in an
location to sample (Larochelle and Hinton, 2010; Mnih et al.,           instance-based way, and then ‘‘replays’’ it offline, learning
2014) (Figure 1A). One such network was able to use this selec-         anew from successes or failures that occurred in the past. Expe-
tive attentional mechanism to ignore irrelevant objects in a            rience replay is critical to maximizing data efficiency, avoids the


                                                                                                            Neuron 95, July 19, 2017 247

## Page 4

Neuron

                                                                                                                                        Review




Figure 1. Parallels between AI Systems and Neural Models of Behavior
(A) Attention. Schematic of recurrent attention model (Mnih et al., 2014). Given an input image (xt) and foveal location (lt 1), the glimpse sensor extracts a multi-
resolution ‘‘retinal’’ representation (r(xt, lt 1)). This is the input to a glimpse network, which produces a representation that is passed to the LSTM core, which
defines the next location to attend to (lt) (and classification decision).
(B) Schematic of complementary learning systems and episodic control. Top: non-parametric fast learning hippocampal system and parametric slow-learning
neocortical system (i.e., parametric: a fixed number of parameters; non-parametric: the number of parameters can grow with the amount of data). Hippocampus/
instance-based system supports rapid behavioral adjustment (i.e., episodic control; Blundell et al., 2016) and experience replay, which supports interleaved
training (i.e., on random subsets of experiences) of deep neural network (Mnih et al., 2015) or neocortex. Bottom: episodic control (from Blundell et al., 2016).
Game states (Atari shown) are stored within buffers (one for each possible action) together with the highest (discounted) return experienced from that state (i.e.,
Q-value). When experiencing a new state, the policy (p) is determined by averaging the Q-value across the k nearest neighbors in each action buffer and selecting
the action with the highest expected return.
(C) Illustration of parallels between macroscopic organization of models of working memory and the differentiable neural computer (Graves et al., 2016) (or Neural
Turing Machine). The network controller (typically recurrent) is analogous to the central executive (typically viewed to be instantiated in the prefrontal cortex) and
attends/reads/writes to an external memory matrix (phonological loo /sketchpad in working memory model). Architecture is shown performing copy task.
(D) Illustration of parallel between neurobiological models of synaptic consolidation and the elastic weight consolidation (EWC) algorithm. Left: two-photon
structural imaging data showing learning-related increase in size of dendrites (each corresponding approximately to a single excitatory synapse) that persists for
months (from Yang et al., 2009). Middle: schematic of Cascade model of synaptic consolidation (adapted with permission from Fusi et al., 2005). Binary synapses
transition between metaplastic states which are more/less plastic (least plastic states at bottom of diagram), as a function of prior potentiation/depression events.
Right panel: schematic of elastic weight consolidation (EWC) algorithm. After training on the first task (A), network parameters are optimized for good perfor-
mance: single weight (w1A* illustrated). EWC implements a constraint analogous to a spring that anchors weights to the previously found solution (i.e., for task A),
when training on a new task (e.g., task B), with the stiffness of the spring proportional to the importance of that parameter for task A performance (Kirkpatrick
et al., 2017).



destabilizing effects of learning from consecutive correlated ex-                    shot learning), but this information is gradually consolidated to
periences, and allows the network to learn a viable value function                   the neocortex in sleep or resting periods that are interleaved
even in complex, highly structured sequential environments such                      with periods of activity. This consolidation is accompanied by
as video games.                                                                      replay in the hippocampus and neocortex, which is observed
   Critically, experience replay was directly inspired by theories                   as a reinstatement of the structured patterns of neural activity
that seek to understand how the multiple memory systems in                           that accompanied the learning event (O’Neill et al., 2010; Skaggs
the mammalian brain might interact. According to a prominent                         and McNaughton, 1996) (Figure 1B). This theory was originally
view, animal learning is supported by parallel or ‘‘complemen-                       proposed as a solution to the well-known problem that in con-
tary’’ learning systems in the hippocampus and neocortex (Ku-                        ventional neural networks, correlated exposure to sequential
maran et al., 2016; McClelland et al., 1995). The hippocampus                        task settings leads to mutual interference among policies, re-
acts to encode novel information after a single exposure (one-                       sulting in catastrophic forgetting of one task as a new one is


248 Neuron 95, July 19, 2017

## Page 5

Neuron

Review

learned. The replay buffer in DQN might thus be thought of as a          (Elman, 1990; Hopfield and Tank, 1986; Jordan, 1997). This
very primitive hippocampus, permitting complementary learning            work enabled later, more detailed modeling of human working
in silico much as is proposed for biological brains. Later work          memory (Botvinick and Plaut, 2006; Durstewitz et al., 2000), but
showed that the benefits of experience replay in DQN are                 it also laid the foundation for further technical innovations that
enhanced when replay of highly rewarding events is prioritized           have proved pivotal in recent AI research. In particular, one can
(Schaul et al., 2015), just as hippocampal replay seems to favor         see close parallels between the learning dynamics in these early,
events that lead to high levels of reinforcement (Singer and             neuroscience-inspired networks and those in long-short-term
Frank, 2009).                                                            memory (LSTM) networks, which subsequently achieved state
   Experiences stored in a memory buffer can not only be used to         of the art performance across a variety of domains. LTSMs allow
gradually adjust the parameters of a deep network toward an              information to be gated into a fixed activity state and maintained
optimal policy, as in DQN, but can also support rapid behavioral         until an appropriate output is required (Hochreiter and Schmid-
change based on an individual experience. Indeed, theoretical            huber, 1997). Variants of this type of network have shown some
neuroscience has argued for the potential benefits of episodic           striking behaviors in challenging domains, such as learning to
control, whereby rewarded action sequences can be internally             respond to queries about the latent state of variables after training
re-enacted from a rapidly updateable memory store, imple-                on computer code (Zaremba and Sutskever, 2014).
mented in the biological case in the hippocampus (Gershman                  In ordinary LSTM networks, the functions of sequence control
and Daw, 2017). Further, normative accounts show that episodic           and memory storage are closely intertwined. This contrasts with
control is particularly advantageous over other learning mecha-          classic models of human working memory, which, as mentioned
nisms when limited experience of the environment has been                above, separate these two. This neuroscience-based schema
obtained (Lengyel and Dayan, 2007).                                      has recently inspired more complex AI architectures where con-
   Recent AI research has drawn on these ideas to overcome the           trol and storage are supported by distinct modules (Graves et al.,
slow learning characteristics of deep RL networks, developing            2014, 2016; Weston et al., 2014). For example, the differential
architectures that implement episodic control (Blundell et al.,          neural computer (DNC) involves a neural network controller
2016). These networks store specific experiences (e.g., actions          that attends to and reads/writes from an external memory matrix
and reward outcomes associated with particular Atari game                (Graves et al., 2016). This externalization allows the network
screens) and select new actions based on the similarity between          controller to learn from scratch (i.e., via end-to-end optimization)
the current situation input and the previous events stored in            to perform a wide range of complex memory and reasoning tasks
memory, taking the reward associated with those previous events          that currently elude LSTMs, such as finding the shortest
into account (Figure 1B). As predicted from the initial, neurosci-       path through a graph-like structure, such as a subway map, or
ence-based work (Lengyel and Dayan, 2007), artificial agents             manipulating blocks in a variant of the Tower of Hanoi task
employing episodic control show striking gains in performance            (Figure 1C). These types of problems were previously argued
over deep RL networks, particularly early on during learning (Blun-      to depend exclusively on symbol processing and variable
dell et al., 2016). Further, they are able to achieve success on tasks   binding and therefore beyond the purview of neural networks
that depend heavily on one-shot learning, where typical deep RL          (Fodor and Pylyshyn, 1988; Marcus, 1998). Of note, although
architectures fail. Moreover, episodic-like memory systems more          both LSTMs and the DNC are described here in the context of
generally have shown considerable promise in allowing new con-           working memory, they have the potential to maintain information
cepts to be learned rapidly based on only a few examples (Vinyals        over many thousands of training cycles and so may thus be
et al., 2016). In the future, it will be interesting to harness the      suited to longer-term forms of memory, such as retaining and
benefits of rapid episodic-like memory and more traditional              understanding the contents of a book.
incremental learning in architectures that incorporate both of           Continual Learning
these components within an interacting framework that mirrors            Intelligent agents must be able to learn and remember many
the complementary learning systems in mammalian brain. We                different tasks that are encountered over multiple timescales.
discuss these future perspectives below in more detail later, in         Both biological and artificial agents must thus have a capacity
‘‘Imagination and planning.’’                                            for continual learning, that is, an ability to master new tasks
Working Memory                                                           without forgetting how to perform prior tasks (Thrun and Mitchell,
Human intelligence is characterized by a remarkable ability to           1995). While animals appear relatively adept at continual
maintain and manipulate information within an active store,              learning, neural networks suffer from the problem of catastrophic
known as working memory, which is thought to be instantiated             forgetting (French, 1999; McClelland et al., 1995). This occurs as
within the prefrontal cortex and interconnected areas (Gold-             the network parameters shift toward the optimal state for per-
man-Rakic, 1990). Classic cognitive theories suggest that this           forming the second of two successive tasks, overwriting the
functionality depends on interactions between a central controller       configuration that allowed them to perform the first. Given the
(‘‘executive’’) and separate, domain-specific memory buffers             importance of continual learning, this liability of neural networks
(e.g., visuo-spatial sketchpad) (Baddeley, 2012). AI research            remains a significant challenge for the development of AI.
has drawn inspiration from these models, by building architec-              In neuroscience, advanced neuroimaging techniques (e.g.,
tures that explicitly maintain information over time. Historically,      two-photon imaging) now allow dynamic in vivo visualization
such efforts began with the introduction of recurrent neural             of the structure and function of dendritic spines during
network architectures displaying attractor dynamics and rich             learning, at the spatial scale of single synapses (Nishiyama
sequential behavior, work directly inspired by neuroscience              and Yasuda, 2015). This approach can be used to study


                                                                                                              Neuron 95, July 19, 2017 249

## Page 6

Neuron

                                                                                                                  Review

neocortical plasticity during continual learning (Cichon and           lacking in most AI systems (Gilmore et al., 2007; Gopnik and
Gan, 2015; Hayashi-Takagi et al., 2015; Yang et al., 2009).            Schulz, 2004; Lake et al., 2016). Among these capabilities are
There is emerging evidence for specialized mechanisms that             knowledge of core concepts relating to the physical world,
protect knowledge about previous tasks from interference               such as space, number, and objectness, which allow people to
during learning on a new task. These include decreased syn-            construct compositional mental models that can guide inference
aptic lability (i.e., lower rates of plasticity) in a proportion of    and prediction (Battaglia et al., 2013; Spelke and Kinzler, 2007).
strengthened synapses, mediated by enlargements to den-                   AI research has begun to explore methods for addressing this
dritic spines that persist despite learning of other tasks             challenge. For example, novel neural network architectures have
(Cichon and Gan, 2015; Yang et al., 2009) (Figure 1D). These           been developed that interpret and reason about scenes in a
changes are associated with retention of task performance              humanlike way, by decomposing them into individual objects
over several months, and indeed, if they are ‘‘erased’’ with           and their relations (Battaglia et al., 2016; Chang et al., 2016;
synaptic optogenetics, this leads to forgetting of the task            Eslami et al., 2016) (Figures 2A and 2B). In some cases, this
(Hayashi-Takagi et al., 2015). These empirical insights are            has resulted in human-level performance on challenging
consistent with theoretical models that suggest that memories          reasoning tasks (Santoro et al., 2017). In other work, deep RL
can be protected from interference through synapses that               has been used to capture the processes by which children
transition between a cascade of states with different levels           gain commonsense understanding of the world through interac-
of plasticity (Fusi et al., 2005) (Figure 1D).                         tive experiments (Denil et al., 2016). Relatedly, deep generative
   Together, these findings from neuroscience have inspired the        models have been developed that are able to construct rich
development of AI algorithms that address the challenge of             object models from raw sensory inputs (Higgins et al., 2016).
continual learning in deep networks by implementing of a form          These leverage constraints first identified in neuroscience,
of ‘‘elastic’’ weight consolidation (EWC) (Kirkpatrick et al.,         such as redundancy reduction (Barlow, 1959), which encourage
2017), which acts by slowing down learning in a subset of              the emergence of disentangled representations of independent
network weights identified as important to previous tasks,             factors such as shape and position (Figure 2C). Importantly,
thereby anchoring these parameters to previously found solu-           the latent representations learned by such generative models
tions (Figure 1D). This allows multiple tasks to be learned without    exhibit compositional properties, supporting flexible transfer to
an increase in network capacity, with weights shared efficiently       novel tasks (Eslami et al., 2016; Higgins et al., 2016; Rezende
between tasks with related structure. In this way, the EWC algo-       et al., 2016a). In the caption associated with Figure 2, we provide
rithm allows deep RL networks to support continual learning at         more detailed information about these networks.
large scale.                                                           Efficient Learning
                                                                       Human cognition is distinguished by its ability to rapidly learn
The Future                                                             about new concepts from only a handful of examples, leveraging
In AI, the pace of recent research has been remarkable. Artificial     prior knowledge to enable flexible inductive inferences. In order
systems now match human performance in challenging object              to highlight this human ability as a challenge for AI, Lake and col-
recognition tasks (Krizhevsky et al., 2012) and outperform expert      leagues recently posed a ‘‘characters challenge’’ (Lake et al.,
humans in dynamic, adversarial environments such as Atari              2016). Here, an observer must distinguish novel instances of
video games (Mnih et al., 2015), the ancient board game of Go          an unfamiliar handwritten character from other, similar items af-
(Silver et al., 2016), and imperfect information games such as         ter viewing only a single exemplar. Humans can perform this task
heads-up poker (Morav     cı́k et al., 2017). Machines can autono-    well, but it is difficult for classical AI systems.
mously generate synthetic natural images and simulations of               Encouragingly, recent AI algorithms have begun to make
human speech that are almost indistinguishable from their real-        progress on tasks like the characters challenge, through both
world counterparts (Lake et al., 2015; van den Oord et al.,            structured probabilistic models (Lake et al., 2015) and deep
2016), translate between multiple languages (Wu et al., 2016),         generative models based on the abovementioned DRAW
and create ‘‘neural art’’ in the style of well-known painters (Gatys   model (Rezende et al., 2016b). Both classes of system can
et al., 2015).                                                         make inferences about a new concept despite a poverty of
   However, much work is still needed to bridge the gap between        data and generate new samples from a single example concept
machine and human-level intelligence. In working toward closing        (Figure 2D). Further, recent AI research has developed networks
this gap, we believe ideas from neuroscience will become               that ‘‘learn to learn,’’ acquiring knowledge on new tasks by
increasingly indispensable. In neuroscience, the advent of new         leveraging prior experience with related problems, to support
tools for brain imaging and genetic bioengineering have begun          one-shot concept learning (Santoro et al., 2016; Vinyals et al.,
to offer a detailed characterization of the computations occurring     2016) and accelerating learning in RL tasks (Wang et al., 2016).
in neural circuits, promising a revolution in our understanding of     Once again, this builds on concepts from neuroscience: learning
mammalian brain function (Deisseroth and Schnitzer, 2013). The         to learn was first explored in studies of animal learning (Harlow,
relevance of neuroscience, both as a roadmap for the AI                1949), and has subsequently been studied in developmental
research agenda and as a source of computational tools is              psychology (Adolph, 2005; Kemp et al., 2010; Smith, 1995).
particularly salient in the following key areas.                       Transfer Learning
Intuitive Understanding of the Physical World                          Humans also excel at generalizing or transferring generalized
Recent perspectives emphasize key ingredients of human intel-          knowledge gained in one context to novel, previously unseen do-
ligence that are already well developed in human infants but           mains (Barnett and Ceci, 2002; Holyoak and Thagard, 1997). For


250 Neuron 95, July 19, 2017

## Page 7

Neuron

Review




Figure 2. Examples of Recent AI Systems that Have Been Inspired by Neuroscience
(A) Intuitive physics knowledge. Illustration of the ability of the interaction network (Battaglia et al., 2016) to reason and make predictions about the physical
interaction between objects in the bouncing ball problem (top) and spaceship problem (bottom: Hamrick et al., 2017). The network takes as input objects and their
relations and accurately simulates their trajectories by modeling collisions, gravitational forces, etc., effectively acting as a learned physics engine.
(B) Scene understanding through structured generative models (Eslami et al., 2016). Top: iterative inference in a variational auto-encoder architecture. The
recurrent network attends to one object at a time, infers its attributes, and performs the appropriate number of inference steps for each input image (x). Scenes are
described in terms of groups of latent variables (Z) that specify presence/absence (zpres), properties such as position (zwhere), and shape (zwhat). Inference network
(black connections), and the generator network (red arrow), which produces reconstructed image (y). Bottom: illustration of iterative inference in multiple MNIST
images (green indicates the first step and red the second step). Right: inference about the position/shape of multiple objects in realistic scene (note that inference
is accurate, and hence it is difficult to distinguish inferred positions [red line] from ground truth). Latent representations in this network speed learning on
downstream tasks (e.g., addition of MNIST digits) (not depicted; see Eslami et al., 2016).
(C) Unsupervised learning of core object properties (Higgins et al., 2016) is shown. Left: schematic illustrating learning of disentangled factors of sensory input by
deep generative model (left: variational auto-encoder [VAE]), whose representations can speed learning on downstream tasks (Eslami et al., 2016), as compared
to relatively entangled representation learned by typical deep network (e.g., DQN: right). Right panel illustrates latent representation of VAE; latent units coding for
factors of variation, such as object position, rotation, and scale, are shown by effect of independently changing the activity of one latent unit. Such networks can
learn intuitive concepts such as ‘‘objectness,’’ being able to support zero-shot transfer (i.e., reasoning about position or scale of an unseen object with a novel
shape; Higgins et al., 2016).
(D) One-shot generalization in deep sequential generative models (Rezende et al., 2016b) is shown. Deep generative models specify a causal process for
generating the observed data using a hierarchy of latent variables, with attentional mechanisms supporting sequential inference. Illustrated are generated
samples from the Rezende et al. model, conditioned on a single novel character from a held-out alphabet from the Omniglot dataset (Lake et al., 2015),
demonstrating abilities that mirror human abilities to generalize from a single concept.
(E) Imagination of realistic environments in deep networks (Chiappa et al., 2017) is shown. Generated (left) and real (right) frames from procedural mazes (i.e., new
maze layout on each episode) produced by an action-conditional recurrent network model 150 and 200 frames after the last observed image, respectively.



example, a human who can drive a car, use a laptop computer,                          learn rapidly in another, promising the sort of ‘‘far transfer’’ that
or chair a committee meeting is usually able act effectively when                     is characteristic of human skill acquisition (Rusu et al., 2016a).
confronted with an unfamiliar vehicle, operating system, or social                    Progressive networks have also been successfully employed
situation. Progress is being made in developing AI architectures                      to transfer knowledge for a simulated robotic environment to a
capable of exhibiting strong generalization or transfer, for                          real robot arm, massively reducing the training time required
example by enabling zero-shot inferences about novel shapes                           on the real world (Rusu et al., 2016b). Intriguingly, the proposed
outside the training distribution based on compositional repre-                       architecture bears some resemblance to a successful computa-
sentations (Higgins et al., 2016; Figure 2C). Others have shown                       tional model of sequential task learning in humans (Collins and
that a new class of architecture, known as a progressive                              Koechlin, 2012; Donoso et al., 2014). In the neuroscience litera-
network, can leverage knowledge gained in one video game to                           ture, one hallmark of transfer learning has been the ability to


                                                                                                                                  Neuron 95, July 19, 2017 251

## Page 8

Neuron

                                                                                                                        Review

reason relationally, and AI researchers have also begun to make            human learning (Craik, 1943). By now, a large volume of literature
progress in building deep networks that address problems of this           exists on AI planning techniques, including model-based RL
nature, for example by solving visual analogies (Reed et al.,              methods, which seek to implement this forecast-based method
2015). More generally however, how humans or other animals                 of action selection. Furthermore, simulation-based planning,
achieve this sort of high-level transfer learning is unknown, and          particularly Monte Carlo tree search (MCTS) methods, which
remains a relatively unexplored topic in neuroscience. New                 use forward search to update a value function and/or policy
advances on this front could provide critical insights to spur AI          (Browne et al., 2012), played a key role in recent work in which
research toward the goal of lifelong learning in agents, and we            deep RL attained expert-level performance in the game of Go
encourage neuroscientists to engage more deeply with this                  (Silver et al., 2016).
question.                                                                     AI research on planning, however, has yet to capture some of
   At the level of neural coding, this kind of transfer of abstract        the key characteristics that give human planning abilities their
structured knowledge may rely on the formation of conceptual               power. In particular, we suggest that a general solution to this
representations that are invariant to the objects, individuals, or         problem will require understanding how rich internal models,
scene elements that populate a sensory domain but code instead             which in practice will have to be approximate but sufficiently ac-
for abstract, relational information among patterns of inputs (Dou-        curate to support planning, can be learned through experience,
mas et al., 2008). However, we currently lack direct evidence for          without strong priors being handcrafted into the network by the
the existence of such codes in the mammalian brain. Neverthe-              experimenter. We also argue that AI research will benefit from
less, one recent report made the very interesting claim that neural        a close reading of the related literature on how humans imagine
codes thought to be important in the representation of allocentric         possible scenarios, envision the future, and carry out simulation-
(map-like) spaces might be critical for abstract reasoning in more         based planning, functions that depend on a common neural
general domains (Constantinescu et al., 2016). In the mammalian            substrate in the hippocampus (Doll et al., 2015; Hassabis and
entorhinal cortex, cells encode the geometry of allocentric space          Maguire, 2007, 2009; Schacter et al., 2012). Although imagina-
with a periodic ‘‘grid’’ code, with receptive fields that tile the local   tion has an intrinsically subjective, unobservable quality, we
space in a hexagonal pattern (Rowland et al., 2016). Grid codes            have reason to believe that it has a conserved role in simula-
may be an excellent candidate for organizing conceptual knowl-             tion-based planning across species (Hassabis and Maguire,
edge, because they allow state spaces to be decomposed                     2009; Schacter et al., 2012). For example, when paused at a
efficiently, in a way that could support discovery of subgoals             choice point, ripples of neural activity in the rat hippocampus
and hierarchical planning (Stachenfeld et al., 2014). Using func-          resemble those observed during subsequent navigation of the
tional neuroimaging, the researchers provide evidence for the              available trajectories (‘‘preplay’’), as if the animal were ‘‘imag-
existence of such codes while humans performed an abstract                 ining’’ each possible alternative (Johnson and Redish, 2007;
categorization task, supporting the view that periodic encoding            Ólafsdóttir et al., 2015; Pfeiffer and Foster, 2013). Further, recent
is a generalized hallmark of human knowledge organization                  work has suggested a similar process during non-spatial plan-
(Constantinescu et al., 2016). However, much further work is               ning in humans (Doll et al., 2015; Kurth-Nelson et al., 2016).
required to substantiate this interesting claim.                           We have discussed above the ways in which the introduction
Imagination and Planning                                                   of mechanisms that replay and learn offline from past experi-
Despite their strong performance on goal-directed tasks, deep              ences can improve the performance of deep RL agents such
RL systems such as DQN operate mostly in a reactive way,                   as DQN (as discussed above in Episodic Memory).
learning the mapping from perceptual inputs to actions that                   Some encouraging initial progress toward simulation-based
maximize future value. This ‘‘model-free’’ RL is computationally           planning has been made using deep generative models (Eslami
inexpensive but suffers from two major drawbacks: it is relatively         et al., 2016; Rezende et al., 2016a, 2016b) (Figure 2). In partic-
data inefficient, requiring large amounts of experience to derive          ular, recent work has introduced new architectures that have
accurate estimates, and it is inflexible, being insensitive to             the capacity to generate temporally consistent sequences of
changes in the value of outcomes (Daw et al., 2005). By contrast,          generated samples that reflect the geometric layout of newly
humans can more flexibly select actions based on forecasts of              experienced realistic environments (Gemici et al., 2017; Oh
long-term future outcomes through simulation-based planning,               et al., 2015) (Figure 2E), providing a parallel to the function of
which uses predictions generated from an internal model of the             the hippocampus in binding together multiple components to
environment learned through experience (Daw et al., 2005; Dolan            create an imagined experience that is spatially and temporally
and Dayan, 2013; Tolman, 1948). Moreover, planning is not a                coherent (Hassabis and Maguire, 2007). Deep generative
uniquely human capacity. For example, when caching food,                   models thus show the potential to capture the rich dynamics of
scrub jays consider the future conditions under which it is likely         complex realistic environments, but using these models for
to be recovered (Raby et al., 2007), and rats use a ‘‘cognitive            simulation-based planning in agents remains a challenge for
map’’ when navigating, allowing inductive inferences during                future work.
wayfinding and facilitating one-shot learning behaviors in                    Insights from neuroscience may provide guidance that facili-
maze-like environments (Daw et al., 2005; Tolman, 1948). Of                tates the integration of simulation with control. An emerging
course, this point has not been lost on AI researchers; indeed,            picture from neuroscience research suggests that the hippo-
early planning algorithms such as Dyna (Sutton, 1991) were                 campus supports planning by instantiating an internal model of
inspired by theories that emphasized the importance of ‘‘mental            the environment, with goal-contingent valuation of simulated
models’’ in generating hypothetical experiences useful for                 outcomes occurring in areas downstream of the hippocampus


252 Neuron 95, July 19, 2017

## Page 9

Neuron

Review

such the orbitofrontal cortex or striatum (Redish, 2016). Notably,    to generate synthetic images by maximizing the activity of
however, the mechanisms that guide the rolling forward of an          certain classes of unit (Nguyen et al., 2016; Simonyan et al.,
internal model of the environment in the hippocampus remain           2013). Elsewhere, neuroscience-inspired analyses of linearized
uncertain and merit future scrutiny. One possibility is that this     networks have uncovered important principles that may be of
process is initiated by the prefrontal cortex through interactions    general benefit in optimizing learning these networks, and under-
with the hippocampus. Indeed, this notion has distinct parallels      standing the benefits of network depth and representational
with proposals from AI research that a separate controller inter-     structure (McClelland and Rogers, 2003; Saxe et al., 2013).
acts with an internal model of the environment in a bidirectional        While this initial progress is encouraging, more work is
fashion, querying the model based on task-relevant goals and          needed. It remains difficult to characterize the functioning of
receiving predicted simulated states as input (Schmidhuber,           complex architectures such as networks with external memory
2014). Further, recent efforts to develop agents have employed        (Graves et al., 2016). Nevertheless, AI researchers are in the
architectures that instantiate a separation between controller        unique position of having ground truth knowledge of all compo-
and environmental model to effect simulation-based planning           nents of the system, together with the potential to causally
in problems involving the interaction between physical objects        manipulate individual elements, an enviable scenario from the
(Hamrick et al., 2017).                                               perspective of experimental neuroscientists. As such, we
   In enhancing agent capabilities in simulation-based planning,      encourage AI researchers to use approaches from neuroscience
it will also be important to consider other salient properties of     to explore properties of network architectures and agents
this process in humans (Hassabis and Maguire, 2007, 2009).            through analysis, visualization, causal manipulation, not forget-
Research into human imagination emphasizes its constructive           ting the need for carefully designed hypothesis-driven experi-
nature, with humans able to construct fictitious mental scenarios     ments (Jonas and Kording, 2017; Krakauer et al., 2017). We think
by recombining familiar elements in novel ways, necessitating         that virtual brain analytics is likely to be an increasingly integral
compositional/disentangled representations of the form present        part of the pipeline of algorithmic development as the complexity
in certain generative models (Eslami et al., 2016; Higgins et al.,    of architectures increases.
2016; Rezende et al., 2016a). This fits well with the notion that
planning in humans involves efficient representations that sup-       From AI to Neuroscience
port generalization and transfer, so that plans forged in one         Thus far, our review has focused primarily on the role of neurosci-
setting (e.g., going through a door to reach a room) can be lever-    ence in accelerating AI research rather than vice versa. Histori-
aged in novel environments that share structure. Further,             cally, however, the flow of information between neuroscience
planning and mental simulation in humans are ‘‘jumpy,’’ bridging      and AI has been reciprocal. Machine learning techniques
multiple temporal scales at a time; for example, humans seem to       have transformed the analysis of neuroimaging datasets—for
plan hierarchically, by considering in parallel terminal solutions,   example, in the multivariate analysis of fMRI and magnetoence-
interim choice points, and piecemeal steps toward the goal            phalographic (MEG) data (Cichy et al., 2014; Çukur et al., 2013;
(Balaguer et al., 2016; Solway et al., 2014; Huys et al., 2012).      Kriegeskorte and Kievit, 2013)—with promise for expediting con-
We think that ultimately these flexible, combinatorial aspects of     nectomic analysis (Glasser et al., 2016), among other techniques.
planning will form a critical underpinning of what is perhaps the     Going further, we believe that building intelligent algorithms has
hardest challenge for AI research: to build an agent that can         the potential to offer new ideas about the underpinnings of intel-
plan hierarchically, is truly creative, and can generate solutions    ligence in the brains of humans and other animals. In particular,
to challenges that currently elude even the human mind.               psychologists and neuroscientists often have only quite vague
Virtual Brain Analytics                                               notions of the mechanisms that underlie the concepts they study.
One rather different way in which neuroscience may serve AI is        AI research can help, by formalizing these concepts in a quanti-
by furnishing new analytic tools for understanding computation        tative language and offering insights into their necessity and suf-
in AI systems. Due to their complexity, the products of AI            ficiency (or otherwise) for intelligent behavior.
research often remain ‘‘black boxes’’; we understand only poorly         A key illustration of this potential is provided by RL. After ideas
the nature of the computations that occur, or representations         from animal psychology helped to give birth to reinforcement
that are formed, during learning of complex tasks. However, by        learning research, key concepts from the latter fed back to
applying tools from neuroscience to AI systems, synthetic equiv-      inform neuroscience. In particular, the profile of neural signals
alents of single-cell recording, neuroimaging, and lesion tech-       observed in midbrain dopaminergic neurons in conditioning
niques, we can gain insights into the key drivers of successful       paradigms was found to bear a striking resemblance to TD-
learning in AI research and increase the interpretability of these    generated prediction errors, providing neural evidence that the
systems. We call this ‘‘virtual brain analytics.’’                    brain implements a form of TD learning (O’Doherty et al., 2003;
   Recent work has made some progress along these lines. For          Schultz et al., 1997). This overall narrative arc provides an excel-
example, visualizing brain states through dimensionality reduc-       lent illustration of how the exchange of ideas between AI
tion is commonplace in neuroscience, and has recently been            and neuroscience can create a ‘‘virtuous circle’’ advancing the
applied to neural networks (Zahavy et al., 2016). Receptive field     objectives of both fields.
mapping, another standard tool in neuroscience, allows AI                In another domain, work focused on enhancing the perfor-
researchers to determine the response properties of units in a        mance of CNNs has also yielded new insights into the nature
neural network. One interesting application of this approach in       of neural representations in high-level visual areas (Khaligh-
AI is known as activity maximization, in which a network learns       Razavi and Kriegeskorte, 2014; Yamins and DiCarlo, 2016). For


                                                                                                            Neuron 95, July 19, 2017 253

## Page 10

Neuron

                                                                                                                    Review

example, one group systematically compared the ability of more           nections, even when held fixed throughout network training, are
than 30 network architectures from AI to explain the structure of        sufficient to allow the backpropagation algorithm to function
neural representations observed in the ventral visual stream of          effectively through a process whereby adjustment of the forward
humans and monkeys, finding favorable evidence for deep                  weights allows backward projections to transmit useful teaching
supervised networks (Khaligh-Razavi and Kriegeskorte, 2014).             signals (Lillicrap et al., 2016).
Further, these deep convolutional network architectures offer a             A second core objection to the biological plausibility of back-
computational account of recent neurophysiological data                  propagation is that weight updates in multi-layered networks
demonstrating that the coding of category-orthogonal properties          require access to information that is non-local (i.e., error signals
of objects (e.g., position, size) actually increases as one pro-         generated by units many layers downstream) (for review, see
gresses higher up the ventral visual stream (Hong et al., 2016).         Bengio et al., 2015). In contrast, plasticity in biological synapses
While these findings are far from definitive as yet, it shows how        depends primarily on local information (i.e., pre- and post-syn-
state-of-the-art neural networks from AI can be used as plausible        aptic neuronal activity) (Bi and Poo, 1998). AI research has begun
simulacra of biological brains, potentially providing detailed ex-       to address this fundamental issue. In particular, recent work has
planations of the computations occurring therein (Khaligh-Ra-            shown that hierarchical auto-encoder networks and energy-
zavi and Kriegeskorte, 2014; Yamins and DiCarlo, 2016). Relat-           based networks (e.g., continuous Hopfield networks) (Scellier
edly, properties of the LSTM architecture have provided key              and Bengio, 2016; Whittington and Bogacz, 2017)—models
insights that motivated the development of working memory                that have strong connections to theoretical neuroscience ideas
models that afford gating-based maintenance of task-relevant             about predictive coding (Bastos et al., 2012)—are capable of
information in the prefrontal cortex (Lloyd et al., 2012; O’Reilly       approximating the backpropagation algorithm, based on weight
and Frank, 2006).                                                        updates that involve purely local information. Indeed, concrete
   We also highlight two recent strands of AI research that may          connections have been drawn between learning in such net-
motivate new research in neuroscience. First, neural networks            works and spike-timing dependent plasticity (Scellier and Ben-
with external memory typically allow the controller to iteratively       gio, 2016), a Hebbian mechanism instantiated widely across
query or ‘‘hop through’’ the contents of memory. This mecha-             the brain (Bi and Poo, 1998). A different class of local learning
nism is critical for reasoning over multiple supporting input state-     rule has been shown to allow hierarchical supervised networks
ments that relate to a particular query (Sukhbaatar et al., 2015).       to generate high-level invariances characteristic of biological
Previous proposals in neuroscience have argued for a similar             systems, including mirror-symmetric tuning to physically sym-
mechanism in human cognition, but any potential neural sub-              metric stimuli, such as faces (Leibo et al., 2017). Taken together,
strates, potentially in the hippocampus, remain to be described          recent AI research offers the promise of discovering mecha-
(Kumaran and McClelland, 2012). Second, recent work high-                nisms by which the brain may implement algorithms with the
lights the potential benefits of ‘‘meta-reinforcement learning,’’        functionality of backpropagation. Moreover, these develop-
where RL is used to optimize the weights of a recurrent network          ments illustrate the potential for synergistic interactions between
such that the latter is able to implement a second, emergent RL          AI and neuroscience: research aimed to develop biologically
algorithm that is able to learn faster than the original (Duan et al.,   plausible forms of backpropagation have also been motivated
2016; Wang et al., 2016). Intriguingly, these ideas connect with a       by the search for alternative learning algorithms. Given the
growing neuroscience literature indicating a role for the prefron-       increasingly deep networks (e.g., >20 layer) used in AI research,
tal cortex in RL, alongside more established dopamine-based              factors such as the compounding of successive non-linearities
mechanisms (Schultz et al., 1997). Specifically, they indicate           pose challenges for optimization using backpropagation (Bengio
how a relatively slow-learning dopaminergic RL algorithm may             et al., 2015).
support the emergence of a freestanding RL algorithm instanti-
ated with the recurrent activity dynamics of the prefrontal cortex       Conclusions
(Tsutsui et al., 2016).                                                  In this perspective, we have reviewed some of the many ways
   Insights from AI research are also providing novel perspec-           in which neuroscience has made fundamental contributions to
tives on how the brain might implement an algorithmic parallel           advancing AI research, and argued for its increasingly impor-
to backpropagation, the key mechanism that allows weights                tant relevance. In strategizing for the future exchange between
within multiple layers of a hierarchical network to be optimized         the two fields, it is important to appreciate that the past con-
toward an objective function (Hinton et al., 1986; Werbos,               tributions of neuroscience to AI have rarely involved a simple
1974). Backpropagation offers a powerful solution to the prob-           transfer of full-fledged solutions that could be directly re-im-
lem of credit assignment within deep networks, allowing efficient        plemented in machines. Rather, neuroscience has typically
representations to be learned from high dimensional data (LeCun          been useful in a subtler way, stimulating algorithmic-level
et al., 2015). However, until recently, several aspects of the back-     questions about facets of animal learning and intelligence of
propagation algorithm were viewed to be biologically implau-             interest to AI researchers and providing initial leads toward
sible (e.g., see Bengio et al., 2015). One important factor is that      relevant mechanisms. As such, our view is that leveraging in-
backpropagation has typically been thought to require perfectly          sights gained from neuroscience research will expedite prog-
symmetric feedback and feedforward connectivity, a profile that          ress in AI research, and this will be most effective if AI re-
is not observed in mammalian brains. Recent work, however,               searchers actively initiate collaborations with neuroscientists
has demonstrated that this constraint can in fact be relaxed             to highlight key questions that could be addressed by empir-
(Liao et al., 2015; Lillicrap et al., 2016). Random backward con-        ical work.


254 Neuron 95, July 19, 2017

## Page 11

Neuron

Review

   The successful transfer of insights gained from neuroscience                    Blundell, C., Uria, B., Pritzel, A., Yazhe, L., Ruderman, A., Leibo, J.Z., Rae, J.,
                                                                                   Wierstra, D., and Hassabis, D. (2016). Model-free episodic control. arXiv,
to the development of AI algorithms is critically dependent on                     arXiv:160604460.
the interaction between researchers working in both these
fields, with insights often developing through a continual hand-                   Botvinick, M.M., and Plaut, D.C. (2006). Short-term memory for serial order: a
                                                                                   recurrent neural network model. Psychol. Rev. 113, 201–233.
ing back and forth of ideas between fields. In the future, we
hope that greater collaboration between researchers in neuro-                      Brooks, R., Hassabis, D., Bray, D., and Shashua, A. (2012). Turing centenary: is
science and AI, and the identification of a common language                        the brain a good model for machine intelligence? Nature 482, 462–463.

between the two fields (Marblestone et al., 2016), will permit a                   Browne, C., Powley, E., Whitehouse, D., Lucas, S.M., Cowling, P.I.,
virtuous circle whereby research is accelerated through shared                     Rohlfshagen, P., Tavener, S., Perez, D., Samothrakis, S., and Colton, S.
                                                                                   (2012). A survey of Monte-Carlo tree search methods. IEEE Trans. Comput.
theoretical insights and common empirical advances. We                             Intell. AI Games 4, 1–43.
believe that the quest to develop AI will ultimately also lead to
a better understanding of our own minds and thought pro-                           Chang, M.B., Ullman, T., Torralba, A., and Tenenbaum, J.B. (2016). A
                                                                                   compositional object-based approach to learning physical dynamics. arXiv,
cesses. Distilling intelligence into an algorithmic construct and                  arXiv:161200341.
comparing it to the human brain might yield insights into
                                                                                   Chiappa, S., Racaniere, S., Wierstra, D., and Mohamed, S. (2017). Recurrent
some of the deepest and the most enduring mysteries of the                         environment simulators. Proceedings of the 32nd International Conference
mind, such as the nature of creativity, dreams, and perhaps                        on Machine Learning, pp. 1–61.
one day, even consciousness.
                                                                                   Churchland, P.S., and Sejnowski, T.J. (1988). Perspectives on cognitive neuro-
                                                                                   science. Science 242, 741–745.
ACKNOWLEDGMENTS
                                                                                   Cichon, J., and Gan, W.B. (2015). Branch-specific dendritic Ca(2+) spikes
                                                                                   cause persistent synaptic plasticity. Nature 520, 180–185.
We thank Peter Battaglia, Koray Kavukcuoglu, Neil Rabinowitz, Adam Santoro,
Greg Wayne, Daan Wierstra, Jane Wang, Martin Chadwick, Joel Leibo, and             Cichy, R.M., Pantazis, D., and Oliva, A. (2014). Resolving human object recog-
David Barrett for useful discussions and comments.                                 nition in space and time. Nat. Neurosci. 17, 455–462.

                                                                                   Collins, A., and Koechlin, E. (2012). Reasoning, learning, and creativity: frontal
REFERENCES                                                                         lobe function and human decision-making. PLoS Biol. 10, e1001293.

Adolph, K. (2005). Learning to learn in the development of action. In Action as    Constantinescu, A.O., O’Reilly, J.X., and Behrens, T.E. (2016). Organizing con-
an organizer of perception and cognition during learning and development, J.       ceptual knowledge in humans with a gridlike code. Science 352, 1464–1468.
Lockman, J. Reiser, and C.A. Nelson, eds. (Erlbaum Press), pp. 91–122.
                                                                                   Craik, K. (1943). The Nature of Explanation (Cambridge University Press).
Anderson, J.R., Bothell, D., Byrne, M.D., Douglass, S., Lebiere, C., and Qin, Y.
(2004). An integrated theory of the mind. Psychol. Rev. 111, 1036–1060.            Çukur, T., Nishimoto, S., Huth, A.G., and Gallant, J.L. (2013). Attention during
                                                                                   natural vision warps semantic representation across the human brain. Nat.
Ba, J.L., Mnih, V., and Kavukcuoglu, K. (2015). Multiple object recognition with   Neurosci. 16, 763–770.
visual attention. arXiv, arXiv:14127755.
                                                                                   Daw, N.D., Niv, Y., and Dayan, P. (2005). Uncertainty-based competition be-
Baddeley, A. (2012). Working memory: theories, models, and controversies.          tween prefrontal and dorsolateral striatal systems for behavioral control. Nat.
Annu. Rev. Psychol. 63, 1–29.                                                      Neurosci. 8, 1704–1711.

Bahdanau, D., Cho, K., and Bengio, Y. (2014). Neural machine translation by        Deisseroth, K., and Schnitzer, M.J. (2013). Engineering approaches to illumi-
jointly learning to align and translate. arXiv, arXiv:14090473.                    nating brain structure and dynamics. Neuron 80, 568–577.

Balaguer, J., Spiers, H., Hassabis, D., and Summerfield, C. (2016). Neural         Deng, J., Dong, W., Socher, R., Li, L.J., Li, K., and Fei-Fei, L. (2009). Imagenet:
Mechanisms of Hierarchical Planning in a Virtual Subway Network. Neuron            a large-scale hierarchical image database. In Computer Vision and Pattern
90, 893–903.                                                                       Recognition, pp. 1–8.

Barlow, H. (1959). Sensory mechanisms, the reduction of redundancy, and            Denil, M., Agrawal, P., Kulkarni, T.D., Erez, T., Battaglia, P., and de Freitas, N.
intelligence. In The Mechanisation of Thought Processes (National Physical         (2016). Learning to perform physics experiments via deep reinforcement
Laboratory, UK: H.M. Stationery Office), pp. 535–539.                              learning. arXiv, arXiv:161101843.

Barnett, S.M., and Ceci, S.J. (2002). When and where do we apply what we           Dolan, R.J., and Dayan, P. (2013). Goals and habits in the brain. Neuron 80,
learn? A taxonomy for far transfer. Psychol. Bull. 128, 612–637.                   312–325.

Bastos, A.M., Usrey, W.M., Adams, R.A., Mangun, G.R., Fries, P., and Friston,      Doll, B.B., Duncan, K.D., Simon, D.A., Shohamy, D., and Daw, N.D. (2015).
K.J. (2012). Canonical microcircuits for predictive coding. Neuron 76,             Model-based choices involve prospective neural activity. Nat. Neurosci. 18,
695–711.                                                                           767–772.

Battaglia, P.W., Hamrick, J.B., and Tenenbaum, J.B. (2013). Simulation as an       Donoso, M., Collins, A.G., and Koechlin, E. (2014). Human cognition. Founda-
engine of physical scene understanding. Proc. Natl. Acad. Sci. USA 110,            tions of human reasoning in the prefrontal cortex. Science 344, 1481–1486.
18327–18332.
                                                                                   Doumas, L.A., Hummel, J.E., and Sandhofer, C.M. (2008). A theory of the dis-
Battaglia, P., Pascanu, R., Lai, M., Rezende, D., and Kavukcuoglu, K. (2016).      covery and predication of relational concepts. Psychol. Rev. 115, 1–43.
Interaction networks for learning about objects, relations and physics. arXiv,
arXiv:161200222.                                                                   Duan, Y., Schulman, J., Chen, X., Bartlett, P.L., Sutskever, I., and Abbeel, P.
                                                                                   (2016). RL^2: fast reinforcement learning via slow reinforcement learning.
Bengio, Y., Lee, D.H., Bornschein, J., Mesnard, T., and Lin, Z. (2015). Towards    arXiv, arXiv:1611.02779.
biologically plausible deep learning. arXiv, arXiv:150204156.
                                                                                   Durstewitz, D., Seamans, J.K., and Sejnowski, T.J. (2000). Neurocomputa-
Bi, G.Q., and Poo, M.M. (1998). Synaptic modifications in cultured hippo-          tional models of working memory. Nat. Neurosci. 3 (Suppl ), 1184–1191.
campal neurons: dependence on spike timing, synaptic strength, and postsyn-
aptic cell type. J. Neurosci. 18, 10464–10472.                                     Elman, J.L. (1990). Finding structure in time. Cogn. Sci. 14, 179–211.



                                                                                                                                Neuron 95, July 19, 2017 255

## Page 12

Neuron

                                                                                                                                         Review
Eslami, A., Heess, N., Weber, T.Y.T., Szepesvari, D., Kavukcuoglu, K., and          and optical erasure of synaptic memory traces in the motor cortex. Nature
Hinton, G. (2016). Attend, infer, repeat: fast scene understanding with genera-     525, 333–338.
tive models. arXiv, arXiv:160308575.
                                                                                    Hebb, D.O. (1949). The Organization of Behavior (John Wiley & Sons).
Esser, S.K., Merolla, P.A., Arthur, J.V., Cassidy, A.S., Appuswamy, R., Andreo-
poulos, A., Berg, D.J., McKinstry, J.L., Melano, T., Barch, D.R., et al. (2016).    Higgins, I., Matthey, L., Glorot, X., Pal, A., Uria, B., Blundell, C., Mohamed, S.,
Convolutional networks for fast, energy-efficient neuromorphic computing.           and Lerchner, A. (2016). Early visual concept learning with unsupervised deep
Proc. Natl. Acad. Sci. USA 113, 11441–11446.                                        learning. arXiv, arXiv:160605579.

Fodor, J.A., and Pylyshyn, Z.W. (1988). Connectionism and cognitive architec-       Hinton, G.E., McClelland, J.L., and Rumelhart, D.E. (1986). Distributed Repre-
ture: a critical analysis. Cognition 28, 3–71.                                      sentations. In Explorations in the Microstructure of Cognition (MIT Press),
                                                                                    pp. 77–109.
French, R.M. (1999). Catastrophic forgetting in connectionist networks. Trends
Cogn. Sci. 3, 128–135.                                                              Hinton, G.E., Osindero, S., and Teh, Y.W. (2006). A fast learning algorithm for
                                                                                    deep belief nets. Neural Comput. 18, 1527–1554.
Fukushima, K. (1980). Neocognitron: a self organizing neural network model
for a mechanism of pattern recognition unaffected by shift in position. Biol.       Hinton, G.E., Srivastava, N., Krizhevsky, A., Sutskever, I., and Salakhutdinov,
Cybern. 36, 193–202.                                                                R.R. (2012). Improving neural networks by preventing co-adaptation of feature
                                                                                    detectors. arXiv, arXiv:12070580.
Fusi, S., Drew, P.J., and Abbott, L.F. (2005). Cascade models of synaptically
stored memories. Neuron 45, 599–611.                                                Hochreiter, S., and Schmidhuber, J. (1997). Long short-term memory. Neural
                                                                                    Comput. 9, 1735–1780.
Gallistel, C., and King, A.P. (2009). Memory and the Computational Brain: Why
Cognitive Science will Transform Neuroscience (Wiley-Blackwell).                    Holyoak, K.J., and Thagard, P. (1997). The analogical mind. Am. Psychol.
                                                                                    52, 35–44.
Gatys, L.A., Ecker, A.S., and Bethge, M. (2015). A neural algorithm of artistic
style. arXiv, arXiv:1508.06576.                                                     Hong, S., Oh, J., Bohyung, H., and Lee, H. (2015). Learning transferrable
                                                                                    knowledge for semantic segmentation with deep convolutional neural
Gemici, M., Hung, C., Santoro, A., Wayne, G., Mohamed, S., Rezende, D.,             network. arXiv, arXiv:151207928.
Amos, D., and Lillicrap, T. (2017). Generative temporal models with memory.
arXiv, arXiv:170204649.                                                             Hong, H., Yamins, D.L., Majaj, N.J., and DiCarlo, J.J. (2016). Explicit informa-
                                                                                    tion for category-orthogonal object properties increases along the ventral
Gershman, S.J., and Daw, N.D. (2017). Reinforcement learning and episodic           stream. Nat. Neurosci. 19, 613–622.
memory in humans and animals: an integrative framework. Annu. Rev. Psy-
chol. 68, 101–128.                                                                  Hopfield, J.J. (1982). Neural networks and physical systems with emergent
                                                                                    collective computational abilities. Proc. Natl. Acad. Sci. USA 79, 2554–2558.
Gilmore, C.K., McCarthy, S.E., and Spelke, E.S. (2007). Symbolic arithmetic
knowledge without instruction. Nature 447, 589–591.                                 Hopfield, J.J., and Tank, D.W. (1986). Computing with neural circuits: a model.
                                                                                    Science 233, 625–633.
Glasser, M.F., Smith, S.M., Marcus, D.S., Andersson, J.L., Auerbach, E.J.,
Behrens, T.E., Coalson, T.S., Harms, M.P., Jenkinson, M., Moeller, S., et al.       Hubel, D.H., and Wiesel, T.N. (1959). Receptive fields of single neurones in the
(2016). The Human Connectome Project’s neuroimaging approach. Nat.                  cat’s striate cortex. J. Physiol. 148, 574–591.
Neurosci. 19, 1175–1187.
                                                                                    Huys, Q.J., Eshel, N., O’Nions, E., Sheridan, L., Dayan, P., and Roiser, J.P.
Goldman-Rakic, P.S. (1990). Cellular and circuit basis of working memory in         (2012). Bonsai trees in your head: how the pavlovian system sculpts goal-
prefrontal cortex of nonhuman primates. Prog. Brain Res. 85, 325–335.               directed choices by pruning decision trees. PLoS Comput. Biol. 8, e1002410.

Gopnik, A., and Schulz, L. (2004). Mechanisms of theory formation in young          Johnson, A., and Redish, A.D. (2007). Neural ensembles in CA3 transiently
children. Trends Cogn. Sci. 8, 371–377.                                             encode paths forward of the animal at a decision point. J. Neurosci. 27,
                                                                                    12176–12189.
Graves, A., Wayne, G., and Danihelka, I. (2014). Neural turing machines. arXiv,
arXiv:1410.5401.                                                                    Jonas, E., and Kording, K.P. (2017). Could a neuroscientist understand a
                                                                                    microprocessor? PLoS Comput. Biol. 13, e1005268.
Graves, A., Wayne, G., Reynolds, M., Harley, T., Danihelka, I., Grabska-Bar-
winska, A., Colmenarejo, S.G., Grefenstette, E., Ramalho, T., Agapiou, J.,         Jordan, M.I. (1997). Serial order: a parallel distributed processing approach.
et al. (2016). Hybrid computing using a neural network with dynamic external        Adv. Psychol. 121, 471–495.
memory. Nature 538, 471–476.
                                                                                    Kemp, C., Goodman, N.D., and Tenenbaum, J.B. (2010). Learning to learn
Gregor, K., Danihelka, I., Graves, A., Renzende, D., and Wierstra, D. (2015).       causal models. Cogn. Sci. 34, 1185–1243.
DRAW: a recurrent neural network for image generation. arXiv,
arXiv:150204623.                                                                    Khaligh-Razavi, S.M., and Kriegeskorte, N. (2014). Deep supervised, but not
                                                                                    unsupervised, models may explain IT cortical representation. PLoS Comput.
Hafner, R., and Riedmiller, M. (2011). Reinforcement learning in feedback con-      Biol. 10, e1003915.
trol. Mach. Learn. 84, 137–169.
                                                                                    Kirkpatrick, J., Pascanu, R., Rabinowitz, N., Veness, J., Desjardins, G., Rusu,
Hamrick, J.B., Ballard, A.J., Pascanu, R., Vinyals, O., Heess, N., and Battaglia,   A.A., Milan, K., Quan, J., Ramalho, T., Grabska-Barwinska, A., et al. (2017).
P.W. (2017). Metacontrol for adaptive imagination-based optimization. Pro-          Overcoming catastrophic forgetting in neural networks. Proc. Natl. Acad.
ceedings of the 5th International Conference on Learning Representations            Sci. USA 114, 3521–3526.
(ICLR 2017), pp. 1–21.
                                                                                    Koch, C., and Ullman, S. (1985). Shifts in selective visual attention: towards the
Harlow, H.F. (1949). The formation of learning sets. Psychol. Rev. 56, 51–65.       underlying neural circuitry. Hum. Neurobiol. 4, 219–227.

Hassabis, D., and Maguire, E.A. (2007). Deconstructing episodic memory with         Krakauer, J.W., Ghazanfar, A.A., Gomez-Marin, A., MacIver, M.A., and
construction. Trends Cogn. Sci. 11, 299–306.                                        Poeppel, D. (2017). Neuroscience needs behavior: correcting a reductionist
                                                                                    bias. Neuron 93, 480–490.
Hassabis, D., and Maguire, E.A. (2009). The construction system of the brain.
Philos. Trans. R. Soc. Lond. B Biol. Sci. 364, 1263–1271.                           Kriegeskorte, N., and Kievit, R.A. (2013). Representational geometry: inte-
                                                                                    grating cognition, computation, and the brain. Trends Cogn. Sci. 17, 401–412.
Haugeland, J. (1985). Artificial Intelligence: The Very Idea (MIT Press).
                                                                                    Krizhevsky, A., Sutskever, I., and Hinton, G. (2012). ImageNet classification
Hayashi-Takagi, A., Yagishita, S., Nakamura, M., Shirai, F., Wu, Y.I.,              with deep convolutional neural networks. In Advances in Neural Information
Loshbaugh, A.L., Kuhlman, B., Hahn, K.M., and Kasai, H. (2015). Labelling           Processing Systems 25, pp. 1097–1105.



256 Neuron 95, July 19, 2017

## Page 13

Neuron

Review
Kumaran, D., and McClelland, J.L. (2012). Generalization through the recurrent      Moore, T., and Zirnsak, M. (2017). Neural mechanisms of selective visual atten-
interaction of episodic memories: a model of the hippocampal system. Psy-           tion. Annu. Rev. Psychol. 68, 47–72.
chol. Rev. 119, 573–616.
                                                                                    Morav  cı́k, M., Schmid, M., Burch, N., Lisý, V., Morrill, D., Bard, N., Davis, T.,
Kumaran, D., Hassabis, D., and McClelland, J.L. (2016). What learning sys-          Waugh, K., Johanson, M., and Bowling, M. (2017). DeepStack: expert-level
tems do intelligent agents need? Complementary learning systems theory              artificial intelligence in heads-up no-limit poker. Science 356, 508–513.
updated. Trends Cogn. Sci. 20, 512–534.
                                                                                    Nguyen, A., Dosovitskiy, A., Yosinski, J., Borx, T., and Clune, J. (2016). Synthe-
Kurth-Nelson, Z., Economides, M., Dolan, R.J., and Dayan, P. (2016). Fast           sizing the preferred inputs for neurons in neural networks via deep generator
sequences of non-spatial state representations in humans. Neuron 91,                networks. arXiv, arXiv:160509304.
194–204.
                                                                                    Nishiyama, J., and Yasuda, R. (2015). Biochemical computation for spine
Lake, B.M., Salakhutdinov, R., and Tenenbaum, J.B. (2015). Human-level              structural plasticity. Neuron 87, 63–75.
concept learning through probabilistic program induction. Science 350,
1332–1338.                                                                          O’Doherty, J.P., Dayan, P., Friston, K., Critchley, H., and Dolan, R.J. (2003).
                                                                                    Temporal difference models and reward-related learning in the human brain.
Lake, B.M., Ullman, T.D., Tenenbaum, J.B., and Gershman, S.J. (2016).               Neuron 38, 329–337.
Building machines that learn and think like people. arXiv, arXiv:1604.00289.
                                                                                    O’Neill, J., Pleydell-Bouverie, B., Dupret, D., and Csicsvari, J. (2010). Play it
Larochelle, H., and Hinton, G. (2010). Learning to combine foveal glimpses          again: reactivation of waking experience and memory. Trends Neurosci. 33,
with a third-order Boltzmann machine. NIPS’10 Proceedings of the Interna-           220–229.
tional Conference on Neural Information Processing Systems, pp. 1243–1251.
                                                                                    O’Reilly, R.C., and Frank, M.J. (2006). Making working memory work: a
LeCun, Y., Boser, B., Denker, J.S., Henderson, D., Howard, R.E., Hubbard, W.,       computational model of learning in the prefrontal cortex and basal ganglia.
and Jackel, L.D. (1989). Backpropagation applied to handwritten zip code            Neural Comput. 18, 283–328.
recognition. Neural Comput. 1, 541–551.
                                                                                    Oh, J., Guo, X., Lee, H., Lewis, R., and Singh, S. (2015). Action-conditional
LeCun, Y., Bengio, Y., and Hinton, G. (2015). Deep learning. Nature 521,            video prediction using deep networks in Atari games. arXiv, arXiv:150708750.
436–444.
                                                                                    Ólafsdóttir, H.F., Barry, C., Saleem, A.B., Hassabis, D., and Spiers, H.J. (2015).
Leibo, J.Z., Liao, Q., Anselmi, F., Freiwald, W.A., and Poggio, T. (2017). View-    Hippocampal place cells construct reward related sequences through unex-
tolerant face recognition and Hebbian Learning imply mirror-symmetric neural        plored space. eLife 4, e06063.
tuning to head orientation. Curr. Biol. 27, 62–67.
                                                                                    Olshausen, B.A., Anderson, C.H., and Van Essen, D.C. (1993). A neurobiolog-
Legg, S., and Hutter, M. (2007). A collection of definitions of intelligence. In    ical model of visual attention and invariant pattern recognition based on dy-
Advances in Artificial General Intelligence: Concepts, Architectures and Algo-      namic routing of information. J. Neurosci. 13, 4700–4719.
rithms—Proceedings of the AGI Workshop, B. Goertzel and P. Wang, eds.
(Amsterdam IOS), pp. 17–24.                                                         Pfeiffer, B.E., and Foster, D.J. (2013). Hippocampal place-cell sequences
                                                                                    depict future paths to remembered goals. Nature 497, 74–79.
Lengyel, M., and Dayan, P. (2007). Hippocampal contributions to control: the
third way. In Advances in Neural Information Processing Systems 20, pp.             Posner, M.I., and Petersen, S.E. (1990). The attention system of the human
889–896.                                                                            brain. Annu. Rev. Neurosci. 13, 25–42.

Liao, Q., Leibo, J.Z., and Poggio, T. (2015). How important is weight symmetry      Raby, C.R., Alexis, D.M., Dickinson, A., and Clayton, N.S. (2007). Planning for
in backpropagation? arXiv, arXiv:151005067.                                         the future by western scrub-jays. Nature 445, 919–921.

Lillicrap, T.P., Cownden, D., Tweed, D.B., and Akerman, C.J. (2016). Random         Redish, A.D. (2016). Vicarious trial and error. Nat. Rev. Neurosci. 17, 147–159.
synaptic feedback weights support error backpropagation for deep learning.
Nat. Commun. 7, 13276.                                                              Reed, S., Zhang, Y., Zhang, Y., and Lee, S. (2015). Deep visual analogy-
                                                                                    making. In NIPS’15 Proceedings of the 28th International Conference on Neural
Lloyd, K., Becker, N., Jones, M.W., and Bogacz, R. (2012). Learning to use          Information Processing Systems, pp. 1252–1260.
working memory: a reinforcement learning gating model of rule acquisition in
rats. Front. Comput. Neurosci. 6, 87.                                               Reed, S., Akata, Z., Mohan, S., Tenka, S., Schiele, B., and Lee, H. (2016).
                                                                                    Learning what and where to draw. arXiv, arXiv:161002454.
Marblestone, A.H., Wayne, G., and Kording, K.P. (2016). Toward an integration
of deep learning and neuroscience. Front. Comput. Neurosci. 10, 94.                 Rezende, D., Eslami, A., Mohamed, S., Battaglia, P., Jaderberg, M., and
                                                                                    Heess, N. (2016a). Unsupervised learning of 3D structure from images. arXiv,
Marcus, G.F. (1998). Rethinking eliminative connectionism. Cognit. Psychol.         arXiv:160700662.
37, 243–282.
                                                                                    Rezende, D., Mohamed, S., Danihelka, I., Gregor, K., and Wierstra, D. (2016b).
Markram, H. (2006). The blue brain project. Nat. Rev. Neurosci. 7, 153–160.         One-shot generalization in deep generative models. arXiv, arXiv:160305106.

Marr, D., and Poggio, T. (1976). From understanding computation to under-           Riesenhuber, M., and Poggio, T. (1999). Hierarchical models of object recog-
standing neural circuitry. A.I. Memo 357, 1–22.                                     nition in cortex. Nat. Neurosci. 2, 1019–1025.

McClelland, J.L., and Rogers, T.T. (2003). The parallel distributed processing      Rosenblatt, F. (1958). The perceptron: a probabilistic model for information
approach to semantic cognition. Nat. Rev. Neurosci. 4, 310–322.                     storage and organization in the brain. Psychol. Rev. 65, 386–408.

McClelland, J.L., McNaughton, B.L., and O’Reilly, R.C. (1995). Why there are        Rowland, D.C., Roudi, Y., Moser, M.B., and Moser, E.I. (2016). Ten years of
complementary learning systems in the hippocampus and neocortex: insights           grid cells. Annu. Rev. Neurosci. 39, 19–40.
from the successes and failures of connectionist models of learning and mem-
ory. Psychol. Rev. 102, 419–457.                                                    Rumelhart, D.E., Hinton, G., and Williams, R.J. (1985). Learning internal repre-
                                                                                    sentations by error propagation. In Parallel Distributed Processing: Explora-
McCulloch, W., and Pitts, W. (1943). A logical calculus of ideas immanent in        tions in the Microstructure of Cognition, Volume 1 (MIT Press), pp. 318–362.
nervous activity. Bull. Math. Biophys. 5, 115–133.
                                                                                    Rumelhart, D.E., McClelland, J.L., and Group, P.R. (1986). Parallel Distributed
Mnih, V., Heess, N., Graves, A., and Kavukcuoglu, K. (2014). Recurrent models       Processing: Explorations in the Microstructures of Cognition, Volume 1
of visual attention. arXiv, arXiv:14066247.                                         (MIT Press).

Mnih, V., Kavukcuoglu, K., Silver, D., Rusu, A.A., Veness, J., Bellemare, M.G.,     Rusu, A.A., Rabinowitz, N., Desjardins, G., Soyer, H., Kirkpatrick, J., Kavuk-
Graves, A., Riedmiller, M., Fidjeland, A.K., Ostrovski, G., et al. (2015). Human-   cuoglu, K., Pascanu, R., and Hadsell, R. (2016a). Progressive neural networks.
level control through deep reinforcement learning. Nature 518, 529–533.             arXiv, arXiv:160604671.



                                                                                                                                  Neuron 95, July 19, 2017 257

## Page 14

Neuron

                                                                                                                                          Review
Rusu, A.A., Vecerik, M., Rothorl, T., Heess, N., Pascanu, R., and Hadsell, R.        Summerfield, J.J., Lepsien, J., Gitelman, D.R., Mesulam, M.M., and Nobre,
(2016b). Sim-to-real robot learning from pixels with progressive nets. arXiv,        A.C. (2006). Orienting attention based on long-term memory experience.
arXiv:161004286.                                                                     Neuron 49, 905–916.

Salinas, E., and Abbott, L.F. (1997). Invariant visual responses from attentional    Sutton, R.S. (1991). Dyna, an integrated architecture for learning, planning,
gain fields. J. Neurophysiol. 77, 3267–3272.                                         and reacting. ACM SIGART Bull. 2, 160–163.
Santoro, A., Bartunov, S., Botvinick, M., Wierstra, D., and Lillicrap, T. (2016).    Sutton, R.S., and Barto, A.G. (1981). Toward a modern theory of adaptive net-
One-shot Learning with Memory-Augmented Neural Networks. arXiv,                      works: expectation and prediction. Psychol. Rev. 88, 135–170.
arXiv:160506065.
                                                                                     Sutton, R., and Barto, A. (1998). Reinforcement Learning (MIT Press).
Santoro, A., Raposo, D., Barrett, D.G.T., Malinowski, M., Pascanu, R., Batta-
glia, P., and Lillicrap. T. (2017). A simple neural network module for relational    Tesauro, G. (1995). Temporal difference learning and TD-Gammon. Commun.
reasoning. arXiv, arXiv:1706.01427, https://arxiv.org/abs/1706.01427.                ACM 38, 58–68.
Saxe, A.M., Ganguli, S., and McClelland, J.L. (2013). Exact solutions to
                                                                                     Thrun, S., and Mitchell, T.M. (1995). Lifelong robot learning. Robot. Auton.
the nonlinear dynamics of learning in deep linear neural networks. arXiv,
                                                                                     Syst. 15, 25–46.
arXiv:13126120v3.

Scellier, B., and Bengio, Y. (2016). Equilibrium propagation: bridging the gap       Tolman, E.C. (1948). Cognitive maps in rats and men. Psychol. Rev. 55,
between energy-based models and backpropagation. arXiv, arXiv:160205179.             189–208.

Schacter, D.L., Addis, D.R., Hassabis, D., Martin, V.C., Spreng, R.N., and           Tsutsui, K., Grabenhorst, F., Kobayashi, S., and Schultz, W. (2016). A dynamic
Szpunar, K.K. (2012). The future of memory: remembering, imagining, and              code for economic object valuation in prefrontal cortex neurons. Nat.
the brain. Neuron 76, 677–694.                                                       Commun. 7, 12554.

Schaul, T., Quan, J., Antonoglou, I., and Silver, D. (2015). Prioritized experi-     Tulving, E. (1985). How many memory systems are there? American Psychol-
ence replay. bioRxiv, arXiv:1511.05952.                                              ogist 40, 385–398.

Schmidhuber, J. (2014). Deep learning in neural networks: an overview. arXiv,        Tulving, E. (2002). Episodic memory: from mind to brain. Annu. Rev. Psychol.
14047828.                                                                            53, 1–25.

Schultz, W., Dayan, P., and Montague, P.R. (1997). A neural substrate of pre-        Turing, A.M. (1936). On computable numbers, with an application to the
diction and reward. Science 275, 1593–1599.                                          Entscheidungs problem. Proc. Lond. Math. Soc. 2, 230–265.
Serre, T., Wolf, L., Bileschi, S., Riesenhuber, M., and Poggio, T. (2007). Robust    Turing, A. (1950). Computing machinery and intelligence. Mind 236, 433–460.
object recognition with cortex-like mechanisms. IEEE Trans. Pattern Anal.
Mach. Intell. 29, 411–426.                                                           van den Oord, A., Dieleman, S., Zen, H., Simonyan, K., Vinyals, O., Graves, A.,
                                                                                     Kalchbrenner, N., Senior, A., and Kavukcuoglu, K. (2016). WaveNet: a gener-
Shallice, T. (1988). From Neuropsychology to Mental Structure (Cambridge
                                                                                     ative model for raw audio. arXiv, arXiv:160903499.
University Press).

Silver, D., Huang, A., Maddison, C.J., Guez, A., Sifre, L., van den Driessche, G.,   Vinyals, O., Blundell, C., Lillicrap, T., Kavukcuoglu, K., and Wierstra, D. (2016).
Schrittwieser, J., Antonoglou, I., Panneershelvam, V., Lanctot, M., et al. (2016).   Matching networks for one shot learning. arXiv, arXiv:160604080.
Mastering the game of Go with deep neural networks and tree search. Nature
529, 484–489.                                                                        Wang, J., Kurth-Nelson, Z., Tirumala, D., Soyer, H., Leibo, J.Z., Munos, R.,
                                                                                     Blundell, C., Kumaran, D., and Botvinick, M.M. (2016). Learning to reinforce-
Simonyan, K., Vedaldi, A., and Zisserman, A. (2013). Deep inside convolutional       ment learn. arXiv, arXiv:161105763.
networks: visualising image classification models and saliency maps. arXiv,
arXiv:13126034.                                                                      Werbos, P.J. (1974). Beyond Regression: New Tools for Prediction and Anal-
                                                                                     ysis in the Behavioral Sciences (Harvard University).
Singer, A.C., and Frank, L.M. (2009). Rewarded outcomes enhance reactiva-
tion of experience in the hippocampus. Neuron 64, 910–921.                           Weston, J., Chopra, S., and Bordes, A. (2014). Memory networks. arXiv,
                                                                                     arXiv:14103916.
Skaggs, W.E., and McNaughton, B.L. (1996). Replay of neuronal firing
sequences in rat hippocampus during sleep following spatial experience.              Whittington, J.C.R., and Bogacz, R. (2017). An approximation of the error
Science 271, 1870–1873.                                                              backpropagation algorithm in a predictive coding network with local Hebbian
                                                                                     synaptic plasticity. Neural Comput. 29, 1229–1262.
Smith, L.B. (1995). Self-organizing processes in learning to learn words: devel-
opment is not induction. In Basic and Applied Perspectives on Learning,              Wu, Y., Schuster, M., Chen, Z., Le, Q.V., Norouzi, M., Macherey, W., Krikun,
Cognition, and Development. The Minnesota Symposia on Child Psychology               M., Cao, Y., Gao, Q., Macherey, K., et al. (2016). Google’s neural machine
(Lawrence Erlbaum Associates), pp. 1–32.                                             translation system: bridging the gap between human and machine translation.
                                                                                     arXiv, arXiv:160908144.
Solway, A., Diuk, C., Córdova, N., Yee, D., Barto, A.G., Niv, Y., and Botvinick,
M.M. (2014). Optimal behavioral hierarchy. PLoS Comput. Biol. 10, e1003779.          Xu, K., Kiros, J., Courville, A., Salakhutdinov, R., and Bengio, Y. (2015). Show,
                                                                                     attend and tell: neural image caption generation with visual attention. arXiv,
Spelke, E.S., and Kinzler, K.D. (2007). Core knowledge. Dev. Sci. 10, 89–96.
                                                                                     arXiv:150203044.
Squire, L.R., Stark, C.E., and Clark, R.E. (2004). The medial temporal lobe.
Annu. Rev. Neurosci. 27, 279–306.                                                    Yamins, D.L., and DiCarlo, J.J. (2016). Using goal-driven deep learning models
                                                                                     to understand sensory cortex. Nat. Neurosci. 19, 356–365.
St. John, M.F., and McClelland, J.L. (1990). Learning and applying contextual
constraints in sentence comprehension. Artif. Intell. 46, 217–257.                   Yang, G., Pan, F., and Gan, W.B. (2009). Stably maintained dendritic spines are
                                                                                     associated with lifelong memories. Nature 462, 920–924.
Stachenfeld, K., Botvinick, M.M., and Gershman, S.J. (2014). Design principles
of hippocampal cognitive maps. In Advances in Neural Information Processing          Zahavy, T., Zrihem, N.B., and Mannor, S. (2016). Graying the black box: under-
Systems 27, pp. 2528–2536.                                                           standing DQNs. arXiv, arXiv:160202658.

Sukhbaatar, S., Szlam, A., Weston, J., and Fergus, R. (2015). End-to-end             Zaremba, W., and Sutskever, I. (2014). Learning to execute. arXiv,
memory networks. arXiv, arXiv:150308895.                                             arXiv:1410.4615.




258 Neuron 95, July 19, 2017
