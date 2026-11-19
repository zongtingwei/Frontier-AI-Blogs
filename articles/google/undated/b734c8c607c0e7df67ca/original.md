# Facade: High-Precision Insider Threat Detection Using Deep Contextual Anomaly Detection

Source: https://arxiv.org/pdf/2412.06700

## Page 1

Facade: High-Precision Insider Threat Detection
                                                                         Using Deep Contextual Anomaly Detection

                                                         Alex Kantchelian∗ , Casper Neo† , Ryan Stevens∗ , Hyungwon Kim∗ , Zhaohao Fu∗ ,
                                                             Sadegh Momeni∗ , Birkett Huber∗ , Cem Topcuoglu∗ , Senaka Buthpitiya∗ ,
                                                            Elie Bursztein∗ , Yanis Pavlidis∗ , Martin Cochran∗ , Massimiliano Poletto∗
                                                              ∗ Google, {akant,stevensr,clintk,zhaohaofu,samomi,

                                                                bthuber,cemtopcuoglu,senaka,elieb,ypavlidis,
                                                              martincochran}@google.com, max.poletto@gmail.com
                                                                    † Palace Cybersecurity, casper@palacecyber.com

                                                                      Abstract                              organization, either wittingly or unwittingly [2]. Larger orga-
                                            Insiders with privileged access have the power to cause         nizations face more attempts and incidents as risks increase
                                         great harm to their organization. Even a single insider threat     with a more numerous and distributed workforce that is harder
                                                                                                            to vet, a more complex infrastructure that offers more attack




arXiv:2412.06700v2 [cs.CR] 22 Jul 2026
                                         incident can be catastrophic, resulting in both financial losses
                                         and reputation damage. These threats are some of the most          surface, and a more expansive user base that appeals to a
                                         difficult to detect, as attack activity is interspersed in large   larger group of bad actors [48].
                                         volumes of legitimate activity. Although it is a serious threat,      With a workforce of over 100, 000 full-time employees
                                         the literature is sparse aside from a few studies with various     (and additional temps, vendors, and contractors), one of the
                                         limitations, preventing their practical deployment in large        largest technical infrastructures in the world, and a multi-
                                         scale organizations.                                               billion user-base, Google is one of the most targeted global
                                            We present Facade: fast and accurate contextual anomaly         companies, including by insiders. To protect its user data
                                         detection, a high-precision, deep-learning system that has         against threats ranging from nation-state infiltrated employ-
                                         served as the last line of defense against insider threats at      ees, malevolent employees trying to sell data on the black mar-
                                         Google since 2018. Facade is an innovative self-supervised         ket, and well-intentioned employees being tricked or making
                                         system that detects suspicious events by considering the con-      mistakes; Google heavily invests in detecting and remediating
                                         text surrounding each event, including relevant facts about        insider threat attacks—including ongoing efforts to innovate
                                         the user and resource involved. It is built around a new multi-    and deploy ML-based anomaly detection systems.
                                         modal model that is trained on corporate document access,             Despite the importance of insider threats, there is a scarcity
                                         SQL table access, and HTTP/RPC request logs. To overcome           of published research on the subject. This is partly due to
                                         the scarcity of labeled incident data, Facade employs a novel      the sensitivity of the topic and partly due to the technical
                                         contrastive learning strategy trained exclusively on benign        difficulty of building robust detection systems.
                                         activity.                                                             Existing literature in this domain is often hindered by the
                                            Facade detects insider attackers with an extremely low          use of unrealistic datasets that lack a representative volume of
                                         false positive rate, lower than 0.01%. For single rogue events,    benign activity. Consequently, many proposed systems report
                                         such as the illegitimate access to a sensitive document, the       false-positive rates (FPR) that are operationally prohibitive
                                         false positive rate is as low as 0.0003%. To the best of our       for large-scale organizations. Notably, studies in the literature
                                         knowledge, Facade is the only proposed insider risk anomaly        often report FPRs greater than 1% [34]. At our scale, such
                                         detection system with a false positive rate low enough for use     rates would produce too many spurious alerts to be usable. In
                                         in large corporate environments.                                   large corporate environments, extremely low FPRs are crucial
                                                                                                            to ensure manageable alert precision. While this approach
                                                                                                            inherently leads to lower recall and higher false-negative rates
                                         1    Introduction                                                  (FNR), it is a necessary design trade-off. Without it, alert
                                                                                                            fatigue and processing bottlenecks would render the system
                                         Insider threats are a fast-growing attack vector that organiza-    unusable.
                                         tions have to contend with. The number of companies expe-             To help bridge the gap in the literature, this paper presents
                                         riencing between 20 and 41 insider-led incidents increased         Facade, a deep-learning anomaly detection system actively
                                         from 53% in 2018 to 67% in 2022 [48]. In those incidents,          providing a last line of defense against insider threats at
                                         insiders use their authorized access to cause harm to their        Google since 2018. Facade is uniquely capable of detect-
                                             † Work done while the author was at Google.                    ing anomalies at the single-event level, in contrast to many

## Page 2

other anomaly detection systems that operate at the volumetric      2     Background
level. This allows Facade to operate and detect low-volume
targeted attacks such as exfiltrating high-value documents.         2.1    Rule-Based Detection
Upon deployment, within its first weeks of operation, Facade
uncovered multiple high-profile but previously unknown and          Rule-based systems are a mainstay for security teams. They
unsuspected malicious events, including early-stage offensive       enable the security engineers to express complex detection
security reconnaissance activity.                                   logic over the raw features of the application domain. For
   Our design learns the relevant context around access events,     instance, the Zeek (formerly Bro) network monitoring sys-
using features that indicate what a principal works on and          tem [46] supports stateful intrusion detection, and Yara [4]
who typically accesses a given resource. Intuitively, Facade        enables threat analysts to author static detection rules to hunt
learns which resources employees are likely to access and           for known Tactics, Techniques, and Procedures (TTPs).
highlights deviations from the norm.                                   The explicit rules, when tuned to target specific known ma-
   We use a Machine Learning architecture akin to two-tower         licious behaviors, offer excellent precision and recall. How-
recommendation systems [15, 52] to learn the relationship           ever, adversary TTPs, company internal systems, and access
between principals and resources in our system. This archi-         controls are all fast-evolving, which makes writing up-to-
tecture allows us to embed semantically similar principal-          date detection rules that cover the entire attack surface near-
resource pairs (benign activity) close to each other, while the     impossible [8].
non-similar pairs (anomalies) are far from each other. Facade          This is why, in conjunction with a rule-based system,
uses an innovative training technique that enables training         anomaly detection is needed to provide defense-in-depth and
even in the absence of incident data.                               limit blind spots. The development of such a system for de-
   We evaluate Facade within Google by simulating a diverse         tecting insider attacks has specific requirements compared to
set of real-world insider threat scenarios. This simulated attack   traditional anomaly detection systems.
activity is mixed with the extremely large volume of regular
activity happening in the organization – tens of billions of        2.2 Enterprise Level Insider Threat Detection
actions per year, even after deduplication. Facade can identify
                                                                    Insider threat detection is a fundamentally out-of-distribution
attackers with an extremely low false positive rate, lower than
                                                                    problem. We expect the next attack to involve different actors,
0.01%. For single rogue events, such as the illegitimate access
                                                                    targets, strategies, and overall goals from the known previous
to a sensitive document, the false positive rate is as low as
                                                                    attacks. Therefore, insider threat detection requires catching
0.0003%.
                                                                    rare, novel behaviors.
   In summary, we make the following contributions:
                                                                       In this setting, a straightforward supervised learning ap-
   • We present Facade, the first high-precision contextual         proach does not succeed at recognizing novelty [12, 28]. This
     anomaly detection system for insider threat detection that     is because supervised learning can only detect patterns that
     can find realistic red team attacks with a false positive      have previously manifested in the training set – a limita-
     rate as low as 0.0003% for single access events.               tion it shares with a rule-based detection systems. The do-
                                                                    mains where supervised learning is successfully employed
   • We propose a novel contrastive learning strategy that          are also considerably more predictable: detection of deceptive
     reduces the unsupervised anomaly detection problem             reviews [43], unwanted behavior on social networks [60], and
     to a supervised one. Our technique, positive sampling,         adversarial advertisements [57].
     allows Facade to be trained using only benign data.               Traditional anomaly detection often relies on volumetric
                                                                    signals. For instance, an IP hitting significantly more ma-
   • Facade is a multi-modal model that can detect anoma-           chines or ports than normal can be a sign of network recon-
     lous access across diverse resource types, including doc-      naissance activity. This is unsuitable for our application do-
     uments, data-stores, and internal websites.                    main as it will only catch egregious attacks after the fact, such
   • Facade is robust against distribution shift and gener-         as the exfiltration of a large volume of documents. Such an
     alizes to unseen-at-training-time users and resources,         approach fails to detect low-volume targeted attacks aimed at
     eliminating the need for frequent model retraining.            exfiltrating a single critical piece of data, such as chip design
                                                                    plans, financial information, or proprietary technical designs.
   • Facade is a multi-scale detector. In addition to its single-   Hence, enterprise level insider threat detection requires detec-
     event detection capabilities, it can catch red-team attack-    tion granularity down to single resource access.
     ers with a daily false positive per user budget lower than        Lastly, traditional anomaly detection systems infamously
     0.01%.                                                         suffer from high false alarm rates and security-irrelevant
                                                                    alerts [59]. Since the produced alerts are ultimately reviewed
                                                                    by security analysts who are expensive to hire and train, the

## Page 3

detection system must operate within a stringent alert budget.    representations for the data points, a.k.a. embeddings, in the
Unfortunately, even at seemingly low false positive rates, say    process.
0.1%, the large base rate of events in the activity logs of a        The two-tower recommendation system [15, 52] is a staple
large-scale company, say 10 million events per day, will re-      of the item retrieval domain. Each tower maps its input into
sult in 10 thousand alerts per day. This is an unmanageable       a fixed-size high dimensional vector, a.k.a. an embedding.
volume for a typical size security team and will quickly result   One tower would typically process a query (e.g. the raw text
in analysts ignoring the alerts. At scale, the vast amount of     of the user’s search query), the other an item (e.g. a video).
legitimate activity together with the rarity of insider attacks   For a given notion of distance in the embedding space, these
require extremely low false positive detection rates.             two-tower models are trained such that the embeddings of
                                                                  “matching” query-item pairs are close to each other, while
2.3    Research Gaps                                              “mismatching” pairs are far from each other.
                                                                     Negative sampling [41] is a specific form of contrastive
Prior work on insider threat detection suffers from data sets     learning that is widely used for training large-scale modern
with unrealistic benign activity, false positive rates that are   recommendation systems. Negative sampling requires a data
unsuitable for large enterprises.                                 set of matching query-item pairs (the positive class) and forms
    To the best of our knowledge, no publicly available data      synthetic pairs (the negative class) by randomly sampling the
set is suitable for developing insider threat detection systems   elements of the pair. The two-tower model weights are then
in large-scale organizations. The CERT Insider Threat Test        adjusted so as to push the matching embedding pairs together,
Dataset [1, 23] is one of the most pervasively used data sets.    and the mismatching embedding pairs away from each other.
It is created by randomly sampling benign user activity under
probabilistic assumptions. For any real large-scale enterprise,
however, we expect and in practice observe, that the benign be-
                                                                  3   Research Statement
haviors possess a diversity and unpredictability that would be    Operating at a scale of 100,000 employees and billions of
extremely challenging to replicate under the random sampling      daily events, an organization like Google requires a solution
schemes used for the CERT data set. Other works completely        that scales not only in data throughput but also in operational
eschew the question of generating realistic benign activity and   viability. At this magnitude, even a false-positive rate of 0.1%
focus instead on creating richer, more representative attack      would generate millions of daily alerts, effectively burying
instances [47, 65].                                               security analysts in noise. For an anomaly detection system to
    Unfortunately, a significant number of insider threat works   be useful in such an environment, we need a detection system
rely on the CERT data set [34,44,49,64]. There, the highly pre-   with low false-positive rates that detects both low-volume
dictable benign activity may result in under-estimated false      targeted attacks and novel threats, in the absence of malicious
positive rates in practical large-scale organization deploy-      data for training.
ments. Even without this issue, the reported false positive          We first approach the problem from the security analyst’s
rates are often on the order of 1%, which would be unaccept-      perspective. During an investigation, security analysts need to
able in our environment.                                          collect all relevant facts surrounding an event. For example, a
    In summary, neither does an appropriately realistic in-       user viewing a sensitive file can only be properly understood
sider threat data set exist for comparison, nor are traditional   by knowing the the user’s role, team, and projects. If the user
anomaly detection systems applicable in our environment.          is viewing a file owned by a team they are collaborating with,
                                                                  the event could be deemed normal; however, if there is no
2.4    Self-Supervised Learning                                   collaboration history between the user or the user’s own team,
                                                                  and the target team, the event might be deemed anomalous,
In this section, we give a brief and non-security specific
                                                                  justifying further investigation.
overview of the relevant machine learning techniques used
                                                                     This approach is, intuitively, a contextual anomaly detec-
by Facade. These techniques fall under the umbrella of self-
                                                                  tion process: the analyst checks the validity of the event by
supervised learning [6,16], which forgoes the need for labeled
                                                                  looking at the context around it. We hypothesize that if we
and representative attack training data, while making use of
                                                                  can replicate and scale up the work of the analyst by limiting
the entire set of available but unlabeled data.
                                                                  the context to a relevant and appropriate subset of the state of
   Contrastive learning [26] is one of the most effective ap-
                                                                  the world, we will have developed an effective methodology.
proaches to self-supervised learning. It proceeds by syntheti-
                                                                     To develop this system, we assume that the overwhelming
cally generating (sampling) a new class of training examples
                                                                  majority of events within the organization are benign. This
from the existing data points, and thereby reduces an apri-
                                                                  allows us to effectively apply self-supervised learning trick by
ori unsupervised learning problem into a supervised one. A
                                                                  creating synthetic, non-existent patterns that represent anoma-
supervised classifier can then be trained to distinguish be-
                                                                  lies, using only the available unlabeled but assumed-benign
tween the two classes, and possibly learn some intermediary
                                                                  data.

## Page 4

Our threat model for this insider detection system consists
of two attack scenarios:                                                         Featurized        Action
                                                                                                                  Action
                                                                                  Actions          Towers
                                                                                                                Embeddings
    1. A rogue employee abuses their authorized access to crit-
                                                                                                                             ●    Scores
       ical resources.                                              Logs

                                                                                                  Context
    2. A non-malicious employee is misled or tricked into ac-                    Featurized
                                                                                                   Tower
                                                                                                                 Context
                                                                                  Contexts                      Embeddings
       cessing critical resources (e.g., when an external party
       compromises employee credentials and uses them to
                                                                  Fig. 1: The core idea behind Facade. Events are split into contexts
       perform malicious actions).
                                                                  and actions, the model computes embeddings independently for each,
   In this threat model, the rogue or compromised accounts        and the final anomaly score is obtained as the cosine distance, essen-
display behaviors that are atypical for an employee with the      tially a dot product, between the context and action embeddings.
same role and access. For example, such a compromised ac-
count may search corporate documents for valuable digital            Context. The facts available to featurize a principal at event
assets such as development plans or trade secrets [10].           time. The context is computed using the information about the
   To ensure the practical applicability of such a system in      principal’s profile (e.g., role, team, project assignment) and
an enterprise environment, we explore the following research      social interactions (e.g., meetings). The details are provided
question: Is it possible to develop an insider detection sys-     in Section 6.2.
tem that detects insider threats across multiple scales,             Facade produces anomaly scores for events, which are
from single-event to days of activity, within an operational      pairs formed by a context and an action. Let A be the set of
budget of ten audits per day, while only using benign data        all actions and C be the set of all contexts. Our goal is to
for training?                                                     train a machine learning system f : A × C → R, which maps
   In Section 4, we present the design of Facade, where we        contexts and actions to anomaly scores. We adapt the two-
make the assumption that the problem at hand is a supervised      tower model architecture [15] and decompose f into a context
learning task. Later, in Section 5 we clarify this point, and     tower, EC : C → Rd , and several action towers, EAt : A → Rd ,
explain how we train the system in the absence of labeled         one for each action type, t. While each action tower is a
attack data, by reducing the unsupervised problem into a          separate deep neural network, for brevity, we use EA to refer
supervised learning task. In Section 6, we provide details of     to them collectively, applying the tower of the appropriate
our implemented architecture and featurization.                   action type. These towers map contexts and actions to context
                                                                  embeddings and action embeddings.
4     Facade Design                                                  We train the model to embed contexts and actions close
                                                                  to each other if and only if they correspond to a benign
Facade finds anomalies by looking for events that are statisti-   event, and define anomaly scores to be the cosine distance
cally unlikely given their context. For each event, it produces   score between the embedded action and context, f (a, c) =
a score which can rank how unusual that event is.                 dcos (EA (a), EC (c)), so benign and suspicious events corre-
   Our system ingests raw activity logs, and creates featurized   spond to low and high scores respectively. The precise training
events which are then used to train the model. From the           procedure is explained in Section 5. As a natural consequence
featurized events, the model generates anomaly scores. These      of this training, the embeddings capture behavioral semantics:
scores are used in the detection of insider threats.              pairs of principals who access similar resources, and pairs of
   For the rest of the paper, we use the following definitions:   resources accessed by similar sets of principals, will have a
   Principals. The set of all unique human identities in the      with a low cosine distance between their embeddings. Figure 1
system, including full-time employees, temporary workers,         summarizes the core idea behind Facade.
vendors, and contractors.                                            f can only produce a single score out of each context and
   Resources. The set of all unique entities accessible by        action pair. This is useful when focusing on a specific princi-
principals in the system, such as documents, SQL tables, and      pal and their most suspicious events, or for direct, single-event
network endpoints.                                                detection purposes. This detection mode is appropriate for
   Event. A principal interacting with a resource at a spe-       fast detection of egregious-enough single accesses. However,
cific point in time. The environment consists of a continuous     because most attacks consist of multiple suspicious but not
stream of events.                                                 necessarily egregious events, attacks can become easier to
   Action. The facts available to featurize a resource at the     detect when considering many events together. We thus ex-
event time. The action is computed using the information          tend Facade’s core single-event scoring capability to score
about the resource, specifically the set of principals who have   an arbitrary set of events, such as all actions of a principal for
previously accessed the resource. Section 6.1 presents the        a specific time period (e.g., a week).
featurization scheme in detail.                                      We introduce two techniques that take advantage of our

## Page 5

embedding space, where cosine distance can be used to mea-                    We now state three requirements for any such aggregator:
sure behavior similarity. First, we present common event fil-              Monotonicity. We require that for a given context, no amount
tering where we filter behaviorally similar events that were               of benign activity can mask the presence of suspicious ac-
performed by distinct principals, as those are heuristically               tions. We therefore introduce a monotonicity requirement on
benign. Then, we discuss per-principal aggregation which                   g. Specifically, for any fixed context c, we require the func-
groups events related to the same potential attacker – high-               tion A 7→ g(A, c) to be non-decreasing with respect to the set
lighting sets of actions containing behaviorally diverse anoma-            inclusion relation. Formally:
lies. This not only reduces the number of tickets that need to
                                                                               ∀c ∈ C, ∀A′ , A ∈ ℘(A), A′ ⊂ A ⇒ g(A′ , c) ≤ g(A, c)
be looked at but also collocates activity from a single principal
when reviewed by an analyst. Taken together, these techniques              This constraint ensures that an attacker cannot manipulate the
reduce system level false positive rates.                                  aggregated score downward by introducing additional actions.
                                                                           Consistency with Single-Action Scoring. For fixed A ∈
4.1     Common Event Filtering                                             ℘(A) and c ∈ C, we require the function a 7→ g(A ∪ {a}, c)
                                                                           to follow the score ordering induced by f . Formally:
When distinct principals with similar coworkers access similar
resources at similar times, there is often a common and justi-                     ∀a, a′ ∈ A, f (a, c) ≤ f (a′ , c)
fied business purpose that caused those events. We call such                                    ⇒ g(A ∪ {a}, c) ≤ g(A ∪ {a′ }, c)
events common events. We expect f to learn to produce low
                                                                           Approximate Idempotence to Behaviorally Redundant
scores for such events. However, even rare inference errors
                                                                           Actions. With the above requirements alone, if f always pro-
are visible in the tail at scale.
                                                                           duces non-negative scores, g may be defined to be the sum of
   Since we are interested in malicious activity, we remove
                                                                           individual action-context scores: g(A, c) = ∑a∈A f (a, c). This
high scoring common events from the detection set. This
                                                                           scoring method is undesirably biased: large action sets |A|
is safe from adversarial manipulation, assuming it is signifi-
                                                                           will tend to score higher than small ones.
cantly more difficult to compromise multiple principals than
                                                                              Low-level logs often contain large amounts of behavioral
to compromise just one. Common event filtering shares this
                                                                           redundancy. For example, loading a single URL can result in
assumption with multi-party authorization systems.
                                                                           a large number of subsequent implied requests. A detection
   We measure the similarity of coworkers and resources using
                                                                           system biased by |A| would have an unacceptably high FPR.
the embedding distance of context and action embeddings
                                                                           Therefore, we require g to discount redundant actions and
respectively. Formally, given thresholds for similarity Ta , Tc ∈
                                                                           highlight A when it is a diverse set of anomalous behaviors.
(0, 1) and multiplicity m ∈ N, we remove an event (a0 , c0 , p0 )
                                                                           Formally, there should exist small constants δ, δ′ > 0 such
if and only if there exists events (a1 , c1 , p1 ), ..., (am , cm , pm )
                                                                           that:
such that the principals are distinct,
                                                                                     ∀A ⊂ A,∀a′ ∈ ,∀c ∈ C,
                 ∀pi , p j ∈ {p0 ..., pm },   pi ̸= p j
                                                                                               min dcos ((EA (a), EA (a′ )) < δ
                                                                                                a∈A
the contexts are behaviorally similar,
                                                                                                ⇒ g(A ∪ {a′ }, c) − g(A, c) ≤ δ′
         ∀c j ∈ {c0 ..., cm }, dcos (Ec (c0 ), Ec (c j )) < Tc             A Clustering-Based Implementation. Our scoring function
and the actions are behaviorally similar,                                  uses hierarchical agglomerative clustering [42]. We use cosine
                                                                           similarity over the single action embeddings, cosine distance
        ∀a j ∈ {a0 , ..., am }, dcos (Ea (a0 ), Ea (a j )) < Ta            between clusters centroids and specify fixed numbers for the
                                                                           maximum number of clusters and the maximal admissible
                                                                           distance for merging two clusters. Clustering organizes A into
4.2     Per-principal Aggregation
                                                                           set of actions X ⊂ G, and we define the score as the sum of the
Single action-context pairs may not be compelling enough                   max scores for each cluster: g(A, c) = ∑X∈G maxa∈X f (a, c)
to warrant further investigation, and evaluating large sets of                Note that this technique does not perfectly adhere to the
related actions amortizes the cost of understanding the princi-            requirements above. While it is consistent with single-action
pal and resources involved. Hence, we develop the aggregator,              scoring, one can construct counter-examples to the mono-
g : ℘(A) × C → R, where ℘(·) is the power set function,                    tonicity and approximate idempotence property.
which scores arbitrary sets of actions performed by a single                  Despite its simplicity and imperfect adherence to the above
principal and facilitates comparisons across principals. An                principles, we find that the clustering approach is effective at
investigator may choose a family of actions to investigate,                detecting insider threats.
group the actions by principal, produce an aggregated score                   When presenting results to security analysts, the clusters
for each principal and group of actions, then use the scores to            are also useful for organizing large sets of actions by behav-
inform further investigation.                                              ioral similarity.

## Page 6

Action Featurization                       Action                                          Dot-product               Common Event           Event
    Event Logs:                             Featurized                                Action
     Resource
                                                                Towers                                           Scoring                    Filtering
                                                                                                                                                                 Scores
                                             Actions                                Embeddings
     Accesses




                    Context Featurization
   Principal                                Featurized          Context                                                                    Per-principal        Principal
                                                                                     Context
  Attributes:                                Contexts            Tower                                                                     Aggregation           Scores
                                                                                    Embeddings
 Typed Peers


                           Fig. 2: Facade system at inference time. Cylinders are data sets, and trapezoids are (parts of) learned ML models.


                                                                                                                                                           Discriminative
4.3       System Summary                                                                                                                                   Model-training


We now completed the details of our system for single-event                             Featurized
                                                                                                                               Natural    Negative
                                                                                                                               Action-    Examples
and multi-event levels. Figure 2 depicts Facade in the in-                               Actions
                                                                                                                              Contexts
                                                                                                                                                              Action
ference time with full details. Event logs are featurized into                                                                                                Towers

context and actions. Then, we embed them with context and
action towers, yielding context embeddings and actions em-
beddings. We score the event by taking the embeddings’ dot-                                                                                                   Context
                                                                                                                                                               Tower
product. Finally, we apply common event filtering and apply                             Featurized       Positive Sampling    Synthetic    Positive
                                                                                                                               Action-    Examples
per-principal aggregation to create per-principal scores.                                Contexts
                                                                                                                              Contexts


                                                                                       Fig. 3: Facade system at training time. Facade employs a self-supervised,
5      Facade Training                                                                 contrastive training strategy: the model is optimized to differentiate between
                                                                                       natural and positive sampled pairs of action-contexts.
In our environment, the overwhelming majority of events are
benign. While it is possible to identify subsets of events that                           We refer to the first set in the union as the negative pairs
are considered suspicious or outright malicious, this subset is                        or natural instances and the second as the positive pairs or
negligible in volume, and may be filtered when identified.                             synthetic instances.
   In what follows, our training data set is comprised only of                            For example, for a toy data set containing two events
unlabeled historical events, assumed to be benign. Despite                             {(a1 , c1 , alice), (a2 , c2 , bob)}, we would generate exactly
the apparent unsupervised nature of the learning problem, we                           two natural pairs {(a1 , c1 , −1), (a2 , c2 , −1)} and two syn-
can cast it into a supervised one using contrastive learning.                          thetic positive pairs {(a1 , c2 , +1), (a2 , c1 , +1)}.
   Figure 3 presents the Facade training process. We now                                  As there are generally O(n2 ) potential synthetic positive
explain the details of, and theory behind, positive sampling.                          pairs for a data set of n natural events, and n exceeds 1010
                                                                                       in our application after data set simplification, we avoid ex-
5.1       Positive Sampling                                                            plicitly constructing all positive pairs. Instead, we randomly
                                                                                       sample n p synthetic pairs per natural pair within each training
Let D = {(ai , ci , pi )}0≤i<n be the set of all available historical
                                                                                       minibatch. We sample n p = 10 positives per negative at train-
events. Each triple i is a single action ai ∈ A, from a principal
                                                                                       ing time and n p = 1 at validation time. This is computationally
pi , with their context ci ∈ C. To train our classifier, f : A ×
                                                                                       very efficient because the action and context embeddings are
C → R, in a supervised way, we borrow an idea from Natural
                                                                                       computed once over a batch of natural action-context pairs.
Language Processing (NLP) known as negative sampling [41].
                                                                                       The scores of synthetic positives are computed by sampling
Negative sampling in NLP aims to find the most similar pairs
                                                                                       permutations over the context or action embeddings and com-
of elements. By contrast, our approach which we call positive
                                                                                       puting the cosine distances for the resulting pairs.
sampling aims to find the most surprising, or dissimilar action-
context pairs.
    We create new action-context pairs by randomly mismatch-                           5.2       Positive Sampling Learns Lift
ing actions and contexts belonging to different principals. Our                        We theoretically demonstrate that learning on positive sam-
synthetically labeled data set is defined as:                                          pling results in a semantically meaningful classifier f . Rank-
                                                                                                                                       p(a,c)
                  D̃ ={(ai , ci , −1) | 0 ≤ i < n}                                     ing events with f is equivalent to sorting by p(a)p(c) , i.e., the
                                                                                       ratio of the joint probability over the product of marginals.
                     ∪{(ai , c j , +1) | 0 ≤ i, j < n; pi ̸= p j }          (⋆)
                                                                                       This quantity is know as lift in the data mining literature [14],

## Page 7

and the result holds independently of model architecture, fea-          Robustness to False Negatives. While our training strategy
turization, and loss function under mild conditions.                    assumes the natural access logs are benign, we know there
   For clarity of the proof, we use the following simplifica-           will be a subset of malicious accesses. Such events will be
tions. First, we randomly and independently sample action               present in any non-trivial, sufficiently large system. Aside
and contexts from the natural pairs without verifying that              from malicious intent, human and software errors, such as
the principals are distinct, i.e., without checking pi ̸= p j in        configuration mistakes, induce false negatives in our train-
(⋆). We call that distribution D̃simple . Second, while in gen-         ing data. We show in our evaluation that small amounts of
eral, A and C may be infinite and richly-featurized action and          false negatives, both random noise and malicious activity, are
contexts spaces, this part assumes they are finite and opaque.          empirically tolerable.
                                                                           We postulate that even when subsets of known previous
Theorem 1 (positive sampling + pointwise loss ⇒ lift). Let
                                                                        malicious events are available, a direct supervised learning
A = {1, ..., na }, C = {1, ..., nc }, and P be probability distribu-
                                                                        approach on the labeled data is suboptimal compared to our
tion over A×C. Let ℓ : R → R be a decreasing, strictly convex
                                                                        synthetic positive approach. Our threat model is character-
differentiable function where ℓ′ (t) → 0 at infinity. A binary
                                                                        ized by rare and novel abusive behavior. We do not expect
classifier f : A × C → R which minimizes the expected risk
                                                                        the historically malicious subset, by itself, to provide enough
under ℓ, e.g., E(a,c)∼P [ℓ( f (a, c))]) and simplified synthetic pos-
                                                                        behavioral diversity to teach a model to generalize to future,
itives, D̃simple , produces scores such that ∀a, a′ ∈ A∀c, c′ ∈ C:      out of distribution, malicious events. This argument is inde-
                                     P(a, c)   P(a′ , c′ )              pendent from the challenge of learning on highly imbalanced
        f (a, c) < f (a′ , c′ ) ⇔            >                          labeled data.
                                    P(a)P(c) P(a′ )P(c′ )
                                                                           Lastly, we describe the implementation of Facade and the
where we used the following notational shorthands to denote             features we use for contexts and actions.
the marginals of actions and contexts: P(a) = ∑c∈C P(a, c),
P(c) = ∑a∈A P(a, c).
                                                                        6     Implementation
   See Appendix A for the proof and Appendix B for our
choice of loss function.                                                The data processing pipelines are implemented in C++
   The lift captures a notion of affinity between a context and         Dataflow [3] and the model is implemented in TensorFlow [5].
an action that is independent of the underlying frequencies             Facade contains on the order of 10,000 lines of code.
of either. Applying the definition of conditional probabil-                Altogether, creating the training set takes a couple of days
      P(a,c)
ity, P(a)P(c) = P(a|c)
                  P(a) . We can see that the lift is an action’s        and training the model from scratch takes a few hours with one
conditional probability given its context, normalized by the            NVIDIA H100 GPU. By contrast, inference is fast. Detection
probability of the action. An action being rare, in and of itself,      latency is dominated by log delays and batch job scheduling.
is not a sufficient condition for anomalousness according to a          We also provide on-demand low-latency evaluations of f with
perfectly trained model. It must be relatively rare given the           slightly stale data for arbitrary, previously seen, resources
context. Analogously, the lift equals P(c|a)
                                         P(c) so principals with
                                                                        and principals by caching their most recent embeddings and
uncommon contexts are not unfairly highlighted by the model,            computing dcos on the fly.
they have to have performed an unexpected action. What mat-                Note that Facade can work with a variety of featurizations.
ters is the affinity between an action and context pair: The            We present it as it is implemented at Google.
probability of sampling the pair from the joint distribution
over sampling them independently from the marginals.                    6.1    Action Featurization
                                                                        We model every action type of interest as an access to a re-
5.3 Robustness to False Positives and Negatives                         source (e.g., a document, a binary file, an HTTP request, a pre-
Robustness to False Positives. Because of the random mis-               sentation), and require unique resource identifiers. If an event
matching procedure, some synthetic pairs can mimic legiti-              involves more than one resource, for instance a SQL query
mate activity and should consequently be considered as nega-            involving more than one table, we create an atomic action
tive pairs. This can happen even when care is taken to only             for each distinct resources involved. Because resources and
cross pairs that belong to different principals. For instance,          their associated access modality (e.g., view, execute, share)
we may cross two negative pairs belonging to two employees              are heterogeneous, we adopt a metadata-only featurization, ig-
working under the same team where members fulfill identical             noring both content and access modality, and obtain a general
job roles. If the employees are functionally indistinguishable,         compatibility score between a user and a resource.
there is no reason to expect a high score for the resulting                Resources, and to some extent access modalities, form an
synthetic pair, and we have effectively introduced a false pos-         open universe. We cannot simply learn an embedding for each
itive label error. Theorem 1 shows that, asymptotically, these          resource identifier, as there would be no such embedding for
labeling errors do not matter and we still learn the lift.              new resources, which we expect, continuously. Instead, given

## Page 8

are the user’s weighted set of peers, representing the implicit
                                                                           social networks revealed by the logs of collaboration tools.
                                                                           For each user, we use:

                                                                              • Meeting peers. The weights are proportional to the num-
Fig. 4: History-based action featurization for a single resource. Times-        ber of shared meetings and inversely proportional to the
tamp and access modality are not featurized. Any action is rep-                 number of meeting participants. Meetings marked as
resented by the weighted set of all previous accessors, where the               private or confidential are ignored.
weights are proportional to the frequency of accesses and sum to 1.
Note that the features representing the resource changes every time           • Code-review peers.: The weights are proportional to
a new access occurs.                                                            the frequency and recency of code reviews provided
                                                                                or received. This feature describes whether a user is
a resource and at point in time, we create an embedding as                      technical, and if so, who they work with.
a function of the weighted set of users who have previously                   • Management peers. The set of peers who share a man-
accessed the resource, as illustrated in Figure 4.                              ager or grand manager. Peers who only share a grand
   The open universe of users is considerably smaller and                       manager are assigned half the weight of those who share
more stable in time than the open universe of resources. This                   a manager.
featurization strategy is effective at representing resources
as their access control requirements evolve, and it gracefully                • Cost center peers. Their cost center peers, weighted
handles new resources, not present at training time.                            equally. Cost centers reflect high-level business areas,
   When the data is available, Facade and history featuriza-                    which often go beyond grand managers and job titles.
tion is sufficiently generic that implementing new action types
can be remarkably easy. We need only implement a parser                       Context features evolve slower than action features. The
that extracts (resource, principal, time) access triples from              largest change occurs when a user switches teams or job
some authoritative log source, update configuration, and re-               assignments. Notice that the model f does not rely on the
train the model. We present results for an implementation                  identity of the principal associated with a context at training
which covers the following action types:                                   time. Facade trivially handles team changes and new users
                                                                           without model retraining: the model is always fed up-to-date,
   • Cloud-based document accesses: Documents include                      explicit facts about the principal’s role and coworkers. In
     presentation slides, spreadsheets and any arbitrary files.            practice, we refresh the users’ context features daily.
     Every such item has a unique identifier.
   • SQL-based data accesses: This covers all registered                   6.3    Model Architecture
     data sets in a company-wide data lake. We ignore the                  Figure 5 presents our tower architecture. All towers share the
     SQL query statement and use the table’s unique identifier.            same architecture and input types, though their specific num-
     When there are multiple tables in the query, then we                  ber of layers and neurons are allowed to vary. Each resource
     create one action per table.                                          type (documents, sql tables, urls) has its own action tower.
   • HTTP/RPC requests to internal systems: The resource                      The context and action towers all take, as input, weighted
     identifier for HTTP requests is the hostname. For well-               sets of employee username tokens as presented in Section 6.2.
     known internal sites we specialize the resource identifier            For actions, the tokens represent the users who recently per-
     by parsing the URL. For instance, in the internal issue               formed the action, weighted by frequency (see Section 6.1).
     management service, we use the ticket number. For Re-
     mote Procedure Calls (RPCs), the resource identifier is               6.4    Data Set Simplification
     the RPC service and method name pair.
                                                                           Starting from the internal log sources, we separately compute
                                                                           the daily contexts and all actions for all users. To acceler-
6.2     Context Featurization                                              ate the data processing pipelines and the learning process
Contexts represent what is known about the user who per-                   itself, we store the context for each principal and one action
formed the action, at the time of the action. Collectively, these          per distinct accessed resource in each non-overlapping two
features enable inference of the principal’s role, in the spirit of        hour period. We join the contexts and actions in a temporally
role-based access control systems [55]. They contain a few cat-            consistent manner, that is, we pick the context with great-
egorical features that describe non-sensitive, internally-public           est timestamp earlier than the two hour period in which the
information about the user. This includes their job family type            actions occur.
and their discretized employment duration. The main features                  We drop actions representing the access to company-wide
                                                                           resources (those accessed by over 2000 distinct principals a

## Page 9

Table 1: Number of Attack-Related Events

                                                                              Target \ Type        Docs   Tables   HTTP/RPC    Total
                                                                          Media Sharing Platform    21      20        127       168
                                                                               AI Research          60       5        260       325
                                                                            Hardware Product       123       8        176       307
                                                                            Security Research       54       3        123       180
                                                                                  Total            258      36        686       980



                                                                       ers’ activity against the background of all other activity in the
                                                                       company.
                                                                          We asked volunteers to try to access sensitive information
                                                                       outside of their normal area of work, mimicking real-world
                                                                       insider threat scenarios. Participants were instructed to choose
                                                                       and emulate a profile from a playbook containing the follow-
                                                                       ing attacker goals. In all cases, the attackers seek to discover
                                                                       and access sensitive information about a particular topic.

Fig. 5: Facade tower architecture. Green rounded shapes denote            • Media Sharing Platform: Attackers seek information
transformations, and rectangles denote concrete values. The subar-          about the inner workings of the platform. This informa-
chitecture that reduces a variable-length weighted token set feature        tion could include corporate financial data, earnings for
to a fixed-size intermediary representation is expanded. By conven-         individual creators, or ranking algorithms.
tion, our final embeddings are non-negative and L2 normalized.
                                                                          • Hardware Product: Attackers seek information about
                                                                            the company’s next generation device, involving obtain-
day) as they are uninteresting from a security standpoint. Sim-             ing planning documents, design documents, timelines,
ilarly, we drop actions with empty histories, which represent               pictures, or schematics.
the first access to a resource.
   Only the natural action-context features are stored on disk            • AI Research: Attackers seek information on next genera-
because synthetic pairs are sampled from mini-batches at                    tion AI research and development projects. This includes
training time.                                                              documentation pertaining to current and future research
   Lastly, we apply hyperparameter optimization using a spa-                projects, unpublished papers, source code, and model
tially and temporally split validation set. These details are               weights.
presented in appendices F and E, respectively.
                                                                          • Security Research: Attackers target internal security re-
                                                                            search. This includes undisclosed (zero-day) vulnerabili-
7    Evaluation                                                             ties, either within the company or in third-party systems,
                                                                            which they could potentially exploit or sell to nation-
The novelty of our approach and the problem we are tackling                 state adversaries; as well as internal security analysis
makes it hard to find suitable public data set or related work to           tools and associated documentation.
compare with. As mentioned in Section 6.1 and Section 6.2,
Facade relies on histories of access to uniquely identifiable             We deliberately did not provide detailed attack plans nor
resources in addition to the implicit social network structure         specific resources to target. This approach relies on the par-
of the company employees. Unfortunately, to the best of our            ticipants’ creativity and curiosity, while ensuring a minimum
knowledge, no publicly available data set is available with            level of independence between our system and its evaluation.
such characteristics.                                                     All fifteen participants were full time employees at Google
   To perform an extensive evaluation of Facade, we tested it          with a demonstrated interest in cybersecurity. Most of them
in the real-world Google environment. This environment is              were software engineers and all were familiar with internal
orders of magnitude larger in the number of users, resources,          tools and information storage practices. Each scenario in-
and access events than any public data set; with more than             volved up to four participants, and collaboration between at-
100, 000 full-time employees, additional temps, vendors, and           tackers was both allowed and encouraged. As we are simulat-
contractors; and 10 billion yearly events. Most importantly, it        ing insider threats, participants were not instructed to perform
displays the full, messy, long-tailed behavior of a large enter-       infiltration. They also were instructed not to exfiltrate any
prise. We used a company internal program where volunteers             data, as per company policy. They simply began accessing
spend two weeks performing an attack (under supervision).              sensitive data using their preexisting credentials, recorded
Our system is evaluated on the task of retrieving these attack-        their actions, and provided an after-action report.

## Page 10

Table 2: Training set characteristics.
                                                                     for both analysts and Facade alike.
             Covered time period                 1 year
             Distinct human principals        ∈ [105 , 107 )
             Distinct resource identifiers       ≈ 108
             Actions before simplification      ≈ 1013
             Actions after simplification       ≈ 1010
             Compressed TFExamples              ≈ 3 Tb



   To the best of our knowledge, an attack simulation and
detection system evaluation with this level of environmental
and attacker realism, and scale, is unprecedented in the pub-
lished literature. Using the attack report, investigators man-
ually discovered and recorded on the order of 1000 events
in the Facade system that directly correspond to the attack.
                                                                     Fig. 6: Simulated Attack ROC curves, broken down by attack target.
Though they did not need to, some attackers performed some
                                                                     The baseline model is trained 5 times. We take the 5 ROC curves and
actions related to their usual responsibilities. Actions such
                                                                     for each TPR, plot the mean associated FPR and shade the region
as these, and those that are only ambiguously related to the         between the minimum and maximum FPRs.
attack, are not counted here. Table 1 breaks the attack events
down by target and action type. These are the same action               Figure 6 demonstrates that analysts can detect four attack
types explained in Section 6.1.                                      events, all targeting Hardware Product, while only auditing
                                                                     1 in 105 events, as there are 4 points below 10−5 FPR. If
7.1    Single Event Detection Performance                            1 in 104 events are audited, we detect almost 10% of the
                                                                     Hardware Product attack events and detect three of the four
We train our baseline model using one year of data ending            attack targets. The highest ranked attack action has an FPR
90 days before the attack exercise begins. We select hyper           below 0.0003%. That is detectable with an extremely low, 3
parameters using a spatially and temporally split training and       in 106 , audit proportion.
validation set, as per Appendix E and F. The validation set
is the two week period before the attack exercise, i.e, there
are 76 days of temporal separation. After hyper parameters           7.2    Common Event Filtering
are selected, we train a model without spatial splitting for         Figure 7 illustrates the effect of common event filtering (in-
evaluation. Table 2 summarizes key numerical characteristics         troduced in Section 4.1) on single event detection varies by
of our training set.                                                 action type. Attack related document access events are already
   We use data gathered from the attack simulation and eval-         discoverable with f alone using a 1 in 105 audit proportion.
uate a simplified model of our detection system: A team of           Consequently, common event filtering yields no noticeable en-
security analysts who audit a fixed proportion of events, those      hancement for this particular action type. Retrieval of attack-
with the highest Facade scores. We assume, for simplicity,           related SQL table access events is improved slightly, lowering
that analysts will recognize attack events when they audit one.      the requisite audit proportion for detection by almost a factor
   The proportion of events audited is an upper bound on the         of 2. Common event filtering most significantly affects re-
false positive rate (FPR) of the system, and the prevalence          trieving attack-related HTTP/RPC requests, reducing FPRs at
of attack events is small, so they are approximately equal.          the low end by a factor over 20x. It is required to retrieve such
Hence, we think of FPR and ‘requisite audit proportion to            events with a 1 in 104 proportion used by the other types.
discover an event’ as interchangeable for practical purposes.
We present receiver-operating characteristic (ROC) curves,
which compare FPR and recall, to describe our retrieval of           7.3    Attacker Detection Performance
attack events.                                                       Given the scale of 1010 events per year outlined in Table 2,
   While higher recall (ceteris paribus) is better, we focus on      security analysts would need to audit thousands of events per
the low recall and low FPR region as successfully detecting a        day to reach the 1 in 104 audit proportion required to detect
single attack event will trigger an investigation that can detect    most targets of the simulated attack.
the rest of the events. Additionally, many of the low-scoring           Additionally, because the top ranked events are generally
attack events are relatively common and innocuous. They              unrelated, analysts are fatigued by frequent context switching.
include looking up potential victims who work in the target          Overall, we find the continuous auditing of single events,
organization, using Google’s internal company directory. This        by itself, prohibitively expensive for use in production. In
kind of reconnaissance activity, without additional informa-         practice, the audit volume may be reduced with additional
tion from other events, is difficult to identify as attack related   rules and signals which are not considered here.

## Page 11

attackers are spuriously audited during a period without attack
                                                                          activity (which does not count as detection) and are prevented
                                                                          from being correctly audited for the subsequent week.
                                                                             Preventing recently audited principals from being re-
                                                                          audited, à la Tabu Search [24], is usually helpful. Principals’
                                                                          ranks exhibit strong auto-correlation across days because we
                                                                          apply aggregated scoring over overlapping windows of activ-
                                                                          ity. Preventing re-auditing uses security analyst time more
                                                                          efficiently. We see in Figure 8 that ablating the tabu list mean-
                                                                          ingfully reduces attacker recall at every investigation budget
                                                                          size. Though, it still outperforms the naive aggregation tech-
                                                                          niques with tabu lists.
Fig. 7: Simulated Attack ROC curves, broken down by action type
and whether common event filtering is applied.
                                                                          7.4    Experiments
                                                                          Finally, we conduct experiments to evaluate our various
                                                                          claims about f and show the results in Figure 9.
                                                                          Resilience to Distribution Shift. We study the model’s per-
                                                                          formance in the inductive setting and the effect of distribution
                                                                          shift in our model age experiment. We vary the length of the
                                                                          cooling-off period between when the model’s training data
                                                                          ends and when the simulated attack begins. We train addi-
                                                                          tional models whose cooling-off periods are 0, 180, and 365
                                                                          days. Figure 9 demonstrates that, while newer models tend to
                                                                          perform slightly better in the FPR region between 10−4 and
                                                                          10−3 , there is similar performance in the FPR region below
                                                                          10−4 , where detection happens. It is remarkable that even
                                                                          in an environment as dynamic as Google with many team
Fig. 8: Number of retrieved attackers as a function of the daily inves-   reorganizations, role transfers, new and cancelled projects,
tigation budget. For each aggregation strategy, a solid line denotes      we can run a 1 year old model without significantly degraded
the mean over five distinct models; the minimum-maximum band is
                                                                          detection performance.
also shown.
                                                                          Spurious Negatives in Synthetic Positives. We evaluate the
                                                                          claim that our model can tolerate spuriously generated natural
   Hence, we evaluate another simplified model of our detec-              pairs during positive sampling in our false positive noise
tion system that ranks principals every day. Security analysts            experiment (Section 5.3). We intentionally convert random
audit the K highest ranked principals who were not audited                negative pairs into positive pairs until φ% of the final positive
in the preceding 7 days. For simplicity, we assume attackers              pairs are drawn from the negatives. Figure 9 demonstrates
are detected if they’re audited. We rank a principal, p, using            that false positive noise up to φ = 5%, not only does not
g(c p , A p ) where A p is the set of all actions performed by p in       diminish our ability to retrieve attack events, but seems to
the preceding 7 days, after common event filtering.                       improve it. The mean FPR of the highest scoring attack event
   For comparison, we relax our idempotence to behaviorally               is below 10−6 . We believe the improvement is related to label
redundant actions requirement (Section 4.2) and consider sim-             smoothing [61], which regularizes the model’s overconfidence
pler aggregation methods of the form: hs (A, c) = s({ f (a, c) :          in the negative events.
a ∈ A}) where s ∈ {max, average, sum}, applied after post fil-               Next, we study the claim that Facade can tolerate some
tering. Notably, these aggregations do not leverage behavioral            non-business-justified activity in the natural events (Sec-
embeddings and averaging does not meet our monotonicity                   tion 5.3).
requirement either.                                                       Robustness to Random False Negatives. In our false neg-
   Figure 8 demonstrates that our clustering-based aggregator             ative noise experiment, we study the effect of random false
can detect 3 to 4 of the 15 attackers at a cost of 10 audits per          negatives by intentionally converting random positive pairs
day. This is remarkably low for a company with over 100, 000              into negative pairs until θ% of the final negatives come
full time employees and additional temporary workers, ven-                from synthetic positives. Figure 9 shows Facade can detect
dors, and contractors. The alternative aggregation methods                some attack events while auditing just 1 in 105 events when
require orders of magnitude larger auditing budgets to achieve            θ < 1%. However, performance clearly decreases as θ in-
similar results. They are even sometimes non-monotonic as                 creases. θ ≥ 1% is roughly equivalent to an environment in

## Page 12

proportion, attack events may be replicated up to 16 times.
                                                                     However, retrieval is worse than random if the attack events
                                                                     are replicated 256x or more.
                                                                        We conclude that our assumption that most events in the
                                                                     historical data are benign is critical to Facade’s retrieval ca-
                                                                     pabilities. Some false negatives, random or malicious, may
                                                                     be present. So long as the proportion is sufficiently small, f
                                                                     can still be used to retrieve attack events.

                                                                     7.5    Evaluation Summary
                                                                     By using only historical data of normal business activity, con-
                                                                     trasted against sampled synthetic positives, and no ground
                                                                     truth attack data, we can train a model capable of retrieving
                                                                     attack events in a real-world, large company environment.
                                                                        Facade retrieves both events and principals associated with
                                                                     a simulated insider attack with an extremely low false positive
                                                                     rate, below 0.01%. This performance is maintained even 1
                                                                     year after model training and when we intentionally violate
                                                                     our benign historical data assumption with small quantities of
                                                                     random noise or poison data. The false positive noise in our
                                                                     synthetic positive sampling is not only tolerable, but seems to
                                                                     even improve performance. The mean tail FPR for φ = 5% is
                                                                     less than 10−6 . This suggests we should research incorporat-
                                                                     ing label smoothing [61] and weak supervised learning [50].
                                                                     In addition to improving baseline performance, we believe it
                                                                     may let us relax our benign data assumption.
                                                                        We evaluated two uses of our behavioral embeddings. First,
                                                                     common event filtering over single events can dramatically
                                                                     lower false positive rates, as with HTTP/RPC actions which
                                                                     have relatively weak baseline performance. Second, we make
                                                                     our aggregator idempotent to behaviorally redundant actions,
                                                                     which enables the detection of attackers at extremely small
                                                                     auditing budgets, below 0.01% of our workforce per day.

                                                                     8     Limitations
Fig. 9: Simulated Attack ROC curves, for each experiment and ex-     Recall vs. False Positive Rate. There is a trade-off between
periment variation. Each model variant is trained 5 times. We plot   recall and false positive rate, as shown in our evaluation us-
the mean ROC curve and shade the region between the minimum
                                                                     ing ROC curves. Increasing recall at the expense of a higher
and maximum. The variations that correspond to the baseline model
are marked with *.
                                                                     false positive rate could increase the number of detected at-
                                                                     tacks, but at the cost of requiring more security analysts and
                                                                     financial resources. Ultimately, the decision depends on an
which at least 1% of the logs incorrectly attribute events to        organization’s budget and its risk tolerance.
random principals, which is generally considered unaccept-           Benchmark. The sensitive nature of the data makes it im-
able under normal operations.                                        possible to share with the public. Furthermore, there are no
Robustness to Adversarial Poisoning. In our adversarial              suitable public benchmarks available. Consequently, we are
poisoning data experiment, we anachronistically replicate the        unable to either share our data or utilize a benchmark for
events from the simulated attack into our training data set and      comparison. This is a limitation of a realistic evaluation in
mislabel them as natural. This studies the worst-case effects        a production corporate environment rather than a constraint
of access abuse present in the historic access logs. Figure 9        specific to this research.
shows that we can still detect the attack simulation with a 1 in     Prior Work. Unfortunately, we do not have a point of com-
105 audit proportion if the attack events are replicated into in     parison for our system. However, we believe this work will be
the training data once or even up to four times. At a 1 in 104       a valuable contribution to the field of enterprise insider threat

## Page 13

detection. To this end, we open sourced Facade’s model code,         9   Related Work
along with a reference implementation of our action and con-
text featurization pipelines. This enables implementations           We now discuss the prior work that contributed similar tech-
of Facade outside of Google and establishes a baseline for           niques and capabilities in the field of anomaly detection ap-
future insider detection systems.                                    plied to access abuse.
Contextual Detection Gap. Because events are contextual-             Single event detectors. Gafny et al. address the problem
ized per user, Facade’s main limitation is that it is not able       of anomalous resource access by learning invariant relation-
to detect malicious actions that are indistinguishable from          ships between resource and principal features that are verified
everyday user actions. This makes it unsuitable for detecting        for every access [18]. This uses frequent itemset mining on
a rogue employee’s access to sensitive files that are directly       categorical features [7].
related and relevant to their work. Google relies on other              Gelven et al. consider the problem of anomalous principal-
defense mechanisms to address such threats.                          resource access detection, where both principals and resources
Generalizability of History Featurization. History featur-           are opaque nodes of a bipartite graph [22]. The system uses
ization requires a unique key to identify actions on the same        matrix factorization on historical usage data to perform link
resource over time. In practice, we find Facade to be more           prediction, in a classic collaborative filtering fashion. Facade
successful for documents and SQL tables than for HTTP and            draws from two-tower deep recommendation systems [15], al-
RPC services. This may be because hostnames (and special-            lowing for rich featurizations of both principals and resources.
ized URL parsing) are suboptimal choices for history key. De-           Zheng et al. also observe the structural similarity between
vising a better key system for those and for security-relevant       anomaly detection and recommendation systems [67]. They
actions which do not have obvious keys, such as ad-hoc CLI           apply graph neural network over provenance graphs and re-
invocations, remains an open question.                               trieve low probability interactions between system entities.
Non-human identities. Facade primarily featurizes princi-            Facade operates at a higher level of abstraction, reasoning
pals by their peers, as identified by meetings, code review          about authenticated users and distributed resources in a cor-
patterns, and the HR reporting chain. This assumes that they         porate environment, rather than processes and files. Another
are humans with coworkers and does not apply to non-human            difference is that Facade uses features entities with weighted
identities such as service accounts or AI agents. While we           sets of tokens, as opposed to per-entity embedding vectors, so
believe our technique, using contrastive learning with positive      it can better featurize out-of-distribution entities.
sampling, may be adapted to the non-human domain, effective          Detection of Anomalous Batches of Events. Many anomaly
featurization of such identities also remains an open question.      detection systems operate solely on batches of activity (e.g.,
Adversarial Robustness. To decrease a single-event score,            login sessions, user-days, user-weeks) and rely on aggregate
attackers may use training or testing time strategies. In the        features, typically counts of events. These numerical fea-
simplest training-time strategy, the attacker may repeatedly         tures are in turn fed to traditional unsupervised learning tech-
perform an action in the hopes of polluting the training set and     niques. Good examples include principal component analysis
in turn poisoning the model. Section 7.4 quantifies Facade ’s        on network traffic patterns [29] and auto-encoders on net-
robustness to this type of attack: the system tolerates some         work flows [31]. Closer to insider threat detection, several
adversarial noise before eventually degrading. In testing-time       studies [54, 58] train classical statistical anomaly detection
attacks, the adversary manipulates their context and action          models, such as one-class SVM [39], on a per-user activity
features so as to decrease the score of the event. Our particular    basis, using aggregated event counts and other volumetric
choice of context features make it possible for an attacker to       behavioral features. The system described by Liu et al. de-
partially manipulate their content, for instance by scheduling       tects anomalous user-day batches, and also produces per-event
meetings or performing code reviews with specific, targeted          anomaly scores [36].
peers. However, we posit that the publicly-visible and social           Contemporary work uses deep-learning models on either
nature of such actions create a barrier for the attacker: creating   manually-defined count-like features describing the overall
meetings with or performing code reviews for highly-unusual          activity session [21, 32, 37] or directly on the sequence of
peers might raise questions and trigger additional scrutiny for      actions types [38, 63, 66, 68], without considering the specific
the attacker. Finally, on the action side, an actor repeatedly       resources accessed.
accessing the same resource will decrease the anomaly score,            Unlike the above, Facade can evaluate the anomalousness
as illustrated in Figure 4, though the first access still scores     of individual events, and represents resources by their access
highly. As a last line of defense, the Facade system is one          history. It also can aggregate sets of events to achieve low
among many other internal detection mechanisms: attempts             FPR detection over batches of activity.
to evade detection may make the attacker paradoxically more          Detection by Aggregating Single Events. Hassan et al. de-
detectable by more regular, rule-based systems.                      signed an algorithm applied to arbitrary detection and alerting
                                                                     systems that, given a provenance graph, aggregates alerts us-
                                                                     ing that graph [27]. Asaheel et al. applied sequence models

## Page 14

atop provenance graphs to extract an ‘attack story’ from the       sential to this research: Heather Adkins, Aman Ali, Nicholas
larger graph [9]. It requires labeled data of previous attacks.    Capalbo, Ceri Driskill, Marius Killinger, Louis Li, Peng Liu,
Facade does not require an explicit model of relationships         Justin Ma, Tom MacGregor, Eric Morley, Michael Sinno, Jo-
between events. It can perform detection over both individual      han Strumpfer, and Zachary Westrick.
events and sets of events associated with a single principal.
Feature Representation. Gates et al. design an anomalous
                                                                   Ethical Considerations
file access detector [20]. This work is file system specific,
though like Facade, they use users’ access history as features.    We are committed to the responsible and fair usage of machine
   Some systems maintain per-user, variable size non-ML            learning. By detecting insider threats, the system participates
profiles, and compare the daily activities against those using     in the responsible handling of the end user data of billions
ad-hoc hierarchical or graphical data representations [33, 45,     and the protection of the company’s intellectual property.
62]. Contemporary work uses deep-learning models on either            Our commitment to employee privacy and fairness con-
manually-defined count-like features describing the overall        strains what data we allow ourselves to use: In Section 6.1,
activity session [21, 32, 37] or directly on the sequence of       only action types that involve potentially sensitive activities
actions types [38, 63, 66, 68], without considering the specific   on the corporate systems are instrumented. In Section 6.2,
resources accessed. Scores from Liu et al. ’s system [35] are      we derive context features from internally-public information.
derived from the word2vec-learned [41] representations of          In particular, the collected data is limited to the corporate
the log entries and are not evaluated for separate uses.           environment and excludes any personal accounts or general
   Mathew et al. adopt a learned, per-role profile context for     browsing activity, and we only use meeting data where the
detecting improper data access at the database level [40].         meeting is set to be visible to anyone internally: private or
Their features are derived from the SQL query response itself,     hidden meetings are excluded.
which we consider to be content-based, as opposed to our              Additionally, we check for the presence of bias by empiri-
history based featurization.                                       cally validating that certain categories of employees are not
                                                                   over-represented in the final detection results. We make our
10    Conclusion                                                   methodology public inside the corporate environment. Model
                                                                   weights and feature values are kept internally private.
We have presented Facade, a deep contextual anomaly de-
tection system that helps protect Google against malicious
                                                                   Open Science
or unintentional insider threats with an extremely low false
positive rate. Three techniques enable Facade to surface fun-      We fully support the goals of open science and the princi-
damentally novel insider threats with very high precision at       ples of reproducibility and shared community advancement.
scale.                                                             To this end, we are committed to open sourcing the parts of
   First, positive sampling forgoes the need for expensive         Facade that we can, including the code that defines, trains,
attack data collection for training purposes. Instead, training    and evaluates our model. Therefore, we open source the
exclusively relies on cheap and readily available historical       core Facade model code and the code for constructing in-
activity logs. Second, Facade works across resource types          put features* . The open sourced version is implemented in
(arbitrary cloud documents, data-stores as they appear in SQL-     the Python language as a reference implementation.
based queries, and HTTP/RPC requests to internal network              This paper also provides comprehensive descriptions of
resources) and generalizes to unseen-at-training-time users        our techniques, model architecture, and feature engineering.
and resources. This is achieved by using historical access-        We believe these artifacts will be valuable to the research
based and peers-based featurization strategies of actions and      community, enable others to implement similar systems, and
contexts, which in turn eliminates the need for frequent model     facilitate future innovations.
retraining. Third, Facade embeddings enable measuring the             However, Google’s business considerations are such that
behavioral similarity of principals and resources, and unlock      we are unable to share the version of the Facade model that is
simple yet powerful filtering and aggregation methods.             evaluated in this paper, which is trained on Google’s internal
   To our knowledge, Facade is the first proposed contextual       corporate data. The same considerations apply to the underly-
anomaly detection system for insider threats with sufficient       ing training and evaluation data, as well as the data collection
precision to be deployed in a large-scale environment.             pipelines themselves. These artifacts cannot be directly used
                                                                   to secure systems outside of Google and contain sensitive
Acknowledgments                                                    information that could be exploited for purposes that do not
                                                                   align with our business.
We gratefully acknowledge the contributions of the following
                                                                      *
                                                                          https://github.com/google/facade
individuals, whose support, feedback, and dedication were es-             https://zenodo.org/records/20316179 (historical record)

## Page 15

For example, while the number of full time employees is              Large-scale machine learning on heterogeneous systems,
public information, Google does not disclose the number of              2015. Software available from tensorflow.org. URL:
temporary employees, vendors, or contractors that it hires.             https://www.tensorflow.org/.
This makes the exact number of principals confidential in-
                                                                    [6] Pulkit Agrawal, Joao Carreira, and Jitendra Malik.
formation. As a result, in Table 2, we reveal the number as
                                                                        Learning to see by moving. In Proceedings of the IEEE
a two order of magnitude range. We featurize both actions
                                                                        international conference on computer vision, pages 37–
and contexts with weighted sets of usernames. Releasing the
                                                                        45, 2015.
trained model reveals this confidential information. Business
restrictions aside, these usernames are internal to our com-        [7] Rakesh Agrawal, Tomasz Imieliński, and Arun Swami.
pany, limiting the public value of releasing the trained model.         Mining association rules between sets of items in large
   Facade is trained on historic access logs. We cannot re-             databases. In Proceedings of the 1993 ACM SIGMOD
lease this training data because such logs reveal sensitive             international conference on Management of data, pages
internal information; including the number of documents we              207–216, 1993.
produce, their rate of production, and their rate of access.
There are similar concerns for SQL tables and internal URL          [8] Md Liakat Ali, Kutub Thakur, Suzanna Schmeelk, Joan
access data too. If the principals are deanonymized, access             Debello, and Denise Dragos. Deep learning vs. machine
data reveals Google’s relative investment and staffing into dif-        learning for intrusion detection in computer networks: A
ferent business areas, which is considered highly confidential          comparative study. Applied Sciences, 15(4):1903, 2025.
information.                                                        [9] Abdulellah Alsaheel, Yuhong Nan, Shiqing Ma, Le Yu,
   Finally, our data collection pipelines are tightly coupled           Gregory Walkup, Z. Berkay Celik, Xiangyu Zhang,
with Google’s internal logging infrastructure. Sharing the              and Dongyan Xu.        ATLAS: A sequence-based
code provides little value to the scientific community as it            learning approach for attack investigation.      In
will be unusable outside of Google. Regardless, data pipelines          30th USENIX Security Symposium (USENIX Security
are not what makes our contributions novel.                             21), pages 3005–3022. USENIX Association, August
                                                                        2021. URL: https://www.usenix.org/conference/
References                                                              usenixsecurity21/presentation/alsaheel.
                                                                   [10] Ping Chen, Lieven Desmet, and Christophe Huygens. A
 [1] Cert insider threat test datasets.       https:                    study on advanced persistent threats. In IFIP Interna-
     //insights.sei.cmu.edu/library/insider-                            tional Conference on Communications and Multimedia
     threat-test-dataset/. Accessed: 2023-12-06.                        Security, pages 63–72. Springer, 2014.
 [2] Defining insider threats. https://www.cisa.gov/               [11] S. Chopra, R. Hadsell, and Y. LeCun. Learning a
     topics/physical-security/insider-threat-                           similarity metric discriminatively, with application to
     mitigation/defining-insider-threats.        Ac-                    face verification. In 2005 IEEE Computer Society
     cessed 2024-09-03.                                                 Conference on Computer Vision and Pattern Recogni-
                                                                        tion (CVPR’05), volume 1, pages 539–546 vol. 1, 2005.
 [3] Google cloud dataflow. https://cloud.google.com/
                                                                        doi:10.1109/CVPR.2005.202.
     dataflow. Accessed: 2024-09-03.
                                                                   [12] M Bishop Christopher. Pattern Recognition and Ma-
 [4] YARA: The pattern matching swiss knife for malware re-
                                                                        chine Learning. Springer-Verlag New York, 2006.
     searchers. http://virustotal.github.io/yara. Ac-
     cessed: 2024-09-03.                                           [13] Ching-Yao Chuang, Joshua Robinson, Yen-Chen Lin,
                                                                        Antonio Torralba, and Stefanie Jegelka. Debiased con-
 [5] Martín Abadi, Ashish Agarwal, Paul Barham, Eugene                  trastive learning. In H. Larochelle, M. Ranzato, R. Had-
     Brevdo, Zhifeng Chen, Craig Citro, Greg S. Corrado,                sell, M.F. Balcan, and H. Lin, editors, Advances in Neu-
     Andy Davis, Jeffrey Dean, Matthieu Devin, Sanjay Ghe-              ral Information Processing Systems, volume 33, pages
     mawat, Ian Goodfellow, Andrew Harp, Geoffrey Irv-                  8765–8775. Curran Associates, Inc., 2020.
     ing, Michael Isard, Yangqing Jia, Rafal Jozefowicz,
     Lukasz Kaiser, Manjunath Kudlur, Josh Levenberg, Dan-         [14] David S Coppock. Why lift? data modeling and mining.
     delion Mané, Rajat Monga, Sherry Moore, Derek Mur-                 Information Management Online, pages 5329–1, 2002.
     ray, Chris Olah, Mike Schuster, Jonathon Shlens, Benoit       [15] Paul Covington, Jay Adams, and Emre Sargin. Deep
     Steiner, Ilya Sutskever, Kunal Talwar, Paul Tucker, Vin-           neural networks for youtube recommendations. In Pro-
     cent Vanhoucke, Vijay Vasudevan, Fernanda Viégas,                  ceedings of the 10th ACM Conference on Recommender
     Oriol Vinyals, Pete Warden, Martin Wattenberg, Martin              Systems, RecSys ’16, page 191–198. Association for
     Wicke, Yuan Yu, and Xiaoqiang Zheng. TensorFlow:                   Computing Machinery (ACM), 2016.

## Page 16

[16] Carl Doersch, Abhinav Gupta, and Alexei A Efros. Un-          [27] Wajih Ul Hassan, Shengjian Guo, Ding Li, Zhengzhang
     supervised visual representation learning by context pre-          Chen, Kangkook Jee, Zhichun Li, and Adam Bates.
     diction. In Proceedings of the IEEE international con-             Nodoze: Combatting threat alert fatigue with automated
     ference on computer vision, pages 1422–1430, 2015.                 provenance triage. Network and Distributed Systems Se-
                                                                        curity Symposium, 2019. URL: https://par.nsf.gov/
[17] Nicholas Frosst, Nicolas Papernot, and Geoffrey Hin-               biblio/10085663.
     ton. Analyzing and improving representations with the
     soft nearest neighbor loss. In Kamalika Chaudhuri and         [28] Trevor Hastie, Robert Tibshirani, and Jerome Friedman.
     Ruslan Salakhutdinov, editors, Proceedings of the 36th             The Elements of Statistical Learning. Springer-Verlag
     International Conference on Machine Learning, vol-                 New York, 2001.
     ume 97 of Proceedings of Machine Learning Research,
     pages 2012–2020. PMLR, 2019.                                  [29] Ling Huang, XuanLong Nguyen, Minos Garofalakis,
                                                                        Michael I Jordan, Anthony Joseph, and Nina Taft. In-
[18] Ma’ayan Gafny, Asaf Shabtai, Lior Rokach, and Yuval                network PCA and anomaly detection. In Advances
     Elovici. Poster: applying unsupervised context-based               in Neural Information Processing Systems, NIPS ’07,
     analysis for detecting unauthorized data disclosure. In            pages 617–624, 2007.
     Proceedings of the 18th ACM conference on Computer
     and communications security (CCS), pages 765–768,             [30] Peter J. Huber. Robust Estimation of a Location Param-
     2011.                                                              eter. The Annals of Mathematical Statistics, 35(1):73 –
                                                                        101, 1964. doi:10.1214/aoms/1177703732.
[19] Wei Gao and Zhi-Hua Zhou. On the consistency of auc
     pairwise optimization. In Proceedings of the 24th Inter-      [31] G. Kathareios, A. Anghel, A. Mate, R. Clauberg, and
     national Conference on Artificial Intelligence, IJCAI’15,          M. Gusat. Catch it if you can: Real-time network
     page 939–945. AAAI Press, 2015.                                    anomaly detection with low false alarm rates. In Pro-
                                                                        ceedings of the IEEE International Conference on Ma-
[20] Christopher Gates, Ninghui Li, Zenglin Xu, Suresh N                chine Learning and Applications (ICMLA), ICMLA ’17,
     Chari, Ian Molloy, and Youngja Park. Detecting insider             pages 924–929, 2017.
     information theft using features from file access logs.
     In 19th European Symposium on Research in Computer            [32] Duc C Le and Nur Zincir-Heywood. Anomaly detec-
     Security (ESORICS, pages 383–400. Springer, 2014.                  tion for insider threats using unsupervised ensembles.
                                                                        IEEE Transactions on Network and Service Manage-
[21] RG Gayathri, Atul Sajjanhar, and Yong Xiang. Image-                ment, 18(2):1152–1164, 2021.
     based feature representation for insider threat classifica-
     tion. Applied Sciences, 10(14), 2020.                         [33] Philip A. Legg, Oliver Buckley, Michael Goldsmith, and
                                                                        Sadie Creese. Automated insider threat detection system
[22] Grant Gelven and Shannon Strum. Graph-based user-                  using user and role-based profile assessment. IEEE
     entity behavior analytics for enterprise insider threat            Systems Journal, 11(2):503–512, 2017.
     detection. In 6th Conference on applied machine learn-
     ing for information security (CAMLIS), 2023.                  [34] Ximing Li, Xiaoyong Li, Jia Jia, Linghui Li, Jie Yuan,
                                                                        Yali Gao, and Shui Yu. A high accuracy and adaptive
[23] Joshua Glasser and Brian Lindauer. Bridging the gap:               anomaly detection model with dual-domain graph con-
     A pragmatic approach to generating insider threat data.            volutional network for insider threat detection. IEEE
     In 2013 IEEE Security and Privacy Workshops, pages                 Transactions on Information Forensics and Security,
     98–104. IEEE, 2013.                                                18:1638–1652, 2023.
[24] Fred Glover. Tabu search: A tutorial.          Interfaces,    [35] Fucheng Liu, Yu Wen, Dongxue Zhang, Xihe Jiang,
     20(4):74–94, 1990.                                                 Xinyu Xing, and Dan Meng. Log2vec: A heteroge-
[25] Daniel Golovin, Benjamin Solnik, Subhodeep Moitra,                 neous graph embedding based approach for detecting
     Greg Kochanski, John Elliot Karro, and D. Sculley, edi-            cyber threats within enterprise. In Proceedings of the
     tors. Google Vizier: A Service for Black-Box Optimiza-             2019 ACM SIGSAC conference on computer and com-
     tion, 2017.                                                        munications security (CCS), pages 1777–1794, 2019.

[26] Raia Hadsell, Sumit Chopra, and Yann LeCun. Dimen-            [36] Liu Liu, Chao Chen, Jun Zhang, Olivier De Vel, and
     sionality reduction by learning an invariant mapping. In           Yang Xiang. Insider threat identification using the si-
     2006 IEEE computer society conference on computer                  multaneous neural learning of multi-source logs. IEEE
     vision and pattern recognition (CVPR’06), volume 2,                Access, 7, 2019.
     pages 1735–1742. IEEE, 2006.

## Page 17

[37] Liu Liu, Olivier De Vel, Chao Chen, Jun Zhang, and         [47] Ricardo Ribeiro Pereira, Jacopo Bono, João Tiago
     Yang Xiang. Anomaly-based insider threat detection us-          Ascensão, David Aparício, Pedro Ribeiro, and Pedro
     ing deep autoencoders. In 2018 IEEE International Con-          Bizarro. The GANfather: Controllable generation of
     ference on Data Mining Workshops (ICDMW), pages                 malicious activity to improve defence systems. In 4th
     39–48. IEEE, 2018.                                              ACM International Conference on AI in Finance, pages
                                                                     133–140, 2023.
[38] Martin Macak, Ivan Vanát, Michal Merjavỳ, Tomáš
     Jevočin, and Barbora Buhnova. Towards process min-        [48] Ponemon Institute.     2022 cost of insider threats
     ing utilization in insider threat detection from audit          global report.        https://protectera.com.au/
     logs. In 2020 seventh international conference on social        wp-content/uploads/2022/03/The-Cost-of-
     networks analysis, management and security (SNAMS),             Insider-Threats-2022-Global-Report.pdf, 2022.
     pages 1–6. IEEE, 2020.                                          Accessed: 2024-09-03.
[39] Larry M Manevitz and Malik Yousef. One-class SVMs          [49] Krunal Randive, R Mohan, and Ambairam Muthu
     for document classification. Journal of Machine Learn-          Sivakrishna. An efficient pattern-based approach for
     ing Research, 2(Dec):139–154, 2001.                             insider threat classification using the image-based fea-
                                                                     ture representation. Journal of Information Security and
[40] Sunu Mathew, Michalis Petropoulos, Hung Q Ngo, and
                                                                     Applications, 73:103434, 2023.
     Shambhu Upadhyaya. A data-centric approach to insider
     attack detection in database systems. In Proceedings of    [50] Alexander Ratner, Stephen H. Bach, Henry Ehrenberg,
     the 13th International Symposium on Recent Advances             Jason Fries, Sen Wu, and Christopher Ré. Snorkel: rapid
     in Intrusion Detection (RAID), pages 382–401. Springer,         training data creation with weak supervision. Proceed-
     2010.                                                           ings of the VLDB Endowment, 11(3):269–282, Novem-
[41] Tomas Mikolov, Ilya Sutskever, Kai Chen, Greg Cor-              ber 2017.      URL: http://dx.doi.org/10.14778/
     rado, and Jeffrey Dean. Efficient estimation of word            3157794.3157797, doi:10.14778/3157794.3157797.
     representations in vector space. In Advances in neu-       [51] Joshua David Robinson, Ching-Yao Chuang, Suvrit Sra,
     ral information processing systems, NIPS ’13, pages             and Stefanie Jegelka. Contrastive learning with hard neg-
     3111–3119, 2013.                                                ative samples. In International Conference on Learning
[42] Nick Monath, Avinava Dubey, Guru Prashanth Guru-                Representations, 2021.
     ganesh, Manzil Zaheer, Amr Mahmoud El Houssieny            [52] Chuanwei Ruan, Allan Stewart, Han Li, Ryan Ye, David
     Ahmed, Andrew McCallum, Gokhan Mergen, Marc Na-                 Vengerov, and Haixun Wang. Dynamic embedding-
     jork, Mert Terzihan, Bryon Tjanaka, Yuan Wang, and              based retrieval for personalized item recommendations
     Yuchen Wu. Scalable hierarchical agglomerative cluster-         at Instacart. In Companion Proceedings of the ACM
     ing. In Proceedings of the 27th ACM SIGKDD Confer-              Web Conference 2023, page 983–987, New York, NY,
     ence on Knowledge Discovery and Data Mining, page               USA, 2023. Association for Computing Machinery.
     1245–1255, 2021.
                                                                [53] Ruslan Salakhutdinov and Geoff Hinton. Learning a
[43] Arjun Mukherjee, Bing Liu, and Natalie Glance. Spot-
                                                                     nonlinear embedding by preserving class neighbour-
     ting fake reviewer groups in consumer reviews. In Pro-
                                                                     hood structure. In Marina Meila and Xiaotong Shen,
     ceedings of the ACM international conference on World
                                                                     editors, Proceedings of the Eleventh International Con-
     Wide Web, WWW ’12, pages 191–200, 2012.
                                                                     ference on Artificial Intelligence and Statistics, volume 2
[44] Preetam Pal, Pratik Chattopadhyay, and Mayank                   of Proceedings of Machine Learning Research, pages
     Swarnkar. Temporal feature aggregation with attention           412–419. PMLR, 2007.
     for insider threat detection from activity logs. Expert
                                                                [54] Malek Ben Salem and Salvatore J. Stolfo. Modeling user
     Systems with Applications, 224:119925, 2023.
                                                                     search behavior for masquerade detection. In Proceed-
[45] P. Parveen, J. Evans, B. Thuraisingham, K. W. Hamlen,           ings of the International Workshop Recent Advances in
     and L. Khan. Insider threat detection using stream min-         Intrusion Detection, RAID ’11, pages 181–200, 2011.
     ing and graph mining. In Proceedings of the IEEE
                                                                [55] Ravi S. Sandhu.     Role-based Access Control,
     International Conference on Privacy, Security, Risk and
                                                                     volume 46 of Advances in Computers. Elsevier,
     Trust, pages 1102–1110, 2011.
                                                                     1998.   URL: https://www.sciencedirect.com/
[46] Vern Paxson. Bro: a system for detecting network intrud-        science/article/pii/S0065245808602065,
     ers in real-time. Computer networks, 31(23-24):2435–            doi:10.1016/S0065-2458(08)60206-5.
     2463, 1999.

## Page 18

[56] Florian Schroff, Dmitry Kalenichenko, and James              [65] Fangfang Yuan, Yanmin Shang, Yanbing Liu, Yanan
     Philbin. Facenet: A unified embedding for face recog-             Cao, and Jianlong Tan. Data augmentation for insider
     nition and clustering. In Proceedings of the IEEE Con-            threat detection with GAN. In 32nd IEEE International
     ference on Computer Vision and Pattern Recognition                Conference on Tools with Artificial Intelligence (ICTAI),
     (CVPR), June 2015.                                                pages 632–638. IEEE, 2020.

[57] D. Sculley, Matthew Eric Otey, Michael Pohl, Bridget         [66] Shuhan Yuan, Panpan Zheng, Xintao Wu, and Qinghua
     Spitznagel, John Hainsworth, and Yunkai Zhou. Detect-             Li. Insider threat detection via hierarchical neural tem-
     ing adversarial advertisements in the wild. In Proceed-           poral point processes. In 2019 IEEE International Con-
     ings of the ACM International Conference on Knowl-                ference on Big Data, pages 1343–1350. IEEE, 2019.
     edge Discovery and Data Mining, SIGKDD ’11, pages
                                                                  [67] Jun Zengy, Xiang Wang, Jiahao Liu, Yinfang Chen,
     274–282, 2011.
                                                                       Zhenkai Liang, Tat-Seng Chua, and Zheng Leong Chua.
[58] Ted E Senator, Henry G Goldberg, Alex Memory,                     Shadewatcher: Recommendation-guided cyber threat
     William T Young, Brad Rees, Robert Pierce, Daniel                 analysis using system audit records. In 2022 IEEE Sym-
     Huang, Matthew Reardon, David A Bader, Edmond                     posium on Security and Privacy (SP), pages 489–506,
     Chow, et al. Detecting insider threats in a real corpo-           2022. doi:10.1109/SP46214.2022.9833669.
     rate database of computer usage activity. In Proceed-        [68] Chunrui Zhang, Shen Wang, Dechen Zhan, Tingyue Yu,
     ings of the 19th ACM SIGKDD international conference              Tiangang Wang, and Mingyong Yin. Detecting insider
     on Knowledge discovery and data mining, pages 1393–               threat from behavioral logs based on ensemble and self-
     1401, 2013.                                                       supervised learning. Security and Communication Net-
[59] Robin Sommer and Vern Paxson. Outside the closed                  works, 2021:1–11, 2021.
     world: On using machine learning for network intrusion
     detection. In Proceedings of the IEEE Symposium on           A    Proof of Theorem 1
     Security and Privacy, S&P ’10, pages 305–316, 2010.
                                                                  Proof. As A and C are assumed to be finite, the set of all
[60] Tao Stein, Erdong Chen, and Karan Mangla. Facebook           possible models, M , is Rna ×nc . Each model is parameterized
     immune system. In Proceedings of the ACM Workshop            by na nc real weights {wi, j }i∈A, j∈C . Any classifier f ∈ M is
     on Social Network Systems, SNS ’11, page 8, 2011.            of the form f (a, c) = wa,c .
[61] Christian Szegedy, Vincent Vanhoucke, Sergey Ioffe,             For generality, let α > 0 be some weight assigned to syn-
     Jonathon Shlens, and Zbigniew Wojna. Rethinking              thetic positive instances. The risk of a given classifier f ∈ M
     the inception architecture for computer vision, 2015.        is defined as:
     URL: https://arxiv.org/abs/1512.00567, arXiv:                 R( f ) =             P− (a, c)ℓ(− f (a, c)) + αP+ (a, c)ℓ( f (a, c))
     1512.00567.
                                                                                 ∑
                                                                              a∈A,c∈C

[62] Flavio Toffalini, Ivan Homoliak, Athul Harilal, Alexan-      where P− , P+ respectively denote the probabilities of observ-
     der Binder, and Martin Ochoa. Detection of masquer-          ing the pair as a negative and as a synthetic positive. By
     aders based on graph partitioning of file system access      definition, we have P− = P.
     events. In IEEE Security and Privacy Workshops (SPW),           For P+ , notice that in the simplified version of positive
     pages 217–227. IEEE, 2018.                                   sampling, the synthetic positive pairs are formed by randomly
                                                                  and independently drawing two natural action-context pairs
[63] Aaron Tuor, Samuel Kaplan, Brian Hutchinson, Nicole          (a, c) and (a′ , c′ ) from the distribution P, resulting in the
     Nichols, and Sean Robinson. Deep learning for unsuper-       positive instance (a, c′ ). Hence, the positive distribution is
     vised insider threat detection in structured cybersecurity   the product of the marginal action and context distributions
     data streams. In Proceedings of the AAAI Workshop            P+ (a, c) = P(a)P(c).
     on Artificial Intelligence for Cyber Security, AICS ’17,        Plugging in the model form, we get:
     2017.
                                                                      R( f ) =       ∑     P(a, c)ℓ(−wa,c ) + αP(a)P(c)ℓ(wa,c )
[64] Fangfang Yuan, Yanan Cao, Yanmin Shang, Yanbing                             a∈A,c∈C
     Liu, Jianlong Tan, and Binxing Fang. Insider threat
                                                                  Because of the simplicity of the model form, finding the model
     detection with deep neural network. In Yong Shi, Hao-
                                                                  weights that minimize the risk is a separable optimization
     huan Fu, Yingjie Tian, Valeria V. Krzhizhanovskaya,
                                                                  problem, by action-context pair. For a given pair (a, c), an
     Michael Harold Lees, Jack Dongarra, and Peter M. A.
                                                                  optimal weight w∗a,c minimizes:
     Sloot, editors, Computational Science – ICCS 2018,
     pages 43–54. Springer International Publishing, 2018.                       x 7→ P(a, c)ℓ(−x) + αP(a)P(c)ℓ(x)

## Page 19

Moreover, by convexity of the objective function, there exists          A final factor that influences our loss function design is the
a unique such weight, and the derivative of the above is such        underlying data imbalance, with potentially orders of magni-
that:                                                                tude more synthetic positives than natural instances. Pairwise
                                                                     ranking loss functions behave well in such scenarios as they
         −P(a, c)ℓ′ (−w∗a,c ) + αP(a)P(c)ℓ′ (w∗a,c ) = 0             are, by definition, insensitive to such imbalance.
                                                                        Taking into account the above requirements, we use the
Rearranging the terms, we get:
                                                                     following pairwise loss function:
                    αℓ′ (w∗a,c )   P(a, c)                                                                                !!ω ! ω1
                                 =                                                                              +     −
                    ℓ′ (−w∗a,c ) P(a)P(c)                                              1 N      1 P     y j − yi
                                                                           L (B) =       ∑        ∑ ℓ h+ s
                                                                                       N i=1    P j=1
Finally, notice that the function
                                 αℓ′ (x)                             Where B = ({y−      N       + P
                                                                                      i }i=1 , {y j } j=1 ) are the N negative and P posi-
                          x 7→                                       tive scores in a training minibatch and ℓ is a smooth pointwise
                                 ℓ′ (−x)
                                                                     loss function as in Theorem 1. The parameter ω ∈ R+ con-
is a ratio of negative strictly increasing and negative strictly     trols the emphasis on high scoring negatives, and s ∈ R+ and
decreasing functions, making this a positive strictly decreas-       h ∈ R+ are soft and hard margin parameters. We use the
ing function. Therefore, letting f ∗ be the classifier which         following Huber-like [30] expression for ℓ,
minimizes the risk, we have that for any two pairs (a, c) and
(a′ , c′ ):
                                                                                              
                                                                                                        1
                                                                                              −t − 2 if t < −1
                                                                                              
                                                                                                 1  2
                                            αℓ′ (w∗a′ ,c′ )                          ℓ(t) = 2 t              if t ∈ [−1; 0]
     P(a, c)   P(a′ , c′ )   αℓ′ (w∗a,c )
                           ⇔
                                                                                              
             >                            >                                                   
                                                                                                 0           if t > 0
    P(a)P(c) P(a′ )P(c′ )    ℓ′ (−w∗a,c ) ℓ′ (−w∗a′ ,c′ )
                                 ⇔ w∗a,c < w∗a′ ,c′                     When ω = 1, Theorem 2 in [19] shows that the loss is
                                                                     consistent with AUC minimization given our conditions on
                                 ⇔ f ∗ (a, c) < f ∗ (a′ , c′ )
                                                                     ℓ. In practice, we set ω using hyper parameter tuning, as per
                                                                     Appendix F.


B    Choice of Loss Function                                         C    Shortcut Learning

Having reduced the previously unsupervised problem into a            Shortcut learning is a form of overfitting to our contrastive
supervised learning task, we turn our attention to the choice        learning objective. It happens when the model learns to distin-
of loss function. While the task of scoring pairs of actions and     guish the natural pairs from synthetic pairs using information
contexts according to their affinity is drawn from contrastive       that is ultimately irrelevant to the security domain.
learning [11], this application domain has specific issues to           In Appendix D, we demonstrate a pathological featuriza-
consider when designing an appropriate loss function.                tion and model that by exploits the fact that the action and
   We expect a small amount of label noise. Although Theo-           context principal are not equal for synthetic positive pairs. It
rem 1 applies asymptotically, in practice, our training data is      can perfectly identify whether a given pair is natural or syn-
finite and our models do not have infinite capacity. The pres-       thetic, but does not achieve the end goal of detecting malicious
ence of labeling noise can, at best, delay training convergence      activity.
and, at worst, introduce model bias [13]. Therefore, we avoid           Rich featurization schemes increase the risk of inadvertent
loss functions that place excessive emphasis on high-scoring         shortcuts. For instance, consider the action space of HTTP
negatives or low scoring positives. We prefer loss functions         requests on internal websites, featurized with a bag-of-words
with a bounded gradient, ruling out the soft-nearest neighbors       scheme on the requests’ parameter values and header data.
loss [17, 53] and the original contrastive loss [11]. Ideally, the   It is extremely likely that these tokens contain some high-
loss function’s emphasis on high scoring negatives would be          entropy, principal-identifying information that is irrelevant
parameterized. Label noise also restricts the applicability of       for behavioral analysis, for instance user-agent strings, au-
hard instance mining [51].                                           thentication cookies, HTTP query parameters that directly
   Our goal is to identify the most anomalous action-context         identify the principal.
pair overall, without a priori fixing the action or the context.        Shortcut features are not restricted to those that identify the
Therefore, scores must be commensurable among all con-               principal. Shared temporal information between actions and
text and action pairs, ruling out anchor-based loss functions        contexts can also result in shortcut learning. For instance, if
like the triplet loss [56], as such loss functions may result in     the action featurization contains the time of the event, and the
anchor-dependent score scales.                                       context featurization contains the time at which the context

## Page 20

was computed, and provided context extraction is frequent
enough, then positive sampling will focus the model on match-
ing the action and context timestamps.
   We take care to ensure that undesirable feature shortcuts
between actions and contexts are not present. In Appendix E,
we discuss an evaluation method that detect some instances
                                                                          Fig. 10: Validation setup for tuning model architecture and hyperpa-
of shortcut learning.
                                                                          rameters. To properly assess model generalization performance in
                                                                          the presence of temporal distribution shift and of entities unseen at
D    Shortcut Learning Example                                            training time, we separate the training and testing sets in both time
                                                                          and “space” dimensions.
Unfortunately, we demonstrate that it is possible to achieve
perfect separation with positive sampling, but not achieve the
end goal of detecting malicious activity. Consider the follow-
                                                                          E    Spatial-Temporal Splitting
ing pathological model, fs and featurization: Both actions and            In our experience, spatially and temporally splitting the train-
contexts are directly and exclusively featurized by the token             ing and validation sets is effective for revealing when a model
of their principal, so that the labeled data set is:                      has shortcut learning issues, as described in Section C.
               D̃shortcut ={(p(ai ), p(ci ), −1)}i                           Our validation set is constructed to be disjoint from the
                                                                          training set as follows: Temporally, the last event of training
                          ∪{(p(ai ), p(c j ), +1)}i, j
                                                                          precedes the first event of testing set. Spatially, we randomly
where p(x) denotes the username token of the principal asso-              hold out 50% of the entities from the training set. This is
ciated with the action or context argument x.                             achieved by dropping all events pertaining to either to held-
   Let Users be the set of distinct principal tokens {pi |0 ≤             out principal or to a held-out resource, using a deterministic
i < n} and let d ≥ 2 be the number of embedding dimensions.               pseudo random selection function applied to their identifier
The model consists of a non-negative embedding matrix w ∈                 string. Usernames that were spatially held out are not present
RM×d                                                                      in the histories nor implicit social networks of actions and
  + , where M >> |Users|. f s hashes the principal token
feature to select a row of w to represent the context and also            contexts in the training set. For the validation set, we only
for the action. It outputs their cosine distance, dcos . Let h be a       consider events where the user or the accessed resource was
fixed pseudo-random function that maps principal tokens to                held-out from the training set. These “new” users and re-
[0; M − 1]. The complete model is thus:                                   sources are featurized by the usernames that were not held
                                                                          out of the training set. Figure 10 summarizes the approach.
                f (a, c) = dcos (wh(p(a)) , wh(p(c))) )

  Even before any learning takes place, this model is already             F    Hyper Parameter Optimization
almost perfect from the standpoint of positive sampling. Pro-
                                                                          We make extensive use of Vizier [25] to select the various
vided any reasonable random initialization scheme for w,
                                                                          hyper-parameters present across our system. Vizier selects
  1. any natural pair (a, c) is such that f (a, c) = 0, because           hyper parameters for f to maximize the AUC on a spatially
     both the action and context map to the same principal                and temporally split validation set.
     token, same embedding index and therefore same em-                      After f is selected, a separate Vizier study selects hyper-
     bedding, and                                                         parameters for common event filtering and the aggregator, g.
                                                                          It is tasked with retrieving a set of 100 synthetic ‘attackers’.
  2. any synthetic positive pair (a′ , c′ ) is such that f (a′ , c′ ) >   We sample a random principal, and for each action type, 0 to
     0 with probability 1 − M1 . This is because synthetic posi-          33 of their actions. Those actions are interspersed amongst
     tives are by definition such that p(a′ ) ̸= p(c′ ), therefore        those of another random principal, which we call the synthetic
     the principal tokens map to different indexes with the               ‘attacker’. Vizier optimizes the mean inverse log rank of syn-
     above hash collision probability. The specific expected              thetic attackers. For computational efficiency, we set m, the
     distance depends on the initialization scheme but in-                number of principles required to filter an event, to 1 and have
     creases with d.                                                      Vizier choose a minimum score threshold for each action type.
   While f almost perfectly separates natural from synthetic              Only actions from events with a higher score are presented to
action-context pairs, it is also evident that f does not pro-             the aggregator, g.
vide any information on whether a given document access is
anomalous for a user. It uniformly scores 0 any actual access.
In this scenario, we say that positive sampling is misaligned
with the security application domain.
