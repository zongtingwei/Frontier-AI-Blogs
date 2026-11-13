# Interpretable and Pedagogical Examples

Source: https://arxiv.org/pdf/1711.00694

## Page 1

Interpretable and Pedagogical Examples


                                                                              Smitha Milli 1 Pieter Abbeel 1 Igor Mordatch 2


                                                                  Abstract                               trust, and in this case, potential for use in communication
                                              Teachers intentionally pick the most informative           with humans.
                                              examples to show their students. However, if the           We hypothesize that one reason the emergent protocols are
                                              teacher and student are neural networks, the ex-




arXiv:1711.00694v2 [cs.AI] 14 Feb 2018
                                                                                                         uninterpretable is because the agents are typically optimized
                                              amples that the teacher network learns to give,            jointly. Consider how this would play out with a teacher
                                              although effective at teaching the student, are typ-       network T that selects or generates examples to give to a
                                              ically uninterpretable. We show that training the          student network S. If T and S are optimized jointly, then T
                                              student and teacher iteratively, rather than jointly,      and S essentially become an encoder and decoder that can
                                              can produce interpretable teaching strategies. We          learn any arbitrary encoding. T could encode “dog” through
                                              evaluate interpretability by (1) measuring the sim-        a picture of a giraffe and encode “siamese cat” through a
                                              ilarity of the teacher’s emergent strategies to intu-      picture of a hippo.
                                              itive strategies in each domain and (2) conducting
                                              human experiments to evaluate how effective the            The examples chosen by T, although effective at teaching S,
                                              teacher’s strategies are at teaching humans. We            are unintuitive since S does not learn in the way we expect.
                                              show that the teacher network learns to select or          On the other hand, picking diverse dog images to communi-
                                              generate interpretable, pedagogical examples to            cate the concept of “dog” is an intuitive strategy because it
                                              teach rule-based, probabilistic, boolean, and hier-        is the effective way to teach given how we implicitly assume
                                              archical concepts.                                         a student would interpret the examples. Thus, we believe
                                                                                                         that S having an interpretable learning strategy is key to the
                                                                                                         emergence of an interpretable teaching strategy.
                                         1. Introduction                                                 This raises the question of whether there is an alternative
                                         Human teachers give informative examples to help their          to jointly optimizing T and S, in which S maintains an
                                         students learn concepts faster and more accurately (Shafto      interpretable learning strategy, and leads T to learn an in-
                                         et al., 2014; Shafto & Goodman, 2008; Buchsbaum et al.,         terpretable teaching strategy. We would ideally like such an
                                         2011). For example, suppose a teacher is trying to teach        alternative to be domain-agnostic. Drawing on inspiration
                                         different types of animals to a student. To teach what a        from the cognitive science work on rational pedagogy (see
                                         “dog” is they would not show the student only images of         Section 2.1), we propose a simple change:
                                         dalmatians. Instead, they would show different types of
                                         dogs, so the student generalizes the word “dog” to all types      1. Train S on random examples
                                         of dogs, rather than merely dalmatians.
                                                                                                           2. Train T to pick examples for this fixed S
                                         Teaching through examples can be seen as a form of com-
                                         munication between a teacher and a student. Recent work         In Step 1, S learns an interpretable strategy that exploits
                                         on learning emergent communication protocols in deep-           a natural mapping between concepts and examples, which
                                         learning based agents has been successful at solving a vari-    leads T to learn an interpretable teaching strategy in Step 2.
                                         ety of tasks (Foerster et al., 2016; Sukhbaatar et al., 2016;
                                         Mordatch & Abbeel, 2017; Das et al., 2017; Lazaridou et al.,    What do we mean by interpretable? There is no universally
                                         2016). Unfortunately, the protocols learned by the agents are   agreed upon definition of interpretability (Doshi-Velez &
                                         usually uninterpretable to humans (Kottur et al., 2017). In-    Kim, 2017; Weller, 2017; Lipton, 2016). Rather than simply
                                         terpretability is important for a variety of reasons (Caruana   picking one definition, we operationalize interpretability us-
                                         et al., 2017; Doshi-Velez & Kim, 2017), including safety,       ing the following two metrics in the hopes of more robustly
                                           1
                                                                                                         capturing what we mean by interpretable:
                                             UC Berkeley 2 OpenAI. Correspondence to: Smitha Milli
                                         <smilli@berkeley.edu>.
                                                                                                           1. Evaluating how similar T’s strategy is to intuitive
                                                                                                              human-designed strategies (Section 5)

## Page 2

Interpretable and Pedagogical Examples

  2. Evaluating how effective T’s strategy is at teaching          techniques have been suggested to encourage interpretabil-
     humans (Section 6)                                            ity, such as limiting symbol vocabulary size (Mordatch &
                                                                   Abbeel, 2017), limiting memorization capabilities of the
                                                                   speaker (Kottur et al., 2017), or introducing auxiliary tasks
We find that, according to these metrics, T learns to give
                                                                   such as image labelling based on supervision data (Lazari-
interpretable, pedagogical examples to teach rule-based,
                                                                   dou et al., 2016).
probabilistic, boolean, and hierarchical concepts.
                                                                   Despite these modifications, the protocols can still be diffi-
2. Related Work                                                    cult to interpret. Moreover, it is unclear how modifications
                                                                   like limiting vocabulary size apply when communication
2.1. Rational pedagogy                                             is in the form of examples because usually examples are
                                                                   already a fixed length (e.g coordinates in a plane) or con-
What does it mean to rationally teach and learn through
                                                                   strained to be selected from a set of possible examples. So,
examples? One suggestion is that a rational teacher chooses
                                                                   there must be other reasons that humans come up with inter-
the examples that are most likely to make the student infer
                                                                   pretable protocols in these settings, but neural networks do
the correct concept. A rational student can then update their
                                                                   not.
prior belief of the concept given the examples and the fact
that the examples were chosen by a cooperative teacher.            We suggest that one reason may be that these communica-
                                                                   tion protocols are typically learned through joint optimiza-
Shafto et al formalize this intuition in a recursive Bayesian
                                                                   tion of all agents (Foerster et al., 2016; Sukhbaatar et al.,
model of human pedagogical reasoning (Shafto & Good-
                                                                   2016; Mordatch & Abbeel, 2017; Kottur et al., 2017; Lazari-
man, 2008; Shafto et al., 2012; 2014). In their model the
                                                                   dou et al., 2016), and evaluate how changing from a joint
probability a teacher selects an example e to teach a concept
                                                                   optimization to an iterative one can improve interpretability.
c is a soft maximization (with parameter α) over what the
student’s posterior probability of c will be. The student can
then update their posterior accordingly. This leads to two         2.3. Interpretability in machine teaching.
recursive equations:                                               One problem studied in the machine teaching literature is
                                                                   finding a student-teacher pair such that the student can learn
              Pteacher (e|c) ∝ (Pstudent (c|e))α            (1)    a set of concepts when given examples from the teacher
              Pstudent (c|e) ∝ Pteacher (e|c)P (c)          (2)    (Jackson & Tomkins, 1992; Balbach & Zeugmann, 2009).
                                                                   However, it is difficult to formalize this problem in a way
                                                                   that avoids contrived solutions known as “coding tricks.” Al-
Note that in general there are many possible solutions to
                                                                   though the community has not agreed on a single definition
this set of dependent equations. A sufficient condition for
                                                                   of what a coding trick is, it refers to a solution in which
a unique solution is an initial distribution for Pteacher (e|c).
                                                                   the teacher and student simply “collude” on a pre-specified
Shafto et al suggest that a natural initial distribution for the
                                                                   protocol for encoding the concept through examples.
teacher is a uniform distribution over examples consistent
with the concept. They empirically show that the fixed point       Many additional constraints to the problem have been pro-
that results from this initial distribution matches human          posed to try to rule out coding tricks. These additional
teaching strategies.                                               constraints include requiring the student to be able to learn
                                                                   through any superset of the teacher’s examples (Goldman
In our work, we initialize the teacher distribution in the way
                                                                   & Mathias, 1996), requiring the learned protocols to work
suggested by Shafto et al. We optimize in two steps: (1)
                                                                   for any ordering of the concepts or examples (Zilles et al.,
train the student on this initial distribution of examples (2)
                                                                   2011), requiring the student to learn all concepts plus their
optimize the teacher for this fixed student. This approach
                                                                   images under primitive recursive operators (Ott & Stephan,
is analogous to doing one iteration of Equation 2 and then
                                                                   2002), and giving incompatible hypothesis spaces to the
one iteration of Equation 1. We find that one iteration is
                                                                   student and teacher (Angluin & Kriķis, 1997).
sufficient for producing interpretable strategies.
                                                                   The prior work has mainly been theoretically driven. The
2.2. Communication protocol learning.                              papers provide a definition for what it means to avoid collu-
                                                                   sion and then aim to find student-teacher pairs that provably
Teaching via examples can be seen as communication be-             satisfy the proposed definition. Our work takes a more
tween a teacher to a student via examples. Much recent             experimental approach. We provide two criteria for inter-
work has focused on learning emergent communication pro-           pretability and then empirically evaluate how modifying the
tocols in deep-learning based agents (Foerster et al., 2016;       optimization procedure affects these two criteria.
Sukhbaatar et al., 2016). However, these emergent protocols
tend to be uninterpretable (Kottur et al., 2017). A number of

## Page 3

Interpretable and Pedagogical Examples


                                    ···                              Algorithm 2 Best Response (BR) Optimization
      S                    S                    S
                                                                     Require: p(C): distribution over concepts
                                                                       Train student on random examples:
1 e       ĉ        2 ee       ĉ         K e       ĉ      L
                                    ···                                while not converged do
                                                                         Sample c1 , . . . cn ∼ p(C)
      T                    T        ···         T                        for each ci do
                                                                            for k ∈ {1, ..., K} do
                           c                                                   ek ∼ p(·|ci )
                                                                               ĉi,k = S(ek |θS )
                                                                            end for
Figure 1. A visualization of the interaction between T and S. At
                                                                         end for
each step T takes in the true concept and S’s last estimate of the
                                                                         θS = θS − n1 ∇θS i k L(ci , ĉi,k )
                                                                                              P P
concept and outputs an example for S. Then S outputs its new
estimate of the concept.                                               end while
                                                                       Train teacher best response to student:
                                                                       while not converged do
Algorithm 1 Joint Optimization                                           Sample c1 , . . . cn ∼ p(C)
Require: p(C): distribution over concepts                                for each ci do
  while not converged do                                                    Initialize ĉi,0 = 0
    Sample c1 , . . . cn ∼ p(C)                                             for k ∈ {1, ..., K} do
    for each ci do                                                             ek = T(ci , ĉi,k−1 |θT )
      Initialize ĉi,0 = 0                                                     ĉi,k = S(ek |θS )
      for k ∈ {1, ..., K} do                                                end for
         ek = T(ci , ĉi,k−1 |θT )                                       end for
                                                                         θT = θT − n1 ∇θT i k L(ci , ĉi,k )
                                                                                               P P
         ĉi,k = S(ek |θS )
      end for                                                          end while
    end for
    θS = θS − n1 ∇θS Pi Pk L(ci , ĉi,k )
                         P P
    θT = θT − n1 ∇θT i k L(ci , ĉi,k )                              work, both S and T are modeled with deep recurrent neural
  end while                                                          networks parameterized by θS and θT , respectively. Recur-
                                                                     rent memory allows the student and teacher to effectively
                                                                     operate over sequences of examples. T and S are illustrated
                                                                     graphically in Figure 1.
3. Approach
                                                                     In the recent work on learning deep communication pro-
We consider a set of possible concepts C and examples E.             tocols, the standard way to optimize S and T would be to
For example, C may be different animals like cats, dogs,             optimize them jointly, similar to the training procedure of an
parrots, etc and E may be images of those animals. The               autoencoder (Algorithm 1). However, joint optimization al-
prior p(e|c) is a distribution over non-pedagogically selected       lows S and T to form an arbitrary, uninterpretable encoding
examples of the concept. For example, if C is the set of all         of the concept via examples. We compare joint optimiza-
animals, then p(e|c) could be a uniform distribution over            tion to an alternative approach we call a best response (BR)
images of a given animal.                                            optimization (Algorithm 2), which iteratively trains S and
A student S : E 7→ C takes in a running sequence of K                T in two steps:
examples and at each step outputs a guess ĉ for the concept
the sequence of examples corresponds to. A teacher T :                 1. Train S on concept examples e1 , . . . eK ∼ p(·|c) com-
C × C 7→ E takes in the target concept to teach and S’s                   ing from prior example distribution.
current guess of the concept and outputs the next example
for the student at each step. When the set of examples                 2. Train T to select or generate examples for the fixed S
is continuous T outputs the examples directly. When E is                  from Step 1.
discrete we use the Gumbel-Softmax trick (Jang et al., 2016)
to have T generate a sample from E.                                  The intuition behind separating the optimization into two
                                                                     steps is that if S learns an interpretable learning strategy in
The performance of both S and T is evaluated by a loss               Step 1, then T will be forced to learn an interpretable teach-
function L : C × C 7→ R that takes in the true concept and           ing strategy in Step 2. 1 The reason we expect S to learn an
S’s output after K examples (although in some tasks we
                                                                        1
found it useful to sum the losses over all S’s outputs). In our             We also explored doing additional best responses, but this did

## Page 4

Interpretable and Pedagogical Examples

“interpretable” strategy in Step 1 is that it allows S to learn a      is unclear how to define what a bird is via logical rules.
strategy that exploits the natural mapping between concepts            Moreover, some examples of a concept can seem more pro-
and examples. For example, suppose the concept space is                totypical than others (e.g sparrow vs peacock) (Rosch &
the set of all rectangles and p(e|c) is a uniform distribution         Mervis, 1975), and this is not captured by simply modeling
over points within a rectangle (the task in Section 5.1). In           the concept as a set of rules that must be satisfied. An alter-
Step 1, S learns to only guess rectangles that contain all the         native approach models concept learning as estimating the
given examples. Because S expects examples to be within                probability density of the concept (Anderson, 1991; Ashby
the rectangle, then in Step 2, T learns to only give examples          & Alfonso-Reese, 1995; Fried & Holyoak, 1984; Griffiths
that are within the rectangle, without explicitly being con-           et al., 2008).
strained to do so. So, T learns to picks the most informative
                                                                       (Shafto et al., 2014) investigate teaching and learning uni-
examples that are still within the rectangle, which are the
                                                                       modal distributions. But often a concept (e.g lamp) can
corners of the rectangle.
                                                                       have multiple subtypes (e.g. desk lamp and floor lamp).
                                                                       So, we investigate how T teaches a bimodal distribution.
4. Tasks                                                               The bimodal distribution is parameterized as a mixture of
                                                                       two Gaussian distributions and S’s goal is to learn the loca-
The purpose of our experiments is to examine what kind of
                                                                       tion of the modes. T learns the intuitive strategy of giving
emergent teaching strategies T learns and whether or not
                                                                       examples at the two modes.
they are interpretable. However, there are many definitions
of interpretability in the literature (Doshi-Velez & Kim,
2017; Weller, 2017; Lipton, 2016). Rather than selecting
just one, we evaluate interpretability in two ways, hoping
                                                                       Boolean concepts. An object can have many properties,
that together these evaluations more robustly capture what
                                                                       but only a few of them may be relevant for deciding whether
we mean by interpretability. We evaluate interpretability by:
                                                                       the object belongs to a concept or not. For example, a circle
                                                                       is a circle whether it has a radius of 5 centimeters or 100
  1. Evaluating how similar T’s strategies are to intuitive
                                                                       meters. The purpose of this task is to see what strategy T
     human-designed strategies in each task
                                                                       learns to quickly teach S which properties are relevant to a
  2. Evaluating the effectiveness of T’s strategy at teaching          concept.
     humans.
                                                                       The possible examples we consider are images that vary
                                                                       based on four properties: size (small, medium, large), color
We created a variety of tasks for evaluation that capture a
                                                                       (red, blue, green), shape (square vs circle), and border (solid
range of different types of concepts (rule-based, probabilis-
                                                                       vs none). Figure 7 shows possible example images. Only
tic, boolean, and hierarchical concepts). In this section we
                                                                       one to three of these properties define a concept. For exam-
provide a brief description of the tasks and why we chose
                                                                       ple, if the concept is red circles, then red circles of any size
them. Section 5 evaluates our method with respect to the
                                                                       or border fit the concept.
first interpretability criteria, while Section 6 addresses the
second interpretability criteria.                                      T learns the intuitive strategy of picking two examples
                                                                       whose only common properties are the ones required by
Rule-based concepts. We first aimed to replicate a com-                the concept, allowing S to learn that the other properties are
mon task in the rational pedagogy literature in cognitive              not relevant for membership in the concept.
science, known as the rectangle game (Shafto & Goodman,
2008). In the variant of the rectangle game that we consider,
there is a rectangle that is known to the teacher but unknown
to the student. The student’s goal is to infer the boundary of         Hierarchical concepts. Human-defined concepts are of-
the rectangle from examples of points within the rectangle.            ten hierarchical, e.g. animal taxonomies. Humans are sen-
The intuitive strategy that human teachers tend to use is to           sitive to taxonomical structure when learning how to gen-
pick opposite corners of the rectangle (Shafto et al., 2012;           eralize to a concept from an example (Xu & Tenenbaum,
2014). We find that T learns to match this strategy.                   2007). The purpose of this task is to test how T learns
                                                                       to teach when the concepts form a hierarchical structure.
Probabilistic concepts. It is often difficult to define                We create hierarchical concepts by pruning subtrees from
naturally-occurring concepts via rules. For example, it                Imagenet. T’s goal is to teach S nodes from any level in
                                                                       the hierarchy, but can only give images from leaf nodes. T
not increase interpretability compared to just one best response. In
addition, we explored optimizing S and T jointly after pre-training    learns the intuitive strategy of picking two examples whose
S with Step 1, but this did not lead to more interpretable protocols   lowest common ancestor is the concept node, allowing S to
than directly training jointly.                                        generalize to the correct level in the hierarchy.

## Page 5

Interpretable and Pedagogical Examples



                     Joint                                              Teacher




Figure 2. Rule-based concepts. The black rectangle is the ground-truth concept and the blue dashed rectangle is student’s output after
each example. Left: The joint optimization has no clear interpretable strategy. Right: Under BR optimization T learns to give opposite
corners of the rectangle.


                     16                                              T generates examples continuously as a two-dimensional
                                                                     vector.


   Distance to
                     12                                              Figure 2 shows an example of T’s choices and S’s guess
                                                                     of the concept after each example given. Under both BR
                      8
                                                                     and joint optimization S is able to infer the concept in two


Intuitive Strategy
                                                                     examples. However, in joint optimization it is not clear how
                                                                     T’s examples relate to the ground-truth rectangle (black)
                      4
                                                                     or what policy the student (orange) has for inferring the
                                                                     rectangle. On the other hand, in the BR case T outputs
                      0                                              points close to opposite corners of the rectangle, and S
                          Random   Teacher         Joint             expands its estimate of the rectangle to fit the examples the
                                                                     teacher gives.

Figure 3. Rule-based concepts. T’s examples are closer to opppo-
                                                                     Figure 3 measures the distance between the random, best
site corners of the rectangles than randomly generated or jointly    response (teacher), and joint strategy to the intuitive strategy
trained examples.                                                    of giving corners averaged over concepts. Specifically, let
                                                                     e = (e1 , e2 ) be the two examples given and S(c) be the set
                                                                     of tuples of opposite corners of c. The distance measures
5. Evaluation: Strategy Similarity                                   how close these two examples are to a pair of opposite
                                                                     corners and is defined as d(e, c) = mins∈S(c) ||e1 − s1 ||2 +
First, we evaluate interpretability by evaluating how similar        ||e2 − s2 ||2 . T’s examples are much closer to opposite
the strategy T learns is to an intuitive, human-designed             corners than either the random or joint strategy.
strategy for each task.
                                                                     5.2. Probabilistic concepts
5.1. Rule-based concepts
                                                                     A concept is encoded as two-dimensional vector c =
A concept (rectangle) is encoded as a length four vector             (µ1 , µ2 ) ∈ [0, 20]2 where µ1 and µ2 are the locations of
c ∈ [−10, 10]4 of the minimum x, minimum y, maximum                  the two modes and µ1 < µ2 . p(e|c) = 0.5N (µ1 , 1) +
x, and maximum y of the rectangle. p(e|c) is a uniform               0.5N (µ2 , 1) is a mixture of two Gaussians. The loss be-
distribution over points in the rectangle. Examples are two-         tween the true concept c and S’s output ĉ is L(c, ĉ) =
dimensional vectors that encode the x and y coordinate of a          ||c − ĉ||22 . S is first trained against five examples generated
point. The loss between the true concept c and S’s output            from p(e|c). Then T is trained to teach S in two examples.
c0 is L(c, ĉ) = ||c − ĉ||22 and is only calculated on S’s last     T generates examples continuously as a one-dimensional
output. S is first trained against ten examples generated            vector.
from p(e|c). Then T is trained to teach S in two examples.

## Page 6

Interpretable and Pedagogical Examples


     True modes                      Random                           Teacher                                      Joint



                                                                                                                                             Joint
Figure 4. Probabilistic concepts. T picks examples at different modes more consistently than the random policy, which picks examples
near the same mode half of the time. Example are visualized by length of lines.


                     8
                                                                           Random                               Teacher


   Distance to
                     6



                     4



Intuitive Strategy   2

                                                                     Figure 6. Boolean concepts. Examples for the concept “red”. Left:
                     0                                               The concept “red with border” and “red” are consistent with the
                         Random   Teacher          Joint             random examples. Right: Only the true concept “red” is consistent
                                                                     with T’s examples.

Figure 5. Probabilistic concepts. T’s examples are closer to the
two modes than randomly generated or jointly trained examples.


T learns the intuitive strategy of giving the two modes as
the examples. Figure 5 measures the distance to the intuitive
strategy by the distance, ||e − c||2 , between the examples,                          Figure 7. Boolean concepts. Possible example images.
e, and the true modes, c. Both e and c are sorted when
calculating the distance. T learns to match the intuitive                                 100%
strategy better than the random or joint strategy.


                                                                        % Matching
Figure 4 shows an example of the choices of the random,
teacher, and joint strategy. While the random strategy some-
times picks two examples closer to one mode, T is more                                    50%



                                                                     Intuitive Strategy
consistent about picking examples at two of the modes (as
indicated by Figure 5). It is unclear how to interpret the
choices from the joint strategy.
                                                                                           0%
5.3. Boolean concepts                                                                             Random          Teacher         Joint
Examples are images of size 25 x 25 x 3. Concepts are
                                                                     Figure 8. Boolean concepts. T matches the intuitive strategy 87%
ten-dimensional binary vectors where each dimension rep-
                                                                     of the time, compared to 36% for random, and 0% for joint.
resents a possible value of a property (size, color, shape,
border). The value of one in the vector indicates that the
relevant property (e.g. color) must take on that value (e.g.
                                                                     lects an example from a discrete set of all images. We use
red) in order to be considered a part of the concept. p(e|c)
                                                                     the Gumbel-Softmax estimator (Jang et al., 2016) to select
is a uniform distribution over positive examples of the con-
                                                                     discrete examples from final layer of T in a differentiable
cept. The loss between the true concept c and S’s output ĉ is
                                                                     manner.
L(c, ĉ) = ||c − ĉ||22 . S is first trained on five examples gen-
erated from p(e|c). In both BR and joint optimization, we            T learns the intuitive strategy of picking two examples
trained S with a curriculum starting with concepts defined           whose only common properties are the ones required by
by three properties, then two, and then one. T is trained            the concept, so that S can rule out the auxiliary properties.
to teach S with two examples. In this experiment, T se-              For example, Figure 6 shows T’s examples for the concept

## Page 7

Interpretable and Pedagogical Examples

                                          Ape                               to embed each image into a 2048 length vector. p(e|c) is
                                                                            a uniform distribution over the possible examples for the
                                                                            concept. L(c, ĉ) is the softmax cross entropy loss between
                      Great ape                        Lesser ape           the true concept c and S’s output ĉ. S is first trained on five
                                                                            examples generated from p(e|c). T then learns to teach S
                                                                            with two examples. As in 5.3, the final layer of T uses the
                            Gorilla   Chimpanzee
                                                                            Gumbel-Softmax estimator to sample an example image.
                                                                            T learns the intuitive strategy of picking examples from two
                                                                            leaf nodes such that the lowest common ancestor (LCA) of
                                                   Siamang     Gibbon       the leaf nodes is the concept node. This strategy encodes
Orangutan                    …           …
                                                                            the intuition that to teach someone the concept “dog” you
                                                                            wouldn’t only show them images of dalmations. Instead
Figure 9. Hierarchical concepts. An example subtree. T’s strategy
                                                                            you would show examples of different types of dogs, so they
is to give two nodes whose lowest common ancestor is the target
                                                                            generalize to a higher level in the taxonomy. For example, to
concept. For example, to teach ape T could choose to give an
orangutan image and a siamang image.                                        teach what an ape is T could select an image of an orangutan
                                                                            and a siamang because the lowest common ancestor of the
                               Random        Teacher         Joint          two is the ape concept (Figure 9).
                     100%                                                   Figure 10 shows T’s correspondence to the intuitive strategy
                                                                            on the interior nodes of three example subtrees of Imagenet:


   % Matching
                     75%                                                    apes, parrots, and felines. These subtrees have 16, 19, and
                                                                            57 possible concepts respectively. T learns to follow the
                                                                            LCA strategy 100% of the time, whereas the highest the
                     50%



Intuitive Strategy
                                                                            jointly trained strategy ever gets is 20%.
                     25%
                                                                            6. Evaluation: Teaching Humans
                      0%                                                    In the previous section, we evaluated interpretability by
                              Primates       Felines         Parrots        measuring how similar T’s strategy was to a qualitatively
                                                                            intuitive strategy for each task. In this section, we revisit
Figure 10. Hierarchical concepts. T learns to perfectly match the
                                                                            two of the tasks and provide an additional measure of in-
intuitive strategy for hierarchical concepts, but the joint optimiza-
                                                                            terpretability by evaluating how effective T’s strategy is at
tion matches the intuitive strategy less than random examples.
                                                                            teaching humans.

of red. T selects a large red square with no border and then                6.1. Probabilistic concepts
a small red circle with a border. The only property the two
                                                                            We ran experiments to see how well T could teach humans
shapes have in common is red, so the concept must only
                                                                            the bimodal distributions task from Section 5.2. 60 sub-
consist of red. Indeed, 87% of T’s examples only have the
                                                                            jects were recruited on Amazon Mehcanical Turk. They
required properties in common, compared to 36% of ran-
                                                                            were tested on the ten concepts with modes in E =
dom examples, and 0% of jointly trained examples (Figure
                                                                            {4, 8, 12, 16, 20}. 30 subjects were shown two examples
8).
                                                                            generated from p(e|c) for each concept and the other 30
                                                                            subjects were shown two examples generated by T for each
5.4. Hierarchical concepts                                                  concept. The subjects were then given five test lines of
We create a set of hierarchical concepts by pruning a subtree               lengths in E and asked to rate on a scale of one to five how
from Imagenet. Each node in the subtree is a concept and is                 likely they think the line is a part of the concept. For each
encoded as a one-hot vector. We randomly select 10 images                   concept there were two lines with very high probability of
of each leaf node. The possible examples for a leaf node                    being in the concept and three lines with very low probabil-
are any of its ten images. The possible examples for an                     ity of being in the concept. A subject is said to have gotten
interior node are images from any of its descendant leaves.                 the concept correct if they gave the high-probability lines
For example, in the hierarchy of apes shown in Figure 9, the                a rating greater than three and the low-probability lines a
possible examples for the “lesser apes” concept are images                  rating less than or equal to three.
of siamangs or gibbons.                                                     The subjects given examples from the teacher had an average
We use a pretrained ResNet-50 model (He et al., 2015)                       accuracy of 18%, compared to 8% with random examples.

## Page 8

Interpretable and Pedagogical Examples

           40%                                                            100%
                                                       p < 0.001   posed of  one property and five composed of two properties.
                                                                                                                            p < 0.001
                                                                   We recruited 80 subjects on Amazon Mechanical Turk and
                                                                   showed 40 of them two random positive examples of the
                                                                   ten concepts and the other 40 of them two examples chosen

Accuracy                                                              Accuracy
           20%
                                                                   by the teacher. They were then asked to classify four new
                                                                            50%
                                                                   images as either a part of the concept or not. The four new
                                                                   images always had two positive examples and two nega-
                                                                   tive examples for the concept. As shown in Figure 12, the
                                                                   group that received examples from T performed better with
           0%                                                      a mean 0%
                                                                           accuracy of 76%, compared to a mean accuracy of
                   Random                  Teacher                                         Random
                                                                   71% for those that received    random examples.Teacher
                                                                                                                      This dif-
                                                                   ference was highly significant with p < 0.001, calculated
Figure 11. Probabilistic concepts. Humans learned the correct      using the same procedure described in Section 6.1 from
distribution over concepts better than humans given random exam-   (Jaeger, 2008).
ples.

           100%
                                                       p < 0.001
                                                                   7. Discussion
                                                                   What leads the protocols that humans learn to be so different
                                                                   from the protocols that deep learning models learn? One ex-


Accuracy
                                                                   planation is that humans have limitations that deep learning
           50%                                                     models do not.
                                                                   We investigated the impact of one limitation: humans cannot
                                                                   jointly optimize among themselves. We found that switch-
                                                                   ing to an iterative optimization in which (1) the student
            0%                                                     network is trained against examples coming from a non-
                    Random                  Teacher                pedagogical distribution and then (2) the teacher network is
                                                                   trained against this fixed student leads to more interpretable
Figure 12. Boolean concepts. Humans learned to classify test im-   teaching protocols. The intuition behind the approach is
ages better through examples from T.                               that (1) leads the student to learn an interpretable learn-
                                                                   ing strategy, which then constrains the teacher to learn an
 In addition, the teacher group had a much higher standard         interpretable teaching strategy in (2).
 deviation than the random group, 19% compared to 6%. The
 maximum accuracy in the teacher group was 70%, but just           But this is just one of many possible limitations. For ex-
 20% in the random group. The difference between groups            ample, one reason we believe human students did not learn
 was highly significant with p < 0.001, calculated using a         concepts as well as the student network (Section 6) is that
 likelihood-ratio test on an ordinary logit model as described     humans had a different prior over concepts. In the probabilis-
 in (Jaeger, 2008).                                                tic concepts task, humans seemed to believe that the lines
                                                                   came from a unimodal, rather than bimodal, distribution. In
 Although the teacher group did better, neither group had a        the boolean concepts task, humans tended to overemphasize
 high mean accuracy. The task is difficult because a subject       color as a property. It is unrealistic to assume that a teacher
 needs to get the entire distribution correct to be counted        and student have a perfectly matching prior over concepts
 as a correct answer. But another possible reason for poor         or perfect models of each other. An important open ques-
 performance is people may have had the wrong hypothesis           tion is which of these limitations are fundamental for the
 about the structure of concepts. It seems as though many          emergence of interpretable teaching protocols.
 subjects hypothesized that the structure of the concept space
 was unimodal, rather than bimodal, thus believing that lines      While we carried out our experiments in the setting of teach-
 with a length in between the two shown to them were very          ing via examples, another direction for future work is in-
 likely to be a part of the concept. An interesting open           vestigating how an iterative optimization procedure works
 research question is how to ensure that the human has the         in more complex teaching settings (say teaching through
 correct model of the concept space.                               demonstrations) and in communication tasks more broadly.
                                                                   Overall, we hope that our work presents a first step towards
 6.2. Boolean concepts                                             understanding the gap between the interpretability of ma-
 To evaluate human learning of boolean concepts (the task          chine agents and human agents.
 from Section 5.3), we sampled ten test concepts, five com-

## Page 9

Interpretable and Pedagogical Examples

References                                                      Jackson, Jeffrey and Tomkins, Andrew. A computational
                                                                  model of teaching. In Proceedings of the fifth annual
Anderson, John R. The adaptive nature of human catego-
                                                                  workshop on Computational learning theory, pp. 319–
  rization. Psychological Review, 98(3):409, 1991.
                                                                  326. ACM, 1992.
Angluin, Dana and Kriķis, Mārtiņš. Teachers, learners and
  black boxes. In Proceedings of the tenth annual con-          Jaeger, T Florian. Categorical data analysis: Away from
  ference on Computational learning theory, pp. 285–297.          anovas (transformation or not) and towards logit mixed
 ACM, 1997.                                                       models. Journal of memory and language, 59(4):434–
                                                                  446, 2008.
Ashby, F Gregory and Alfonso-Reese, Leola A. Catego-
  rization as probability density estimation. Journal of
                                                                Jang, Eric, Gu, Shixiang, and Poole, Ben. Categorical
  mathematical psychology, 39(2):216–233, 1995.
                                                                  reparameterization with gumbel-softmax. arXiv preprint
Balbach, Frank J and Zeugmann, Thomas. Recent develop-            arXiv:1611.01144, 2016.
  ments in algorithmic teaching. LATA, 9:1–18, 2009.
                                                                Kottur, Satwik, Moura, José MF, Lee, Stefan, and Batra,
Buchsbaum, Daphna, Gopnik, Alison, Griffiths, Thomas L,           Dhruv. Natural language does not emerge’naturally’in
  and Shafto, Patrick. Childrens imitation of causal action       multi-agent dialog. arXiv preprint arXiv:1706.08502,
  sequences is influenced by statistical and pedagogical          2017.
  evidence. Cognition, 120(3):331–340, 2011.
Caruana, Rich, Herlands, William, Simard, Patrice, Wilson,      Lazaridou, Angeliki, Peysakhovich, Alexander, and Baroni,
  Andrew Gordon, and Yosinski, Jason. Proceedings of              Marco. Multi-agent cooperation and the emergence of
  nips 2017 symposium on interpretable machine learning.          (natural) language. arXiv preprint arXiv:1612.07182,
  arXiv preprint arXiv:1711.09889, 2017.                          2016.

Das, Abhishek, Kottur, Satwik, Moura, José MF, Lee, Ste-       Lipton, Zachary C. The mythos of model interpretability.
  fan, and Batra, Dhruv. Learning cooperative visual dialog       arXiv preprint arXiv:1606.03490, 2016.
  agents with deep reinforcement learning. arXiv preprint
  arXiv:1703.06585, 2017.                                       Mordatch, Igor and Abbeel, Pieter. Emergence of grounded
Doshi-Velez, Finale and Kim, Been. Towards a rigorous            compositional language in multi-agent populations. arXiv
  science of interpretable machine learning. arXiv preprint      preprint arXiv:1703.04908, 2017.
  arXiv:1702.08608, 2017.
                                                                Ott, Matthias and Stephan, Frank. Avoiding coding tricks
Foerster, Jakob, Assael, Yannis, de Freitas, Nando, and           by hyperrobust learning. Theoretical Computer Science,
  Whiteson, Shimon. Learning to communicate with deep             284(1):161–180, 2002.
  multi-agent reinforcement learning. In Advances in
  Neural Information Processing Systems, pp. 2137–2145,         Rosch, Eleanor and Mervis, Carolyn B. Family resem-
  2016.                                                           blances: Studies in the internal structure of categories.
Fried, Lisbeth S and Holyoak, Keith J. Induction of category      Cognitive psychology, 7(4):573–605, 1975.
  distributions: A framework for classification learning.
  Journal of Experimental Psychology: Learning, Memory,         Shafto, Patrick and Goodman, Noah. Teaching games: Sta-
  and Cognition, 10(2):234, 1984.                                 tistical sampling assumptions for learning in pedagogical
                                                                  situations. In Proceedings of the 30th annual confer-
Goldman, Sally A and Mathias, H David. Teaching a smarter         ence of the Cognitive Science Society, pp. 1632–1637.
  learner. Journal of Computer and System Sciences, 52(2):        Cognitive Science Society Austin, TX, 2008.
  255–267, 1996.
                                                                Shafto, Patrick, Goodman, Noah D, and Frank, Michael C.
Griffiths, Thomas L, Sanborn, Adam N, Canini, Kevin R,
                                                                  Learning from others: The consequences of psychologi-
  and Navarro, Daniel J. Categorization as nonparamet-
                                                                  cal reasoning for human learning. Perspectives on Psy-
  ric bayesian density estimation. The probabilistic mind:
                                                                  chological Science, 7(4):341–351, 2012.
  Prospects for Bayesian cognitive science, pp. 303–328,
  2008.
                                                                Shafto, Patrick, Goodman, Noah D, and Griffiths, Thomas L.
He, Kaiming, Zhang, Xiangyu, Ren, Shaoqing, and Sun,              A rational account of pedagogical reasoning: Teaching
  Jian. Deep residual learning for image recognition. arXiv       by, and learning from, examples. Cognitive psychology,
  preprint arXiv:1512.03385, 2015.                                71:55–89, 2014.

## Page 10

Interpretable and Pedagogical Examples

Sukhbaatar, Sainbayar, Szlam, Arthur, and Fergus, Rob.
  Learning multiagent communication with backpropaga-
  tion. In Advances in Neural Information Processing Sys-
  tems 29: Annual Conference on Neural Information Pro-
  cessing Systems 2016, December 5-10, 2016, Barcelona,
  Spain, pp. 2244–2252, 2016.
Weller, Adrian. Challenges for transparency. arXiv preprint
 arXiv:1708.01870, 2017.
Xu, Fei and Tenenbaum, Joshua B. Word learning as
  bayesian inference. Psychological review, 114(2):245,
  2007.

Zilles, Sandra, Lange, Steffen, Holte, Robert, and Zinkevich,
  Martin. Models of cooperative teaching and learning.
  Journal of Machine Learning Research, 12(Feb):349–384,
  2011.
