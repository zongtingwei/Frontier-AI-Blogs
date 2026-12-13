# DeepType: Multilingual Entity Linking by Neural Type System Evolution

Source: https://arxiv.org/pdf/1802.01021

## Page 1

DeepType: Multilingual Entity Linking by Neural Type System Evolution

                                                                   Jonathan Raiman                                            Olivier Raiman
                                                                         OpenAI                                                  Agilience
                                                                 San Francisco, California                                      Paris, France
                                                                 raiman@openai.com                                          or@agilience.com




arXiv:1802.01021v1 [cs.CL] 3 Feb 2018
                                                                    Abstract                                 2017), a loss function that trades off specificity for accu-
                                                                                                             racy by incorporating hypo/hypernymy relations (Deng et
                                          The wealth of structured (e.g. Wikidata) and unstructured          al. 2012), using NER types to constrain the behavior of an
                                          data about the world available today presents an incredible        Entity Linking system (Ling, Singh, and Weld 2015), or
                                          opportunity for tomorrow’s Artificial Intelligence. So far, in-
                                          tegration of these two different modalities is a difficult pro-
                                                                                                             more recently integrating explicit type constraints within a
                                          cess, involving many decisions concerning how best to repre-       decoder’s grammar for neural semantic parsing (Krishna-
                                          sent the information so that it will be captured or useful, and    murthy, Dasigi, and Gardner 2017). However, current ap-
                                          hand-labeling large amounts of data. DeepType overcomes            proaches face several difficulties:
                                          this challenge by explicitly integrating symbolic information      • Selection of the right symbolic information based on the
                                          into the reasoning process of a neural network with a type            utility or information gain for a target task.
                                          system. First we construct a type system, and second, we use
                                          it to constrain the outputs of a neural network to respect the     • Design of the representation for symbolic information (hi-
                                          symbolic structure. We achieve this by reformulating the de-          erarchy, grammar, constraints).
                                          sign problem into a mixed integer problem: create a type sys-      • Hand-labelling large amounts of data.
                                          tem and subsequently train a neural network with it. In this
                                          reformulation discrete variables select which parent-child re-        DeepType overcomes these difficulties by explicitly in-
                                          lations from an ontology are types within the type system,         tegrating symbolic information into the reasoning process
                                          while continuous variables control a classifier fit to the type    of a neural network with a type system that is automati-
                                          system. The original problem cannot be solved exactly, so we       cally designed without human effort for a target task. We
                                          propose a 2-step algorithm: 1) heuristic search or stochastic      achieve this by reformulating the design problem into a
                                          optimization over discrete variables that define a type system     mixed integer problem: create a type system by selecting
                                          informed by an Oracle and a Learnability heuristic, 2) gradi-      roots and edges from an ontology that serve as types in a type
                                          ent descent to fit classifier parameters. We apply DeepType to     system, and subsequently train a neural network with it. The
                                          the problem of Entity Linking on three standard datasets (i.e.     original problem cannot be solved exactly, so we propose a
                                          WikiDisamb30, CoNLL (YAGO), TAC KBP 2010) and find
                                                                                                             2-step algorithm:
                                          that it outperforms all existing solutions by a wide margin,
                                          including approaches that rely on a human-designed type sys-      1. heuristic search or stochastic optimization over the dis-
                                          tem or recent deep learning-based entity embeddings, while            crete variable assignments controlling type system design,
                                          explicitly using symbolic information lets it integrate new en-       using an Oracle and a Learnability heuristic to ensure that
                                          tities without retraining.                                            design decisions will be easy to learn by a neural network,
                                                                                                                and will provide improvements on the target task,
                                                             1    Introduction                              2. gradient descent to fit classifier parameters to predict the
                                                                                                                behavior of the type system.
                                        Online encyclopedias, knowledge bases, ontologies (e.g.                 In order to validate the benefits of our approach, we fo-
                                        Wikipedia, Wikidata, Wordnet), alongside image and video             cus on applying DeepType to Entity Linking (EL), the task
                                        datasets with their associated label and category hierarchies        of resolving ambiguous mentions of entities to their referent
                                        (e.g. Imagenet (Deng et al. 2009), Youtube-8M (Abu-El-               entities in a knowledge base (KB) (e.g. Wikipedia). Specif-
                                        Haija et al. 2016), Kinetics (Kay et al. 2017)) offer an un-         ically we compare our results to state of the art systems on
                                        precedented opportunity for incorporating symbolic repre-            three standard datasets (WikiDisamb30, CoNLL (YAGO),
                                        sentations within distributed and neural representations in          TAC KBP 2010). We verify whether our approach can work
                                        Artificial Intelligence systems. Several approaches exist for        in multiple languages, and whether optimization of the type
                                        integrating rich symbolic structures within the behavior of          system for a particular language generalizes to other lan-
                                        neural networks: a label hierarchy aware loss function that          guages1 by training our full system in a monolingual (En-
                                        relies on the ultrametric tree distance between labels (e.g.         glish) and bilingual setup (English and French), and also
                                        it is worse to confuse sheepdogs and skyscrapers than it is
                                                                                                               1
                                        to confuse sheepdogs and poodles) (Wu, Tygert, and LeCun                   e.g. Do we overfit to a particular set of symbolic structures use-

## Page 2

evaluate our Oracle (performance upper bound) on German              ence (Milne and Witten 2008; Ferragina and Scaiella 2010;
and Spanish test datasets. We compare stochastic optimiza-           Yamada et al. 2016).
tion and heuristic search to solve our mixed integer problem
by comparing the final performance of systems whose type             Entity Linking with Types
systems came from different search methodologies. We also            In this work we extend the EL task to associate with each
investigate whether symbolic information is captured by us-          entity a series of types (e.g. Person, Place, etc.) that if
ing DeepType as pretraining for Named Entity Recognition             known, would rule out invalid answers, and therefore ease
(NER) on two standard datasets (i.e. CoNLL 2003 (Sang and            linking (e.g. the context now enables types to disambiguate
Meulder 2003), OntoNotes 5.0 (CoNLL 2012) (Pradhan et                “Washington”). Knowledge of the types T associated with a
al. 2012)).                                                          mention can also help prune entities from the the proposal
   Our key contributions in this work are as follows:                set, to produce a constrained set: Em,T ⊆ Em . In a proba-
• A system for integrating symbolic knowledge into the rea-          bilistic setting it is also possible to rank an entity e in doc-
  soning process of a neural network through a type system,          ument x according to its likelihood under the type system
  to constrain the behavior to respect the desired symbolic          prediction and under the entity model:
  structure, and automatically design the type system with-            P(e|x) ∝ Ptype (types(e)|x) · Pentity (e|x, types(e)). (1)
  out human effort.
• An approach to EL that uses type constraints, reduces              In prior work, the 112 FIGER Types (Ling and Weld 2012)
  disambiguation resolution complexity from O(N 2 ) to               were associated with entities to combine an NER tagger with
  O(N ), incorporates new entities into the system with-             an EL system (Ling, Singh, and Weld 2015). In their work,
  out retraining, and outperforms all existing solutions by          they found that regular NER types were unhelpful, while
  a wide margin.                                                     finer grain FIGER types improved system performance.
We release code for designing, evolving, and training neural                  3    DeepType for Entity Linking
type systems2 . Moreover, we observe that disambiguation
accuracy reaches 99.0% on CoNLL (YAGO) and 98.6% on                  DeepType is a strategy for integrating symbolic knowledge
TAC KBP 2010 when entity types are predicted by an Or-               into the reasoning process of a neural network through a type
acle, suggesting that EL would be almost solved if we can            system. When we apply this technique to EL, we constrain
improve type prediction accuracy.                                    the behavior of an entity prediction model to respect the
   The rest of this paper is structured as follows. In Sec-          symbolic structure defined by types. As an example, when
tion 2 we introduce EL and EL with Types, in Section 3               we attempt to disambiguate “Jaguar” the benefits of this ap-
we describe DeepType for EL, In Section 4 we provide ex-             proach are apparent: our decision can be based on whether
perimental results for DeepType applied to EL and evidence           the predicted type is Animal or Road Vehicle as shown visu-
of cross-lingual and cross-domain transfer of the represen-          ally in Figure 1.
tation learned by a DeepType system. In Section 5 we relate             In this section, we will first define key terminology, then
our work to existing approaches. Conclusions and directions          explain the model and its sub-components separately.
for future work are given in Section 6.
                                                                     Terminology
                           2    Task                                 Relation Given some knowledge graph or feature set, a re-
                                                                     lation is a set of inheritance rules that define membership or
Before we define how DeepType can be used to constrain               exclusion from a particular group. For instance the relation
the outputs of a neural network using a type system, we will         instance of(city) selects all children of the root city
first define the goal task of Entity Linking.                        connected by instance of as members of the group, de-
                                                                     picted by outlined boxes in Figure 2.
Entity Linking The goal is to recover the ground truth en-           Type In this work a type is a label defined by a relation
tities in a KB referred to in a document by locating mentions        (e.g. IsHuman is the type applied to all children of Human
(text spans), and for each mention properly disambiguating           connected by instance of).
the referent entity. Commonly, a lookup table that maps each
mention to a proposal set of entities for each mention m:            Type Axis A set of mutually exclusive types (e.g.
Em = {e1 , . . . , en } (e.g. “Washington” could mean Wash-          IsHuman ∧ IsPlant = {}).
ington, D.C. or George Washington). Disambiguation is                Type System A grouping of type axes, A, along with a
finding for each mention m the a ground truth entity eGT in          type labelling function: {t1 , . . . , tk } = TypeLabeler(e, A).
Em . Typically, disambiguation operates according to two cri-        For instance a type system with two axes {IsA, Topic}
teria: in a large corpus, how often does a mention point to an       assigns to George Washington: {Person, Politics},
entity, LinkCount(m, e), and how often does entity e1 co-            and to Washington, D.C.: {Place, Geography}).
occur with entity e2 , an O(N 2 ) process, often named coher-
ful only in English, or can we discover a knowledge representation   Model
that works across languages?                                         To construct an EL system that uses type constraints we re-
    2
      http://github.com/openai/deeptype                              quire: a type system, the associated type classifier, and a

## Page 3

Sentence
                                                                  The prey saw a jaguar cross in the jungle.                                             The man saw a Jaguar speed on the highway.
                                                                    0.999 “jaguar”                 “jungle”                                                  “Jaguar”               “highway”
                                                              1.0                                                                                                                                             0.80




                                          Type Probability
                                                                                                                                  0.56
                                                              0.5                                                  0.25                                         0.35
                                                                                                                                                                              0.24
                                                                                2e-7 5e-7       0                         1e-5           2e-3            4e-3          4e-3                 1e-4 1e-3 3e-2
                                                              0.0
                                                                              nim                                         nim                                 ni m                                  nim
                                                                             ve    al                                    ve    al                            ve     al                             ve    al
                                                                  A            hi cl                        A              hi cl                 A             hi  cl                  A             hi cle
                                                                  Ph       Re       e                         Ph       Re       e                 Ph       Re        e                  Ph       Re
                                                                      ad
                                                                     ys ic     gion                              ad
                                                                                                                 ys ic     gion                      ys  ad
                                                                                                                                                        ic     g ion                       ad
                                                                                                                                                                                           ys ic     gion
                                                                  Ro      al O                                 Ro     al O                         Ro     al O                           Ro     al O bj
                                                                               bj ec                                       bj ec                               bj  ec                                   ec
                                                                                     t                                           t                                    t                                    t
                                                              Entity             jaguar   Jaguar                     jungle         jungle      jaguar            Jaguar                highway      Highway
                                                   Type                          Animal Road vehicle                 Region         Music       Animal          Road vehicle         Physical Object   Film
                                              only link Prob.                       0.29             0.60              0.35              0.17     0.29                 0.60                0.85          0.04
                                              Prob. w/. types                       1.0               0.0                 1.0            0.0      0.0                   1.0                 1.0              0.0

                        Figure 1: Example model output: “jaguar” refers to different entities depending on context. Predicting the type associated with
                        each word (e.g. animal, region, etc.) helps eliminate options that do not match, and recover the true entity. Bar charts give the
                        system’s belief over the type-axis “IsA”, and the table shows how types affects entity probabilities given by Wikipedia links.

                                                                      subclass of      human         subclass of
… Type k
                                                                                     settlement
                                                                                                                                                ables that define our type system (i.e. boolean variables
    softmax                              instance of                             instance of         …
                                                                                                                                                defining if a parent-child relation gets included in our
                                                                         city                     kibbutz    neighborhood
                                                              Paris                 Fortaleza                       instance of
                                                                                                                                                type system), θ as the parameters for our entity predic-
…       FC
                                     located in                          instance of                        Upper East Side                     tion model and type classifier, and Smodel (A, θ) as the
                                                       Mona Lisa                    Alhambra                                                    disambiguation accuracy given a test corpus containing
 Bi-LSTM
                                                                            Type relation root      non-member entity                           mentions M = (m0 , eGT                             GT
                                                                                                                                                                         0 , Em0 ), . . . , (mn , en , Emn ) .
opout                                                                  Child entity, member    active edge inactive edge
                                                                                                                                                We now assume our model produces some score for
…            Word n
                        Figure 2: Defining group membership with a knowledge                                                                    each proposed entity e given a mention m in a doc-
                        graph relation: children of root (city) via edge (instance of).                                                         ument D, defined EntityScore(e, m, D, A, θ). The pre-
                                                                                                                                                dicted entity for a given mention is thus: e∗ =
                                                                                                                                                argmaxe∈Em EntityScore(e, m, D, A, θ). If e∗ = eGT , the
                        model for predicting and ranking entities given a mention.                                                              mention is disambiguated. Our problem is thus defined as:
                        Instead of assuming we receive a type system, classifier, en-                                                                                                         1eGT (e∗ )
                                                                                                                                                                                  P
                        tity prediction model, we will instead create the type sys-                                                                                                        (m,eGT ,Em )∈M
                        tem and its classifier starting from a given entity predic-                                                               max max Smodel (A, θ) =                                            . (2)
                                                                                                                                                     A          θ                                    |M |
                        tion model and ontology with text snippets containing entity
                        mentions (e.g. Wikidata and Wikipedia). For simplicity we                                                                 This original formulation cannot be solved exactly4 . To
                        use LinkCount(e, m) as our entity prediction model.                                                                     make this problem tractable we propose a 2-step algorithm:
                            We restrict the types in our type systems to use a set of
a jaguar cross in the jungle.                                                                                                                   1. Discrete Optimization of Type System: Heuristic search
                        parent-childThe         man saw a Jaguar speed on the highway.
                                             relations      over the ontology in Wikipedia and
 r”                   “jungle”                  “Jaguar”                “highway”                                                                  or stochastic optimization over the discrete variables of
                        Wikidata, where each type axis has a0.80root node r and an
                          0.56                                                                                                                     the type system, A, informed by a Learnability heuristic
                        edge type g, that0.35sets membership                 or exclusion from the axis
    0
                0.25
                     1e-5
                                                         0.24                                                                                      and an Oracle.
                        (e.g.2e-3 r = 4e-3
                                         human, e   4e-3 = instance 1e-4 1e-3 3e-2
                                                                                  of, splits entities into:
bj
O
  ect
               A
                        human vs. non-human3 ).
                          ni
                         ve
                            m
                           hi
                               al
                              cl           A
                                                           ni
                                                          ve
                                                             m
                                                            hi
                                                                al
                                                               cl                    A
                                                                                                 ni
                                                                                                ve
                                                                                                   m
                                                                                                  hi
                                                                                                      al
                                                                                                     cl
                                                                                                                                                2. Type classifier: Gradient descent over continuous vari-
                                e                                e                                     e
               Ph
                Ro  ic
                       R
                  ys egio
                   ad
                      al O bjec
                               n
                                                Ph ys egio
                            We then reformulate the problem into a mixed inte-
                                                     ic
                                                    Ro
                                                        R
                                                       al O
                                                             ad
                                                            bjec
                                                                n
                                                                                      Ph
                                                                                       Ro
                                                                                         ys egio
                                                                                           ad
                                                                                           ic
                                                                                              R
                                                                                             al O bjec
                                                                                                      n                                            ables θ to fit type classifier and entity prediction model.
                                 t                                t                                     t
r Jaguar        jungle ger jungleproblem,jaguarwhere Jaguar
                                                         discretehighway
                                                                     variablesHighway control which roots
 ) Motors      (forest)       (music)      (feline)     Motors     (road)       (film)
                                                                                                                                                  We will now explain in more detail discrete optimization
      0.60        0.35  r   ,  . .
                          1 0.17 k . , r  and0.29edge   types
                                                          0.60 g   , . .
                                                                  1 0.85 . , g    among
                                                                               k 0.04      all roots R and                                      of a type system, our heuristics (Oracle and Learnability
      0.0         1.0 edge0.0types G 0.0will define       1.0   type1.0 axes, 0.0while the continuous                                           heuristic), the type classifier, and inference in this model.
                        variables θ parametrize a classifier fit to the type system.
                        Our goal in type system design is to select parent-child re-                                                            Discrete Optimization of a Type System
                        lations that a classifier easily predicts, and where the types                                                          The original objective Smodel (A, θ) cannot be solved ex-
                        improve disambiguation accuracy.                                                                                        actly, thus we rely on heuristic search or stochastic opti-
                                                                                                                                                mization to find suitable assignments for A. To avoid train-
                        Objective                                                                                                               ing an entire type classifier and entity prediction model for
                        To formally define our mixed integer problem, let us                                                                    each evaluation of the objective function, we instead use a
                        first denote A as the assignment for the discrete vari-                                                                                                  7
                                                                                                                                                     There are ∼ 22.4·10 choices if each Wikipedia article can be
                                                                                                                                                     4
                             3
                                 Type “instance of:human” mimics the NER PER label.                                                             a type within our type system.

## Page 4

𝜎            Is Animal?
proxy objective J for the discrete optimization5 . To ensure                                      𝜎         Is Animal?
                                                                                                                                                                Type Axis 1 … Type Axis k
                                                                                                                                                                                                                                                subcl
                                                                                                                                                                    Type Axis 1 … Type Axis k
that maximizing J(A) also maximizes Smodel (A, θ), we in-                                FC                                                                         softmax                softmax                                    instance
                                                                                                 FC                                                                                                                          instance of
troduce a Learnability heuristic and an Oracle that quantify                           dropout
                                                                                                                                                                       softmax           softmax                                                Pari
                                                                                                                                                                                                                                                  ci
                                                                                                                                                                       FC            …       FC                                   Paris
the disambiguation power of a proposed type system, an es-                                    dropout                                                                    FC          …      FC
                                                                                                                                                                                                                             located
                                                                                                                                                                                                                         located in
                                                                                                                                                                                                                                      in
                                                                                                                                                                                                                                                   in
timate of how learnable the type axes in the selected solution                         concat                                                                           Stacked Bi-LSTM                                                   Mona L
                                                                                                concat                                                                    Stacked Bi-LSTM                                         Mona Lisa
will be. We measure an upper bound for the disambiguation               prey saw prey
                                                                                   a saw
                                                                                      jaguar cross the
                                                                                          a jaguar crossJungle
                                                                                                         the Jungle                                                           dropout
                                                                                                                                                                               dropout
                                                                                                                                                                                                                                                 Chil
power by measuring disambiguation accuracy Soracle for a                Word embedding
                                                                               Word      Fully-connected
                                                                                    embedding             layerlayer
                                                                                               Fully-connected
                                                                                                                                                                 Word
                                                                                                                                                                Word 11              …
                                                                                                                                                                                     …       Word
                                                                                                                                                                                             Wordn n
type classifier Oracle over a test corpus.                                                       (a)
   To ensure that the additional disambiguation power of a                                                                                                                           (b)
solution A translates in practice we weigh by an estimate of
solution’s learnability Learnability(A) improvements be-                   Figure 3: Text window human   classifier in (a) serves as type Learn-
tween Soracle and the accuracy of a system that predicts only              ability estimator,      whilegreedy
                                                                                      Knowledge Base /     the network inType(b)      takes longerTypetoAxis 1
                                                                                                                                  Axis 1
                                                                                         Relations       beam search                                                Labeled Data     …                              …
according to the entity prediction model6 , Sgreedy .                      train, but (e.g.
                                                                                     discovers
                                                                                            Wikidata) long-term dependencies Type Axisto
                                                                                                                                       k predict Type
                                                                                                                                                typesAxis k
   Selecting a large number of type axes will provide strong               and jointly produces a Cross-Entropy
                                                                                                         distributionMethod
                                                                                                                         for multiple type axes.               Corpus with labels/e
                                                                                                               Genetic Algorithm
                                                                                                                                                                                                                                  (e.g. Wikipedia
disambiguation power, but may lead to degenerate solu-
tions that are harder to train, slow down inference, and lack
higher-level concepts that provide similar accuracy with less              simpler classifiers for each type axis. We measure the area
axes. We prevent this by adding a per type axis penalty of λ.              under its receiver operating characteristics curve (AUC) for
   Combining these three terms gives us the equation for J:                each classifier and compute    the Thetype       system’s learnability:
                                                                                                                                            Sentence
                                                                                                   P                  prey saw a jaguar cross in the jungle.                                                                      The man saw
                                                                                                     t∈A AUC(t)
       J(A) =(Soracle − Sgreedy ) · Learnability(A) +                      Learnability(A) =            |A| 1.0 .  0.999We       use a text “jungle”
                                                                                                                          “jaguar”                window                                                                              “Jaguar”


                                                                                                                         Sentence
                                                                                                                                            Type Probability
                                                                 (3)       classifier trained over windows Theof
                                                                                                               0.5 10     words
                                                                                                                   prey saw            before
                                                                                                                                 a jaguar       and
                                                                                                                                          cross in       0.56
                                                                                                                                                    the after
                                                                                                                                                         jungle.                                                                            The m
             Sgreedy − |A| · λ.                                                                                                                0.25                                                                                        0.35

                                                                           a mention. Words are represented         with
                                                                                                                0.999
                                                                                                           1.0 0.0
                                                                                                                         2e-7
                                                                                                                               randomly initialized
                                                                                                                               5e-7
                                                                                                                        “jaguar”     0              1e-5
                                                                                                                                                       “jungle”2e-3                                                                4e-3            “J
                                                                                                                                                                                                                                                 4e-3
                                                                                                                                                                            ni                               ni                           ni
Oracle Our Oracle is a methodology for abstracting away                    word embeddings; the classifier is illustrated in Figure 3a.                                       m                                m




                                                                                                                         Type Probability
                                                                                                                                                                       ad        al                               al                        m al
                                                                                                                                                              0.56
                                                                                                                                                                A
                                                                                                                                                                           vehi cl                A
                                                                                                                                                                                                            vehi cl           A          vehi
                                                                                                           0.5                                                   Ph       R
                                                                                                                                                                    ys egio
                                                                                                                                                                                  e               Ph      R
                                                                                                                                                                                                     ys egio
                                                                                                                                                                                                      ad
                                                                                                                                                                                                                   e
                                                                                                                                                                                                                                  ad         cle    0
machine learning performance from the underlying repre-                    AUC is averaged over 4 training runs2e-7for        5e-7each
                                                                                                                                     0   type 0.25
                                                                                                                                                 axis. 1e-5
                                                                                                                                                                  Ro  ic
                                                                                                                                                                    2e-3
                                                                                                                                                                        al O bjec
                                                                                                                                                                                 n
                                                                                                                                                                                   t
                                                                                                                                                                                                  Ro   ical O bjec
                                                                                                                                                                                                                  n
                                                                                                                                                                                                                    t
                                                                                                                                                                                                                               Ph
                                                                                                                                                                                                                               Ro ys egio
                                                                                                                                                                                                                                    ic
                                                                                                                                                                                                                                       R
                                                                                                                                                                                                                                      al O
                                                                                                                                                                                                                                              n
                                                                                                                                                                                                                                            4e-3
                                                                                                                                                0.0Entity
sentational power of a type system A. It operates on a test                                                                                          Type
                                                                                                                                                                  Ro nim
                                                                                                                                                                     ad
                                                                                                                                                                            jaguar   Jaguar
                                                                                                                                                                            Animal Road vehicle
                                                                                                                                                                               al
                                                                                                                                                                                                        jungle
                                                                                                                                                                                                        Region
                                                                                                                                                                                                                  jungle
                                                                                                                                                                                                                 ni
                                                                                                                                                                                                                  Music
                                                                                                                                                                                                                   m  al
                                                                                                                                                                                                                             jaguar
                                                                                                                                                                                                                             Animal    nim
                                                                                                                                                                                                                                             Jagu
                                                                                                                                                                                                                                           Road ve
                                                                                                                                                                                                                                                ve
corpus with a set of mentions, entities, and proposal sets:                Type Classifier                                                        A
                                                                                                                                                only link Prob.Ph       R
                                                                                                                                                                  ys egio
                                                                                                                                                                         vehi cl
                                                                                                                                                                              0.29
                                                                                                                                                                                e          0.60   A   Ph   0.35
                                                                                                                                                                                                              R
                                                                                                                                                                                                         ys egio
                                                                                                                                                                                                        ad
                                                                                                                                                                                                                vehi cl
                                                                                                                                                                                                                   0.17e       0.29   A
                                                                                                                                                                                                                                          al
                                                                                                                                                                                                                                            ad
                                                                                                                                                                                                                                                  hic
                                                                                                                                                                                                                                                  0.60

mi , eGT
                                                                                                                                                                    ic         n                           ic         n
      i , Emi . The Oracle prunes each proposal set to only
                                                                                                                                                Prob. w/. types       al O bj 1.0          0.0        Ro     al
                                                                                                                                                                                                           1.0  O  0.0
                                                                                                                                                                                                                  bj           0.0        Ro      1.0
                                                                           After the discrete optimizationEntity
                                                                                                               has completed
                                                                                                                         jaguar
                                                                                                                                       we now
                                                                                                                                    Jaguar
                                                                                                                                                    have
                                                                                                                                                jungle jungle
                                                                                                                                                                             ec  t                                  ec  t
                                                                                                                                                                                                                                      jaguar
contain entities whose types match those of eGT i , yielding               a type system A. We can nowType     use this       typeRoad
                                                                                                                         Animal     system
                                                                                                                                       vehicle to  labelMusic
                                                                                                                                                Region                                                                                Animal         R
Em,oracle . Types fully disambiguate when |Em,oracle | = 1,                data in multiple languages from      text
                                                                                                        only link Prob. snippets 0.60
                                                                                                                           0.29     associated0.35with 0.17                                                                            0.29
otherwise we use the entity prediction model to select the                 the ontology7 , and supervizeProb.
                                                                                                          a w/.
                                                                                                              Typetypes    1.0
                                                                                                                         classifier.  0.0         1.0    0.0                                                                              0.0

right entity in the remainder set Emi ,oracle :                               The goal for this classifier is to discover long-term de-
       Oracle(m) = argmax Pentity (e|m, types(x)).               (4)       pendencies in the input data that let it reliably predict types
                     e∈Em,oracle                                           across many contexts and languages. For this reason we se-
                                                                           lect a bidirectional-LSTM (Lample et al. 2016) with word,
If Oracle(m) = eGT , the mention is disambiguated.                         prefix, and suffix embeddings as done in (Andor et al. 2016).
Oracle accuracy is denoted Soracle given a type sys-                       Our network is shown pictorially in Figure 3b. Our clas-
tem
    over a test corpus containing mentions M =                            sifier is trained to minimize the negative log likelihood of
  (m0 , eGT                        GT
         0 , Em0 ), . . . , (mn , en , Emn ) :                             the per-token types for each type axis in the document D
                                                                                                Pk
                     (m,eGT ,Em )∈M 1eGT (Oracle(m))
                                                                           with L tokens: − i=1 log Pi (ti,1 , . . . , ti,L |D). When us-
                 P
       Soracle =                                     . (5)                 ing Wikipedia as our source of text snippets our label super-
                                     |M |                                  vision is partial8 , so we make a conditional independence
                                                                           assumption about our predictions and use Softmax as our
Learnability To ensure that disambiguation gains ob-                                              Pk PL
                                                                           output activation: − i=1 j=1 log Pi (ti,j |wj , D).
tained during the discrete optimization are available when
we train our type classifier, we want to ensure that the types             Inference
selected are easy to predict. The Learnability heuristic em-
pirically measures the average performance of classifiers at               At inference-time we incorporate classifier belief into our
predicting the presence of a type within some Learnability-                decision process by first running it over the full context
specific training set.                                                     and obtaining a belief over each type axis for each in-
   To efficiently estimate Learnability for a full type sys-               put word w0 , . . . , wL . For each mention m covering words
tem we make an independence assumption and model it as                     wx , . . . , wy , we obtain the type conditional probability for
the mean of the Learnability for each individual axis, ig-                 all type axes i: {Pi (·|wx , D), . . . , Pi (·|wy , D)}. In multi-
noring positive or negative transfer effects between differ-               word mentions we must combine beliefs over multiple to-
ent type axes. This assumption lets us parallelize training of             kens x . . . y: the product of the beliefs over the mention’s
                                                                           tokens is correct but numerically unstable and slightly less
   5
      Training of the type classifier takes ∼3 days on a Titan X Pas-
                                                                              7
cal, while our Oracle can run over the test set in 100ms.                       Wikidata’s ontology has cross-links with Wikipedia, IMDB,
    6                                                                      Discogs, MusicBrainz, and other encyclopaedias with snippets.
      For an entity prediction model based only on link counts, this
                                                                              8
means always picking the most linked entity.                                    We obtain type labels only on the intra-wiki link anchor text.

## Page 5

performant than max-over-time9 , which we denote for the           Search methodologies
i-th type axis: Pi,∗ (·|m, D).
   The score se,m,D,A,θ = EntityScore(e, m, D, A, θ) of            Beam Search and Greedy selection We iteratively con-
an entity e given these conditional probability distributions      struct a type system by choosing among all remaining type
P1,∗ (·|m, D), . . . , Pk,∗ (·|m, D), and the entities’ types in   axes and evaluating whether the inclusion of a new type axis
each axis t1 , . . . , tk can then be combined to rank entities    improves our objective: J(A ∪ {tj }) > J(A). We use a
according to how predicted they were by both the entity pre-       beam size of b and stop the search when all solutions stop
diction model and the type system. The chosen entity e∗            growing.
for a mention m is chosen by taking the option that maxi-
mizes the score among the Em possible entities; the equa-
tion for scoring and e∗ is given below, with PLink (e|m) =         Cross-Entropy Method (CEM) (Rubinstein 1999) is a
P LinkCount(m,e)           , αi a per type axis smoothing param-   stochastic optimization procedure applicable to the selection
   j∈Em LinkCount(m,j)
                                                                   of types. We begin with a probability vector P~0 set to pstart ,
eter, β is a smoothing parameter over all types:                   and at each iteration we sample MCEM vectors ~s from the
                                                                  Bernoulli distribution given by P~i , and measure each sam-
 se,m,D,A,θ =PLink (e|m) · 1 − β + β ·                             ple’s fitness with Eq. 3. The NCEM highest fitness elements
                                                                   are our winning population St atP iteration t. Our probabili-
                                                      (6)                                                   ~
                                                                                                             s
             ( k                                   )
                                                                                                       ∈St
               Y                                                   ties are fit to St giving Pt+1 = N~sCEM . The optimization is
                   (1 − αi + αi · Pi,∗ (ti |m, D))    .
                                                                   complete when the probability vector is binary.
                  i=1

                        4    Results                               Genetic Algorithm The best subset of type axes can
Type System Discovery                                              be found by representing type axes as genes carried by
                                                                   Npopulation individuals in a population undergoing muta-
In the following experiments we evaluate the behavior              tions and crossovers (Harvey 2009) over G generations. We
of different search methodologies for type system discov-          select individuals using Eq. 3 as our fitness function.
ery: which method best scales to large numbers of types,
achieves high accuracy on the target EL task, and whether          Search Methodology Performance Impact To validate
the choice of search impacts learnability by a classifier or       that λ controls type system size, and find the best trade-
generalisability to held-out EL datasets.                          off between size and accuracy, we experiment with a range
   For the following experiments we optimize DeepType’s            of values and find that accuracy grows more slowly below
type system over a held-out set of 1000 randomly sam-              0.00007, while system size still increases.
pled articles taken from the Feb. 2017 English Wikipedia              From this point on we keep λ = 0.00007, and we com-
dump, with the Learnability heuristic text window classifiers      pare the number of iterations needed by different search
trained only on those articles. The type classifier is trained     methods to converge, against two baselines: the empty set
jointly on English and French articles, totalling 800 million      and the mean performance of 100 randomly sampled sets of
tokens for training, 1 million tokens for validation, sampled      128 types (Table 1a). We observe that the performance of
equally from either language.                                      stochastic optimizers GA and CEM is similar to heuristic
   We restrict roots R and edges G to the most common              search, but requires orders of magnitude less function eval-
1.5·105 entities that are entity parents through wikipedia         uations.
category or instance of edges, and eliminate type                     Next, we compare the behavior of the different search
axes where Learnability(·) is 0, leaving 53,626 type axes.         methods to a human designed system and state of the art ap-
                                                                   proaches on three standard datasets (i.e. W IKI -D ISAMB 30
Human Type System Baseline To isolate discrete opti-               (WKD30) (Ferragina and Scaiella 2010)12 , CoNLL(YAGO)
mization from system performance and gain perspective on           (Hoffart et al. 2011), and TAC KBP 2010 (Ji et al. 2010)),
the difficulty and nature of the type system design we in-         along with test sets built by randomly sampling 1000 ar-
corporate a human-designed type system. Human design-              ticles from Wikipedia’s February 2017 dump in English,
ers have access to the full set of entities and relations          French, German, and Spanish which were excluded from
in Wikipedia and Wikidata, and compose different inheri-           training the classifiers. Table 1c has Oracle performance for
tance rules through Boolean algebra to obtain higher level         the different search methods on the test sets, where we re-
concepts (e.g. woman = IsHuman ∧ IsFemale, or                      port disambiguation accuracy per annotation. A LinkCount
animal = IsTaxon∧¬{IsHuman∨IsPlant}10 ). The                       baseline is included that selects the mention’s most fre-
final human system uses 5 type axes11 , and 1218 inheritance       quently linked entity13 . All search techniques’ Oracle ac-
rules.
                                                                     12
                                                                         We apply the preprocessing and link pruning as (Ferragina and
   9
     The choice of max-over-time is empirically motivated: we      Scaiella 2010) to ensure the comparison is fair.
compared product mean, min, max, and found that max was com-          13
                                                                         Note that LinkCount accuracy is stronger than the one found
parable to mean, and slightly better than the alternatives.        in (Ferragina and Scaiella 2010) or (Milne and Witten 2008) be-
  10
     Taxon is the general parent of living items in Wikidata.      cause newer Wikipedia dumps improve link coverage and reduce
  11
     IsA, Topic, Location, Continent, and Time.                    link distribution noisiness.

## Page 6

Table 1: Method comparisons. Highest value in bold, excluding oracles.

                                                              (b) NER F1 score comparison for DeepType pretraining vs. baselines.
          (a) Type system discovery method comparison
                                                                                                 CoNLL 2003         OntoNotes
                                                            Model
    Approach              Evals      Accuracy     Items                                           Dev   Test        Dev    Test
    BeamSearch        5.12 · 107         97.84      130     Bi-LSTM
                                                                                                      -   76.29         -   77.77
    Greedy            6.40 · 106         97.83      130     (Chiu and Nichols 2015)
    GA                 116, 000         96.959      128     Bi-LSTM-CNN + emb + lex
                                                                                                94.31     91.62    84.57    86.28
    CEM                 43, 000          96.26       89     (Chiu and Nichols 2015)
    Random                  N/A    92.9 ± 0.28      128     Bi-LSTM (Ours)                      89.49     83.40    82.75    81.03
    No types                   0         92.10        0     Bi-LSTM-CNN (Ours)                  90.54     84.74    83.17    82.35
                                                            Bi-LSTM-CNN (Ours) + types          93.54     88.67    85.11    83.12
     (c) Entity Linking model Comparison. Significant improvements over prior work denoted by ∗ for p < 0.05, and ∗∗ for p < 0.01.

   Model                                      enwiki       frwiki     dewiki       eswiki    WKD30         CoNLL        TAC 2010
   M&W(Milne and Witten 2008)                                                                84.6          -            -
   TagMe (Ferragina and Scaiella 2010)        83.224                  80.711                 90.9          -            -
   (Globerson et al. 2016)                                                                   -             91.7         87.2
   (Yamada et al. 2016)                                                                      -             91.5         85.2
   NTEE (Yamada et al. 2017)                                                                 -             -            87.7
   LinkCount only                             89.064∗∗     92.013     92.013∗∗     89.980    82.710        68.614       81.485
                                manual        94.331∗∗     92.967                            91.888∗∗      93.108∗∗     90.743∗
                        manual (oracle)       97.734       98.026     98.632       98.178    95.872        98.217       98.601
                                 greedy       93.725∗∗     92.984                            92.375∗∗      94.151∗∗     90.850∗
                         greedy (oracle)      98.002       97.222     97.915       98.246    97.293        98.982       98.278
                                              93.707∗∗                                       92.247∗∗      93.962∗∗     90.302∗
   Ours
                                  CEM                      92.415
                           CEM (oracle)       97.500       96.648     97.480       97.599    96.481        99.005       96.767
                                    GA        93.684∗∗     92.027                            92.062∗∗      94.879∗∗     90.312∗
                            GA (oracle)       97.297       96.783     97.408       97.609    96.268        98.461       96.663
                      GA (English only)       93.029∗∗                                       91.743∗∗      93.701∗∗     -



curacy significantly improve over LinkCount, and achieve               accuracy we query the public web API14 available in Ger-
near perfect accuracy on all datasets (97-99%); furthermore            man and English, while other methods can be compared on
we notice that performance between the held-out Wikipedia              CoNLL(YAGO) and TAC KBP 2010. Models trained on a
sets and standard datasets sets is similar, supporting the             human type system outperform all previous approaches to
claim that the discovered type systems generalize well. We             entity linking, while type systems discovered by machines
note that machine discovered type systems outperform hu-               lead to even higher performance on all datasets except En-
man designed systems: CEM beats the human type sys-                    glish Wikipedia.
tem on English Wikipedia, and all search method’s type
systems outperform human systems on W IKI -D ISAMB 30,                 Cross-Lingual Transfer
CoNLL(YAGO), and TAC KBP 2010.
                                                                       Type systems are defined over Wikidata/Wikipedia, a multi-
                                                                       lingual knowledge base/encyclopaedia, thus type axes are
                                                                       language independent and can produce cross-lingual super-
Search Methodology Learnability Impact To under-                       vision. To verify whether this cross-lingual ability is use-
stand whether the type systems produced by different search            ful we train a type system on an English dataset and ver-
methods can be trained similarly well we compare the type              ify whether it can successfully supervize French data. We
system built by GA, CEM, greedy, and the one constructed               also measure using the Oracle (performance upper bound)
manually. EL Disambiguation accuracy is shown in Table                 whether the type system is useful in Spanish or German. Or-
1c, where we compare with recent deep-learning based ap-               acle performance across multiple languages does not appear
proaches (Globerson et al. 2016), or recent work by Ya-                to degrade when transferring to other languages (Table 1c).
mada et al. for embedding word and entities (Yamada et                 We also notice that training in French with an English type
al. 2016), or documents and entities (Yamada et al. 2017),             system still yields improvements over LinkCount for CEM,
along with count and coherence based techniques Tagme                  greedy, and human systems.
(Ferragina and Scaiella 2010) and Milne & Witten (Milne
                                                                         14
and Witten 2008). To obtain Tagme’s Feb. 2017 Wikipedia                       https://tagme.d4science.org/tagme/

## Page 7

Because multi-lingual training might oversubscribe the          and constrain our model’s output, however our type system
model, we verified if monolingual would outperform bilin-         is task-specific and designed by a machine with a disam-
gual training: we compare GA in English + French with only        biguation accuracy objective, and unlike the authors we find
English (last row of Table 1c). Bilingual training does not       that types improve accuracy. The work of (Krishnamurthy,
appear to hurt, and might in fact be helpful.                     Dasigi, and Gardner 2017) uses a type-aware grammar to
  We follow-up by inspecting whether the bilingual word           constrain the decoding of a neural semantic parser. Our work
vector space led to shared representations: common nouns          makes use of type constraints during decoding, however the
have their English-French translation close-by, while proper      grammar and types in their system require human engineer-
nouns do not (French and US politicians cluster separately).      ing to fit each individual semantic parsing task, while our
                                                                  type systems are based on online encyclopaedias and on-
Named Entity Recognition Transfer                                 tologies, with applications beyond EL.
The goal of our NER experiment is to verify whether Deep-
Type produces a type sensitive language representation use-       Neural Entity Linking Current approaches to entity link-
ful for transfer to other downstream tasks. To measure this       ing make extensive use of deep neural networks, distributed
we pre-train a type classifier with a character-CNN and word      representations. In (Globerson et al. 2016) a neural net-
embeddings as inputs, following (Kim et al. 2015), and re-        work uses attention to focus on contextual entities to dis-
place the output layer with a linear-chain CRF (Lample et al.     ambiguate. While our work does not make use of attention,
2016) to fine-tune to NER data. Our model’s F1 scores when        RNNs allow context information to affect disambiguation
transferring to the CoNLL 2003 NER task and OntoNotes             decisions. In the work of (Yamada et al. 2016) and (Yamada
5.0 (CoNLL 2012) split are given in Table 1b. We com-             et al. 2017), the authors adopt a distributed representation
pare with two baselines that share the architecture but are       of context which either models words and entities, or doc-
not pre-trained, along with the current state of the art (Chiu    uments and entities such that distances between vectors in-
and Nichols 2015).                                                forms disambiguation. We also rely on word and document
   We see positive transfer on Ontonotes and CoNLL: our           vectors produced by RNNs, however entities are not explic-
baseline Bi-LSTM strongly outperforms (Chiu and Nichols           itly represented in our neural network, and we use context to
2015)’s baseline, while pre-training gives an additional 3-4      predict entity types, thereby allowing us to incorporate new
F1 points, with our best model outperforming the state of         entities without retraining.
the art on the OntoNotes development split. While our base-
line LSTM-CRF performs better than in the literature, our                              6   Conclusion
strongest baseline (CNN+LSTM+CRF) does not match the
state of the art with a lexicon. We find that DeepType al-        In this work we introduce DeepType, a method for integrat-
ways improves over baselines and partially recovers lexicon       ing symbolic knowledge into the reasoning process of a neu-
performance gains, but does not fully replace lexicons.           ral network. We’ve proposed a mixed integer reformulation
                                                                  for jointly designing type systems and training a classifier
                                                                  for a target task, and empirically validated that when this
                   5    Related Work                              technique is applied to EL it is effective at integrating sym-
Neural Network Reasoning with Symbolic structures                 bolic information in the neural network reasoning process.
Several approaches exist for incorporating symbolic struc-        When pre-training with DeepType for NER, we observe im-
tures into the reasoning process of a neural network by de-       proved performance over baselines and a new state of the art
signing a loss function that is defined with a label hierar-      on the OntoNotes dev set, suggesting there is cross-domain
chy. In particular the work of (Deng et al. 2012) trades off      transfer: symbolic information is incorporated in the neural
specificity for accuracy, by leveraging the hyper/hyponymy        network’s distributed representation. Furthermore we find
relation to make a model aware of different granularity lev-      that type systems designed by machines outperform those
els. Our work differs from this approach in that we design        designed by humans on three benchmark datasets, which
our type system within an ontology to meet specific accu-         is attributable to incorporating learnability and target task
racy goals, while they make the accuracy/specificity tradeoff     performance goals within the design process. Our approach
at training time, with a fixed structure. More recently (Wu,      naturally enables multilingual training, and our experiments
Tygert, and LeCun 2017) use a hierarchical loss to increase       show that bilingual training improves over monolingual, and
the penalty for distant branches of a label hierarchy using the   type systems optimized for English operate at similar accu-
ultrametric tree distance. We also aim to capture the most        racies in French, German, and Spanish, supporting the claim
important aspects of the symbolic structure and shape our         that the type system optimization leads to the discovery of
loss function accordingly, however our loss shaping is a re-      high level cross-lingual concepts useful for knowledge rep-
sult of discrete optimization and incorporates a learnability     resentation. We compare different search techniques, and
heuristic to choose aspects that can easily be acquired.          observe that stochastic optimization has comparable perfor-
   A different direction for integrating structure stems from     mance to heuristic search, but with orders of magnitude less
constraining model outputs, or enforcing a grammar. In the        objective function evaluations.
work of (Ling, Singh, and Weld 2015), the authors use                The main contributions of this work are a joint formu-
NER and FIGER types to ensure that an EL model follows            lation for designing and integrating symbolic information
the constraints given by types. We also use a type system         into neural networks, that enable us to constrain the out-

## Page 8

puts to obey symbolic structure, and an approach to EL that            Table 2: Hyperparameters for type system discovery search.
uses type constraints. Our approach reduces EL resolution
complexity from O(N 2 ) to O(N ), while allowing new en-                      Method                    Parameter                 Value
tities to be incorporated without retraining, and we find on                  Greedy                             b                     1
three standard datasets (WikiDisamb30, CoNLL (YAGO),                      Beam Search                            b                     8
TAC KBP 2010) that our approach outperforms all existing                                                   MCEM                    1000
solutions by a wide margin, including approaches that rely                             CEM                  pstart         50
                                                                                                                          |R| ≈ 0.001
                                                                                                                                      15
on a human-designed type system (Ling, Singh, and Weld
                                                                                                           NCEM                     200
2015) and the more recent work by Yamada et al. for embed-
                                                                                                                G                   200
ding words and entities (Yamada et al. 2016), or document
                                                                                                      Npopulation                  1000
and entities (Yamada et al. 2017). As a result of our experi-                          GA
                                                                                              mutation probability                   0.5
ments, we observe that disambiguation accuracy using Ora-
                                                                                             crossover probability                   0.2
cles reaches 99.0% on CoNLL (YAGO) and 98.6% on TAC
KBP 2010, suggesting that EL would be almost solved if we
can close the gap between type classifiers and the Oracle.
    The results presented in this work suggest many direc-             Text Window Classifier The text window classifiers have
tions for future research: we may test how DeepType can                5-dimensional word embeddings, and use Dropout of 0.5.
be applied to other problems where incorporating symbolic              Empirically we find that two passes through the dataset with
structure is beneficial, whether making type system design             a batch size of 128 is sufficient for the window classifiers to
more expressive by allowing hierarchies can help close the             converge. Additionally we train multiple type axes in a sin-
gap between model and Oracle accuracy, and seeing if addi-             gle batch, reaching a training speed of 2.5 type axes/second.
tional gains can be obtained by relaxing the classifier’s con-
ditional independence assumption.
                                                                                B     Wikipedia Link Simplification
Acknowledgments We would like to thank the anony-
mous reviewers for their valuable feedback. In addition, we            Link statistics collected on large corpuses of entity mentions
thank John Miller, Andrew Gibiansky, and Szymon Sidor for              are extensively used in entity linking. These statistics pro-
thoughtful comments and fruitful discussion.                           vide a noisy estimate of the conditional probability of an en-
                                                                       tity e for a mention m P(e|m). Intra-wiki links in Wikipedia
                                                                       provide a multilingual and broad coverage source of links,
                                                                       however annotators often create link anaphoras: “king” →
Appendices                                                             Charles I of England. This behavior increases polysemy
                                                                       (“king” mention has 974 associated entities) and distorts link
   A    Training details and hyperparameters                           frequencies (“queen” links to the band Queen 4920 times,
                                                                       Elizabeth II 1430 times, and monarch only 32 times).
Optimization                                                               Problems with link sparsity or anaphora were previously
Our models are implemented in Tensorflow and optimized                 identified, however present solutions rely on pruning rare
with Adam with a learning rate of 10−4 , β1 = 0.9, β2 =                links and thus lose track of the original statistics (Ferrag-
0.999,  = 10−8 , annealed by 0.99 every 10,000 iterations.            ina and Scaiella 2010; Hasibi, Balog, and Bratsberg 2016;
   To reduce over-fitting and make our system more robust              Ling, Singh, and Weld 2015). We propose instead to de-
to spelling changes we apply Dropout to input embeddings               tect anaphoras and recover the generic meaning through
and augment our data with noise: swap input words with                 the Wikidata property graph: if a mention points to en-
a special <UNK> word, remove capitalization or a trailing              tities A and B, with A being more linked than B, and
“s.” In our NER experiments we add Gaussian noise during               A is B’s parent in the Wikidata property graph, then re-
training to the LSTM weights with σ = 10−6 .                           place B with A. We define A to be the parent of B if
   We use early stopping in our NER experiments when val-              they connect through a sequence of Wikidata properties
idation F1 score stops increasing. Type classification model           {instance of, subclass of, is a list of}, or
selection is different as the models did not overfit, thus we          through a single edge in {occupation, position
instead stop training when no more improvements in F1 are              held, series16 }. The simplification process is repeated
observed on held-out type-training data (∼ 3 days on one               until no more updates occur. This transformation reduces
Titan X Pascal).                                                       the number of associated entities for each mention (“king”
                                                                       senses drop from 974 to 143) and ensures that the semantics
Architecture
Character representation Our character-convolutions                      15
                                                                             The choice of pstart affects the system size at the first step of
have character filters with (width, channels):                         the CEM search: setting it too low leads to poor search space ex-
{(1, 50), (2, 75), (3, 75), (4, 100), (5, 200), (6, 200), (7, 200)},   ploration, while too high increase the cost of the objective function
a maximum word length of 40, and 15-dimensional char-                  evaluation. Empirically we know that for a given λ the solution will
                                                                                                                   s
acter embeddings followed by 2 highway layers. We learn                have an expected size s. Setting pstart = |R|   leads to sufficient ex-
6-dimensional embeddings for 2 and 3 character prefixes                ploration to reach the performance of larger pstart .
                                                                          16
and suffixes.                                                                e.g. Return of the Jedi → Star Wars
                                                                                                     series

## Page 9

Table 3: Link change statistics per iteration during English
Wikipedia Anaphora Simplification.                                                                          0.955

                                                                                                            0.950

          Step                         Replacements          Links changed                                  0.945
             1                            1,109,408              9,212,321                                  0.940
             2                                13922              1,027,009                       Accuracy   0.935
             3                                 1229                364,500                                  0.930
             4                                  153                 40,488
                                                                                                            0.925
             5                                   74                 25,094
                                                                                                            0.920
             6                                    4                  1,498                                          10 5     10 4       10 3   10 2
                                                                                                                                    Penalty


                                                                                     Figure 5: Effect of varying λ on CEM type system discovery
of multiple specific links are aggregated (number of “queen”
links to monarch increase from 32 to 3553).
                                                                                             E          Learnability Heuristic behavior
                                 106                     Original (Mean = 4.73)
                                                         Simplified (Mean = 3.93)    To better understand the behavior of the population of classi-
                                 105
                                                                                     fiers used to obtain AUC scores for the Learnability heuris-
                                 104


             Count (log-scale)
                                                                                     tic we investigate whether certain type axes are systemati-
                                 103                                                 cally easier or harder to predict, and summarize our results
                                 102                                                 in Figure 7. We find that type axes with a instance of
                                 101                                                 edge have on average higher AUC scores than type axes re-
                                                                                     lying on wikipedia category. Furthermore, we also
                                 100
                                       0   2000 4000 6000 8000 10000 12000           wanted to ensure that our methodology for estimating learn-
                                                     Polysemy                        ability was not flawed or if variance in our measurement was
                                                                                     correlated with AUC for a type axis. We find that there is no
 Figure 4: Mention Polysemy change after simplification.                             obvious relation between the standard deviation of the AUC
                                                                                     scores for a type axis and the AUC score itself.
   After simplification we find that the mean number of
senses attached to polysemous mentions drops from 4.73 to                                F       Multilingual Part of Speech Tagging
3.93, while over 10,670,910 links undergo changes in this
process (Figure 4). Table 3 indicates that most changes result                       Finally the usage of multilingual data allows some amount
from mentions containing entities and their immediate par-                           of subjective experiments. For instance in Figure 8 we show
ents. This simplification method strongly reduces the num-                           some samples from the model trained jointly on english and
ber of entities tied to each Wikipedia mention in an auto-                           french correctly detecting the meaning of the word “car”
matic fashion across multiple languages.                                             across three possible meanings.

   C    Multilingual Training Representation                                                                   G           Human Type System
Multilingual data creation is a side-effect of the ontology-                         To assist humans with the design of the system, the rules are
based automatic labeling scheme. In Table 4 we present                               built interactively in a REPL, and execute over the 24 million
nearest-neighbor words for words in multiple languages.                              entities in under 10 seconds, allowing for real time feedback
We note that common words (he, Argentinian, hypothesis)                              in the form of statistics or error analysis over an evaluation
remain close to their foreign language counterpart, while                            corpus. On the evaluation corpus, disambiguation mistakes
proper nouns group with country/language-specific terms.                             can be grouped according to the ground truth type, allowing
We hypothesize that common words, by not fulfilling a role                           a per type error analysis to easily detect areas where more
as a label, can therefore operate in a language independent                          granularity would help. Shown below are the 5 different type
way to inform the context of types, while proper nouns will                          axes designed by humans.
have different type requirements based on their labels, and
thus will not converge to the same representation.
                                                                                                                             References
         D             Effect of System Size Penalty                                [Abu-El-Haija et al. 2016] Abu-El-Haija, S.; Kothari, N.;
We measure the effect of varying λ on type system discov-                            Lee, J.; Natsev, P.; Toderici, G.; Varadarajan, B.; and Vi-
ery when using CEM for our search. The effect averaged                               jayanarasimhan, S. 2016. Youtube-8m: A large-scale video
on 10 trials for a variety of λ penalties is shown in Figure                         classification benchmark. arXiv preprint arXiv:1609.08675.
6. In particular we notice that there is a crossover point in                       [Andor et al. 2016] Andor, D.; Alberti, C.; Weiss, D.; Sev-
the performance characteristics when selecting λ, where a                            eryn, A.; Presta, A.; Ganchev, K.; Petrov, S.; and Collins,
looser penalty has diminishing returns in accuracy around                            M. 2016. Globally normalized transition-based neural net-
λ = 10−4 .                                                                           works. arXiv preprint arXiv:1603.06042.

## Page 10

Table 4: Top-k Nearest neighbors (cosine distance) in shared English-French word vector space.

              k    Argentinian           lui             Sarkozy                Clinton            hypothesis
              1    argentin (0.259)      he (0.333)      Bayron (0.395)         Reagan (0.413)     paradox (0.388)
              2    Argentina (0.313)     il (0.360)      Peillon (0.409)        Trump (0.441)      Hypothesis (0.459)
              3    Argentine (0.315)     him (0.398)     Montebourg (0.419)     Cheney (0.495)     hypothèse (0.497)

        Table 5: Additional set of Top-k Nearest neighbors (cosine distance) in shared English-French word vector space.

                                             k    feu                computer
                                             1    killing (0.585)    Computer (0.384)
                                             2    terrible (0.601)   computers (0.446)
                                             3    beings (0.618)     informatique (0.457)


[Chiu and Nichols 2015] Chiu, J. P., and Nichols, E. 2015.             base population track. In Third Text Analysis Conference
 Named entity recognition with bidirectional lstm-cnns.                (TAC 2010), volume 3, 3–3.
 arXiv preprint arXiv:1511.08308.                                     [Kay et al. 2017] Kay, W.; Carreira, J.; Simonyan, K.; Zhang,
[Deng et al. 2009] Deng, J.; Dong, W.; Socher, R.; Li, L.-J.;          B.; Hillier, C.; Vijayanarasimhan, S.; Viola, F.; Green, T.;
 Li, K.; and Fei-Fei, L. 2009. Imagenet: A large-scale hi-             Back, T.; Natsev, P.; et al. 2017. The kinetics human action
 erarchical image database. In Computer Vision and Pattern             video dataset. arXiv preprint arXiv:1705.06950.
 Recognition, 2009. CVPR 2009. IEEE Conference on, 248–               [Kim et al. 2015] Kim, Y.; Jernite, Y.; Sontag, D.; and Rush,
 255. IEEE.                                                            A. M. 2015. Character-aware neural language models. arXiv
[Deng et al. 2012] Deng, J.; Krause, J.; Berg, A. C.; and Fei-         preprint arXiv:1508.06615.
 Fei, L. 2012. Hedging your bets: Optimizing accuracy-                [Krishnamurthy, Dasigi, and Gardner 2017] Krishnamurthy,
 specificity trade-offs in large scale visual recognition. In          J.; Dasigi, P.; and Gardner, M. 2017. Neural semantic
 Computer Vision and Pattern Recognition (CVPR), 2012                  parsing with type constraints for semi-structured tables. In
 IEEE Conference on, 3450–3457. IEEE.                                  EMNLP, volume 17, 1532–1543.
[Ferragina and Scaiella 2010] Ferragina, P., and Scaiella, U.         [Lample et al. 2016] Lample, G.; Ballesteros, M.; Subrama-
 2010. Tagme: on-the-fly annotation of short text fragments            nian, S.; Kawakami, K.; and Dyer, C. 2016. Neural ar-
 (by wikipedia entities). In Proceedings of the 19th ACM in-           chitectures for named entity recognition. arXiv preprint
 ternational conference on Information and knowledge man-              arXiv:1603.01360.
 agement, 1625–1628. ACM.                                             [Ling and Weld 2012] Ling, X., and Weld, D. S. 2012. Fine-
[Globerson et al. 2016] Globerson,      A.;    Lazic,   N.;            grained entity recognition. In AAAI. Citeseer.
 Chakrabarti, S.; Subramanya, A.; Ringaard, M.; and                   [Ling, Singh, and Weld 2015] Ling, X.; Singh, S.; and Weld,
 Pereira, F. 2016. Collective entity resolution with multi-            D. S. 2015. Design challenges for entity linking. Trans-
 focal attention. In Proceedings of the 54th Annual Meeting            actions of the Association for Computational Linguistics
 of the Association for Computational Linguistics (Volume              3:315–328.
 1: Long Papers), volume 1, 621–631.
                                                                      [Milne and Witten 2008] Milne, D., and Witten, I. H. 2008.
[Harvey 2009] Harvey, I. 2009. The microbial genetic algo-             Learning to link with wikipedia. In Proceedings of the 17th
 rithm. In European Conference on Artificial Life, 126–133.            ACM conference on Information and knowledge manage-
 Springer.                                                             ment, 509–518. ACM.
[Hasibi, Balog, and Bratsberg 2016] Hasibi, F.; Balog, K.;            [Pradhan et al. 2012] Pradhan, S.; Moschitti, A.; Xue, N.;
 and Bratsberg, S. E. 2016. On the reproducibility of the              Uryupina, O.; and Zhang, Y. 2012. Conll-2012 shared
 tagme entity linking system. In European Conference on                task: Modeling multilingual unrestricted coreference in
 Information Retrieval, 436–449. Springer.                             ontonotes. In EMNLP-CoNLL Shared Task.
[Hoffart et al. 2011] Hoffart, J.; Yosef, M. A.; Bordino, I.;         [Rubinstein 1999] Rubinstein, R.         1999.     The cross-
 Fürstenau, H.; Pinkal, M.; Spaniol, M.; Taneva, B.; Thater,          entropy method for combinatorial and continuous optimiza-
 S.; and Weikum, G. 2011. Robust Disambiguation of Named               tion. Methodology and computing in applied probability
 Entities in Text. In Conference on Empirical Methods in               1(2):127–190.
 Natural Language Processing, EMNLP 2011, Edinburgh,                  [Sang and Meulder 2003] Sang, E. F. T. K., and Meulder,
 Scotland, 782–792.                                                    F. D. 2003. Introduction to the conll-2003 shared task:
[Ji et al. 2010] Ji, H.; Grishman, R.; Dang, H. T.; Griffitt, K.;      Language-independent named entity recognition. In CoNLL.
 and Ellis, J. 2010. Overview of the tac 2010 knowledge               [Wu, Tygert, and LeCun 2017] Wu, C.; Tygert, M.; and Le-

## Page 11

30                                                                   0.955
                   70
                                                                                                                                                                                 0.950                                                             0.94
                   60
                                                                                                            25




                                                                                Iterations to convergence
                                                                                                                                                                                 0.945
                   50                                                                                                                                                                                                                              0.93


   Solution size
                                                                                                                                                                                 0.940
                                                                                                                                                                      Accuracy
                   40                                                                                       20
                                                                                                                                                                                                                                             J     0.92
                   30                                                                                                                                                            0.935

                   20                                                                                       15                                                                   0.930                                                             0.91

                   10                                                                                                                                                            0.925                                                             0.90
                                                                                                            10
                   0                                                                                                                                                             0.920
                        10 5      10 4        10 3          10 2                                                 10 5    10 4               10 3   10 2                                  10 5         10 4         10 3   10 2                            10 5          10 4             10 3         10 2
                                          Penalty                                                                                      Penalty                                                                Penalty                                                                Penalty

                                          (a)                                                                                          (b)                                                                     (c)                                                                   (d)

 Figure 6: Effect of varying λ on CEM type system discovery: Solution size (a) and iterations to convergence (b) grow exponen-
 tially with penalty decrease, while accuracy plateaus (c) around λ = 10−4 . Objective function increases as penalty decreases,
 since solution size is less penalized (d). Standard deviation is shown as the red region around the mean.


                                wikipedia category                                                                                  12000                                                                                        0.4
                    3.5         instance of
                    3.0                                                                                                             10000
                                                                                                                                                                                                                                 0.3
                    2.5                                                                                                             8000

   Frequency                                                                                                            Frequency
                    2.0                                                                                                             6000                                                                                  std    0.2
                    1.5
                                                                                                                                    4000
                    1.0                                                                                                                                                                                                          0.1
                    0.5                                                                                                             2000
                                                                                                                                                                                                                                 0.0
                    0.0                                                                                                                 0
                          0.0       0.2             0.4         0.6       0.8                                    1.0                         0.0          0.1       0.2                         0.3          0.4                       0.0   0.2                 0.4           0.6              0.8          1.0
                                                          AUC                                                                                               standard deviation AUC                                                                                     AUC

                                                          (a)                                                                                                       (b)                                                                                                (c)

 Figure 7: Most instance of type-axes have higher AUC scores than wikipedia categories (a). The standard deviation for AUC
 scoring with text window classifiers is below 0.1 (b), AUC is not correlated with AUC’s standard deviation.


                                                                      This is                                    a car , ceci n’ est pas une voiture car c’ est un car .
                                                                      PRON VERB DET NOUN PCT PRON PART VERB ADV DET                                                                               NOUN        CONJ PRON VERB DET NOUN PCT



 Figure 8: Model trained jointly on monolingual POS corpora
 detecting the multiple meanings of “car” (shown in bold) in
 a mixed English-French sentence.


 Cun, Y. 2017. Hierarchical loss for classification. arXiv
 preprint arXiv:1709.01062.
[Yamada et al. 2016] Yamada, I.; Shindo, H.; Takeda, H.;
 and Takefuji, Y. 2016. Joint learning of the embedding of
 words and entities for named entity disambiguation. arXiv
 preprint arXiv:1601.01343.
[Yamada et al. 2017] Yamada, I.; Shindo, H.; Takeda, H.;
 and Takefuji, Y. 2017. Learning distributed representations
 of texts and entities from knowledge base. arXiv preprint
 arXiv:1705.02494.

## Page 12

Table 6: Human Type Axis: IsA

Activity
Aircraft
Airport
Algorithm
Alphabet
Anatomical structure
Astronomical object
Audio visual work
Award
Award ceremony
Battle
Book magazine article
Brand
Bridge
Character
Chemical compound
Clothing
Color
Concept
Country
Crime
Currency
Data format
Date
Developmental biology period
Disease
Electromagnetic wave
Event
Facility
Family
Fictional character
Food
Gas
Gene
Genre
Geographical object
Geometric shape
Hazard
Human
Human female
Human male
International relations

## Page 13

Table 7: Human Type Axis: IsA (continued)

          Kinship
          Lake
          Language
          Law
          Legal action
          Legal case
          Legislative term
          Mathematical object
          Mind
          Molecule
          Monument
          Mountain
          Musical work
          Name
          Natural phenomenon
          Number
          Organization
          Other art work
          People
          Person role
          Physical object
          Physical quantity
          Plant
          Populated place
          Position
          Postal code
          Radio program
          Railroad
          Record chart
          Region
          Religion
          Research
          River
          Road vehicle
          Sea
          Sexual orientation
          Software
          Song
          Speech
          Sport
          Sport event
          Sports terminology
          Strategy
          Taxon
          Taxonomic rank
          Title
          Train station
          Union
          Unit of mass

## Page 14

Table 8: Human Type Axis: IsA (continued)

              Value
              Vehicle
              Vehicle brand
              Volcano
              War
              Watercraft
              Weapon
              Website
              Other

## Page 15

Table 9: Human Type Axis: Topic

 Archaeology
 Automotive industry
 Aviation
 Biology
 Botany
 Business other
 Construction
 Culture
 Culture-comics
 Culture-dance
 Culture-movie
 Culture-music
 Culture-painting
 Culture-photography
 Culture-sculpture
 Culture-theatre
 Culture arts other
 Culture ceramic art
 Culture circus
 Culture literature
 Economics
 Education
 Electronics
 Energy
 Engineering
 Environment
 Family
 Fashion
 Finance
 Food
 Health-alternative-medicine
 Health-science-audiology
 Health-science-biotechnology
 Healthcare
 Health cell
 Health childbrith
 Health drug
 Health gene
 Health hospital
 Health human gene
 Health insurance
 Health life insurance
 Health medical
 Health med activism
 Health med doctors
 Health med society
 Health organisations
 Health people in health
 Health pharma
 Health protein

## Page 16

Table 10: Human Type Axis: Topic (continued)

        Health protein wkp
        Health science medicine
        Heavy industry
        Home
        Hortculture and gardening
        Labour
        Law
        Media
        Military war crime
        Nature
        Nature-ecology
        Philosophy
        Politics
        Populated places
        Religion
        Retail other
        Science other
        Science-anthropology
        Science-astronomy
        Science-biophysics
        Science-chemistry
        Science-computer science
        Science-geography
        Science-geology
        Science-history
        Science-mathematics
        Science-physics
        Science-psychology
        Science-social science other
        Science chronology
        Science histology
        Science meteorology
        Sex industry
        Smoking
        Sport-air-sport
        Sport-american football
        Sport-athletics
        Sport-australian football
        Sport-baseball
        Sport-basketball
        Sport-climbing
        Sport-combat sport
        Sport-cricket
        Sport-cue sport
        Sport-cycling
        Sport-darts
        Sport-dog-sport
        Sport-equestrian sport
        Sport-field hockey
        Sport-golf

## Page 17

Table 11: Human Type Axis: Topic (continued)

            Sport-handball
            Sport-ice hockey
            Sport-mind sport
            Sport-motor sport
            Sport-multisports
            Sport-other
            Sport-racquet sport
            Sport-rugby
            Sport-shooting
            Sport-soccer
            Sport-strength-sport
            Sport-swimming
            Sport-volleyball
            Sport-winter sport
            Sport water sport
            Toiletry
            Tourism
            Transportation
            Other




     Table 12: Human Type Axis: Time

                 Post-1950
                 Pre-1950
                 Other




    Table 13: Human Type Axis: Location

        Africa
        Antarctica
        Asia
        Europe
        Middle East
        North America
        Oceania
        Outer Space
        Populated place unlocalized
        South America
        Other
