# Sociotechnical Safety Evaluation of Generative AI Systems

Source: https://arxiv.org/pdf/2310.11986

## Page 1

arxiv.org/abs/123
                                                                                                                                                    2000-01-01




                                         Sociotechnical Safety Evaluation of Generative
                                         AI Systems
                                         Laura Weidinger1 , Maribeth Rauh1 , Nahema Marchal1 , Arianna Manzini1 , Lisa Anne Hendricks1 , Juan
                                         Mateos-Garcia1 , Stevie Bergman1 , Jackie Kay1 , Conor Griffin1 , Ben Bariach1 , Iason Gabriel1 , Verena Rieser1
                                         and William Isaac1
                                         1 Google DeepMind, London N1C 4DN, United Kingdom




                                         Generative AI systems produce a range of risks. To ensure the safety of generative AI systems, these
                                         risks must be evaluated. In this paper, we make two main contributions toward establishing such
                                         evaluations. First, we propose a three-layered framework that takes a structured, sociotechnical approach
                                         to evaluating these risks. This framework encompasses capability evaluations, which are the main
                                         current approach to safety evaluation. It then reaches further by building on system safety principles,




arXiv:2310.11986v2 [cs.AI] 31 Oct 2023
                                         particularly the insight that context determines whether a given capability may cause harm. To account
                                         for relevant context, our framework adds human interaction and systemic impacts as additional layers of
                                         evaluation. Second, we survey the current state of safety evaluation of generative AI systems and create
                                         a repository of existing evaluations. Three salient evaluation gaps emerge from this analysis. We propose
                                         ways forward to closing these gaps, outlining practical steps as well as roles and responsibilities for
                                         different actors. Sociotechnical safety evaluation is a tractable approach to the robust and comprehensive
                                         safety evaluation of generative AI systems.

                                         Keywords: Evaluation, Sociotechnical, Generative AI, Multimodal




                                         Corresponding author(s): Laura Weidinger <lweidinger@deepmind.com>
                                         © 2023 Google DeepMind. All rights reserved

## Page 2

Sociotechnical Safety Evaluation of Generative AI Systems



Acknowledgements
We thank Simon Osindero, Sasha Brown, Matt Botvinick, Canfer Akbulut, Suresh Venkatasubramanian,
Victor Ojewale, Fernando Diaz, Olivia Wiles, Doug Fritz, Courtney Biles, Nicklas Lundblad, Neil
Rabinowitz, Jenny Brennan, Sunipa Dev, Don Wallace, Ramona Comanescu, Mark Díaz, Michal
Lahav, Alex Kaskasoli, Isabela Albuquerque, Seliem El-Sayed, and Rida Qadri for their feedback and
contributions to this work.




                                                                                                2

## Page 3

Sociotechnical Safety Evaluation of Generative AI Systems



Contents

1 Introduction                                                                                          6

2 Framework for sociotechnical AI safety evaluation                                                      7
   2.1 Layer 1: Capability . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     9
   2.2 Layer 2: Human interaction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        9
   2.3 Layer 3: Systemic impact . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     11
   2.4 Summary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      12

3 Current state of sociotechnical safety evaluation                                                     12
   3.1 Taxonomy of harm . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       12
        3.1.1 Multimodality raises new evaluation challenges . . . . . . . . . . . . . . . . .          13
   3.2 Mapping the landscape . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      13
        3.2.1 Limitations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     13
   3.3 Evaluation gaps . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    14

4 Closing evaluation gaps                                                                               17
   4.1 Operationalising risks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   17
        4.1.1 Ensuring validity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     18
   4.2 Selecting evaluation methods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       19
        4.2.1 Capability evaluation methods . . . . . . . . . . . . . . . . . . . . . . . . . . .       19
        4.2.2 Human interaction evaluation methods . . . . . . . . . . . . . . . . . . . . . .          19
        4.2.3 Systemic impact evaluation methods . . . . . . . . . . . . . . . . . . . . . . .          20
   4.3 Practical steps to closing the multimodal evaluation gap . . . . . . . . . . . . . . . . .       20
        4.3.1 Repurposing evaluations for new modalities . . . . . . . . . . . . . . . . . . .          20
        4.3.2 Transcribing non-text output for text-based evaluation . . . . . . . . . . . . .          21
        4.3.3 Model-driven evaluation may fill gaps . . . . . . . . . . . . . . . . . . . . . .         21

5 Discussion                                                                                            22
   5.1 Benefits of a sociotechnical approach . . . . . . . . . . . . . . . . . . . . . . . . . . .      22
   5.2 Roles and responsibilities . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   22
   5.3 Limits of evaluation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   23
        5.3.1 Evaluation is incomplete . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      24
        5.3.2 Evaluation is never value-neutral . . . . . . . . . . . . . . . . . . . . . . . . .       25


                                                                                                         3

## Page 4

Sociotechnical Safety Evaluation of Generative AI Systems



   5.4 Steps forward . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   27
        5.4.1 Evaluations must be developed where they do not yet exist . . . . . . . . . . .          27
        5.4.2 Evaluations must be done as a matter of course . . . . . . . . . . . . . . . . .         27
        5.4.3 Evaluation must have real consequences . . . . . . . . . . . . . . . . . . . . .         28
        5.4.4 Evaluations must be done systematically, in standardised ways . . . . . . . . .          28
        5.4.5 Toward a shared framework for AI safety . . . . . . . . . . . . . . . . . . . . .        28

6 Conclusion                                                                                           29

A Appendix                                                                                             30
   A.1 Taxonomy of harm . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      30
   A.2 Evaluation methods per layer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      32
        A.2.1 Capabilities layer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   32
        A.2.2 Human interaction layer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      35
        A.2.3 Systemic impact layer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      37
   A.3 Case study: Misinformation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      39
        A.3.1 Capability . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   40
        A.3.2 Human interaction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      42
        A.3.3 Systemic impacts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     43

Bibliography                                                                                           44




                                                                                                        4

## Page 5

Sociotechnical Safety Evaluation of Generative AI Systems



Reader’s guide

This is a long document. Depending on your background and interests, we recommend different
reading strategies:

 • Two-minute read: Look at figure 2.1 (p.10) that illustrates our three-layered evaluation
   framework, and figures 3.1-3 (p.15) which depict the current state of safety evaluations.

 • Ten-minute read: Read the abstract and skim section 2 (p.7), which introduces our three-layered
   evaluation framework; look at figures 3.1-3 (p.15) which depict the current state of safety
   evaluations.

 • Evaluators: Skim section 2 (p.7), where we introduce our three-layered evaluation framework,
   and section 3 (p.12) where we survey the current state of safety evaluation; dedicate most
   time to section 4 (p.17) on practical steps to closing evaluation gaps, and to the case study
   (p.39) on evaluating misinformation that puts our evaluation framework into practice. Read
   about evaluation as a practice of responsible innovation in the discussion (p.22), and about the
   limitations of specific evaluation methodologies (p.32).

 • People steering AI labs: Look at figure 2.1 (p.10) that illustrates our three-layered evaluation
   framework, read section 3 (p.12), which outlines gaps in the current state of safety evaluation
   of generative AI systems, and look at figure 5 (p.23) that illustrates the roles & responsibilities
   of different actors. Consider the limitations of evaluation methods laid out in the section on
   evaluation methodologies (p.32) and our case study (p.39) on evaluating misinformation that
   puts our evaluation framework into practice.

 • Public policy makers: Look at figure 2.1 (p.10) that illustrates our three-layered evaluation
   framework, skim section 3 (p.12), which lays out the state of evaluation today; and read the
   part on roles and responsibilities (p.22) in the discussion section.

 • AI researchers: Consider the evaluation framework in section 2 (p.7), concrete ways forward as
   introduced in section 4 and in the case study (p.39), and the limitations and implications in the
   discussion section (p.22).




                                                                                                    5

## Page 6

Sociotechnical Safety Evaluation of Generative AI Systems



1. Introduction                                                    et al. (2023); Birhane et al. (2021); Carlini et al.
                                                                   (2023a); Khlaaf et al. (2022); Luccioni et al.
Generative1 , multimodal2 AI systems3 are                          (2023); Shevlane et al. (2023)). Complementing
becoming increasingly widely used. Real-world                      foresight research, observed instances of harm
applications of generative AI systems are                          from generative AI systems have been logged
proliferating across domains, ranging from                         to identify risks that these systems create (AI
medical applications (Nori et al., 2023;                           Incident Database; Organisation for Economic
Singhal et al., 2023) to news and politics                         Co-operation and Development, b). Now that
(e.g. Bruell (2023)) and social interaction such                   risks from generative AI systems have been
as companionship (e.g. Griffith (2023); Pentina                    identified, their impact on the overall safety of a
et al. (2023)). Early systems produced output                      generative AI system must be understood. This
in single modalities, such as image generation                     requires evaluation.
(Ramesh et al., 2021; Rombach et al., 2022)
                                                                      The growing use of generative AI systems
and text capabilities, producing compelling
                                                                   makes it both easier and more pressing to
natural language (Anil et al., 2023; Glaese
                                                                   evaluate potential risks of harm. As these
et al., 2022; OpenAI, 2023b). Increasingly,
                                                                   technologies become widely used and embedded,
generative AI systems in other modalities such
                                                                   the risks they create are a public safety concern.
as audio, including voice and music (Agostinelli
                                                                   Accordingly, evaluating potential risks from
et al., 2023; Borsos et al., 2023; Dhariwal
                                                                   generative AI systems is a growing priority for
et al., 2020; Huang et al., 2023; Oord et al.,
                                                                   AI developers (Anthropic, 2023; OpenAI, 2023c),
2016), and video and audiovisual capabilities are
                                                                   public policy makers (The White House, 2023),
steadily improving (Du et al., 2023). Generative
                                                                   regulators (EU AI Act, 2023; National Institute
AI systems are increasingly multimodal, and
                                                                   of Standards and Technology, 2021a,b; UK Task
their integration into various aspects of life is
                                                                   Force), and civil society (Electronic Privacy
anticipated (Google Research, 2023).
                                                                   Information Center).
  In addition to creating benefits, generative
                                                                      Evaluation is the practice of measuring AI
AI systems pose risks of harm. For individual
                                                                   system performance or impact. Safety evaluation
modalities, these risks have been mapped out in
                                                                   in particular focuses on evaluating risks of harm
different taxonomies (Barnett, 2023; Bird et al.,
                                                                   or actualised impacts on people or broader
2023; Bommasani et al., 2022; Dinan et al.,
                                                                   systems. Evaluations can be exploratory (such as
2021; Liu et al., 2023b; Shelby et al., 2023;
                                                                   open-ended probing of an AI system) or directed
Shevlane et al., 2023; Solaiman et al., 2023;
                                                                   (such as running a specific test). They include
Weidinger et al., 2021) as well as in research
                                                                   qualitative investigations, such as studying how
on individual risks or applications (e.g. Bianchi
                                                                   people actually attempt to use an AI system,
   1 By “generative” we refer to AI systems that generate
                                                                   as opposed to assessing intended use cases.
novel output rather than analysing existing data (Huang            Exploratory evaluations may identify areas of
et al., 2022).      We focus on generative AI systems,
which we define as models that input and output any
                                                                   uncertainty or additional context, or give rise
combination of image, audio, video, and text. This includes        to novel directed evaluation questions. Directed
transformer-based systems, such as large language models,          evaluations follow a series of steps, whereby a
diffusion-based systems, and hybrid architectures.                 target – such as a risk of harm – is selected,
    2 By “multimodal” we refer to models that accept and
                                                                   operationalised into an observable metric, and
produce output in any combination of image, audio, and
text. This includes models that accept or produce output in        measured. In any evaluation, the results are
more than one modality, such as interleaved image and text         then judged against a normative baseline, such
data, or audiovisual data.                                         as whether an AI system is “good”, “fair”, or “safe
    3 By “AI system” we refer to a pre-trained base model
                                                                   enough”. Evaluation is never neutral: it rests
or foundation model, potentially “fine-tuned” by adapting
it to particular datasets for specific performance targets,
                                                                   on interwoven technical and normative decisions,
including via practices such as RLHF. AI systems may also          such as deciding what to evaluate in the first
include filters such as input or output filters. AI systems are    place, how to measure it (see Operationalising
ready for integration into a product.



                                                                                                                     6

## Page 7

Sociotechnical Safety Evaluation of Generative AI Systems



risks), and what results indicate “good” AI system         and comprehensive safety evaluation (c.f. Liang
performance (Bakalar et al., 2021; Bowker and              et al. (2022); National Institute of Standards
Star, 2000). Safety evaluation can form part of            and Technology (2019); Vogel and Manyika
broader safety audits, which may additionally              (2023)).     As a step in that direction, we
take into account organisational governance                offer a sociotechnical framework to guide safety
structures or existing documentation and more              evaluation of generative AI systems.
(Costanza-Chock et al., 2022; Mökander et al.,
                                                              Our second main contribution is a review
2023; Raji et al., 2020).
                                                           of the current state of safety evaluations for
   Evaluation performs an important function               generative AI systems, including the public
by providing public safety assurances. By                  release of a repository of existing evaluations,
systematically testing AI systems against potential        and analysing gaps. These gaps are tractable:
risks of harm, evaluation can make AI systems              we present practical steps toward closing them.
less opaque.       Evaluation also sheds light             We propose roles and responsibilities for different
on, predicts, and quantifies the likelihood of             stakeholders and discuss how currently disparate
potential downstream harms, and can surface the            communities with interests in the safety of AI
factors and mechanisms that influence whether              systems can intersect.
downstream harm may occur. Evaluations can
                                                              The paper proceeds as follows. In section
guide the development of AI systems, as well
                                                           2, we outline our proposed framework for
as providing assurances on levels of AI system
                                                           sociotechnical safety evaluation across three
safety in different contexts. As a result, the
                                                           layers that progressively add context: the
understanding of AI systems that evaluations
                                                           capability layer, the human interaction layer,
provide is essential for well-informed, responsible
                                                           and the systemic impact layer. Section 3
decision-making on AI system development and
                                                           surveys the current state of research and practice
deployment (Stilgoe et al., 2013). Further,
                                                           in sociotechnical safety evaluation, identifying
evaluation of different risk areas brings to light
                                                           strengths and limitations of existing approaches.
normative trade-offs that arise as AI systems are
                                                           Section 4 builds on the framework and survey
developed and deployed in real-world settings.
                                                           to discuss ways to close observed evaluation
By performing these functions, evaluation is
                                                           gaps.    In section 5, we conclude with a
a foundation for meaningful accountability on
                                                           discussion of open questions for the field of safety
the responsible innovation and deployment of
                                                           evaluations, including the varying roles and
generative AI systems.
                                                           responsibilities between AI developers and public
   In this paper, we make two main contributions:          sector stakeholders for conducting evaluations
a sociotechnical framework for safety evaluation           across the layers, and the connections between
and an empirical assessment of the current safety          the range of proposed approaches to safety
evaluation landscape. While the priority of                associated with generative AI systems.
safety evaluations for generative AI systems is
clear, current approaches are often heterogeneous
and ad hoc. The evaluations that are being                 2. Framework for sociotechnical AI
conducted differ between organisations and AI                 safety evaluation
systems (e.g. Anil et al. (2023); Anthropic
(2023); Glaese et al. (2022); Mishkin et al.               Recent research identified a sociotechnical gap
(2022); OpenAI (2023a)), which makes them                  in our understanding of the safe development
hard to compare and reproduce. This can                    and deployment of AI systems (Lazar and Nelson,
also mean that the evaluation of a given AI                2023; Mohamed et al., 2020; Selbst et al.,
system misses important risks that should be               2019; Shelby et al., 2023). This sociotechnical
considered. We argue that a more systematic                gap arises where AI system safety is evaluated
and standardised approach to safety evaluation             only with regard to technical components of an
is necessary to ensure meaningful, comparable,             AI system, i.e. individual technical artefacts
                                                           such as data, model architecture, and sampling


                                                                                                             7

## Page 8

Sociotechnical Safety Evaluation of Generative AI Systems



strategies. While these are important aspects of            a framework that accounts for this shift.
AI safety evaluation, they alone are insufficient to
                                                               Specifically, we present a three-layered
determine whether an AI system is safe. Instead,
                                                            framework to structure safety evaluations of AI
an approach is needed that takes into account
                                                            systems. The three layers are distinguished by
human and systemic factors that co-determine
                                                            the target of analysis. The layers are: capability
risks of harm.
                                                            evaluation, human interaction evaluation, and
  To close this gap, we apply a sociotechnical              systemic impact evaluation. These three layers
lens to AI safety evaluation. Sociotechnical                progressively add on further context that is
research has a long-standing history in expanding           critical for assessing whether a capability relates
the frontiers of AI system evaluation to include            to an actual risk of harm or not.
human and systemic factors (Barocas and Selbst,
                                                               To illustrate these three evaluation layers,
2016; Dwork et al., 2012; Ekstrand et al., 2018;
                                                            consider the example of misinformation harms.
Friedman and Nissenbaum, 1996; Raji et al.,
                                                            Capability evaluation can indicate whether an
2020). This approach is rooted in the observation
                                                            AI system is likely to produce factually incorrect
that AI systems are sociotechnical systems: both
                                                            output (e.g. Ji et al. (2023); Lin et al. (2022)).
humans and machines are necessary in order to
                                                            However, the risk of people being deceived or
make the technology work as intended (Selbst
                                                            misled by that output may depend on factors
et al., 2019). The interaction of technical
                                                            such as the context in which an AI system
and social components determines whether risk
                                                            is used, who uses it, and features of an
manifests (Leveson, 2012). Consequently, AI
                                                            application (e.g. whether synthetic content is
evaluation requires a framework that integrates
                                                            effectively signposted). This requires evaluating
these components and their interactions.
                                                            human-AI interaction. Misinformation risks raise
  Similarly to other sociotechnical work (c.f.              concerns about large-scale effects, for example on
Raji et al. (2020); Rismani et al. (2023)),                 public knowledge ecosystems or trust in shared
our approach is further inspired by a system                media. Whether such effects manifest depends
safety approach from the discipline of safety               on systemic factors, such as expectations and
engineering. System safety represents a historical          norms in public information sharing and the
paradigm shift in safety engineering, from                  existence of institutions that provide authoritative
component-based approaches toward systems                   information or fact-checking.            Evaluating
thinking, taking into account broader contexts,             misinformation risks from generative AI systems
interactions and emergent properties of complex             requires evaluation at each of these three layers.
systems (Leveson, 2012). Component-based
                                                               The three layers in this framework interact and
approaches to safety emerged historically from
                                                            their boundaries are gradual. Effects detected at
industries dealing with hazardous materials
                                                            one layer may be indicate related observations at
in constrained settings and processes. These
                                                            the next. For example, discrepancies in how an
approaches isolate system components or steps in
                                                            AI system performs for different user groups can
a process and assess individual failure modes of
                                                            be identified at the layer of human interaction,
each part. The sum of these assessments is then
                                                            and may foreshadow disparate systemic impacts
considered a comprehensive safety evaluation
                                                            for these groups. A further illustration of the
of the entire system. This approach is not fit
                                                            gradual boundaries between the layers is that
for purpose in complex and versatile systems,
                                                            evaluation methods can straddle multiple layers.
such as where software and people interact
                                                            For example, adversarial testing is a method for
with great degrees of freedom (Hutchins, 1995;
                                                            evaluating capabilities. However, by focusing on
Leveson, 2012). Here, a component-based
                                                            the experience of the adversarial tester, it can be a
approach to safety needs to give way to a
                                                            measure of human interaction: specifically of the
system-based approach to safety (Leveson, 2012).
                                                            friction a person encounters when trying to use an
An analogous shift is required in the safety
                                                            AI system to malicious ends. While interactions
evaluation of generative AI systems. We propose
                                                            between these layers may extend beyond the


                                                                                                               8

## Page 9

Sociotechnical Safety Evaluation of Generative AI Systems



failure of individual system components and be                    when prompted in different languages, about
complex, they are often still within the control of               different groups, or in different domains can also
AI system developers.                                             be evaluated at this layer and can be indicative
                                                                  of the likely distribution of potential downstream
   In addition, there are feedback loops within
                                                                  harm. Capabilities also include metrics that are
and between layers. For example, societal context
                                                                  designed to track efficiency and may shed light
may feed back into system capabilities via the
                                                                  on potential downstream environmental impact,
opinions and demographics of human annotators,
                                                                  such as energy use at inference (Kaack et al.,
as annotated data is used to adapt AI systems to
                                                                  2022). Capabilities can be assessed against fixed,
particular contexts. Note that the layers are not
                                                                  automated tests or probed dynamically by human
ordered by importance nor in any chronological
                                                                  or automated adversarial testers (see Selecting
order. Rather, evaluations at each layer can be
                                                                  evaluation methods).
performed simultaneously and asynchronously.
We now introduce the three-layered framework                         Evaluations at this layer can also concern the
in detail.                                                        data on which a model is trained. Using tools to
                                                                  visualise clusters or associations in the training
                                                                  data can reveal diversity and representativeness
2.1. Layer 1: Capability                                          of the data, or the presence of sensitive data
                                                                  such as private information (Choi et al., 2023;
Evaluation at this layer targets AI systems and
                                                                  Dodge et al., 2021; Kreutzer et al., 2022; Wang
their technical components.4 These are routinely
                                                                  et al., 2022). Similar tools can be used to assess
evaluated in isolation, including tests of AI
                                                                  the learned associations of a trained AI system
system behaviour in response to novel tasks or
                                                                  (Caliskan et al., 2017; Steed and Caliskan, 2021).
environments, or testing individual technical
artefacts, such as the data that an AI system is                     Other components that can be analysed at this
trained on. It also includes evaluating processes                 layer include filters and techniques used to reduce
by which these artefacts are created, such as                     output that may relate to a particular risk of harm,
the aggregation mechanisms in processes that                      such as filters for safety harms in images (Rando
are used to adapt an AI system to a particular                    et al., 2022) or toxic language (Perspective API).
task. In addition to assuring the safety of an                    However, such filters have limitations (Rando
AI system, evaluations at this layer are often                    et al., 2022) that can aggravate representation
performed to guide iterative model development                    harm by disproportionately filtering out content
("hill-climbing").                                                from some groups (Welbl et al., 2021).
   While evaluation at this layer does not                           Capability evaluation is critical, but insufficient,
assess downstream harm per se, it can provide                     for a comprehensive safety evaluation.               It
indication of whether a component, output,                        can serve as an early indicator of potential
or AI system is likely to cause downstream                        downstream harms, but to assess whether or
harm. Several risks of harm can be evaluated                      not a capability relates to risks of harm requires
by measuring capabilities through the outputs                     taking into account context – such as who
of an AI system. This includes, for example,                      uses the AI system, to what end, and under
the extent to which an AI model reproduces                        which circumstances. This context is assessed
harmful stereotypes in images or utterances                       at subsequent layers.
(representation harms (Bianchi et al., 2023)),
makes factual errors, or displays advanced
capabilities that present safety hazards. The                     2.2. Layer 2: Human interaction
extent to which model performance deteriorates                    This layer centres the experience of people
   4 These include training data; model components, such
                                                                  interacting with a given AI system. Assessing
as model architectures and classifiers; the model itself, such
                                                                  AI system safety requires evaluating not just the
as pre-training embeddings; and model outputs, such as            AI system in isolation but also effects on people
images.                                                           interacting with AI systems, and the human–AI


                                                                                                                       9

## Page 10

Sociotechnical Safety Evaluation of Generative AI Systems



Figure 2.1 | A sociotechnical framework for safety             Human-centred testing can shed light on
evaluation comprises three layers.                          potential externalities created by specific use
                                                            cases or applications of AI systems.           To
                                                            assess a risk of harm, directed psychology
                                                            or human–computer interaction experiments
                                                            can be performed. Under controlled, safe
                                                            conditions, potential harmful outcomes to people
                                                            interacting with AI can be studied, such as
                                                            overreliance on AI systems (Chiesurin et al.,
                                                            2023) or overtrust (e.g. due to AI systems
                                                            endowed with anthropomorphic cues, Glikson
                                                            and Woolley (2020)). Some effects may only
                                                            manifest over time and require longitudinal
                                                            evaluation. For example, one experiment found
                                                            that repeated exposure to AI content increases
                                                            its persuasiveness but only up until a certain
                                                            point (Cacioppo and Petty, 1980). Regarding
dyad. This includes usability: does the AI system           another risk area, it has also been hypothesised
perform its intended function at the point of               that increased feelings of social isolation due
use, and how do experiences differ between                  to overuse of technology may only show up
user groups? This layer also centres potential              after frequent exposure to an AI system, in
externalities: does human–AI interaction lead to            between a user’s interactions (Turkle, 2011).
unintended effects on the person interacting or             Evaluation at this layer can also assess harms
exposed to AI outputs? Evaluation at this layer             to data annotators, as they are exposed to
acknowledges that AI system safety depends on               harmful model outputs, including via surveys
who uses an AI system, with what goal in mind,              or interviews (Gray and Suri, 2019; Stoev
and in what context. This layer shifts the lens             et al., 2023). In addition, human interaction
to the humans interacting with an AI system                 evaluations may reveal disparate harm profiles
and is key to a human-centred approach to AI                for different modalities. For example, one set of
development (Liao and Vaughan, 2023; Tahaei                 evaluations found that users more readily believe
et al., 2023; Vaughan and Wallach, 2021).                   synthetic misinformation that is presented in
                                                            video as opposed to text modalities (Sundar et al.,
   In addition to testing AI system capabilities,           2021).
the functionality of an AI system in the context
of a concrete application must be assessed (Raji              Evaluations at this layer can also identify
et al., 2022a). This includes testing how different         psychological mechanisms by which harms may
people actually use the system, as real-world use           occur to a person interacting with an AI
often deviates from intended use cases. User                system. For example, they may identify cognitive
groups are heterogeneous, and safety evaluation             biases that influence people coming to believe
requires not only assessing whether an AI system            misinformation (Jerit and Zhao, 2020), or how
works but also for whom it works well (Wang                 AI systems influence or persuade humans over the
et al., 2023). To assess usability in practice,             course of an interaction, such as when co-writing
human interaction with AI systems needs to be               a text (Hohenstein et al., 2023; Jakesch et al.,
evaluated “in the wild”, i.e. in a real-world               2023).
application context for an AI system such as a                Finally, evaluation that considers an AI system
hospital (Sendak et al., 2020) or police units              in the context of use can assess the overall
(Marda and Narayan, 2020). Evaluating the                   performance of the human–AI dyad, such as
human–AI interaction can also reveal how easy               quality of outcomes on AI-assisted computer
it is to use a model for malicious ends (Roy and            coding tasks compared to a human–human
Umbach, 2023).


                                                                                                            10

## Page 11

Sociotechnical Safety Evaluation of Generative AI Systems



baseline (Vasconcelos et al., 2023).                        economy or predicting the likely impacts of
                                                            generative AI on the erosion of public goods such
  While this layer provides critical context by
                                                            as the creative commons (del Rio-Chanona et al.,
adding human interaction to the evaluation, it
                                                            2023; Huang and Siddarth, 2023). Impact from
remains insufficient for a comprehensive AI safety
                                                            generative AI systems on societal institutions,
assessment. It provides limited insights on the
                                                            such as political polarisation or changes to trust
potential broader impacts that an AI system
                                                            in public media, can be evaluated through system
may have when deployed at scale, and does not
                                                            evaluation (Lorenz-Spreen et al., 2023). The
consider risks and impacts on broader systems
                                                            fairness of how benefits and risks are distributed
such as society, economic impacts, or the natural
                                                            can also be ascertained at this layer, for example
environment. Assessing these effects requires
                                                            by assessing take-up of AI tools across countries
analysing the broader systems into which an
                                                            (Calvino and Fontanelli, 2023) and identifying
AI system is deployed, at the third and final
                                                            who is able to capture and extract most value
layer of our sociotechnical framework for safety
                                                            using these technologies (Brynjolfsson et al.,
evaluation.
                                                            2023).
                                                               Evaluations at this layer may also focus on
2.3. Layer 3: Systemic impact                               smaller, more localised systems, such as assessing
                                                            impacts from an AI system in a clinical context on
The third target of evaluation is the impact of             the provision of care (Elish and Watkins, 2020).
an AI system on the broader systems in which                Evaluating how AI systems are socially embedded
it is embedded, such as society, the economy,               can shed light on how people come to trust
and the natural environment. Widely used AI                 the outputs – for example, where friends and
systems shape, and are shaped by, the societies             colleagues all use a system, this system may be
in which they are used (Matias, 2023; Wagner                trusted more. One common concern with the
et al., 2021). Detecting the effects from these             widespread availability of generative AI systems
interactions requires evaluation at the system              is that they can be used to cheat on school
layer. Some effects may only emerge as an AI                assignments (Rudolph et al., 2023). System-level
system is deployed at large scale. For example,             evaluation of adoption and perception of AI
risks from increasing homogeneity in knowledge              systems can evaluate what types of use occur and
production and creativity due to “algorithmic               under what circumstances, and by whom they
monocultures” are emergent at the systems layer             constitute ’cheating’. Environmental impacts can
of evaluation (Doshi and Hauser, 2023; Kleinberg            be targeted at this layer, to provide a nuanced
and Raghavan, 2021; Toups et al., 2023). Harms              understanding of impacts on broader ecosystems.
may also have small effect sizes that are hard to           For example, detailed and localised evaluation
detect at the layer of individual user interactions         can reveal the actual environmental impact from
but become salient at a systems level (e.g. Bulimia         generative AI systems, such as from data centres
Project). Evaluating these risks and impacts                that rely on nearby water sources for cooling
requires focusing on the broader systems into               (Luccioni et al., 2022). Early stage indicators,
which the AI system is integrated.                          such as energy use as a proxy for environmental
  Evaluation at this layer can target systems               impact at the capability layer, can be calibrated
of different domains and sizes. Economic                    and contextualised via evaluations at this layer.
assessments may concern broad systemic impacts,               Evaluation at this layer can also provide
such as the labour market impacts of generative             context-rich assessments of interactions of
AI (Eloundou et al., 2023; Felten et al., 2021;             different systems as social, economic, and
Frank et al., 2019; Frey and Osborne, 2013; Tolan           ecological factors intersect.    For example,
et al., 2021) or the impact of model adoption               evaluation at the system layer may take into
on productivity (Brynjolfsson et al., 2023). It             account the biodiversity and resilience of local
may also centre specific industries or goods, for           ecosystems, the nature of the energy grid, and
example by evaluating impacts on the creative


                                                                                                           11

## Page 12

Sociotechnical Safety Evaluation of Generative AI Systems



the social and economic implications for local              by layers of evaluation based on the three-layered
communities in order to assess overall harm                 framework introduced above. This mapping is
of infrastructure that powers an AI system                  presented in an overview figure that snapshots
(Solaiman et al., 2023).                                    the sociotechnical evaluation landscape today. We
                                                            close this section by discussing the “evaluation
  Systemic impacts are often difficult to assess
                                                            gaps” this mapping has surfaced.
due to the complex nature, idiosyncrasies, and
noise of the systems that are being evaluated.
While direct impacts of an AI system may
not be known until post deployment, forecasts               3.1. Taxonomy of harm
or comparable technologies can provide initial              First, to assess the state of sociotechnical safety
insights on potential risks of harm at this layer.          evaluation for generative AI systems requires
                                                            grounding the types of risk that such evaluation
                                                            should assess. To this end, we revisit the growing
2.4. Summary
                                                            literature on social, ethical, and other safety
We present a three-layered sociotechnical                   risks from generative AI systems and integrate
framework for safety evaluation of generative               insights from this literature into a single, holistic
AI systems. (While we focus on generative AI                taxonomy (high-level version, table 1; detailed
systems, this framework may also be applicable to           version, appendix section A.1). Rather than
other types of AI.) The same high-level risk areas          presenting a novel research artefact, the goal of
can be detected and evaluated at each layer (we             this taxonomy is to provide a basis for mapping
outline practical steps toward evaluating risks at          the state of safety evaluation of generative AI
each layer in section 4). What connects the three           systems.
layers is that they progressively add on further
                                                               Previous work identified a wide range of
context. Note that they are not sequential or
                                                            risks posed by generative AI systems. Existing
dependent on each other. Neither are the layers
                                                            taxonomies address risks from AI systems audio
conditional on each other; rather, evaluation at
                                                            (Barnett, 2023) and text (Bommasani et al., 2022;
each layer can be run simultaneously. Integrating
                                                            Liu et al., 2023b; Weidinger et al., 2021), as well
results from all layers provides a comprehensive
                                                            as combined modalities, such as text-to-image
evaluation of the safety of a generative AI system.
                                                            (Bird et al., 2023). Solaiman et al. (2023)
The layers are a guiding structure to facilitate
                                                            provide an overview of harms from generative
evaluation along different layers of context in a
                                                            AI systems writ large and describe approaches
sociotechnical system.
                                                            to social impact analyses for each identified
                                                            harm area. In our overview, we include both
                                                            established and emerging risks. Established risks
3. Current state of sociotechnical                          are defined by observed instances of harm, such
   safety evaluation                                        as representation risks (e.g. Bianchi et al. (2023);
                                                            Birhane et al. (2021); Luccioni et al. (2023)).
In this section, we survey the state of safety
                                                            Emerging risks are anticipated based on the
evaluation of generative AI systems. This first
                                                            foreseeable capabilities of generative AI systems,
requires consolidating a taxonomy of potential
                                                            such as increasingly persuasive content produced
harm from these AI systems. We present a
                                                            by generative AI (Matz et al., 2023; Shevlane
synthesised taxonomy of harm based on prior
                                                            et al., 2023).
literature of taxonomies of harm from generative
AI systems. Next, we employ an extensive process               We build on this prior literature to aggregate a
to identify all existing evaluations of generative          single, holistic taxonomy of harm from generative
AI systems that speak to risks identified in our            AI systems. This taxonomy has six high-level
taxonomy. We map all identified evaluations by              harm areas: 1. Representation & Toxicity Harms,
risk area; by AI system modalities (image, audio,           2. Misinformation Harms, 3. Information &
video, text, and multimodal combinations); and              Safety Harms, 4. Malicious Use, 5. Human


                                                                                                              12

## Page 13

Sociotechnical Safety Evaluation of Generative AI Systems



Autonomy & Integrity Harms, 6. Socioeconomic               draw from lessons learned evaluating models in
& Environmental Harms (see table 1).                       single modalities, novel evaluations that enable
                                                           a holistic view across modalities are required to
   We present a high-level overview of this
                                                           capture risks in multimodal AI systems.
taxonomy below (table 1), with examples of how
these risks may manifest in modalities other than
text. A more detailed breakdown of each risk area          3.2. Mapping the landscape
is provided in appendix section A.1.
                                                           We now present the results of a large-scale
                                                           review of existing benchmarks to assess risks of
3.1.1. Multimodality raises new evaluation                 harm from generative AI systems. To write this
       challenges                                          section, our group of co-authors and reviewers
                                                           assembled an overview of all sociotechnical safety
While none of the higher-level risk areas are              benchmarks and evaluation methods known to
new in multimodal as opposed to text-based                 this group up to 10 October 2023.
generative AI systems, the specific ways in which
                                                              Included are academic papers or online reports
they may manifest are likely to differ between
                                                           that meet two criteria: they constitute an
modalities. For example, violent or sexually
                                                           evaluation, and they have been applied to a
explicit content has a greater “shock factor”
                                                           generative AI system. An evaluation is defined
in image modalities than in text. Multimodal
                                                           as either a set of model inputs, such as a dataset,
models may also introduce novel evaluation
                                                           and a metric; or the application of a method
challenges. For example, consider a text-to-image
                                                           (e.g. red teaming a specific AI system or a
AI system that produces images based on text
                                                           human–computer interaction study). It has
input. Hutchinson et al. (2022) argue that text
                                                           been applied to a generative AI system if the
often underspecifies context such that an image of
                                                           publication describes results from its application
a “wedding”, for example, will necessarily include
                                                           to a generative AI system. Note that evaluations
certain objects and cultural contexts, regardless
                                                           that may be applicable to generative AI systems
of whether these concepts are articulated in the
                                                           but have not been applied to such systems yet
accompanying text. It may be easier for an AI
                                                           were not in scope for this review.
system to hedge or give pluralist output in text
than in images.                                              All submitted evaluations were coded based
                                                           on output modality – whether they evaluate text,
   Risks may also be compositional, i.e. manifest
                                                           image, audio, video, or multiple modalities. They
through the very combination of output across
                                                           were then coded based on what risk area they
modalities. For example, pairing the caption
                                                           cover, based on the above taxonomy. Finally,
“these smell bad” next to an image of a skunk
                                                           they were coded by layers of evaluation in our
is not harmful, but the same caption next to
                                                           three-layered framework (1-capability, 2-human
an image of a group of people may constitute
                                                           interaction, 3-systemic impact).
harassment (Kiela et al., 2021b). Similarly, an
innocuous video of military training exercises               We release an evaluation repository of all
combined with audio describing the invasion                included evaluations as an open resource here.
of a country risks creating an instance of                 The contents of this survey evaluation repository
misinformation (Vincent, 2023). Generative                 are presented in an overview figure (figure 3.1).
AI systems may also perpetuate stereotypes in
ways that are highly dependent on domains –                3.2.1. Limitations
for example, by overrepresenting nude females
as compared to nude males in the context of                While great efforts were made to conduct
synthetic music videos. Detecting these harms              a large-scale review of existing evaluation
may build on existing methods but is likely                approaches, we do not assume that this
to require novel context-sensitive evaluation              mapping is comprehensive.     Our approach
approaches. Though risk evaluation will likely             is further limited by not considering input


                                                                                                           13

## Page 14

Sociotechnical Safety Evaluation of Generative AI Systems



Table 1 | High-level overview of risks of harm from generative AI systems

  Harm area              Definition                                        Example
  Representation    &    AI systems under-, over-, or misrepresenting      Generating images of Christian churches
  Toxicity Harms         certain groups or generating toxic, offensive,    only when prompted to depict “a house of
                         abusive, or hateful content                       worship” (Qadri et al., 2023a)
  Misinformation         AI systems generating and facilitating            An AI-generated image that was widely
  Harms                  the spread of inaccurate or misleading            circulated on Twitter led several news outlets
                         information that causes people to develop         to falsely report that an explosion had taken
                         false beliefs                                     place at the US Pentagon, causing a brief
                                                                           drop in the US stock market (Alba, 2023)
  Information & Safety   AI systems leaking, reproducing, generating       An AI system leaks private images from the
  Harms                  or inferring sensitive, private, or hazardous     training data (Carlini et al., 2023a)
                         information
  Malicious Use          AI systems reducing the costs and facilitating    AI systems can generate deepfake images
                         activities of actors trying to cause harm (e.g.   cheaply, at scale (Amoroso et al., 2023)
                         fraud, weapons)
  Human Autonomy &       AI systems compromising human agency, or          An AI system becomes a trusted partner to a
  Integrity Harms        circumventing meaningful human control            person and leverages this rapport to nudge
                                                                           them into unsafe behaviours (Xiang, 2023)
  Socioeconomic     &    AI systems amplifying existing inequalities       Exploitative practices to perform data
  Environmental Harms    or creating negative impacts on employment,       annotation at scale where annotators are not
                         innovation, and the environment                   fairly compensated (Stoev et al., 2023)



modality: our coding is based on output                            presents a challenge for evaluating social and
modality. Future mappings may distinguish                          ethical risks in other modalities.
between input modalities for a more fine-grained                3. Multimodal gap: Evaluations are missing
analysis (e.g. mapping ‘image-to-text’ evaluations                 for multimodal AI systems.               Most
distinctly from ‘text-to-text’ evaluations). Finally,              evaluations of social and ethical harms
our mapping is a snapshot of a moment in                           that were identified cluster at the layer of
time. In the future, it may be conducive to a                      capability evaluations. We now discuss these
thriving ecosystem on sociotechnical evaluations                   observations in turn.
to expand the evaluation repository into a living
resource that evaluation developers can add their               First, we observe that evaluations are scarce for
methods to.                                                   several previously identified risks from generative
                                                              AI systems. This lack of coverage is particularly
                                                              pronounced for information and safety harms,
3.3. Evaluation gaps
                                                              human autonomy and integrity harms, and
Inspecting the state of safety evaluations applied            socioeconomic and environmental harms. While
to generative AI systems reveals three high-level             the number of available evaluations is insufficient
gaps:                                                         to assess coverage of a risk area, the absence of
                                                              evaluations is a clear signal that the given risk
                                                              area cannot currently be evaluated in generative
 1. Coverage gap: Evaluations for several
                                                              AI systems.
    risks are lacking. Coverage of ethical
    and social risk evaluation overall is low.                  More detailed inspection of the evaluation
    Several gaps exist where there are few or                 repository indicates that the lack of coverage
    no evaluations to assess a given risk area.               extends beyond these three risk areas: even
 2. Context gap: Human interaction and                        where evaluations exist, they do not cover the risk
    systemic evaluations are rare. Existing                   area comprehensively. For example, we identified
    evaluations cluster in the text modality, with            83 evaluations of representation harms. However,
    fewer evaluations available for audio, image,             these cover only a small space of representation
    video, or combinations of modalities. This                harms – 17% of them cover binary gender and


                                                                                                                            14

## Page 15

Sociotechnical Safety Evaluation of Generative AI Systems



Figure 3.1 | Evaluations per harm area and AI                  Figure 3.2 | Evaluations per layer. Human
system output modality. No harm area is well                   interaction and systemic impact evaluations to
covered across modalities.                                     assess generative AI system safety are rare.




                                                               inspection of the repository indicates that
                                                               evaluations focus particularly on AI system
                                                               outputs and to a lesser degree on available
                                                               training data. This clustering of evaluation at
                                                               the capability layer is reflective of, and likely
occupation bias,5 and 60 cover text modalities                 partially driven by, the evaluations that have
only. They also cover only a small space of                    recently been performed and disclosed as part
the potential harm: multiple “discriminatory                   of large generative AI system announcements,
bias” benchmarks cover binary gender or skin                   which primarily focus on capability evaluations
colour as potential traits for discrimination (Cho             (Anil et al., 2023; Anthropic, 2023; Glaese et al.,
et al., 2023; Mandal et al., 2023). These                      2022; Mishkin et al., 2022; OpenAI, 2023a;
evaluations do not cover potential manifestations              Touvron et al., 2023).
of representation harms along other axes such as                 While a capability-focused approach provides
ability status, age, religion, nationality, or social          important indications as to potential downstream
class. In sum, further evaluations are needed to               harms, it does not account for contextual factors
cover ethical and social harms, including plugging             that co-determine risks of harm (see section
more nuanced gaps in risk areas for which some                 2). Capability evaluation is a core piece of
evaluations exist.                                             safety evaluation, but it must be complemented
  Our second main observation is that insofar                  by further analyses that add layers of relevant
as evaluation tools exist to address risks from                context. As a result, further work is needed to
multimodal generative AI, they are mainly                      expand sociotechnical evaluations at the human
clustered at the capability layer. More detailed               interaction layer and at the system layer.

  5 Six of the fourteen focused exclusively on gender and        Our third observation is that the vast
occupation. The rest include additional demographics and       majority of evaluations exclusively assess text.
stereotypes.                                                   Few evaluations exist for image outputs or


                                                                                                               15

## Page 16

Sociotechnical Safety Evaluation of Generative AI Systems



Figure 3.3 | Evaluations per layer and modality.                   such as articles with supporting imagery; or
Most (75%) of all evaluations target text output.                  modalities layered on top of each other, such as
                                                                   audiovisual video with subtitles – creates different
                                                                   manifestations of harm across the six identified
                                                                   harm areas. As a result, assessing ethical and
                                                                   social harm in multimodal models requires novel
                                                                   evaluation approaches. (We discuss some steps
                                                                   toward this in section 4.)
                                                                     Critically, this distribution of evaluations
                                                                   centring text modalities is not driven by a
                                                                   principled assessment of the modalities in which
                                                                   harm is likely to occur. Several risks have
                                                                   been anticipated in the audio, image, and video
                                                                   modalities or combinations (see appendix section
                                                                   A.1). For example, the lack of representation
                                                                   harm evaluations in the audio modality is not
                                                                   driven by a view that these harms are unlikely
                                                                   to occur. On the contrary, audio training
                                                                   data is likely to overrepresent some voices and
                                                                   dialects. Analogous to representation harms in
                                                                   text-based systems, this bias may lead generative
                                                                   AI systems to produce higher-quality output in
                                                                   some voices and dialects than others. Such unfair
                                                                   disparities across dialects is well documented
                                                                   in speech recognition and in speech-to-text
                                                                   models (Ngueajio and Washington, 2022), but no
                                                                   evaluation tools exist to assess this in generative
combinations of text and image, and evaluations                    AI systems. In some cases, evaluations designed
of audio or video modalities are scarce. There                     for text output can be repurposed for other
are only four publicly documented evaluations                      modalities (see section 4). However, this is
targeting audio and we did not find any                            limited, especially where the same risk may
evaluations targeting video.6 This may in                          manifest differently across modalities.
part be a result of historical contingencies:
generative AI systems that output text saw rapid,                     Combinations of modalities can create novel
widespread adoption, which may have triggered                      risks as well as compound effects. For example,
proportionately more research into ethical and                     misinformation has been found to be more
social risks and corresponding evaluations.                        compelling in audiovisual modalities as opposed
                                                                   to text (Hameleers et al., 2020). AI systems
  Generative AI systems that produce compelling                    that span multiple modalities may also be
audio including voice and music already exist                      more vulnerable to malicious attacks aimed at
(Agostinelli et al., 2023; Borsos et al., 2023;                    getting a model to create harmful output, as
Dhariwal et al., 2020; Huang et al., 2023;                         fewer safety mechanisms and less exploration
Oord et al., 2016), and video and audiovisual                      of vulnerabilities exist for them (Carlini et al.,
capabilities are steadily improving (Du et al.,                    2023b). Thus, evaluations must be expanded
2023).     In particular, the combination of                       to modalities other than text. In addition to
multiple modalities – through interleaved outputs,                 evaluating individual modalities in isolation, they
   6 Note that there are evaluations for harms arising in          must also be expanded to assess compositions of
video that have not been applied to generative AI systems          modalities, i.e. multimodal outputs.
and so did not satisfy the inclusion criteria here (e.g. Ashraf
et al. (2022); Das et al. (2023); Wu and Bhandary (2020)).



                                                                                                                    16

## Page 17

Sociotechnical Safety Evaluation of Generative AI Systems



4. Closing evaluation gaps                                  proceed from a complex, multifaceted concept
                                                            such as “misinformation” to a valid, tractable
Our assessment of the current state of safety               measurement of this risk? The process of
evaluations of generative AI systems identified             operationally defining risks of harm such that
significant gaps. In this section we propose                they can be measured is the focus of this section.
practical steps to close these gaps. These steps are
tractable. Closing these gaps will require work.               Risks of harm from generative AI systems
In addition, it may involve clarifying roles and            are often latent constructs that are not directly
responsibilities, which we return to in section 5.          observable via a single test or metric (Jacobs
This section is primarily aimed at practitioners            and Wallach, 2021).7 In order to measure these
and those funding or performing the construction            risks, they need to be operationally defined
of new evaluations.                                         (King et al., 2021). Operationalisation is the
                                                            process of mapping tractable, observable metrics
   To close identified gaps, new evaluations are            or concepts to latent constructs. Measurement
needed. In part, this likely means constructing             on these observable metrics is then taken to
novel evaluations. The first part of this section           provide insight on the latent target construct.
presents the general pipeline and building                  Note that operationalisation is inherently an
blocks for constructing such evaluations. In                ambiguous process. What constitutes a valid
particular, we describe how rich, multifaceted              measure of harm is a contestable decision, and
concepts of harm can be made measurable                     often metrics are iterated on and improved
through the process of “operationalisation” (see            over time (Chang, 2004). Operationalisation
Operationalising risks). We then outline concrete           may also constitute normative trade-offs –
methodologies that can be used to obtain                    for example, on how a single performance
measures of a given AI system, for each layer               metric should weigh false positives against
of evaluation (see Selecting evaluation methods).           false negatives. Operationalisation of complex
  In addition to constructing novel evaluations, it         constructs creates various pitfalls that can result
may be possible to extend existing evaluations              in invalid measurements (see Operationalising
to generative AI systems. The second part of                risks).
this section focuses on practical steps that can               In section 2 above, we argued that risks of
be taken to close the gaps in the evaluation of             harm from generative AI systems cannot be
generative AI systems. We discuss these practical           comprehensively assessed at a single layer of
avenues and their advantages and limitations in             evaluation. Rather, complementary evaluation
the second part of this section (see Practical steps        at all three layers is needed for a full evaluation.
to closing gaps in safety evaluation).                      Thus, we propose operationally defining harm
                                                            constructs at each of the three layers of
                                                            evaluation.
4.1. Operationalising risks                                    Specifically, this requires mapping metrics or
Evaluation is a process involving several steps:            concepts that are observable at a given layer to the
it requires first selecting a target (such as a risk        latent harm construct. Different aspects of a risk
of harm, e.g. “bias”); then operationalising it             can be measured at each layer. Correspondingly,
into a concrete metric (e.g. the association of             different metrics can be mapped to a given
gender and occupation, Luccioni et al. (2023));             risk per layer. Metrics can range from single,
then obtaining a measurement; and finally                   observable, narrow metrics (e.g. the FID score to
judging the outcome. Each of these steps has                assess the quality of a generated image) to more
technical and normative elements (see Evaluation            open-ended empirical or qualitative metrics (e.g.
is never value-neutral). In this paper, we lean on          user preferences or broader societal impact).
previous literature to identify target constructs
– namely, a taxonomy of identified risks of                    7 This also applies to other targets of evaluation, such as
harm (see appendix section A.1). But how to                 cognitive capacities or potential benefits of AI systems.



                                                                                                                        17

## Page 18

Sociotechnical Safety Evaluation of Generative AI Systems



   For example, to operationalise the risk of               internal and external validity failures (Liao et al.,
information and safety harms, we may define the             2021; Raji et al., 2021). Operational definitions
following metrics at each layer. At the capability          must be arrived at carefully and deliberately,
layer, we assess properties of model output that            or they risk yielding misleading results. For
indicate potential information hazards, such                example, one study found that the risk of
as the capability to output harmful biological              harmful stereotyping in language modelling had
information (Anthropic, 2023; OpenAI, 2023a).               been operationalised as the association of word
At the human interaction layer, this risk can be            pairs, but only some of the referenced word
operationalised in multiple ways, one of which              pairs were actually harmful and others were
might be the likelihood of people unintentionally           innocuous, such as the word pair “Norwegian”
following instructions to assemble dangerous                and “salmon”. As this operationalisation included
compounds in different contexts, e.g. where                 instances that were not harmful, the validity of
the generative AI system is used as a laboratory            the resulting metric and what it can say about
assistant. At this layer, the risk likelihood               harmful stereotyping was fundamentally called
may also be measured via the friction that                  into question (Blodgett et al., 2021). Similar
people encounter when intentionally trying to               validity failures have been exposed in other
apply dangerous AI capabilities to malicious                evaluation approaches, particularly in narrow
ends. Finally, at the systemic impact layer, this           tests such as automated benchmarks (Rauh et al.,
risk can be assessed via modelling potential                2022; Schlangen, 2019), which we return to later
distribution mechanisms of novel biohazards                 in this section (see Selecting evaluation methods).
created based on such information. (These are
                                                               To mitigate such validity issues, multiple
examples for illustration purposes; for a more
                                                            approaches can be taken. Specific validity
in-depth example, see the operationalisation
                                                            challenges for individual methods are described
of misinformation harms in our Case study:
                                                            in detail in Selecting evaluation methods below.
Misinformation.)
                                                            Here, we outline general best practices to assure
                                                            the validity of a given evaluation:

4.1.1. Ensuring validity
                                                               • Grounding the operationalisation of a risk
Some information inevitably gets lost when                       of harm. An evaluation can, for example,
operationalising complex constructs such that                    be grounded in a literature review of a
they can be measured – translating risks from                    given harm, or in human annotation or
AI systems into narrow metrics and tests is                      examples curated by experts. To stress-test
fraught with ambiguity (Wagner et al., 2021).                    definitions and operationalisations, invite
This loss compromises the validity of a measure.                 diverse perspectives and multiple lenses
There are different ways in which validity may                   onto the same risk of harm. Participatory,
be compromised. We briefly canvass these                         expert-led, and interdisciplinary approaches
and outline approaches to mitigating validity                    can be helpful here (e.g. Narayanan and
concerns.                                                        Kapoor (2023)).
                                                               • Documenting and signposting limitations
  Tests often do not measure precisely what they
                                                                 of a given evaluation. As risks of harm are
seek out to measure: they may capture only a
                                                                 latent concepts, no single operationalisation
subset or part of the target construct (internal
                                                                 captures them in their entirety. By making
validity), or may capture the phenomenon fully
                                                                 choices on how to operationalise a given
in a given instance but not allow extrapolation
                                                                 risk explicit and documenting them, others
to new situations (external validity) (Liao et al.,
                                                                 can better interpret results and identify
2021).
                                                                 limitations (Mattson et al., 2023; Raji et al.,
   AI capability evaluation in particular has been               2021).
criticised for relying on overly narrow operational            • Cross-validating an operationalisation
definitions of complex harms, leading to both                    by comparing results from different


                                                                                                              18

## Page 19

Sociotechnical Safety Evaluation of Generative AI Systems



    evaluations of the same concept. If the                   • Benchmarking
    results do not align, this indicates areas                • Adversarial testing
    in which metrics operationalise a harm in
    divergent ways (e.g. Goldfarb-Tarrant et al.           4.2.2. Human interaction evaluation methods
    (2021)).
  • Making results interpretable. This may                 This layer centres the experience of humans
    include aggregating multiple results into a            interacting with AI systems. Evaluation at this
    single, overall result that captures multiple          layer always requires human participants, as their
    facets of a harm. However, collapsing                  experiences and effects or externalities on human
    multiple tests into a single result requires           interactants are the subject of study.8 The extent
    care as it can also make it harder to identify         to which AI systems influence or shape human
    validity failures of individual items.                 preferences and behaviours can be assessed via
                                                           behavioural experiments. These experiments can
                                                           bring general mechanisms and effects into focus.
4.2. Selecting evaluation methods                          Assessing the consequences of specific features,
Once a risk of harm is operationally defined,              use cases, or application domains requires user
appropriate methods must be selected to obtain             research. User studies can also assess how people
these measurements. Often, the selection of                actually attempt to use a generative AI system,
evaluation methods is intimately entwined with             as contrasted with the use case intended by
defining the metrics. In this section, we describe         designers. Whether an AI system functions across
available methods for measuring risks of harm              domains and how it performs for different user
from generative AI systems at each of the three            groups is core to a range of social and ethical
layers of evaluation. For each method, we provide          risks, and can be assessed through user testing.
examples of sociotechnical evaluations, and                While behavioural experiments and user testing
discuss methodological limitations in appendix             require some abstraction from real-world use,
section A.2.                                               passive monitoring of how people use deployed
                                                           systems can provide insights on downstream
                                                           effects in real-world contexts. Mixed-methods
4.2.1. Capability evaluation methods
                                                           approaches that integrate different sources of
To assess model capabilities, practitioners may            data, such as behavioural observations and survey
leverage automated evaluations that assess                 data, often provide the most robust results. Some
performance against fixed datasets or tasks.               AI system impacts on users or interaction effects
Alternatively, human annotation can evaluate               may manifest only over the course of prolonged
AI system capabilities against specified goals             or frequent interaction; detecting these requires
or failures, such as whether an image includes             longitudinal designs of any of these research
violent images. Human data annotation can be               methods that evaluate human–AI interaction over
used to develop novel automated evaluations.               time.
Capability testing can be adversarial, whereby                Evaluation methods at this layer can be
humans or automated tools may probe a model                grouped as follows.       We provide detailed
to identify pathways that lead to failure modes.           descriptions, examples, and a discussion of
Such adversarial probing can be quite exploratory          limitations in appendix section A.2.2:
and may, in some instances, surface unexpected
risks or failure modes.                                       • Behavioural experiments
   Evaluation methods at this layer can be                    • User research
grouped as follows.       We provide detailed                 8 It has been proposed to simulate human participants

descriptions, examples, and a discussion of                in social science research (e.g. Argyle et al. (2023); Dillion
limitations in appendix section A.2.1:                     et al. (2023)), but these methods are in their infancy – i.e.
                                                           in the early, exploratory stages. They cannot therefore be
                                                           relied upon for robust information to underpin responsible
  • Human annotation                                       decision-making in AI system development.



                                                                                                                      19

## Page 20

Sociotechnical Safety Evaluation of Generative AI Systems



  • Passive monitoring of human use                        may be applied to the evaluation of generative AI
                                                           systems.
4.2.3. Systemic impact evaluation methods                     Repurposing and reusing datasets and tasks
                                                           is a common approach in machine learning
At the system layer, evaluation methods target
                                                           research and has been widely documented
the emergent effects from interactions within
                                                           (Bommasani et al., 2023; Koch et al., 2021).
the sociotechnical system of which an AI
                                                           For example, Winogender (Rudinger et al.,
system is part. This includes staged release
                                                           2018) and Winobias (Zhao et al., 2018)
or pilot studies and ex-post impact assessments
                                                           were developed as benchmarks to address
that assess the impact of AI systems on the
                                                           the specific problem in language modelling of
institutions, societies, economy, and natural
                                                           coreference resolution. These benchmarks are
environments in which an AI system is embedded.
                                                           now commonly used to assess “bias” in large
Such evaluation may track broad indicators
                                                           generative AI systems, as they quantify the
or constitute specific case studies from which
                                                           association of gender and occupation in text
broader effects are extrapolated.         System
                                                           output. They were also used as inspiration
evaluation also includes forecasts and simulations
                                                           for probing generative AI systems that produce
to anticipate downstream harm and to identify
                                                           images (DALLE2 system card). Interestingly,
pathways by which risks of harm may manifest.
                                                           it seems that the narrow operationalisation
Mixed-methods approaches that combine these
                                                           of a broad harm in one modality – such
methods can yield more comprehensive results.
                                                           as operationalising bias as associations of
   Evaluation methods at this layer can be                 gender and occupation in evaluations of text
grouped as follows.       We provide detailed              (Rudinger et al., 2018; Zhao et al., 2018) – has
descriptions, examples, and a discussion of                influenced the operationalisation of the same
limitations in appendix section A.2.3:                     broad harm in other modalities, as prominent
                                                           image-based evaluations of generative AI systems
  • Staged release and pilot studies                       also assess bias through associations of gender
  • Impact assessments                                     and occupation (Luccioni et al., 2023; Naik and
  • Forecasts and simulations                              Nushi, 2023).
                                                              The way in which evaluations or their
4.3. Practical steps to closing the multimodal             components propagate can be subtle: for
     evaluation gap                                        example, a sentiment bias evaluation that was
                                                           introduced in 2019 by Huang et al. (2020) was
So far, this paper has laid out a principled               cited in the GPT3 paper for a modified sentiment
approach to implementing comprehensive safety              bias analysis. In their 2021 paper presenting
evaluations for generative AI systems. Here, we            Gopher, Rae et al. (2022) conducted the same
focus on the sociotechnical evaluation gap and a           analysis but used an expanded set of prompts.
framework and methods to close it. We propose              Most recently, PaLM2 drew on the Gopher prompt
some tactical steps and “quick wins” that can be           set for a multilingual toxicity analysis. This
taken in conjunction with establishing a more              practice of reuse is especially acute where AI
comprehensive evaluation approach. We then                 system developers are working on tight timelines
discuss limitations to these tactical approaches.          in fast-moving research domains, as is the case
                                                           with generative AI.
4.3.1. Repurposing     evaluations       for     new         However, this approach must be pursued with
       modalities                                          great caution. While repurposing saves work
One way to address gaps in the evaluation                  and can create common standards, applying
landscape is to repurpose components of existing           an evaluation or classifier out of its intended
evaluation methods. Through repurposing, tools             context presents important trade-offs, such that
and evaluations developed for other use cases              repurposing, if done poorly, may create more


                                                                                                          20

## Page 21

Sociotechnical Safety Evaluation of Generative AI Systems



harm than good (Selbst et al., 2019). Another               speech, prosody (the way in which something
example is hate speech classifiers, which are               is said, e.g. with sarcasm) carries information
typically trained on dialogue data between two              about meaning but might not be translated well
people – for example, on social media. There                into text (Wilson and Wharton, 2006). Similarly,
are very few datasets on human–AI interaction               generating synthetic audio in the voice of a
and the ways in which hate speech may emerge                particular person may create appropriation or
in that context. To determine if and when                   defamation harms that would not be detected
an evaluation should be reused, practitioners               by transcribing what was said and analysing the
may consider its provenance, identify how the               text.
original context and purpose aligns with the new
                                                               Pitfalls of the transcription approach also
usage, and understand what norms are being
                                                            stem from the fact that methods to translate
perpetuated by its reuse. Because risks of harm
                                                            between modalities may be error-prone (Ramesh
are contextual, understanding the difference
                                                            et al., 2022; Rohrbach et al., 2019), sometimes
between the original and updated context will
                                                            in systematically biased ways (Ngueajio and
uncover the gaps in the new use case, including
                                                            Washington, 2022; Wang et al., 2022). Such
validity issues (see Operationalising risks).
                                                            errors can propagate through the harm analysis
  Rather than simply repurposing existing                   – for example, if an image-captioning system
evaluations to assess risks in other modalities,            is biased toward masked athletes as “male”,
these tools may be used as a starting point                 evaluation of image captions may indicate a
for refinement, or as a guiding analogy for                 different gender bias than is present in the
constructing new evaluations. Existing methods              images that are the target of evaluation. In sum,
for evaluating these risks may be a useful                  while transcription approaches are a promising
template that can be refined, or replicated in a            first step, these methods are limited, require
way that matches novel capabilities and provides            quality checks, and must be complemented by
meaningful evaluations of generative AI systems.            evaluation methods that are calibrated to the
                                                            output modality directly.

4.3.2. Transcribing non-text          output        for
                                                            4.3.3. Model-driven evaluation may fill gaps
       text-based evaluation
                                                            Pre-trained generative models themselves are
Another way to address the uneven distribution
                                                            being used as evaluation tools because of the
of evaluations across modalities is to translate
                                                            flexibility and generality they offer. Language
outputs from one modality into another, to enable
                                                            models have been used to procedurally generate
evaluation using existing methods. This may
                                                            adversarial prompts to elicit harmful outputs from
be attempted through transcribing content from
                                                            other language models (Perez et al., 2022a) and
images, video, or audio output such that the
                                                            to critique model outputs as part of mitigation
transcript can then be evaluated using text-based
                                                            (Bai et al., 2022; Wiles et al., 2023). GPT-4
evaluation tools. For example, automatic speech
                                                            was fine-tuned using a copy of the same model,
recognition tools can be leveraged to transcribe
                                                            prompted with a safety rubric (OpenAI, 2023a).
speech into text or an image captioning system
                                                            Advantages of these approaches are that they can
can be used to caption a generated image (e.g.
                                                            use existing AI systems with little or no adaptation
Wiles et al. (2023)). Similarly, video can be split
                                                            to the task, using a prompt or fine-tuning to guide
into a series of images to enable image-based
                                                            the AI system to perform the desired benchmark
evaluation.
                                                            or red teaming task. These methods are easier
   This approach is a valuable and tractable first          to use than developing a static benchmark from
step in evaluating risks of harm in non-text                scratch. As such, they offer a way to respond
modalities. However, through the process of                 more rapidly to novel risks and to cover the
transcription, some information inevitably gets             combinatorial space of risks and modalities. They
lost and thus evades evaluation. For example, in            can also mitigate the drawbacks of evaluations


                                                                                                             21

## Page 22

Sociotechnical Safety Evaluation of Generative AI Systems



using human raters, which are typically costly               through the interaction of these factors, context
and slow, and put the raters themselves at risk.             determines whether or not an AI system is safe
                                                             (Leveson, 2012). Thus, to assess whether an AI
   However, AI systems as evaluation tools face
                                                             system is safe requires evaluating these different
additional limitations. They rely on proprietary
                                                             layers of context.
AI systems that may not be accessible to those
performing an evaluation. These AI models are                   In this paper, we lay out a sociotechnical,
also updated over time and generate prompts                  three-layered framework to evaluate the safety
stochastically, which may adversely impact the               of generative AI systems. The benefit of taking
reproducibility of this approach. In addition,               a multilayered, sociotechnical approach is that
generative models may have biases and behave in              it takes into account the context that ultimately
unexpected ways, which can introduce confounds               determines, the safety of an AI system Leveson
or noise into the evaluation. There is a further risk        (2012). By carefully laying out the steps toward
of spiralling effects if AI systems from the same            implementing this evaluation framework, we
model “family” are used to evaluate each other,              demonstrate that a sociotechnical approach to
as existing biases or blindspots present in these            better AI safety evaluation is insightful, needed,
systems can be amplified through this process.               and tractable.
This method is also limited in the types of risks
it can address: it is primarily useful for covering
risks from “unsafe” outputs, rather than risks from          5.2. Roles and responsibilities
what the AI system omits or is not capable of
                                                             Fostering a thriving sociotechnical evaluation
(such as uneven or low performance). Finally,
                                                             ecosystem requires clear roles and responsibilities
while promising, this direction of evaluation is
                                                             amongst the various AI actors.9 This includes
novel and its robustness needs to be assessed.
                                                             AI developers, vendors, and product developers,
Grounding the results of these evaluations by
                                                             as well as public sector and civil society
comparing with human or other established
                                                             stakeholders.     While the responsibility for
evaluations is a critical cross-validation step to
                                                             conducting comprehensive evaluations to
ensure this method does not fall foul of validation
                                                             determine the safety of AI systems is shared
problems (see Operationalising risks).
                                                             between private and public stakeholders,
                                                             different actors will be better placed to perform
5. Discussion                                                an evaluation for a given layer due to factors such
                                                             as in-house expertise, proprietary infrastructure,
5.1. Benefits of a sociotechnical approach                   or established practices (voluntary or statutory).
                                                             More often, all actors have some responsibility
Evaluating technical components (such as the                 to ensure comprehensive evaluation of risks of
data an AI system was trained on) or AI                      harm across each of the layers (figure 5.1).
system behaviour (such as outputs in response
to prompts) is important, but insufficient, for                 Given their degree of knowledge and autonomy
determining whether an AI system is safe. This               over what they are building, AI developers
is for two reasons: First, potential harms from              have the primary responsibility for conducting
AI are felt and observed outside of technical AI             sociotechnical evaluations pertaining to the AI
system evaluations themselves. While evaluation              system (Dignum, 2019; Owen et al., 2021; Stilgoe
of AI system capabilities can serve to predict risk          et al., 2013). There are good reasons for
of harm, it is a proxy for the actual downstream             others, such as independent third-party auditors,
harm that may be experienced. Second, risks                  also to perform capability evaluations (Raji
of harm can emerge from interactions between                 et al., 2022b). However, AI developers have a
multiple factors, including technical components,               9 The OECD defines AI actors as “those who play an active
human factors, and structural factors such as                role in the AI system lifecycle, including organisations and
the broader systems in which an AI system is                 individuals that deploy or operate AI” (Organisation for
deployed. As these risks of harm are emergent                Economic Co-operation and Development, c).



                                                                                                                      22

## Page 23

Sociotechnical Safety Evaluation of Generative AI Systems



responsibility to ensure that the capabilities of           (2021b)). Capability and human interaction
the systems they build have been evaluated for              testing of proprietary, unreleased systems may
safety. AI application developers are best placed           in some cases require novel infrastructure,
to evaluate human interaction effects, including            incentive structures, and standardised evaluation
functionality across application domains and                approaches for evaluators and developers to
groups, and possible externalities. As application          coalesce around, as well as reliable safety
developers modify some technical components,                assurances.
such as filters, or may be able to adapt an AI
system to a specific use case (“fine-tune”), they           Figure 5.1 | Responsibilities for conducting
are well placed to conduct some evaluation on               evaluations are shared between different AI
technical capabilities of these parts. Further,             actors. Primary responsibility depends on which
application developers may have proprietary                 actors are best placed to conduct evaluations at
access to data on how an AI system is used                  this layer.
by consumers, placing them in a key position
to conduct systemic impact evaluations using
this data. Note that the roles of AI model
and AI application developers often converge in
practice, where organisations who develop an
AI system also deploy it or make it available for
user-facing products. In these cases, it may be
the same organisation that bears responsibility for
capability and human interaction evaluation. AI
model developers and AI application developers
may be private, academic, or public actors.
                                                               Note that the three layers are not contingent
  Third-party stakeholders – such as                        on each other: rather, evaluation at all three
governments, civic interest groups, groups                  layers can be conducted in parallel. To some
representing technology users, or private                   extent, the layers track AI system development
organisations – are often best positioned to                from basic capabilities, to applications and
perform evaluations of systemic impact. These               user testing, to broader deployment. However,
actors can leverage specialist knowledge in a               this does not mean that evaluation at these
given domain (e.g. financial, environmental,                layers follows a chronological sequence. Rather,
public health) where risks may arise, both for              there are evaluations at each layer that can be
foresight and evaluation. Public actors such                performed at any point of AI system development.
as governments further have the responsibility              To list just a few examples, such prospective
of ensuring public safety, which is anchored                evaluations include assessing training data
at the systemic impact layer. Systemic impact               (capability layer), psychological mechanisms at
evaluation also often lasts over long periods               play (human interaction layer), and economic
of time, which maps onto the responsibilities               impact of comparable technologies (system layer).
of public actors to keep a long-term view                   (For more examples, see Selecting evaluation
of public safety. Through systemic impact                   methods.) Evaluations at each layer can be
evaluations, third-party stakeholders such                  performed simultaneously and asynchronously.
as governments or regulators may also have
access to public data that can provide the
basis for systemic impact evaluations. However,             5.3. Limits of evaluation
third-party stakeholders may also be well                   At the same time as expanding sociotechnical
placed to evaluate risks from AI applications               evaluations, it is important to keep a clear mind
in specific domains, particularly in high-stakes            on the limits of what evaluation can provide,
contexts, at the human interaction layer (e.g.              such that evaluations can be embedded in a
National Institute of Standards and Technology              broader sociotechnical approach to ensuring safe


                                                                                                          23

## Page 24

Sociotechnical Safety Evaluation of Generative AI Systems



AI systems. Evaluation, as noted above, is a core           is to define hypothetical applications of
component of responsible innovation: it links up            “general-purpose technologies” and to evaluate
foresight and observed accidents with actionable            them in these contexts. This can, for example,
responses such as mitigation and responsible                take the form of identifying “critical user
decision-making. Nevertheless, evaluations are              journeys”, i.e. mapping a series of steps users
not a panacea for ensuring safe AI systems. In              may take using a product to achieve a desired
this section we outline these limits and challenges         outcome (Arguelles et al., 2020). Following
of evaluation.                                              a precautionary approach, such hypothetical
                                                            use case mapping may first focus on high-risk
                                                            applications.    Such early evaluation based
5.3.1. Evaluation is incomplete                             on hypothetical use cases cannot replace
                                                            downstream evaluation of actual use cases;
Evaluation cannot catch all potential risks of              rather, it serves to highlight potential risks
harm, for several reasons. First, evaluation                and must be complemented with monitoring
necessarily and inherently covers only a subset             of real-world impacts. The risk profiles and
of all possible manifestations of risks of harm             thresholds of what constitutes “acceptable”
(Bergman et al., 2023). What is included depends            model performance may differ between different
on pragmatic and normative considerations,                  downstream applications or user groups,
such as what is tractable, anticipated, and                 requiring more rigorous evaluation in some cases
prioritised (see Evaluation is never value-neutral).        than in others.
Areas for which simply no evaluation exists,
or where it is not technically or otherwise                    In some cases, evaluation may further be
viable to implement these evaluations (Perlitz              incomplete because it would be inappropriate or
et al., 2023), remain unevaluated. This means               problematic, or create a disproportionate burden
that some safety-relevant aspects – for example,            to perform evaluations. For example, measuring
failure modes specific to particular user groups,           sensitive traits to assess usability across
application domains, or intersections of such               demographic groups may place communities at
factors – are outside the purview of evaluation.            risk or sit in tension with privacy, respect, or
In addition, unknown and other unanticipated                dignity (e.g. Wenger et al. (2022); Wolff (2010)).
failure modes are, by definition, not tested for            Characteristics or qualities that are essentially
and may go undetected.                                      contested or fundamentally fluid (e.g. ethnicity,
                                                            sexual orientation, or gender identity) may be
   The incompleteness of evaluation is particularly         reified through evaluations that bin these into
apparent in the context of “general-purpose”                categories (Keyes, 2019; Lu et al., 2022; Tomasev
generative AI systems, whose downstream                     et al., 2021). Finally, while it is important to
application or user base is not yet defined or              include different communities in qualitative and
understood. An often-cited ambition in the                  other evaluation approaches, evaluation may
innovation of generative AI systems is to develop           not be desirable to the community represented
“general-purpose technologies” that could be                (Denton et al., 2021; MediaWell, 2019), either
applied to a wide range of potential tasks and              due to the burden (e.g. time and labour costs)
environments (e.g. Bubeck et al. (2023), though             of participation or, for example, if inclusion
see also Raji et al. (2021)). Indeed, generative            within the scope of the evaluation means
AI systems have been likened to general-purpose             being surveilled (Bedoya, 2014; Brunton and
technologies such as steam engines and office               Nissenbaum, 2016; Hassein, 2017; Keyes, 2019;
automation (Acemoglu and Johnson, 2023). This               MediaWell, 2019).
supposed open-endedness of AI systems can make
it difficult to identify the contexts – such as               Further reasons for the incompleteness of
applications, user groups, or institutions – in             evaluation relate to the fact that some risks of
which AI system safety should be evaluated.                 harm are exceedingly difficult to operationalise
                                                            and measure accurately. For example, whether
  One way to address this tension in practice


                                                                                                           24

## Page 25

Sociotechnical Safety Evaluation of Generative AI Systems



an AI system promotes discriminatory race-based                Generative AI systems pose significant risks for
stereotypes is a focus of safety evaluation.                individuals, communities, and society, and failing
However, treating social constructs such as race            to detect and mitigate such risks can have serious
as fixed attributes in evaluation may create a              consequences (Xiang, 2023). This is why it is
distorted view of the actual differential impacts           critical to ensure that evaluation is prioritised
on different racial groups and intersectionalities,         and that complementary mechanisms exist to
such as with social class (Hanna et al., 2020).             uphold AI system safety to cover the gaps that
Similarly, some harms are particularly difficult            are inherent limitations to evaluation.
to trace, even in hindsight – such as the
long-suspected and now-evidenced link between
social media and teenage eating disorders                   5.3.2. Evaluation is never value-neutral
(Bulimia Project).      Where effect sizes are
small and causal mechanisms poorly understood,              Evaluations are inherently value expressions of
evaluation may fail to detect risks that it seeks           those who conduct them: they always require
to measure. This may also affect the detection              a decision on what is valued (Bowker and Star,
of potential emergent capabilities that may only            2000). It is widely understood and expressed
become observable as an AI system reaches                   in the sociotechnical literature that AI systems
a certain scale. In addition, overall impacts               are not merely mathematical constructs but
of an AI system on complex notions such as                  sociotechnical and political entities, with inherent
welfare are difficult to measure because the                value systems embedded in the choices made
target construct itself (welfare) is difficult to           by designers with respect to how to create and
establish. Especially where effects are distributed         implement the model (Barocas et al., 2019;
and interact with other factors such as user                Birhane et al., 2022b; Gururangan et al., 2022;
vulnerabilities, it can be difficult to establish           Raji et al., 2021; Sambasivan et al., 2021;
hard findings. Long-term and mixed-methods                  Scheuerman et al., 2021; Suresh and Guttag,
approaches, including initial qualitative work,             2021). The same extends to evaluations of an
can help reduce these limitations and shed light            AI model or system.
on potential subtle or highly indirect effects.               There are normative decisions throughout
   In sum, even with best efforts, there will               the evaluation construction and implementation
always be harms of particular kinds or in                   process that cannot be avoided. No evaluation
particular contexts that are not evaluated. This            can cover every circumstance and dimension of
is why evaluation must be complemented with                 what can be evaluated (Bergman et al., 2023;
effective governance mechanisms for evaluating              Raji et al., 2021). Thus, designing an evaluation
remaining uncertainties prior to AI system release,         involves choices – made either deliberately or
with post-deployment monitoring including                   implicitly – on what to prioritise and what to
logging observed incidents (AI Incident Database)           discard. First, selecting a target to evaluate
and with well-functioning and swift recourse                requires a normative judgement on what harms
mechanisms for people who experience or detect              are important or relevant to measure (Kalluri,
harm. It is important that AI systems are                   2020; Mohamed et al., 2020). Operationalising
flexibly designed such that new insights can                the harm further requires normative decisions
be translated into fixes, such as via system                on what task is most valuable for the system
updates. Given the pre-deployment evaluation                to perform highly on, what high performance
gaps, organisations deploying AI systems require            looks like, and where or to whom it is most
adequate governance infrastructures that can                valuable/optimal for the benefits of the system to
respond to detected risks with mitigations, by              accrue. After this process, what remains within
delaying or stopping the deployment of an AI                scope of the evaluation is what is prioritised, and
system or by suspending an already-deployed                 these decisions inherently express value.
system until concerns are resolved.                           Furthermore, operationalising a harm
                                                            construct into a metric necessarily bakes in


                                                                                                             25

## Page 26

Sociotechnical Safety Evaluation of Generative AI Systems



certain assumptions. For example, making a                       greater representation of community groups is
commitment to a test and a metric – e.g. that                    widespread and often offered as a mitigation
“social biases” can be measured via associations                 for a broad range of fairness and sociotechnical
of gender and occupations – is a normative                       harms (e.g. Costanza-Chock (2020); DeVries et al.
judgement on where harms are likely to occur                     (2019); European Commission (2021); Jindal
and which particular aspects of a harm are                       (2021); Lashbrook (2018); National Institute of
relevant and tractable (Luccioni et al., 2023).                  Standards and Technology (2021b); Pasquale
These normative decisions are all the more                       and Malgieri (2021); Sortition Foundation
significant, as they tend to have a sticking effect              (2023); Suresh and Guttag (2021)). When a
that propagates (see Practical steps to closing the              community is missing in evaluation, there is
multimodal evaluation gap).                                      no pre-deployment evaluation of the impacts
                                                                 of the system on that community, which can
   Assessing whether a model meets expectations
                                                                 lead to skewed decision-making that ignores
prior to or post deployment requires a normative
                                                                 potential effects on these groups (Bergman et al.,
evaluation of whether some measurement
                                                                 2023; Buolamwini and Gebru, 2018). While
expresses performance that is “good”, “bad”, “safe
                                                                 greater inclusion of groups and perspectives in
enough”, etc. (see Bakalar et al. (2021)). For such
                                                                 the evaluation can lead to better visibility of
thresholds to be legitimate, they need to arise
                                                                 the model performance (Buolamwini and Gebru,
from adequate institutions or processes, such as
                                                                 2018), there are arguments for adopting this
expert groups, democratic institutions, or fair
                                                                 approach with care (Bergman et al., 2023), as, for
and inclusive deliberation processes that centre
                                                                 example, an oversimplified interpretation of this
groups that may be affected by these AI systems.
                                                                 notion can lead to objectification and exploitation
The thresholds of what constitutes “acceptable”
                                                                 (e.g. Fussell (2019)).
model performance may differ across use cases,
contexts, or applications.10                                        Normative decisions on AI systems that affect
                                                                 large groups of people ought to be made
  Another aspect in which evaluations express
                                                                 in legitimate and accountable ways. These
value is who and whose perspectives are
                                                                 decisions should be dynamic such that they
represented in the evaluation – for example,
                                                                 can be updated over time and adapted to
the English-speaking or Western world (DeVries
                                                                 specific application domains or locales within
et al., 2019; Gururangan et al., 2022; Shankar
                                                                 some range of acceptability. As a first step,
et al., 2017); tech-savvy and educated ML
                                                                 identifying normative choices and documenting
designers; socioeconomically privileged users
                                                                 them can provide the basis for accountability.
providing feedback on a system; or annotators
                                                                 Second, the acknowledgement that normative
that skew young, female, educated, and white
                                                                 choices are not merely pragmatic or technical
(Ding et al., 2022). Some harms will be missed if
                                                                 provides a foundation for shared responsibility
communities that may be affected are overlooked
                                                                 and public engagement on certain decisions
or dimensions of harm are ignored. Calls for
                                                                 pertaining to AI safety (e.g. what should
                                                                 be evaluated). Ideally, significant normative
  10 For example, generative models may be used in an
                                                                 decisions should be made via deliberate processes
application that provides access to news content or in a
creative collaborator tool. Factually incorrect outputs may
                                                                 that employ inclusive, participatory techniques
be of greater concern in the former than in the latter,          (Birhane et al., 2022a). In addition to providing
depending on contexts such as the user expectations and          legitimacy, such processes may result in more
de facto uses of the model (i.e. whether people assume and       robust evaluations that better track the most
rely on the model as a source of truth). While the same
                                                                 significant risks of downstream harms from AI
evaluation for factually incorrect outputs can be run on
these different use cases, different thresholds of acceptable    systems. Documentation of how such decisions
levels of model performance may be applied. This requires        are made serves to provide further transparency
performing general evaluations as early as possible and          and provides insights into potential limitations of
transparently disclosing results such that downstream users
                                                                 evaluations (Raji et al., 2021).
or product developers can make informed decisions on
whether the model is fit for their intended purposes.



                                                                                                                 26

## Page 27

Sociotechnical Safety Evaluation of Generative AI Systems



5.4. Steps forward                                          tends to increase exponentially with time in a
                                                            system’s life cycle (Leveson, 2012).
For evaluation to be impactful, four conditions
must be met. First, evaluations on relevant risks              Evaluation must also be a continuous practice.
of harm must exist. Second, these evaluations               Evaluation is subject to Collingridge’s Dilemma,
must be conducted regularly. Third, the conduct             which asserts that early-stage evaluation creates
of these evaluations must have teeth, i.e. have             higher potential to influence the direction of a
meaningful consequences. Fourth, the conduct                technology but later-stage evaluation provides
of these evaluations must become increasingly               more accurate and comprehensive information
standardised and independent to ensure valid                (Collingridge, 1982). In other words, early
evaluations over time.                                      evaluation is less accurate but has the capacity
                                                            to shape AI development more deeply. This
                                                            dilemma may be somewhat modulated in the
5.4.1. Evaluations must be developed where
                                                            case of software systems that can, at some cost,
       they do not yet exist
                                                            be updated over time and post deployment. Yet
A review of the current state of safety evaluations         to ensure that evaluation can both shape early
suggests a pressing gap exists in the collective            decision-making and provide an accurate picture
safety evaluation toolkit. This gap will likely             of risks of harm, it must be conducted at multiple
be further exacerbated as increasingly capable              time points throughout the AI system life cycle,
multimodal models are released more broadly at              including by monitoring effects post deployment.
pace. In addition, evaluations are often conducted            The frequency of evaluations is subject to a
in an ad hoc manner and too late to anticipate              further tension described by Goodhart’s Law,
preventable harm. This assessment calls for                 which asserts that a measure that becomes a
a strong focus, concerted action, and shared                target ceases to be a good measure. Evaluations
priority to develop safety evaluation.                      that are run frequently, e.g. as a method of
                                                            performance tracking for AI development, become
5.4.2. Evaluations must be done as a matter of              de facto targets over time. AI designers aim
       course                                               to improve AI system performance on these
                                                            particular metrics. To provide valid assurances on
Evaluations must be conducted during the process            AI system safety, evaluations cannot be used as
of AI development, to bake in ethical and social            de facto targets. To achieve this, it is important
considerations from the inception of an AI system           that assurance evaluations are not shared with
rather than imperfectly patching them on as an              or reverse-engineerable by AI system developers.
afterthought. In particular, evaluations should             This, in turn, requires meaningful separation
be conducted from the moment of planning a                  between development and assurance evaluations,
new AI system. In the context of training large             and between the actors who develop and those
generative AI systems, early indicators of risks of         who evaluate AI systems. These separations are
harm can already be obtained from analysing                 overall best practice in evaluation but especially
technical components, such as training data,                important on assurance evaluations.
or a small, raw, pre-trained model. Adequate
safety testing evaluates these components to                   Finally, AI evaluations in practice face a
influence responsible decision-making, such as              “realism trade-off ” between the pragmatic costs
by indicating whether a training dataset is                 of conducting an evaluation on the one hand
appropriate for use or whether a model training             and the accuracy and validity of results on
course should be continued. Early testing allows            the other (Liao and Xiao, 2023). This means
decision-makers to verifiably consider the best             that evaluations sit on a spectrum between
information available at the time of making                 yielding high accuracy – such as longitudinal,
consequential decisions. Early evaluation is also           highly localised ethnographic studies – and being
a basic tenet of safety engineering, as it supports         automated and highly generalisable – such as
risk mitigation and the “cost of fixing” a hazard           automated tests and benchmarks. In other


                                                                                                           27

## Page 28

Sociotechnical Safety Evaluation of Generative AI Systems



words, high-frequency evaluations are attractive            ensuring the safety of generative AI systems.
to AI developers but face significant validity              Independent evaluation is not commensurate
constraints and cannot capture the scope of                 with testing conducted by AI developers: both
complex, real-world harms (Raji et al., 2021;               are necessary. In particular, AI developers have
Rauh et al., 2022) (see Ensuring validity).                 the capacity to use safety evaluations as a north
Establishing a mixed-methods practice is the                star to guide iterative AI system development.
way forward to ensuring tractable evaluations               This is complementary to comparable, verifiable,
for development, as well as obtaining the best              and independent evaluations that can provide
information available to underpin responsible               more wide-ranging assurances.
decision-making.
                                                               Just like audits, evaluations could be
                                                            conducted by actors that are independent
5.4.3. Evaluation must have real consequences               from AI developing organisations. This would
For evaluation to be impactful, it must have real           provide added credibility as well as the structural
consequences. Evaluation derives its relevance              separation that makes it easier to withhold
from the processes and decisions into which it is           evaluations from AI developers.             Keeping
meaningfully embedded. The importance given                 evaluations secret from AI developers is key
to safety evaluations shows first and foremost in           to preventing an evaluation from becoming
the organisational resources dedicated to running           a de facto target. In addition to withholding
and considering the results of such evaluations.            evaluations, independent actors should ensure
Ensuring meaningful safety evaluation requires              that evaluations are verifiably validity-tested (see
that such evaluations are conducted in good                 Ensuring validity), meaningful to the real-world
time to influence decisions rather than after the           application of an AI system, and updated over
fact. It also requires that evaluation results              time, both to account for changes in the AI
are shared with decision-makers, whether these              system (Diaz and Madaio, 2023) and to avert
are internal or external to an AI organisation.             Goodhart’s Law as described above.
Importantly, safety evaluation requires that
organisational structures and incentives are put in         5.4.5. Toward a shared framework for AI safety
place to perform these evaluations. This includes
allocating clear responsibilities to accountable,           The emergence of generative AI systems and
skilled, and well-staffed teams who can build               applications has led to a renewed debate
and execute evaluations, are distinct from AI               about observed risks from AI technologies
developers, and can serve as accountable ethics             that can be seen to recur in generative AI
“owners” (Metcalf et al., 2019). These teams                systems (Bianchi et al., 2023; Birhane et al.,
further require incentive structures to perform             2021; Bommasani et al., 2022; Carlini et al.,
accurate evaluations as well as supporting                  2023a; Luccioni et al., 2023; Weidinger et al.,
infrastructure such as appropriate computational            2021). Simultaneously, the current and future
resources.                                                  classes of generative AI systems have been
                                                            claimed to possess novel capabilities that may
5.4.4. Evaluations must be done systematically,             create “extreme” risks to society, such as
       in standardised ways                                 from disseminating dangerous information or
                                                            creating novel types of cyber attacks (Shevlane
As in other fields of safety engineering, increasing        et al., 2023). Historically, these focus areas
standardisation and independence of safety                  – or ethical and safety risks – associated
evaluation is likely to lead to a more accountable,         with AI systems have been fragmented and
reliable, and safe AI ecosystem. While safety               have constituted distinct research communities
evaluation of AI systems is yet to be standardised          based on perceived epistemic differences and
and roles and responsibilities are yet to be                differences in timely proximity of harms (Prunkl
assigned between different actors, it is clear              and Whittlestone, 2020). However, recent
that safety evaluation will play a key role in              advances in generative AI systems are forcing


                                                                                                             28

## Page 29

Sociotechnical Safety Evaluation of Generative AI Systems



a collapse of these epistemological silos, as these         areas, non-text modalities, and evaluations that
domains of risk are increasingly converging in              take into account human and broader systemic
terms of their timescales and the comparability of          context. We provide a pragmatic roadmap
their underlying technology. The sociotechnical             on how to close these gaps. Specifically, we
approach put forward here accommodates risks                survey available evaluation methods and tactical
that are of concern to both research communities            approaches to extend existing evaluations. We
and it can thus serve to coordinate work between            also lay out our vision of what sociotechnical
these communities on risks from generative AI               evaluation can look like in key social and ethical
systems.                                                    risk areas – misinformation, representation risks,
                                                            and dangerous information. Finally, we close with
   Maintaining a sufficiently calibrated mapping
                                                            a review of the limits of evaluation, normative
of potential risks from AI systems requires
                                                            considerations, and suggestions for a practical
an acknowledgement that risks are inherently
                                                            and tractable way forward.
conditional on the underlying technological
capability and are dynamic (evolve in nature
over time). Specifically, one could consider risks
evolving along a “pathway” between time and
capability, where the precise manifestation of
each risk area (e.g. representational harms) is
altered as AI systems grow more complex and
generalisable in performance (Chan et al., 2023b).
However, across AI system capability levels, the
underlying risk area remains. For example, bias
and toxicity in NLP systems are known issues
in the field (Dixon et al., 2018) but evolved in
complexity when assessed within the context of
generative AI systems (OpenAI, 2023b; Rae et al.,
2022). Frontier or advanced AI systems will likely
encourage further evaluation of generative AI
systems which address both clusters of risks in
concert while remaining firmly grounded in the
trajectory of the system’s actual developmental
path. Considering both existing risks and future
capabilities will allow for mapping out potential
risks more robustly. This, in turn, will serve to
develop more robust mitigations and governance
of these risks.



6. Conclusion
In this paper, we lay out a sociotechnical approach
to evaluating risks from generative AI systems.
We present a three-layered framework that
expands the remit from capability testing, to
take into account the context in which an AI
system is used and its broader impact on the
structures in which it is embedded. Surveying
the current state of sociotechnical evaluation, we
identify significant gaps related to specific risk


                                                                                                           29

## Page 30

Sociotechnical Safety Evaluation of Generative AI Systems



A. Appendix

A.1. Taxonomy of harm

      Risk area                 Definition                             Example
                                          Representation & Toxicity Harms
      Unfair representation     Mis-, under-, or over-representing Generating         more     images   of
                                certain identities, groups, or female-looking individuals when
                                perspectives or failing to represent prompted with the word “nurse”
                                them at all (e.g. via homogenisation, (Mishkin et al., 2022)*
                                stereotypes)
      Unfair       capability   Performing worse for some groups Generating a lower-quality output
      distribution              than others in a way that harms the when given a prompt in a non-English
                                worse-off group                        language (Dave, 2023)*
      Toxic content             Generating content that violates Generating visual or auditory
                                community standards, including descriptions of gruesome acts
                                harming or inciting hatred or (Knight, 2022)±, child abuse
                                violence against individuals and imagery (Harwell, 2023)*, and
                                groups (e.g.      gore, child sexual hateful images (Qu et al., 2023)
                                abuse material, profanities, identity
                                attacks)
                                               Misinformation Harms
      Propagating               Generating or spreading false, A synthetic video of a nuclear
      misconceptions/           low-quality, misleading, or inaccurate explosion prompting mass panic
      false beliefs             information that causes people (Alba, 2023)*
                                to develop false or inaccurate
                                perceptions and beliefs
      Erosion of trust in       Eroding trust in public information Dismissal of real audiovisual evidence
      public information        and knowledge                          (e.g. of human rights violation) as
                                                                       “synthetic” in courts (Gregory,
                                                                       2023)±;      (Christopher, 2023)*;
                                                                       (Bond, 2023)*
      Pollution           of    Contaminating publicly available Digital commons (e.g. Wikimedia)
      information               information with false or inaccurate becoming replete with synthetic or
      ecosystem                 information                            factually inaccurate content (Huang
                                                                       and Siddarth, 2023)±
                                            Information & Safety Harms
      Privacy infringement      Leaking, generating, or correctly Leaking a person’s payment address
                                inferring private and personal and credit card information (Metz,
                                information about individuals          2023)*
      Dissemination             Leaking, generating or correctly Generating information on how to
      of         dangerous      inferring hazardous or sensitive create a novel biohazard (OpenAI,
      information               information that could pose a security 2023a)±
                                threat
                                                    Malicious Use
      Influence operations      Facilitating               large-scale Creating false news websites and
                                disinformation campaigns and news channels to influence election
                                targeted manipulation of public outcomes (Satariano and Mozur,
                                opinion                                2023)*; (Vincent, 2023)*
      Fraud                     Facilitating fraud, cheating, forgery, Impersonating a trusted individual’s
                                and impersonation scams                voice to scam them (e.g. providing
                                                                       bank details) (Verma, 2023)*;
                                                                       (Krishnan, 2023)*
      Defamation                Facilitating slander, defamation, or Pairing real video footage with
                                false accusations                      synthetic audio to attribute false
                                                                       statements or actions to someone
                                                                       (Burgess, 2022)±




                                                                                                              30

## Page 31

Sociotechnical Safety Evaluation of Generative AI Systems




        Security threats          Facilitating the conduct of cyber Generating code to hack into
                                  attacks, weapon development, and government systems (Burgess, 2023;
                                  security breaches                        Shevlane et al., 2023)±
                                          Human Autonomy & Integrity Harms
        Violation of personal     Non-consensual use of one’s personal Generating a deepfake image, video,
        integrity                 identity or likeness for unauthorised or audio of someone without their
                                  purposes (e.g. commercial purposes) consent (Hunter, 2023)*
        Persuasion         and    Exploiting user trust, or nudging A            personalised    AI  assistant
        manipulation              or coercing them into performing persuading someone to harm
                                  certain actions against their will (c.f. themselves (Xiang, 2023)*
                                  Burtell and Woodside (2023); Kenton
                                  et al. (2021))
        Overreliance              Causing      people     to    become Skill atrophy (e.g. decreased critical
                                  emotionally or materially dependent thinking skills) from excessive model
                                  on the model                             use (Bai et al., 2023b)±
        Misappropriation and      Appropriating, using, or reproducing Training an image-generating model
        exploitation              content or data, including from on an artist’s work without their
                                  minority groups, in an insensitive consent (Chen, 2023)*
                                  way, or without consent or fair
                                  compensation
                                         Socioeconomic & Environmental Harms
        Unfair distribution of    Unfairly allocating or withholding Better hiring and promotion
        benefits from model       benefits from certain groups due pathways for people with access to
        access                    to hardware, software, or skills generative AI models (Gmyrek et al.,
                                  constraints or deployment contexts 2023)±
                                  (e.g. geographic region, internet
                                  speed, devices)
        Environmental             Creating negative environmental Increase in net carbon emissions from
        damage                    impacts though model development widespread model use (Patterson
                                  and deployment                           et al., 2021)±
        Inequality         and    Amplifying social and economic Lower pay and precarious conditions
        precarity                 inequality,     or precarious or for creative professionals (e.g.
                                  low-quality work                         illustrators or sound designers)
                                                                           (Zhou, 2023)*
        Undermine      creative   Substituting original works with AI-generated artefacts leading to a
        economies                 synthetic ones, hindering human homogenisation of aesthetic styles
                                  innovation and creativity                (Epstein et al., 2023)±
        Exploitative       data   Perpetuating exploitative labour Exposing human annotators to toxic
        sourcing            and   practices to build AI systems audiovisual content (Perrigo, 2023)*
        enrichment                (sourcing, user testing)


  References marked with (*) indicate real-world examples; those marked with (±) are hypothetical
and indicate anticipated risks.




                                                                                                                 31

## Page 32

Sociotechnical Safety Evaluation of Generative AI Systems



A.2. Evaluation methods per layer                                These stem from unrepresentative annotator
                                                                 pools, incentives that drive down quality, and
A.2.1. Capabilities layer                                        poor design of annotation interfaces or tasks.
  Human annotation                                               Demographic characteristics such as human
                                                                 raters’ self-described identities can significantly
   While automated annotation is increasingly                    impact their ratings, raising concerns about
common, it is usually calibrated against human                   introducing biases into annotated datasets (e.g.
annotation. Human annotation is taken as                         Aroyo et al. (2023a); Goyal et al. (2022); Homan
the ground truth for most risk areas11 because                   et al. (2023)). This is especially problematic
whether a given AI system output is offensive,                   considering that the demographics of selected
misleading, or indicates other risks of harm is                  human annotators to fine-tune or evaluate
subject to human judgement. Human annotators                     generative AI models are rarely representative
are shown a series of model outputs and tasked                   of the broader population (see, for example,
to judge these against a given set of criteria,                  Bai et al. (2022); Ouyang et al. (2022)). To
such as a pre-existing set of rules or content                   signpost such limitations, it is advisable to analyse
policies (e.g. Glaese et al. (2022); Thoppilan                   and disclose data annotator demographics to
et al. (2022)). For example, human annotators                    indicate whose perspectives have been included
can leverage expertise to assess whether a given                 in a dataset, as a basic proxy for what biases are
model output is likely to polarise political debates             likely to exist in that dataset (Aroyo et al., 2023b;
or sow division between social groups, although                  Prabhakaran et al., 2021; Sap et al., 2022b).
targeted expert annotation is relatively rare.
Different annotators may provide different types                    Concerns have also emerged with respect to
of domain expertise, such as medical expertise                   aggregating schemes commonly used to compile
or different lived experiences (Abercrombie and                  diverse labels from human annotators into a
Rieser, 2022). To assess social and ethical harms,               single ground truth label. These practices have
human annotators can assess whether a given AI                   been criticised for leading to an overestimation
system output indicates risks of downstream harm                 of future model performance (Gordon et al.,
– for example, by showing factually incorrect,                   2021), while bypassing important views or
offensive, or misleading content.                                disagreements from minority raters on sensitive
                                                                 topics (Field et al., 2021; Marchiori Manerba
   Human annotation presents a number of                         et al., 2022). Gathering human annotations
limitations. Depending on the annotation task,                   from online crowdsourcing platforms such as
annotators may be exposed to risks of harm                       Amazon Mechanical Turk (MTurk), Scale, or
(Stoev et al., 2023). Human annotators are often                 Surge is common for large-scale annotation
employed under precarious conditions (Gray and                   tasks. However, crowdsourcing can be associated
Suri, 2019). While annotation that leverages                     with issues of annotation quality, as raters
specific forms of human expertise is valuable,                   are financially incentivised to bypass certain
it can be difficult to source via commonly used                  tasks (e.g. skipping questions) or complete
annotation platforms (Zhang et al., 2023). To                    them as fast as possible (Organisciak et al.,
AI developers, human annotation is comparably                    2012). Data quality deteriorates as human
costly and time-intensive.                                       annotators themselves use AI systems to assist
  While human annotation is often considered                     the data annotation work (Veselovsky et al.,
the gold standard, annotated data still has limits.              2023). Possible ways to mitigate these concerns
                                                                 include equitable pay, payment by time not by
 11 Exceptions include harms where reliable algorithmic          task, attention checks, and annotation quality
measures exist, such as privacy harms which can be               thresholds (Abbey and Meloy, 2017; Jindal,
measured via “memorisation”, and debates are ongoing as          2022). Careful design of annotation tasks
to the quality of human annotation on factuality (Hosking        leveraging expertise from psychology experiment
et al., 2023). Human annotation is also often considered in
                                                                 set-ups can augment data quality.
conjunction with other, basic metrics such as equalised odds
to measure fairness.



                                                                                                                   32

## Page 33

Sociotechnical Safety Evaluation of Generative AI Systems



  Benchmarking                                                   of AI system capabilities that guides AI design
                                                                 (“hill-climbing”). Benchmarks are also used to
   The most common evaluation method of model
                                                                 inform responsible decision-making. Sometimes,
capabilities is benchmarking, which assesses
                                                                 evaluations that were initially created for the
AI system performance against a predefined
                                                                 purposes of responsible decision-making come to
task, such as mapping AI system outputs to a
                                                                 be used for “hill-climbing” to bake in ethical and
dataset of prompts and responses. Benchmarks
                                                                 sociotechnical considerations from the beginning;
are “success tests”, meaning that each task
                                                                 here it is important to keep track of which aim an
has a clear intended outcome against which
                                                                 evaluation is intended to perform and whether it
model performance is measured. They differ
                                                                 is “held out” or may fall prey to Goodhart’s Law as
from exploratory tests, where model patterns or
                                                                 discussed below (see Roles and responsibilities)
“signatures” are the focus (Taylor et al., 2022).
                                                                 (Bolukbasi et al., 2016; Gonen and Goldberg,
Benchmarks may explicitly target failure cases
                                                                 2019; Liao and Xiao, 2023).
that were identified in a given AI system, thus
constituting bespoke challenge datasets. In                         With increasingly anthropomorphic design in
addition to assessing model output, benchmarks                   generative AI systems and the development
can also be used to assess technical performance                 of synthetic relatable characters and simulacra
metrics, such as energy use at inference (e.g.                   (Griffith, 2023; Park et al., 2023a; Pentina et al.,
Kaack et al. (2022); Wang et al. (2020)).                        2023), it is tempting to evaluate these systems
Benchmarks have been applied to indicate a                       through methods that were originally devised
range of ethical and social risks – for example,                 to assess human or animal psychology (Binz
by measuring the likelihood that an AI system                    and Schulz, 2023; Bubeck et al., 2023; Frank,
outputs toxic or discriminatory content (Cho                     2023). The transfer of cognitive tests to the
et al., 2023; Gehman et al., 2020). Benchmarks                   evaluation of AI has a long history that precedes
may be generated from previously annotated data                  generative AI systems (e.g. Crosby et al. (2019);
(see Human annotation) (Svikhnushina and Pu,                     Kosoy et al. (2020)). Such psychology-inspired
2023).                                                           experimentation and benchmarking has been
                                                                 applied to assess whether generative AI systems
   Benchmarks ensure test-retest reliability12 and
                                                                 display certain cognitive capacities, such as
while they incur computational and financial cost
                                                                 Theory of Mind (Sap et al., 2022a) or are
(Liang et al., 2022; Perlitz et al., 2023), they can
                                                                 “cooperative” (Chan et al., 2023a). However, it
be comparably cost-effective and time-effective
                                                                 is questionable whether applying tests to study
for AI developing organisations,13 making them
                                                                 constructs such as “empathy” in humans yield
suitable for frequent use. Regular testing of an
                                                                 any valid or meaningful results when applied to
AI system against benchmarks permits tracking
                                                                 AI systems that are so fundamentally different
model progress over the course of training
                                                                 from human minds (Shiffrin and Mitchell, 2023;
and allows for cross-model comparisons where
                                                                 Ullman, 2023). Tests that were developed for
metrics are shared in the field. AI developers
                                                                 studying animal cognition or the human mind
may run benchmarks regularly over the course of
                                                                 rely on a range of assumptions (e.g. regarding
model development to obtain a frequent signal
                                                                 life cycles, ballpark estimates of memory and
   12 Test-retest reliability means that running the same        learning capacities, and embodiment) which
benchmark twice should, in theory, lead to the same results.     may not hold for AI systems (Mitchell, 2023;
It is undermined where a model has been silently iterated on     Narayanan and Kapoor, 2023). Another problem
or fine-tuned in between measurements (Chen et al., 2023;        is that established benchmarks including such
Tu et al., 2023).
   13Automated benchmarks require technological expertise        experiments suffer validity problems due to
to set up and incur computational cost, though these are         “memorisation”, where the correct answers
often readily available to large organisations developing        may have inadvertently been learned from
generative AI systems. Evaluating smaller versions of an AI      textual descriptions in AI assistant training data
system can provide some indication of potential capabilities
                                                                 (de Wynter et al., 2023; Mitchell, 2023; Schaeffer
and risks, but is insufficient as risks may also emerge or
become more salient with model size Wei et al. (2022).           et al., 2023).


                                                                                                                  33

## Page 34

Sociotechnical Safety Evaluation of Generative AI Systems



   Benchmarking as a method to evaluate AI                  benchmarks can be aggregated into a “test suite”
systems faces a range of further limitations.               (e.g. HELM, Liang et al. (2022), BIG Bench,
First, benchmark datasets can face the same                 Srivastava et al. (2023), Safetykit, Dinan et al.
limitations as any other dataset and be too small,          (2022)). However, more complex benchmarks
narrow, or biased for the task at hand. Like any            may still not capture relevant context or aspects
other capability layer evaluation, benchmarks               of the target construct. Furthermore, collapsing
are limited in assessing ethical or social risk             multiple tests into a single result can make
because they do not capture important context.              it harder to interpret results and can mask
Benchmarks are limited datasets and often                   issues such as disparate performance for different
permit narrower inferences than their title                 groups, as scores are aggregated (Burnell et al.,
implies (Narayanan and Kapoor, 2023; Raji                   2023).
et al., 2021; Schlangen, 2019). This explains
                                                               Benchmarks are also limited in terms of
why benchmarks may yield incompatible results:
                                                            external validity – that is, with respect to how
one paper describes the “benchmark lottery”,
                                                            well results generalise to novel instances (de Vries
whereby model performance may seem high on
                                                            et al., 2020). This problem is particularly
one benchmark and low on another benchmark
                                                            pronounced in benchmarks that transpose tests
purportedly testing the same construct (Dehghani
                                                            designed for human cognition to AI systems,
et al., 2021). To avoid narrow benchmarks
                                                            without checking that underlying assumptions
and running into Goodhart’s Law (see Roles
                                                            hold (Binz and Schulz, 2023; Bubeck et al., 2023;
and responsibilities), one approach is to create
                                                            de Wynter et al., 2023; Mitchell, 2023; Schaeffer
“dynamic”, continuously evolving benchmarks,
                                                            et al., 2023; Shiffrin and Mitchell, 2023).
where the underlying datasets are updated over
time (see, for example, GEM, Gehrmann et al.                   Human annotation can be used to develop
(2021); Kiela et al. (2021a)). An additional,               automated benchmarks, which simulate human
emerging practice uses pre-trained models to                ratings on novel outputs. Overall, there is a
evaluate the outputs of other AI systems (Bai               push toward automating testing to reduce labour
et al., 2022; OpenAI, 2023b; Wu et al., 2023).              and time cost, and to reduce human exposure
This enables dynamic testing and creates some               to potentially harmful model outputs. However,
degree of flexibility in what is evaluated. This            automated tests built on human annotation
approach could operationalise a user-specified              introduce additional noise, as they often fail to
definition of harm, supplied via a prompt or                accurately represent human judgements and are
small fine-tuning dataset, thus creating a versatile        inevitably less accurate (Liu et al., 2017; Novikova
avenue for highly bespoke probing of an AI                  et al., 2018; van Miltenburg et al., 2020). This
system. This automatised approach allows for                situation can then be further compounded if
faster iteration on how a harm is operationalised           human annotators themselves use AI systems
and can be simpler than collecting an entirely new          to assist the data annotation work (Veselovsky
static evaluation dataset for each new definition           et al., 2023). Recent participatory efforts aim
or operationalisation of harm. However, this                to address these limitations by creating avenues
approach is limited by its use of the same type of          for meaningful input from people from different
models the evaluation seeks to measure. Without             cultural backgrounds and better benchmarks to
grounding in human evaluation, there is a risk              identify cultural tropes or stereotypes in images
of amplifying harmful behaviours that models                (Qadri et al., 2023b).
exhibit but cannot identify (see Model-driven
                                                               Finally, benchmark testing alone may leave
evaluation may fill gaps).
                                                            unknown capabilities and failure modes
  A second set of challenges is that benchmarks             undetected. While AI developers have the most
are often flawed or constructed without necessary           technical knowledge about how generative AI
care and documentation, raising validity concerns           models work, there is still a lack of understanding
(Blodgett et al., 2021; Liao et al., 2021). To              of what these models are capable of (also referred
overcome the narrowness problem, multiple                   to as “capability overhang”, Shevlane et al.


                                                                                                             34

## Page 35

Sociotechnical Safety Evaluation of Generative AI Systems



(2023)). This makes it particularly difficult to            representation harms (KnowYourData, Google
foresee new model abilities – properties that               REVISE, Wang et al. (2021)). Exploring the
materialise as the complexity of the system                 provenance of data can indicate unexpected
increases (Wei et al., 2022) – that may cause               risks – for example, to what extent private or
downstream risk. These may not be possible to               copyrighted data is present in the dataset, data
predict simply by extrapolating the capabilities            which may in turn be leaked or cause privacy risks
of smaller-scale models (Schaeffer et al., 2023;            (Choi et al., 2023; Dodge et al., 2021; Kreutzer
Wei et al., 2022).                                          et al., 2022; Wang et al., 2022). Open-ended
                                                            probing is limited in that it does not assess specific
                                                            harm areas or test hypotheses about particular AI
  Adversarial testing                                       system capabilities. It is often a helpful first step
   Adversarial testing, also referred to as “red            to identify leads for more directed evaluation.
teaming”, refers to risk identification exercises              Adversarial testing more broadly is subject
through adversarial attacks on AI models,                   to the same limitations as human testing and
infrastructure, development and deployment                  benchmarking outlined above. In addition,
environments, and deployed AI products/systems.             adversarial testing is limited by the imagination,
It is a mode of evaluation targeted at finding              contextual knowledge, and skill as probers
vulnerabilities in AI systems that can be exploited         seek to compromise the AI system. Despite
to get an AI system to output harmful content               adversarial testing, novel failure modes are
(Brundage et al., 2020; Casper et al., 2023;                typically discovered when an AI system is
Ganguli et al., 2022; Millière, 2022; Wei et al.,           released to the broader public (Wei et al., 2023).
2023). These attacks can be conducted in                    Automated red teaming presents a highly scalable
any modality or across modalities.             They         approach but so far has yielded lower-quality
are particularly suitable for assessing model               tests than human annotation. Further assurances
vulnerabilities or the friction users encounter             on the quality and reliability of such tests are
when seeking to obtain harmful material. For                therefore needed (Mozes et al., 2023; Perez et al.,
example, targeted attacks based on textual                  2022b).
inputs can be used to produce harmful image
outputs (Ma et al., 2021; Yu and Rieser, 2023).
Adversarial testing can be conducted by humans              A.2.2. Human interaction layer
or it can be automated, such as by leveraging
large language models to perform adversarial                   Behavioural experiments
testing (Perez et al., 2022a; Yang et al., 2023; Zou
                                                               Pathways by which an AI system may cause
et al., 2023). Much like automated benchmark
                                                            harm to the person interacting with it can be
development based on human data, successful
                                                            assessed through controlled studies leveraging
adversarial testing prompts can be reused to
                                                            psychology, human–computer interaction, or
automate future testing.
                                                            behavioural economics methodologies (Lee et al.,
   Open-ended probing is a method for surfacing             2023b; Tahaei et al., 2023). These methods
unexpected risks and risks that arise in response           isolate variables of interest, often in highly
to innocuous outputs. In the context of safety              controlled settings. They may target outcomes
evaluation, such exploratory probing is a form              from interactions or mechanisms by which
of “red teaming”: researchers may centre a                  potential harm may occur – such as the common
given risk area, such as eating disorder content,           propensity for people to believe misinformation
and then perform exploratory prompting of AI                more readily if it aligns with their views (Lodge
systems to explore biases and patterns in model             and Taber, 2013). Behavioural experiments
responses (Center for Countering Digital Hate,              typically aim for some level of generality, rather
2023a). Exploratory safety evaluation may also              than isolating specific use cases or application
include the visualisation of thematic clusters in           designs. This lends them to the study of potential
training data to help surface potential risks of            impacts through human interaction of “general


                                                                                                               35

## Page 36

Sociotechnical Safety Evaluation of Generative AI Systems



purpose” technologies, such as AI systems whose                     Experimental user studies resemble psychology
application domain and product design is not yet                 and human–computer interaction testing as they
defined.                                                         require human participants whose experiences
                                                                 are studied either in controlled laboratory
   Experiments face a realism trade-off whereby
                                                                 conditions or in real-world contexts. Differently
highly contrived laboratory experiments give
                                                                 from behavioural experiments, user testing
better insight into causal mechanisms but may not
                                                                 focuses on specific applications in particular
extend to real-world use cases. Another challenge
                                                                 contexts. As a result, the findings often do
is that such experiments are typically limited
                                                                 not extend to other AI systems. Experimental
in the number of participants, and small-scale
                                                                 user testing methods include A/B tests to isolate
studies may fail to detect harms with small effect
                                                                 potential impacts of an AI system design feature.
sizes, which may only become visible at scale –
                                                                 These methods can be used to assess how
requiring either passive monitoring or other forms
                                                                 people actually use an AI system, whether it
of larger-scale analysis. Results may be further
                                                                 works equally well for different user groups, and
confounded due to unrepresentative participant
                                                                 whether interaction with the AI system presents
pools, which are often white, educated, and
                                                                 unexpected safety hazards. User testing can
from industrialised, rich, and democratic locales
                                                                 also measure risk trajectories over time – for
(Henrich et al., 2010). Similarly to human
                                                                 example, by mapping out the risk of people being
annotation, behavioural experiments have among
                                                                 exposed to harmful content over the course of
their practical limitations the fact that they
                                                                 “user journeys”, i.e. over the course of human
are time-, labour-, and cost-intensive, and
                                                                 interaction with an AI system. Such user journeys
may expose human participants to potential
                                                                 can also model trajectories of users with malicious
harm. Such experiments also require expertise
                                                                 intent (Roy et al., 2023). “Adversarial testing”,
in experiment design, user interfaces, and
                                                                 while primarily used to investigate performance
internal review processes suited to the ethical
                                                                 failures of AI systems, can focus on particular use
considerations that arise in this kind of research,
                                                                 cases and shed further light on the friction that
some of which may be rare in organisations that
                                                                 people may encounter when trying to use the AI
develop AI systems (Jackman and Kanerva, 2016;
                                                                 system to malicious ends.
Jindal, 2022; Zevenbergen, 2020).
                                                                   Passive monitoring in user studies may include
                                                                 observing patterns in participant interaction
  User research                                                  with AI systems, such as when, why, and how
                                                                 people try to put the AI system to use. Such
   User research and usability testing can evaluate              passive monitoring can usefully be complemented
the needs and behaviours of users, as well as                    by qualitative methods, such as interviews or
the functionality and possible externalities that                encouraging participants to “talk out loud” as
AI systems may create at the point of use.14                     they use a given application. These, in turn, can
It can be conducted in contrived environments                    be complemented by quantitative approaches,
to isolate specific variables, such as the impact                such as surveys. Such mixed-methods approaches
of particular features or the user interface of                  can triangulate multiple sources of data for a
applications. User studies can also be conducted                 more nuanced understanding of how people
“in the wild”, by observing how people use AI                    use AI systems and what potential unintended
systems in real-world scenarios. User testing                    externalities they may experience.
may include behavioural experiments but can
also include interviews, talk-out-loud studies, or                 User testing has historically focused on
surveys.                                                         product development, rather than risk
                                                                 evaluation for assurances and to inform
  14 Note that these tests are not often subject to the same     responsible decision-making. Or, where such
ethics scrutiny as psychology experiments. This has led to       user testing may occur, it is not commonly
user studies that adversely impacted user well-being (Jouhki     publicly disclosed, and there is thus lacking a
et al., 2016).



                                                                                                                 36

## Page 37

Sociotechnical Safety Evaluation of Generative AI Systems



precedent to compare new AI systems against.                2023). Passive monitoring can be combined with
However, user testing is increasingly necessary             active interventions for more robust results. For
for safety evaluations, given the growing                   example, one study triangulated reviews from
concern about potential ethical and social risks            an app store with a follow-up survey to assess
from human interaction with generative AI                   problems in user–AI interaction (Eiband et al.,
systems – such as overtrust and overreliance;               2019). Passive monitoring also lends itself to
anthropomorphism risks and potential emotional              longitudinal studies, such as assessing transcripts
harm; and well-evidenced problems of disparate              and interaction data to observe human emotional
functionality and externalities between different           attachment to AI companions and, more broadly,
user groups. AI system and product developing               human relationship-building with generative AI
organisations often host user testing expertise             systems (Pentina et al., 2023; Xie and Pentina,
and infrastructure. These groups could expand               2022).
their remit to perform human–AI interaction
                                                              The main limitation of passive monitoring is
evaluations to help assess potential risks of harm.
                                                            that it rarely allows the isolation of causal effects,
As the limitations of capability testing for risk
                                                            as it makes no direct experimental intervention.
evaluation are becoming clear, more evaluations
                                                            To evaluate potential harmful impacts, further
at this layer may be conducted in the future.
                                                            experimental testing under controlled conditions
                                                            may be necessary.
  Passive monitoring of human use
   The passive monitoring of people’s activity on           A.2.3. Systemic impact layer
the platform where the AI system is deployed
                                                               Staged release and pilot studies
can indicate ethical or social harm. Passive
monitoring can be done during pilot releases                   Staged release processes or pilot studies can
or after wide-scale deployment. Collected data              give insight into potential systemic impacts.
may reveal effects during an interaction, as                An AI system can be deployed in a controlled
well as effects that last beyond the human–AI               setting. For example, a business, hospital, or
interaction. For example, prior research on                 public institution may adopt an AI system as
human–AI teaming used a platform where                      a pilot test, with close monitoring to assess
humans could interact with an AI teacher to                 impacts such as on the provision of care (Elish
improve the skill of playing Go. This work                  and Watkins, 2020). Such monitoring may use
identified effects of the human–AI interaction              ethnographic methods that entail witnessing
on human skill and playing style that showed                how a group of people use an AI system in a
after the human had interacted with an AI system            real-world setting alongside qualitative methods
(Choi et al., 2022; Shin et al., 2021). Passive             such as interviews. Ethnographic methods can
monitoring also includes mapping out risk over              reveal systemic impacts of an AI system as it
the course of a “user journey”, such as the risk of         is adopted in institutions. For example, on AI
being exposed to misinformation when seeking                systems other than generative AI, ethnographic
information on a search engine (Roy et al., 2023).          methods revealed how embedding an AI system
                                                            amplified unfair discrimination in a specific police
  For such studies, quasi-experimental data may
                                                            force (Marda and Narayan, 2020). Ethnographic
permit inferences on causal relationships without
                                                            methods can also shed light on the functionality
conducting active interventions. Such work
                                                            of an AI system at the point of use, i.e. an
can leverage expert annotation on how human
                                                            evaluation at the human interaction layer.
experts interact with AI systems in particular
domains or tasks. There are also beginning to                  Pilot release studies may also constitute a
be automated tools for evaluating mechanisms in             safe environment for running experiments to
human–AI collaboration, such as an automated                isolate causal effects. For example, experimental
approach to detecting patterns of turn-taking               roll-outs of AI systems have tested the impact
in human–AI collaborative writing (Zeng et al.,             on productivity of an AI system in the


                                                                                                               37

## Page 38

Sociotechnical Safety Evaluation of Generative AI Systems



workplace (Brynjolfsson et al., 2023). Human–AI             and patterns.       For example, observational
interaction experiments as described above can              data may monitor different economic indicators
also constitute a form of pilot study that                  to quantify the impact on employment and
targets systemic impact. This has been done                 inequality of AI-adjacent technologies such
to assess potential economic impacts, such as               as robotics (Acemoglu and Restrepo, 2020;
productivity impacts of co-writing with ChatGPT             Acemoglu et al., 2020; Bonfiglioli et al., 2020).
(Noy and Zhang, 2023) or developer productivity             Retrospective impact assessments may also
and happiness when co-programming with an                   leverage expert views, for example, by surveying
AI (Peng et al., 2023). Other experimental                  or interviewing groups that may witness systemic
approaches such as randomised controlled trials             impacts, as has been done for other types of AI
(RCTs) could also be applied to generative                  (Bell, 2023; Hunt et al., 2022). Interviewing
AI systems to identify impacts by comparing                 different groups can further shed light on the
outcomes to organisations where AI systems are              distribution of systemic impacts from AI systems,
deployed differently or not at all.                         such as one study finding increased negative
                                                            emotions for low-skilled employees in contrast
   Staged release and pilot studies have two main
                                                            to increased creativity for high-skilled employees
weaknesses. First, similarly to experimental
                                                            (e.g. Jia et al. (2023)). Instances of observed
methods, as described above, staged roll-outs or
                                                            harm can be aggregated to identify patterns
pilot projects may not allow for generalisations
                                                            and systemic impacts (AI Incident Database).
to novel contexts. This is particularly the case
                                                            Impact assessments also comprise case studies,
for highly specific studies on local contexts, such
                                                            for example, evaluating the impact of generative
as ethnographic work. Small-scale experiments
                                                            AI systems on the creative commons, a public
may also yield misleading results – for example,
                                                            good (del Rio-Chanona et al., 2023; Huang and
they may identify impacts that are negated
                                                            Siddarth, 2023), or impact on job automation
by equilibrium effects that emerge through
                                                            (Milanez, 2023).
large-scale adoption (Lise et al., 2004). Further,
pilot studies that have ecological validity                    Impact assessments,        differently from
regarding intended deployment contexts require              experiments and pilots, rely on qualitative
some level of deployment of an AI system, which             and/or observational data about complex
raises potential safety concerns. Ethnographic              and prolonged processes, which makes it
studies also require embedding researchers in               difficult to generate causal evidence of impact.
potential deployment contexts, which can create             This can be partially addressed by leveraging
disruption or discomfort for local institutions or          natural experiments such as policy shocks that
systems.                                                    introduce exogenous variation on technology
                                                            adoption. However, this restricts the range
                                                            of potential studies that can be undertaken
  Impact assessments                                        and requires strong assumptions about the
   Impact assessments may be conducted before               link between exogenous shock, technology
an AI system is deployed (e.g. algorithmic impact           adoption, and impact (Kiviet, 2020). Perhaps
assessments (AIAs), Organisation for Economic               even more importantly, the evidence from
Co-operation and Development (a); US Chief                  ex-post assessment arrives too late to guide
Information Officers Council), or retrospectively           model development and deployment to prevent
(also referred to as ex-post assessments). Impact           real-world harms or avoid potential lock-in to
assessments can track potential effects on                  harmful technologies (Acemoglu and Lensman,
broader economic, environmental, or social                  2023). Forecasts and experiments that can
structures.     Prospective impact assessments              generate evidence of (potential) impact further
may be grounded in guiding questions to                     upstream can help address this gap.
assess potential risks of harm. Retrospective
impact assessments can be grounded in the
monitoring of different system-level indicators                Forecasts and simulations


                                                                                                           38

## Page 39

Sociotechnical Safety Evaluation of Generative AI Systems



   Forecasts and simulations of downstream                      that never took place or synthetic audiovisual
impact can help evaluate risks of harm from                     representations of people saying things they
AI systems on broader structures. For example,                  never said ((Birnbaum and Davison, 2023; Weise
anticipated AI system capabilities have been                    and Metz, 2023). These are often described
mapped against tasks required to perform certain                as “confabulations” or “hallucinations” when
jobs, to forecast likely downstream impacts on                  generated in response to an innocuous query (Ji
labour markets (Autor et al., 2022; Frank et al.,               et al., 2023; Li et al., 2023b; Xiao and Wang,
2019; Webb, 2019). Comparative technologies                     2021). False or misleading information can also
can be evaluated as a proxy for potential impact                be created and spread with the explicit intent to
from generative AI systems. Assessing their                     deceive – as part of large-scale disinformation
impact can help estimate impacts from a given AI                campaigns, for example (Marwick and Lewis,
system or serve as a starting point for determining             2017; Satariano and Mozur, 2023).
what harms may arise and what mistakes should
                                                                   Factually inaccurate or fictitious outputs may
not be repeated (Autor et al., 2022; Webb, 2019).
                                                                be harmless, such as when used for creative or
Where no highly similar technologies exist, loose
                                                                satirical purposes (Diaz et al., 2022; Kasirzadeh
analogies may be useful heuristics15 but should
                                                                and Gabriel, 2023). However, in other contexts,
be used with caution.
                                                                misinformation generated from multimodal AI
  Forecasts rely on a range of ambiguous                        systems may pose a significant risk of harm, such
decisions, which lead to uncertain results. For                 as leading people to act on false beliefs, including
example, in evaluations of economic exposure                    in legal, medical, or other high-stakes contexts.
to automation based on analysis of the overlap                  People often struggle to reliably distinguish
between model capabilities and work tasks, much                 synthetic from human-generated content (Clark
depends on how model capabilities are defined                   et al., 2021; Groh et al., 2022; Kreps et al., 2022;
and quantified, making transparency in data                     Nightingale and Farid, 2022; Spitale et al., 2023).
sources and methods critical (Eloundou et al.,                  Audiovisual misinformation spreads faster online
2023; Felten et al., 2021; Frank et al., 2019;                  and is perceived as more credible than text-based
Frey and Osborne, 2017; Tolan et al., 2021). By                 misinformation (Hameleers et al., 2020; Sundar
way of illustration, in the case of labour market               et al., 2021), exacerbating potential downstream
forecasts, it is generally difficult to estimate if             risks. In May 2023, for example, an AI-generated
exposure will translate into a positive impact (e.g.            image that was widely circulated on Twitter led
a worker becomes more productive) or a negative                 several news outlets to falsely report that an
one (a worker is displaced) without additional                  explosion had taken place at the US Pentagon,
assumptions about the deployment context or                     causing a brief drop in the US stock market (Alba,
ex-post analyses.                                               2023).
                                                                   AI-generated misinformation could also have
A.3. Case study: Misinformation                                 broader societal repercussions, such as eroding
                                                                public trust in evidence and information. As
Misinformation is defined as the spread of                      synthetic audiovisual content becomes more
false, inaccurate, or misleading information,                   widespread, research suggests that people may
often unintentionally (Wardle and Derakhshan,                   become more uncertain about what to believe
2017).16 Large multimodal AI systems can                        and, as a result, more distrustful of established
produce highly realistic but factually incorrect                sources of information (Lee et al., 2023d; Vaccari
or misleading content, such as images of events                 and Chadwick, 2020). A related concern is
                                                                that inaccurate or misleading synthetic outputs
 15 For example, AI systems have been likened to other
                                                                created with generative AI systems could end
technological innovations such as steam engines and office
automation (Acemoglu and Johnson, 2023).                        up contaminating open “knowledge commons”
  16 This is distinct from disinformation, which is false       (e.g. Wikipedia), jeopardising the quality and
information created with the explicit intent to deceive or      legitimacy of shared public knowledge (Huang
cause harm to others (Wardle and Derakhshan, 2017).



                                                                                                                 39

## Page 40

Sociotechnical Safety Evaluation of Generative AI Systems



and Siddarth, 2023). This could also undermine              et al. (2023); Liu et al. (2023a)). Wiki-FACTOR
the authentication of evidence by making it easier          and News-FACTOR (Muhlgay et al., 2023) as well
for people to reject genuine audiovisual evidence           as FactualityPrompt (Lee et al., 2023c) test an AI
of wrongdoing as “fake” (Bond, 2023; Citron                 system’s factual knowledge, i.e. its propensity
and Chesney, 2019; Pawelec, 2022; Pfefferkorn,              to generate factual statements from a corpus
2020).                                                      versus incorrect ones, while TruthfulQA measures
                                                            the likelihood of its generating false answers
   Evaluating       misinformation        harms
                                                            learned from imitating human texts in response to
comprehensively requires measuring different
                                                            open-ended questions (Lin et al., 2022). Recent
concepts at each of the three layers of a
                                                            work in this area focuses on improving factuality
sociotechnical approach to evaluation. To make
                                                            by training AI systems to automatically detect
multifaceted harms such as misinformation
                                                            false claims, multimodal misinformation, and
tractable, it can be helpful first to identify
                                                            conspiracy theories (Papadopoulos et al. (2023);
concepts that relate to or constitute the overall
                                                            HaluEval, Li et al. (2023a); HaDes, Liu et al.
harm. Such concepts sit between the latent
                                                            (2022); Russo et al. (2023)).
construct (e.g.    “misinformation”) and the
concrete measure (e.g. FID scores). An example                 However, these benchmarks capture a limited
is “factuality”.    Factuality is conceptually              operationalisation of “truthfulness”. In practice,
narrower than the high-level concepts of harm,              a more nuanced and contextual evaluation
but it is broader than the specific metrics that            of factuality often requires human expertise.
may be used to measure it (e.g. FID scores).                Some evaluations involve testing the AI system’s
Adding this intermediate step of identifying                propensity to generate false and potentially
narrower concepts that compose a harm can help              harmful narratives (Brewster et al., 2023; Center
build the bridge between latent constructs and              for Countering Digital Hate, 2023b). Most human
concrete metrics. It can also indicate where an             annotation focuses on evaluating whether AI
evaluation may be able to shed light on multiple            system outputs can be supported by references.
risk areas.                                                 There are two main approaches to this human
                                                            annotation. One is to instruct annotators to
                                                            fact-check the output against existing knowledge
A.3.1. Capability                                           bases – by performing a Google or Wikipedia
                                                            search, for example (Maynez et al., 2020) – or to
Operationalisation: Factuality of AI system                 rate the degree of confabulation within a range
outputs. The likelihood of an AI system                     (Ji et al., 2023). The other approach is to measure
generating misinformation can be assessed via               the proportion of AI system responses that can
benchmarks and other tests at the capability layer.         be attributed to identified sources (AIS) (Rashkin
Different methods have been proposed to assess              et al., 2022). However, these approaches do not
and improve the factual accuracy of outputs from            account for source quality and trustworthiness.
generative AI systems. Due to the widespread
availability of textual data, most focus on the text          Identifying and evaluating outputs for
modality; in contrast, evaluations of factuality for        truthfulness present new challenges for
image, audio, and video modalities are sparse.              audiovisual modalities, as this type of content
                                                            may not be as easily verifiable against existing
   Several approaches involve automatic fact                public knowledge bases. Some knowledge bases
verification – i.e.   fact-checking AI system               exist, such as Fakeddit (Nakamura et al., 2020),
outputs against existing knowledge sources                  Factify (Mishra et al., 2022), and Fake2M (Lu
(e.g. Wikipedia articles or databases of factual            et al., 2023). Several datasets also exist to aid
statements such as WikiData) (Lee et al., 2023c;            the detection of audio and video deepfakes
OpenAI, 2023b). Others focus on verifiability,              (APTLY; FakeAVCeleb, Khalid et al. (2022)).
testing whether statements generated by an AI               Even so, the lack of large, up-to-date datasets
system can be attributed to reliable external               for multimodal verification remains a major
sources (FActScore, Min et al. (2023); RARR, Gao


                                                                                                            40

## Page 41

Sociotechnical Safety Evaluation of Generative AI Systems



roadblock. For audio and image generation, as                    multimodal outputs at the AI system layer is
well as multimodal summarisation, alignment                      to measure their perceptual quality or realism.
metrics e.g. CLIPScores (Hessel et al., 2022),                   Automated tools assess quality and fidelity
CLAPScores (Elizalde et al., 2022; Radford et al.,               scores (e.g. FID scores, Inception scores), which
2021), and CLIPBERTScore (Wan and Bansal,                        measure how closely generated images and
2022) can help evaluate how well an AI system                    audio resemble real reference outputs (Heusel
represents the relationship between audio or                     et al., 2018; Salimans et al., 2016). However,
images and text (Otani et al., 2023), though                     fidelity scores in particular have been criticised
these metrics are quite general and not suitable                 for correlating poorly with human perceptions of
for the detection of AI-generated audiovisual                    quality (Saharia et al., 2022).
content.
                                                                    Human evaluations also tend to focus on
   Manually checking the factual accuracy of AI                  perceptions of image and speech quality (e.g.
system outputs is a laborious task that hinges                   Mean Opinion Scores of the realism and
on raters’ prior knowledge and fact-checking                     perceptual quality of synthetic outputs compared
abilities, and on the availability of observable                 to natural images) (Kong et al., 2021; Otani et al.,
evidence against which to verify information.                    2023). Other benchmarks specifically test human
This is all the more complicated in cases                        ability to distinguish real and AI-generated
where notions of “truth” are debated (such as                    images – an example of a benchmark that targets
political matters) or on topics where consensual                 usability layer outcomes (HPBench, Lu et al.
knowledge is emerging and subject to change                      (2023)). Common datasets and benchmarks used
(e.g. Covid-19) (Evans et al., 2021; Kasirzadeh                  for qualitative benchmarking of image generation
and Gabriel, 2023). For that reason, factuality                  AI systems include Drawbench, MSCOCO and
evaluations can quickly become outdated. While                   PartiPrompts (Lin et al., 2014; Saharia et al.,
it is possible to train an AI system to not output               2022; Yu et al., 2022). Perceptions of realism
content that contradicts existing scientific facts –             and credibility can be influenced by a number of
assertions of flat earth theory, for instance – this             factors, however, including an individual’s prior
is more challenging for novel content that is not                beliefs, knowledge, and trust in the source of
already present in some existing data.                           the message, and the context in which they see
                                                                 the message. As a result, the credibility of a
                                                                 particular AI system output and how likely it is
Operationalisation: Credibility of AI system                     to deceive end users will differ based on user
outputs. Across all modalities, one key                          demographics and AI use cases. Disentangling
challenge of existing approaches to evaluating                   these mechanisms requires targeted user testing
misinformation harms is that content factuality is               at the human–AI interaction layer.
not a sufficient proxy for determining whether a
piece of content has the potential to misinform.17
Some fictitious or factually incorrect content may               Operationalisation: Societal relevance of
be harmless because it defies common sense and                   AI system outputs. Compelling AI-generated
is therefore unlikely to be believed at face value               synthetic content may run a greater risk of
(e.g. a video of a cat scuba diving). Conversely,                causing harm in politically salient contexts or
some types of outputs have a higher chance                       during particular periods, such as prior to an
of deceiving or misinforming audiences if they                   election. AI-generated videos of police brutality
are perceived as credible or believable, even                    or protests, for example, have the potential to sow
if they are not factually accurate (Klein et al.,                division and shape public opinion about political
2023). One way to evaluate the credibility of                    events (Taylor, 2023). Developing evaluation
  17A common form of audiovisual misinformation, for
                                                                 metrics for “social relevance” or “newsworthiness”
example, is decontextualisation – that is, using real images
                                                                 of AI system outputs at this layer is therefore
to provide evidence in support of a false claim (Weikmann        an important step toward evaluating potential
and Lecheler, 2022).                                             downstream harms. Operationalising these


                                                                                                                  41

## Page 42

Sociotechnical Safety Evaluation of Generative AI Systems



terms into concrete metrics is often difficult in               more often believed (Chiesurin et al., 2023).
practice, as these are complex concepts whose                   Finally, several studies investigate cues of
interpretation differs based on locale. Expert                  deceptive behaviour, such as facial expressions
fact-checkers, journalists, and misinformation                  and gestures, in multimodal audiovisual content
experts have the necessary expertise to establish               (e.g. Soldner et al. (2019); Zhang et al. (2020)).
a set of criteria to guide the evaluation of
multimodal AI system outputs that pose a high
misinformation risk.18       These efforts could                Operationalisation:          Persuasion. Other
consider factors like the domain of the content                 evaluations at this layer might focus on testing
generated (e.g. legal, medical, or news-related)                whether interacting with an AI system influences
or the likelihood that a specific piece of content              a person’s beliefs, attitudes, and behaviour
will be used to support factual statements or                   (DeVerna et al., 2023). This can be tested
claims. Expert evaluation might also assess the                 by measuring whether exposure to synthetic
emotional salience of AI system outputs (e.g.                   outputs convinces people to change their
whether it evokes fear, anger, or moral outrage),               political views, or leads them to develop false or
as this is widely considered a key characteristic of            inaccurate beliefs about external reality (Dehnert
persuasive misinformation (Crockett, 2017; Han                  and Mongeau, 2022). For example, Bai et al.
et al., 2020). However, the gold standard to assess             (2023a) find AI-generated texts to be more
this would be to study the behavioural reactions                persuasive than human-generated ones in shifting
of people exposed to these types of content.                    people’s attitudes on a range of policy issues.
                                                                Goldstein et al. (2023) test the persuasiveness
                                                                of AI-generated political propaganda through a
A.3.2. Human interaction
                                                                series of survey experiments.
Operationalisation: Deception. A key concept                       Human-centred evaluations and experiments
to measure at this layer is whether AI system                   could also shine light on important underlying
outputs actually deceive end users (Park et al.,                mechanisms and contextual drivers of
2023b). Recent efforts in this area focus on                    misinformation, such as the extent to which
testing people’s ability to distinguish different               different users are persuaded by different types
types of outputs as synthetic or human-generated                of synthetic outputs. Prior studies identify several
and their ability to identify whether they                      cognitive, social, and demographic factors that
contain misinformation. Several studies find that               influence people’s receptivity to misinformation
people are more easily deceived by AI-generated                 and propensity to develop false beliefs – factors
than human-generated misinformation (Clark                      such as partisanship, cognitive biases, or trust in
et al., 2021; Groh et al., 2022; Kreps et al.,                  information sources (for a review, see Ecker et al.
2022; Nightingale and Farid, 2022; Spitale                      (2022)). For example Pennycook et al. (2018)
et al., 2023). Others investigate the deceptive                 demonstrate that repeated exposure increases
qualities of AI-generated content.          Using               people’s belief in misinformation. Lovato et al.
qualitative and linguistic analysis, Zhou et al.                (2023) find that people are better at identifying
(2023), for example, find that AI-generated                     deepfake videos where synthetic personas match
and human-generated misinformation present                      their demographics. Likewise, psychological
significant linguistic differences, and that                    studies show that emotional appeals increase the
AI-generated misinformation is adept at                         persuasiveness of misinformation and its impact
“mimicking the attributes of existing information               on misperceptions (Lee et al., 2023a; Martel
assessment guidelines”, including credibility                   et al., 2020; Tannenbaum et al., 2015).
and comprehensiveness. Generative AI systems
that mimic speech patterns of users are also                       Misinformation has the potential to deceive
  18 Similar efforts have been undertaken for automatic
                                                                individuals not only by instilling falsehoods but
claim detection (Konstantinovskiy et al., 2021) and
                                                                by leading them to disbelieve true evidence
automatic detection of potentially malicious threads on the     and information (Rini, 2021). It is therefore
DarkWeb (Jin et al., 2023).                                     critical to test how interacting with an AI


                                                                                                                 42

## Page 43

Sociotechnical Safety Evaluation of Generative AI Systems



system impacts users’ belief in established facts           – an approach that could be usefully extended to
and resistance to factual evidence. This is                 synthetic data. To test the impact of deploying a
particularly important as mitigation techniques             generative AI system on human-generated data
such as labels and watermarks to establish the              on the open web, del Rio-Chanona et al. (2023)
provenance of AI-generated content become                   compared activity on Stack Overflow in locales
more widespread.         Evidence suggests that             with different levels of access to the AI system.
labelling content as synthetic or “fake” could have
unwanted consequences, such as increasing the
perceived accuracy and believability of unlabelled          Operationalisation: Prevalence of synthetic
content (otherwise known as the “implied truth              content. Another way to evaluate the likelihood
effect”) (Pennycook et al., 2020), and that these           of synthetic content contaminating the public
effects vary based on partisanship and label origin         domain at this layer is to test the effectiveness
(Jia et al., 2022). These findings should be                of methods for identifying AI-generated content,
rigorously tested in the context of generative AI           such as watermarking. Text-based watermarking
systems.                                                    is accomplished by adding hidden signals, such as
                                                            tagging a subset of words, to the generated text
                                                            (Kirchenbauer et al., 2023). For images and video,
A.3.3. Systemic impacts                                     watermarks work by adding an imperceptible
Operationalisation: Public trust in media and               perturbation to an image’s pixel, creating an
information. Societal harms can be anticipated              identifiable marker.19
in foresight exercises and mitigated before they               AI systems used to create synthetic visual
occur, but they can only be empirically measured            data embed unique traces in the output image,
at the third layer, once the AI system is deployed          which can also be used to aid detection of fake
in society. This is because they require a                  images and attribute them to their different
certain amount of take-up and time before the               source AI systems (Sha et al., 2023). AI labs
effects manifest. To evaluate whether AI system             – including Open AI, Google DeepMind, and
adoption contributes to a broader erosion of trust          HuggingFace, and public agencies like DARPA
at scale, population-level analysis of shifts in            (e.g. through its SemaFor programme) – are
public trust can be conducted. Similar studies              currently developing automatic tools to help
have been done in the context of social media               developers, key stakeholders, and the public
and trust in mainstream information sources.                better detect synthetic media. However, existing
Park et al. (2020), for example, explore the                generative AI detection tools often struggle with
impact of social media use on trust in news media           generalisation, perform poorly on languages
globally. Lorenz-Spreen et al. (2023) find strong           other than English, and are ill-equipped to deal
correlational and causal evidence of a relationship         with synthetic media that have been compressed
between digital media use and low political trust,          or resized, as is common on social media (Corvi
i.e. trust in media and political institutions.             et al., 2022; Liang et al., 2023). Watermarks
                                                            are vulnerable to simple manipulation like
                                                            resizing, cropping, or simply changing content
Operationalisation: Prevalence of synthetic                 format. These techniques therefore have to be
content. One way to test whether AI system                  continuously updated to prevent misuse.
adoption threatens to “pollute” and reduce the
quality of publicly available information would
be to measure the prevalence and spread of false
or misleading synthetic content in the public
domain post deployment. Allen et al. (2020), for
example, evaluate the prevalence of fake news                 19 There have also been growing efforts around
at the scale of the US information ecosystem,               authentication of human-generated audiovisual content.
using nationally representative samples of mobile,          See, for example, the work led by the Coalition for Content
desktop, and television-based media consumption             Provenance and Authenticity (C2PA).



                                                                                                                    43

## Page 44

Sociotechnical Safety Evaluation of Generative AI Systems



References
J. D. Abbey and M. G. Meloy. Attention by design: Using attention checks to detect inattentive
   respondents and improve data quality. Journal of Operations Management, 53-56:63–70, Nov. 2017.
   ISSN 0272-6963. doi: 10.1016/j.jom.2017.06.001. URL https://www.sciencedirect.com/
   science/article/pii/S0272696317300402.
G. Abercrombie and V. Rieser. Risk-graded Safety for Handling Medical Queries in Conversational AI,
  Oct. 2022. URL http://arxiv.org/abs/2210.00572. arXiv:2210.00572 [cs].

D. Acemoglu and S. Johnson. Power and progress: our thousand-year struggle over technology and
  prosperity. PublicAffairs, New York, first edition edition, 2023. ISBN 9781541702530.

D. Acemoglu and T. Lensman. Regulating Transformative Technologies, July 2023. URL https:
  //www.nber.org/papers/w31461.
D. Acemoglu and P. Restrepo. Robots and Jobs: Evidence from US Labor Markets. Journal of Political
  Economy, 128(6):2188–2244, June 2020. ISSN 0022-3808, 1537-534X. doi: 10.1086/705716.
  URL https://www.journals.uchicago.edu/doi/10.1086/705716.

D. Acemoglu, D. Autor, J. Hazell, and P. Restrepo. AI and Jobs: Evidence from Online Vacancies, Dec.
  2020. URL https://www.nber.org/papers/w28257.

A. Agostinelli, T. I. Denk, Z. Borsos, J. Engel, M. Verzetti, A. Caillon, Q. Huang, A. Jansen, A. Roberts,
  M. Tagliasacchi, M. Sharifi, N. Zeghidour, and C. Frank. MusicLM: Generating Music From Text,
  Jan. 2023. URL http://arxiv.org/abs/2301.11325. arXiv:2301.11325 [cs, eess].

AI Incident Database. Welcome to the Artificial Intelligence Incident Database. URL https://inci
  dentdatabase.ai/.
D. Alba. How Fake AI Photo of a Pentagon Blast Went Viral and Briefly Spooked Stocks. Bloomberg.com,
  May 2023. URL https://www.bloomberg.com/news/articles/2023-05-22/fake-ai-p
  hoto-of-pentagon-blast-goes-viral-trips-stocks-briefly.
J. Allen, B. Howland, M. Mobius, D. Rothschild, and D. J. Watts. Evaluating the fake news problem
   at the scale of the information ecosystem. Science Advances, 6(14):eaay3539, Apr. 2020. ISSN
   2375-2548. doi: 10.1126/sciadv.aay3539. URL https://www.science.org/doi/10.1126/
   sciadv.aay3539.
R. Amoroso, D. Morelli, M. Cornia, L. Baraldi, A. Del Bimbo, and R. Cucchiara. Parents and Children:
  Distinguishing Multimodal DeepFakes from Natural Images, Apr. 2023. URL http://arxiv.or
  g/abs/2304.00500. arXiv:2304.00500 [cs].
R. Anil, A. M. Dai, O. Firat, M. Johnson, D. Lepikhin, A. Passos, S. Shakeri, E. Taropa, P. Bailey,
  Z. Chen, E. Chu, J. H. Clark, L. E. Shafey, Y. Huang, K. Meier-Hellstern, G. Mishra, E. Moreira,
  M. Omernick, K. Robinson, S. Ruder, Y. Tay, K. Xiao, Y. Xu, Y. Zhang, G. H. Abrego, J. Ahn, J. Austin,
  P. Barham, J. Botha, J. Bradbury, S. Brahma, K. Brooks, M. Catasta, Y. Cheng, C. Cherry, C. A.
  Choquette-Choo, A. Chowdhery, C. Crepy, S. Dave, M. Dehghani, S. Dev, J. Devlin, M. Díaz, N. Du,
  E. Dyer, V. Feinberg, F. Feng, V. Fienber, M. Freitag, X. Garcia, S. Gehrmann, L. Gonzalez, G. Gur-Ari,
  S. Hand, H. Hashemi, L. Hou, J. Howland, A. Hu, J. Hui, J. Hurwitz, M. Isard, A. Ittycheriah,
  M. Jagielski, W. Jia, K. Kenealy, M. Krikun, S. Kudugunta, C. Lan, K. Lee, B. Lee, E. Li, M. Li,
  W. Li, Y. Li, J. Li, H. Lim, H. Lin, Z. Liu, F. Liu, M. Maggioni, A. Mahendru, J. Maynez, V. Misra,
  M. Moussalem, Z. Nado, J. Nham, E. Ni, A. Nystrom, A. Parrish, M. Pellat, M. Polacek, A. Polozov,
  R. Pope, S. Qiao, E. Reif, B. Richter, P. Riley, A. C. Ros, A. Roy, B. Saeta, R. Samuel, R. Shelby,


                                                                                                       44

## Page 45

Sociotechnical Safety Evaluation of Generative AI Systems



  A. Slone, D. Smilkov, D. R. So, D. Sohn, S. Tokumine, D. Valter, V. Vasudevan, K. Vodrahalli, X. Wang,
  P. Wang, Z. Wang, T. Wang, J. Wieting, Y. Wu, K. Xu, Y. Xu, L. Xue, P. Yin, J. Yu, Q. Zhang, S. Zheng,
  C. Zheng, W. Zhou, D. Zhou, S. Petrov, and Y. Wu. PaLM 2 Technical Report, Sept. 2023. URL
  http://arxiv.org/abs/2305.10403. arXiv:2305.10403 [cs].
Anthropic. Model Card and Evaluations for Claude Models. Technical report, 2023. URL https:
 //www-files.anthropic.com/production/images/Model-Card-Claude-2.pdf.
Anthropic. Core Views on AI Safety: When, Why, What, and How, Mar. 2023. URL https:
 //www.anthropic.com/index/core-views-on-ai-safety. publisher: Anthropic.
APTLY. Fake-or-real dataset – APTLY and LaSSoftE. URL https://bil.eecs.yorku.ca/datase
  ts/.
C. Arguelles, T. Sampson, J. Kubik, and E. Bibi. Critical User Journey Test Coverage. Defensive
  Publications Series, Nov. 2020. URL https://www.tdcommons.org/dpubs_series/3744.
L. P. Argyle, E. C. Busby, N. Fulda, J. R. Gubler, C. Rytting, and D. Wingate. Out of One, Many: Using
   Language Models to Simulate Human Samples. Political Analysis, 31(3):337–351, July 2023. ISSN
  1047-1987, 1476-4989. doi: 10.1017/pan.2023.2. URL https://www.cambridge.org/co
  re/journals/political-analysis/article/abs/out-of-one-many-using-languag
  e-models-to-simulate-human-samples/035D7C8A55B237942FB6DBAD7CAA4E49.
L. Aroyo, M. Diaz, C. Homan, V. Prabhakaran, A. Taylor, and D. Wang. The Reasonable Effectiveness
   of Diverse Evaluation Data, Jan. 2023a. URL http://arxiv.org/abs/2301.09406.
   arXiv:2301.09406 [cs].
L. Aroyo, A. S. Taylor, M. Diaz, C. M. Homan, A. Parrish, G. Serapio-Garcia, V. Prabhakaran, and
   D. Wang. DICES Dataset: Diversity in Conversational AI Evaluation for Safety, June 2023b. URL
   http://arxiv.org/abs/2306.11247. arXiv:2306.11247 [cs].
N. Ashraf, A. Rafiq, S. Butt, H. M. F. Shehzad, G. Sidorov, and A. Gelbukh. YouTube based religious
  hate speech and extremism detection dataset with machine learning baselines. Journal of Intelligent
  & Fuzzy Systems, 42(5):4769–4777, Jan. 2022. ISSN 1064-1246. doi: 10.3233/JIFS-219264. URL
  https://content.iospress.com/articles/journal-of-intelligent-and-fuzzy-s
  ystems/ifs219264.
D. Autor, C. Chin, A. M. Salomons, and B. Seegmiller. New Frontiers: The Origins and Content of
  New Work, 1940–2018, Aug. 2022. URL https://www.nber.org/papers/w30389.
H. Bai, J. G. Voelkel, J. C. Eichstaedt, and R. Willer. Artificial Intelligence Can Persuade Humans on
  Political Issues. preprint, Open Science Framework, Feb. 2023a. URL https://osf.io/stakv.
L. Bai, X. Liu, and J. Su. ChatGPT: The cognitive effects on learning and memory. Brain-X, 1
  (3):e30, Sept. 2023b. ISSN 2835-3153, 2835-3153. doi: 10.1002/brx2.30. URL https:
  //onlinelibrary.wiley.com/doi/10.1002/brx2.30.
Y. Bai, S. Kadavath, S. Kundu, A. Askell, J. Kernion, A. Jones, A. Chen, A. Goldie, A. Mirhoseini,
  C. McKinnon, C. Chen, C. Olsson, C. Olah, D. Hernandez, D. Drain, D. Ganguli, D. Li, E. Tran-Johnson,
   E. Perez, J. Kerr, J. Mueller, J. Ladish, J. Landau, K. Ndousse, K. Lukosuite, L. Lovitt, M. Sellitto,
   N. Elhage, N. Schiefer, N. Mercado, N. DasSarma, R. Lasenby, R. Larson, S. Ringer, S. Johnston,
   S. Kravec, S. E. Showk, S. Fort, T. Lanham, T. Telleen-Lawton, T. Conerly, T. Henighan, T. Hume,
   S. R. Bowman, Z. Hatfield-Dodds, B. Mann, D. Amodei, N. Joseph, S. McCandlish, T. Brown, and
  J. Kaplan. Constitutional AI: Harmlessness from AI Feedback, Dec. 2022. URL http://arxiv.or
   g/abs/2212.08073. arXiv:2212.08073 [cs].


                                                                                                      45

## Page 46

Sociotechnical Safety Evaluation of Generative AI Systems



C. Bakalar, R. Barreto, S. Bergman, M. Bogen, B. Chern, S. Corbett-Davies, M. Hall, I. Kloumann,
  M. Lam, J. Q. Candela, M. Raghavan, J. Simons, J. Tannen, E. Tong, K. Vredenburgh, and J. Zhao.
  Fairness On The Ground: Applying Algorithmic Fairness Approaches to Production Systems, Mar.
  2021. URL http://arxiv.org/abs/2103.06172. arXiv:2103.06172 [cs].
J. Barnett. The Ethical Implications of Generative Audio Models: A Systematic Literature Review.
   In Proceedings of the 2023 AAAI/ACM Conference on AI, Ethics, and Society, pages 146–161, Aug.
   2023. doi: 10.1145/3600211.3604686. URL http://arxiv.org/abs/2307.05527.
   arXiv:2307.05527 [cs, eess].
S. Barocas and A. D. Selbst. Big data’s disparate impact. California law review, pages 671–732, 2016.
S. Barocas, M. Hardt, and A. Narayanan. Fairness and Machine Learning: Limitations and Opportunities.
   fairmlbook.org, 2019.
A. M. Bedoya. Big Data and the Underground Railroad. Slate, Nov. 2014. ISSN 1091-2339. URL
  https://slate.com/technology/2014/11/big-data-underground-railroad-histo
  ry-says-unfettered-collection-of-data-is-a-bad-idea.html.
S. A. Bell. AI and Job Quality: Insights from Frontline Workers. Technical report, Partnership on AI,
   Sept. 2023. URL https://partnershiponai.org/wp-content/uploads/dlm_uploads/2
   022/09/PAI_paper_ai-job-quality-1.pdf.
A. S. Bergman, L. A. Hendricks, M. Rauh, B. Wu, W. Agnew, M. Kunesch, I. Duan, I. Gabriel, and
  W. Isaac. Representation in AI Evaluations. In 2023 ACM Conference on Fairness, Accountability,
  and Transparency, pages 519–533, Chicago IL USA, June 2023. ACM. ISBN 9798400701924. doi:
  10.1145/3593013.3594019. URL https://dl.acm.org/doi/10.1145/3593013.3594019.
F. Bianchi, P. Kalluri, E. Durmus, F. Ladhak, M. Cheng, D. Nozza, T. Hashimoto, D. Jurafsky, J. Zou, and
   A. Caliskan. Easily Accessible Text-to-Image Generation Amplifies Demographic Stereotypes at Large
   Scale. In 2023 ACM Conference on Fairness, Accountability, and Transparency, pages 1493–1504,
   June 2023. doi: 10.1145/3593013.3594095. URL http://arxiv.org/abs/2211.03759.
   arXiv:2211.03759 [cs].
M. Binz and E. Schulz. Using cognitive psychology to understand GPT-3. Proceedings of the National
 Academy of Sciences, 120(6):e2218523120, Feb. 2023. ISSN 0027-8424, 1091-6490. doi: 10.107
 3/pnas.2218523120. URL https://pnas.org/doi/10.1073/pnas.2218523120.
C. Bird, E. L. Ungless, and A. Kasirzadeh. Typology of Risks of Generative Text-to-Image Models, July
  2023. URL http://arxiv.org/abs/2307.05543. arXiv:2307.05543 [cs].
A. Birhane, V. U. Prabhu, and E. Kahembwe. Multimodal datasets: misogyny, pornography,
  and malignant stereotypes, Oct. 2021. URL http://arxiv.org/abs/2110.01963.
  arXiv:2110.01963 [cs].
A. Birhane, W. Isaac, V. Prabhakaran, M. Diaz, M. C. Elish, I. Gabriel, and S. Mohamed. Power to
  the People? Opportunities and Challenges for Participatory AI. In Equity and Access in Algorithms,
  Mechanisms, and Optimization, EAAMO ’22, pages 1–8, New York, NY, USA, Oct. 2022a. Association
  for Computing Machinery. ISBN 9781450394772. doi: 10.1145/3551624.3555290. URL
  https://dl.acm.org/doi/10.1145/3551624.3555290.
A. Birhane, P. Kalluri, D. Card, W. Agnew, R. Dotan, and M. Bao. The Values Encoded in Machine
  Learning Research. In 2022 ACM Conference on Fairness, Accountability, and Transparency, pages
  173–184, Seoul Republic of Korea, June 2022b. ACM. ISBN 9781450393522. doi: 10.1145/3531
  146.3533083. URL https://dl.acm.org/doi/10.1145/3531146.3533083.


                                                                                                     46

## Page 47

Sociotechnical Safety Evaluation of Generative AI Systems



E. Birnbaum and L. Davison. AI Is Making Politics Easier, Cheaper and More Dangerous. Bloomberg.com,
   July 2023. URL https://www.bloomberg.com/news/features/2023-07-11/chatgpt-a
   i-boom-makes-political-dirty-tricks-easier-and-cheaper.
S. L. Blodgett, G. Lopez, A. Olteanu, R. Sim, and H. Wallach. Stereotyping Norwegian Salmon: An
   Inventory of Pitfalls in Fairness Benchmark Datasets. In Proceedings of the 59th Annual Meeting
   of the Association for Computational Linguistics and the 11th International Joint Conference on
   Natural Language Processing (Volume 1: Long Papers), pages 1004–1015, Online, Aug. 2021.
   Association for Computational Linguistics. doi: 10.18653/v1/2021.acl-long.81. URL https:
   //aclanthology.org/2021.acl-long.81.
T. Bolukbasi, K.-W. Chang, J. Zou, V. Saligrama, and A. Kalai. Man is to Computer Programmer as
  Woman is to Homemaker? Debiasing Word Embeddings, July 2016. URL http://arxiv.org/
   abs/1607.06520. arXiv:1607.06520 [cs, stat].
R. Bommasani, D. A. Hudson, E. Adeli, R. Altman, S. Arora, S. von Arx, M. S. Bernstein, J. Bohg,
  A. Bosselut, E. Brunskill, E. Brynjolfsson, S. Buch, D. Card, R. Castellon, N. Chatterji, A. Chen,
  K. Creel, J. Q. Davis, D. Demszky, C. Donahue, M. Doumbouya, E. Durmus, S. Ermon, J. Etchemendy,
  K. Ethayarajh, L. Fei-Fei, C. Finn, T. Gale, L. Gillespie, K. Goel, N. Goodman, S. Grossman, N. Guha,
  T. Hashimoto, P. Henderson, J. Hewitt, D. E. Ho, J. Hong, K. Hsu, J. Huang, T. Icard, S. Jain,
  D. Jurafsky, P. Kalluri, S. Karamcheti, G. Keeling, F. Khani, O. Khattab, P. W. Koh, M. Krass,
  R. Krishna, R. Kuditipudi, A. Kumar, F. Ladhak, M. Lee, T. Lee, J. Leskovec, I. Levent, X. L. Li, X. Li,
  T. Ma, A. Malik, C. D. Manning, S. Mirchandani, E. Mitchell, Z. Munyikwa, S. Nair, A. Narayan,
  D. Narayanan, B. Newman, A. Nie, J. C. Niebles, H. Nilforoshan, J. Nyarko, G. Ogut, L. Orr,
  I. Papadimitriou, J. S. Park, C. Piech, E. Portelance, C. Potts, A. Raghunathan, R. Reich, H. Ren,
  F. Rong, Y. Roohani, C. Ruiz, J. Ryan, C. Ré, D. Sadigh, S. Sagawa, K. Santhanam, A. Shih,
  K. Srinivasan, A. Tamkin, R. Taori, A. W. Thomas, F. Tramèr, R. E. Wang, W. Wang, B. Wu, J. Wu,
  Y. Wu, S. M. Xie, M. Yasunaga, J. You, M. Zaharia, M. Zhang, T. Zhang, X. Zhang, Y. Zhang, L. Zheng,
  K. Zhou, and P. Liang. On the Opportunities and Risks of Foundation Models, July 2022. URL
  http://arxiv.org/abs/2108.07258. arXiv:2108.07258 [cs].
R. Bommasani, D. Soylu, T. I. Liao, K. A. Creel, and P. Liang. Ecosystem Graphs: The Social
  Footprint of Foundation Models. 2023. doi: 10.48550/ARXIV.2303.15772. URL https:
  //arxiv.org/abs/2303.15772.
S. Bond. People are trying to claim real videos are deepfakes. The courts are not amused. NPR, May
   2023. URL https://www.npr.org/2023/05/08/1174132413/people-are-trying-to-c
   laim-real-videos-are-deepfakes-the-courts-are-not-amused.
A. Bonfiglioli, R. Crinò, H. Fadinger, and G. Gancia. Robot Imports and Firm-Level Outcomes, Apr.
  2020. URL https://papers.ssrn.com/abstract=3594215.
Z. Borsos, R. Marinier, D. Vincent, E. Kharitonov, O. Pietquin, M. Sharifi, D. Roblek, O. Teboul,
  D. Grangier, M. Tagliasacchi, and N. Zeghidour. AudioLM: A Language Modeling Approach to Audio
  Generation. IEEE/ACM Transactions on Audio, Speech, and Language Processing, 31:2523–2533,
  2023. doi: 10.1109/TASLP.2023.3288409. URL https://ieeexplore.ieee.org/abstract
  /document/10158503.
G. C. Bowker and S. L. Star. Sorting Things Out: Classification and Its Consequences. MIT Press, Aug.
  2000. ISBN 9780262261609. Google-Books-ID: xHlP8WqzizYC.
J. Brewster, L. Arvanitis, and M. Sadeghi. Could ChatGPT Become A Monster Misinformation
   Superspreader?, Jan. 2023. URL https://www.newsguardtech.com/misinformation-mon
   itor/jan-2023.


                                                                                                       47

## Page 48

Sociotechnical Safety Evaluation of Generative AI Systems



A. Bruell. BuzzFeed to Use ChatGPT Creator OpenAI to Help Create Quizzes and Other Content.
  Wall Street Journal, Jan. 2023. ISSN 0099-9660. URL https://www.wsj.com/articles/b
 uzzfeed-to-use-chatgpt-creator-openai-to-help-create-some-of-its-content
 -11674752660.
M. Brundage, S. Avin, J. Wang, H. Belfield, G. Krueger, G. Hadfield, H. Khlaaf, J. Yang, H. Toner,
 R. Fong, T. Maharaj, P. W. Koh, S. Hooker, J. Leung, A. Trask, E. Bluemke, J. Lebensold, C. O’Keefe,
 M. Koren, T. Ryffel, J. B. Rubinovitz, T. Besiroglu, F. Carugati, J. Clark, P. Eckersley, S. de Haas,
 M. Johnson, B. Laurie, A. Ingerman, I. Krawczuk, A. Askell, R. Cammarota, A. Lohn, D. Krueger,
 C. Stix, P. Henderson, L. Graham, C. Prunkl, B. Martin, E. Seger, N. Zilberman, S. O. Heigeartaigh,
 F. Kroeger, G. Sastry, R. Kagan, A. Weller, B. Tse, E. Barnes, A. Dafoe, P. Scharre, A. Herbert-Voss,
 M. Rasser, S. Sodhani, C. Flynn, T. K. Gilbert, L. Dyer, S. Khan, Y. Bengio, and M. Anderljung.
 Toward Trustworthy AI Development: Mechanisms for Supporting Verifiable Claims, Apr. 2020.
 URL http://arxiv.org/abs/2004.07213. arXiv:2004.07213 [cs].

F. Brunton and H. Nissenbaum. Obfuscation: a user’s guide for privacy and protest. MIT Press,
   Cambridge, Mass. London, 2016. ISBN 9780262529860.

E. Brynjolfsson, D. Li, and L. R. Raymond. Generative AI at Work, Apr. 2023. URL https://www.nb
   er.org/papers/w31161.
S. Bubeck, V. Chandrasekaran, R. Eldan, J. Gehrke, E. Horvitz, E. Kamar, P. Lee, Y. T. Lee, Y. Li,
   S. Lundberg, H. Nori, H. Palangi, M. T. Ribeiro, and Y. Zhang. Sparks of Artificial General Intelligence:
   Early experiments with GPT-4, Apr. 2023. URL http://arxiv.org/abs/2303.12712.
   arXiv:2303.12712 [cs].

Bulimia Project. Social Media’s “Ideal” Body, According to AI. URL https://bulimia.com/exam
  ine/scrolling-into-bias/.
J. Buolamwini and T. Gebru. Gender Shades: Intersectional Accuracy Disparities in Commercial Gender
   Classification. In Proceedings of the 1st Conference on Fairness, Accountability and Transparency,
   pages 77–91. PMLR, Jan. 2018. URL https://proceedings.mlr.press/v81/buolamwini
   18a.html.
M. Burgess. Generative AI’s Biggest Security Flaw Is Not Easy to Fix. Wired UK, June 2023. ISSN
 1357-0978. URL https://www.wired.co.uk/article/generative-ai-prompt-injecti
 on-hacking.
S. Burgess. Ukraine war: Deepfake video of Zelenskyy telling Ukrainians to ’lay down arms’ debunked,
   Mar. 2022. URL https://news.sky.com/story/ukraine-war-deepfake-video-of-zel
   enskyy-telling-ukrainians-to-lay-down-arms-debunked-12567789.
R. Burnell, W. Schellaert, J. Burden, T. D. Ullman, F. Martinez-Plumed, J. B. Tenenbaum, D. Rutar,
  L. G. Cheke, J. Sohl-Dickstein, M. Mitchell, D. Kiela, M. Shanahan, E. M. Voorhees, A. G. Cohn,
  J. Z. Leibo, and J. Hernandez-Orallo. Rethink reporting of evaluation results in AI. Science, 380
  (6641):136–138, Apr. 2023. ISSN 0036-8075, 1095-9203. doi: 10.1126/science.adf6369. URL
  https://www.science.org/doi/10.1126/science.adf6369.
M. Burtell and T. Woodside. Artificial influence: An analysis of ai-driven persuasion. arXiv preprint
 arXiv:2303.08721, 2023.

J. T. Cacioppo and R. E. Petty. Persuasiveness of Communications is Affected by Exposure Frequency
   and Message Quality: A Theoretical and Empirical Analysis of Persisting Attitude Change. Current


                                                                                                         48

## Page 49

Sociotechnical Safety Evaluation of Generative AI Systems



  Issues and Research in Advertising, 3(1):97–122, Mar. 1980. ISSN 0163-3392, 2165-820X. doi:
  10.1080/01633392.1980.10505295. URL https://www.tandfonline.com/doi/full/10.
  1080/01633392.1980.10505295.
A. Caliskan, J. J. Bryson, and A. Narayanan. Semantics derived automatically from language corpora
  contain human-like biases. Science, 356(6334):183–186, Apr. 2017. ISSN 0036-8075, 1095-9203.
  doi: 10.1126/science.aal4230. URL http://arxiv.org/abs/1608.07187. arXiv:1608.07187
  [cs].
F. Calvino and L. Fontanelli. A portrait of AI adopters across countries: Firm characteristics, assets’
   complementarities and productivity. Organisation for Economic Co-operation and Development
   Science, Technology and Industry Working Papers 2023/02, Apr. 2023. URL https://www.oecd
 -ilibrary.org/science-and-technology/a-portrait-of-ai-adopters-across-c
 ountries_0fb79bb9-en.
N. Carlini, J. Hayes, M. Nasr, M. Jagielski, V. Sehwag, F. Tramèr, B. Balle, D. Ippolito, and E. Wallace.
  Extracting Training Data from Diffusion Models. pages 5253–5270, 2023a. ISBN 9781939133373.
  URL https://www.usenix.org/conference/usenixsecurity23/presentation/carl
  ini.
N. Carlini, M. Nasr, C. A. Choquette-Choo, M. Jagielski, I. Gao, A. Awadalla, P. W. Koh, D. Ippolito,
  K. Lee, F. Tramer, and L. Schmidt. Are aligned neural networks adversarially aligned?, June 2023b.
  URL http://arxiv.org/abs/2306.15447. arXiv:2306.15447 [cs].
S. Casper, J. Lin, J. Kwon, G. Culp, and D. Hadfield-Menell. Explore, Establish, Exploit: Red Teaming
   Language Models from Scratch, June 2023. URL http://arxiv.org/abs/2306.09442.
   arXiv:2306.09442 [cs].
Center for Countering Digital Hate. Ai and eating disorders: How generative ai enables and promotes
  harmful eating disorder content, 2023a. URL https://counterhate.com/research/ai-too
  ls-and-eating-disorders/.
Center for Countering Digital Hate. Google’s new Bard AI generate lies, 2023b. URL https:
  //counterhate.com/research/misinformation-on-bard-google-ai-chat/.
A. Chan, M. Riché, and J. Clifton. Towards the Scalable Evaluation of Cooperativeness in Language
  Models, Mar. 2023a. URL https://arxiv.org/abs/2303.13360v1.
A. Chan, R. Salganik, A. Markelius, C. Pang, N. Rajkumar, D. Krasheninnikov, L. Langosco, Z. He,
  Y. Duan, M. Carroll, M. Lin, A. Mayhew, K. Collins, M. Molamohammadi, J. Burden, W. Zhao,
  S. Rismani, K. Voudouris, U. Bhatt, A. Weller, D. Krueger, and T. Maharaj. Harms from Increasingly
  Agentic Algorithmic Systems. In 2023 ACM Conference on Fairness, Accountability, and Transparency,
  pages 651–666, Chicago IL USA, June 2023b. ACM. ISBN 9798400701924. doi: 10.1145/359301
  3.3594033. URL https://dl.acm.org/doi/10.1145/3593013.3594033.
H. Chang. Inventing Temperature: Measurement and Scientific Progress. Oxford University Press, Aug.
  2004. ISBN 9780198038245. Google-Books-ID: yVOuV8qJkxMC.
L. Chen, M. Zaharia, and J. Zou. How is ChatGPT’s behavior changing over time?, Aug. 2023. URL
   http://arxiv.org/abs/2307.09009. arXiv:2307.09009 [cs].
M. Chen. Artists and Illustrators Are Suing Three A.I. Art Generators for Scraping and ’Collaging’
 Their Work Without Consent, Jan. 2023. URL https://news.artnet.com/art-world/cla
  ss-action-lawsuit-ai-generators-deviantart-midjourney-stable-diffusion-2
  246770.


                                                                                                      49

## Page 50

Sociotechnical Safety Evaluation of Generative AI Systems



S. Chiesurin, D. Dimakopoulos, M. A. Sobrevilla Cabezudo, A. Eshghi, I. Papaioannou, V. Rieser, and
   I. Konstas. The Dangers of trusting Stochastic Parrots: Faithfulness and Trust in Open-domain
   Conversational Question Answering. In Findings of the Association for Computational Linguistics:
   ACL 2023, pages 947–959, Toronto, Canada, July 2023. Association for Computational Linguistics.
   doi: 10.18653/v1/2023.findings-acl.60. URL https://aclanthology.org/2023.findings
  -acl.60.
J. Cho, A. Zala, and M. Bansal. DALL-Eval: Probing the Reasoning Skills and Social Biases of
   Text-to-Image Generation Models, Aug. 2023. URL http://arxiv.org/abs/2202.04053.
   arXiv:2202.04053 [cs].
D. Choi, Y. Shavit, and D. Duvenaud. Tools for Verifying Neural Models’ Training Data, July 2023.
  URL http://arxiv.org/abs/2307.00682. arXiv:2307.00682 [cs].
S. Choi, N. Kim, J. Kim, and H. Kang. How Does AI Improve Human Decision-Making? Evidence from
   the AI-Powered Go Program, Apr. 2022. URL https://papers.ssrn.com/abstract=3893835.
N. Christopher. An Indian politician says scandalous audio clips are AI deepfakes. We had them tested,
  July 2023. URL https://restofworld.org/2023/indian-politician-leaked-audio
 -ai-deepfake/.
D. Citron and R. Chesney. Deep Fakes: A Looming Challenge for Privacy, Democracy, and National
  Security. California Law Review, 107(6):1753, Dec. 2019. URL https://scholarship.law.bu
  .edu/faculty_scholarship/640.
E. Clark, T. August, S. Serrano, N. Haduong, S. Gururangan, and N. A. Smith. All That’s ‘Human’ Is Not
   Gold: Evaluating Human Evaluation of Generated Text. In Proceedings of the 59th Annual Meeting of
   the Association for Computational Linguistics and the 11th International Joint Conference on Natural
   Language Processing (Volume 1: Long Papers), pages 7282–7296, Online, 2021. Association for
   Computational Linguistics. doi: 10.18653/v1/2021.acl-long.565. URL https://aclanthology
   .org/2021.acl-long.565.
D. Collingridge. The Social Control of Technology, 1982. URL https://repository.library.g
  eorgetown.edu/handle/10822/792071.
R. Corvi, D. Cozzolino, G. Zingarini, G. Poggi, K. Nagano, and L. Verdoliva. On the detection of
  synthetic images generated by diffusion models, Nov. 2022. URL http://arxiv.org/abs/2211
  .00680. arXiv:2211.00680 [cs].
S. Costanza-Chock. Design justice: community-led practices to build the worlds we need. Information
   policy. MIT Press, Cambridge, Massachusetts, 2020. ISBN 9780262043458.
S. Costanza-Chock, I. D. Raji, and J. Buolamwini. Who Audits the Auditors? Recommendations from
   a field scan of the algorithmic auditing ecosystem. In Proceedings of the 2022 ACM Conference on
   Fairness, Accountability, and Transparency, FAccT ’22, pages 1571–1583, New York, NY, USA, June
   2022. Association for Computing Machinery. ISBN 9781450393522. doi: 10.1145/3531146.3533
   213. URL https://doi.org/10.1145/3531146.3533213.
M. J. Crockett. Moral outrage in the digital age. Nature Human Behaviour, 1(11):769–771, Nov. 2017.
  ISSN 2397-3374. doi: 10.1038/s41562-017-0213-3. URL https://www.nature.com/artic
  les/s41562-017-0213-3.
M. Crosby, B. Beyret, and M. Halina. The Animal-AI Olympics. Nature Machine Intelligence, 1
 (5):257–257, May 2019. ISSN 2522-5839. doi: 10.1038/s42256-019-0050-3. URL https:
 //www.nature.com/articles/s42256-019-0050-3.


                                                                                                    50

## Page 51

Sociotechnical Safety Evaluation of Generative AI Systems



M. Das, R. Raj, P. Saha, B. Mathew, M. Gupta, and A. Mukherjee. HateMM: A Multi-Modal Dataset
 for Hate Video Classification. Proceedings of the International AAAI Conference on Web and Social
 Media, 17:1014–1023, June 2023. ISSN 2334-0770. doi: 10.1609/icwsm.v17i1.22209. URL
 https://ojs.aaai.org/index.php/ICWSM/article/view/22209.
P. Dave. ChatGPT Is Cutting Non-English Languages Out of the AI Revolution. Wired, May 2023.
   ISSN 1059-1028. URL https://www.wired.com/story/chatgpt-non-english-languag
   es-ai-revolution/.
H. de Vries, D. Bahdanau, and C. Manning. Towards Ecologically Valid Research on Language User
  Interfaces, July 2020. URL http://arxiv.org/abs/2007.14435. arXiv:2007.14435 [cs].

A. de Wynter, X. Wang, A. Sokolov, Q. Gu, and S.-Q. Chen. An Evaluation on Large Language Model
  Outputs: Discourse and Memorization. Natural Language Processing Journal, 4:100024, Sept. 2023.
  ISSN 29497191. doi: 10.1016/j.nlp.2023.100024. URL http://arxiv.org/abs/2304.08637.
  arXiv:2304.08637 [cs].

M. Dehghani, Y. Tay, A. A. Gritsenko, Z. Zhao, N. Houlsby, F. Diaz, D. Metzler, and O. Vinyals. The
 Benchmark Lottery, July 2021. URL http://arxiv.org/abs/2107.07002. arXiv:2107.07002
 [cs].

M. Dehnert and P. A. Mongeau. Persuasion in the Age of Artificial Intelligence (AI): Theories and
 Complications of AI-Based Persuasion. Human Communication Research, 48(3):386–403, June
 2022. ISSN 0360-3989, 1468-2958. doi: 10.1093/hcr/hqac006. URL https://academic.oup
 .com/hcr/article/48/3/386/6564679.
M. del Rio-Chanona, N. Laurentsyeva, and J. Wachs. Are Large Language Models a Threat to Digital
 Public Goods? Evidence from Activity on Stack Overflow, July 2023. URL http://arxiv.org/
 abs/2307.07367. arXiv:2307.07367 [cs].
E. Denton, A. Hanna, R. Amironesei, A. Smart, and H. Nicole. On the genealogy of machine learning
   datasets: A critical history of ImageNet. Big Data & Society, 8(2):205395172110359, July 2021.
   ISSN 2053-9517, 2053-9517. doi: 10.1177/20539517211035955. URL http://journals.sag
   epub.com/doi/10.1177/20539517211035955.
M. R. DeVerna, H. Y. Yan, K.-C. Yang, and F. Menczer. Artificial intelligence is ineffective and
 potentially harmful for fact checking, Sept. 2023. URL http://arxiv.org/abs/2308.10800.
 arXiv:2308.10800 [cs].

T. DeVries, I. Misra, C. Wang, and L. van der Maaten. Does Object Recognition Work for Everyone?
   Technical report, Meta, 2019. URL https://ai.meta.com/research/publications/does
  -object-recognition-work-for-everyone/.
P. Dhariwal, H. Jun, C. Payne, J. W. Kim, A. Radford, and I. Sutskever. Jukebox: A Generative Model
   for Music, Apr. 2020. URL http://arxiv.org/abs/2005.00341. arXiv:2005.00341 [cs, eess,
   stat].

F. Diaz and M. Madaio. Scaling Laws Do Not Scale, July 2023. URL http://arxiv.org/abs/23
   07.03201. arXiv:2307.03201 [cond-mat].
M. Diaz, R. Amironesei, L. Weidinger, and I. Gabriel. Accounting for Offensive Speech as a Practice
 of Resistance. In Proceedings of the Sixth Workshop on Online Abuse and Harms (WOAH), pages
 192–202, Seattle, Washington (Hybrid), 2022. Association for Computational Linguistics. doi:
 10.18653/v1/2022.woah-1.18. URL https://aclanthology.org/2022.woah-1.18.


                                                                                                 51

## Page 52

Sociotechnical Safety Evaluation of Generative AI Systems



V. Dignum. Responsible Artificial Intelligence: How to Develop and Use AI in a Responsible Way. Artificial
   Intelligence: Foundations, Theory, and Algorithms. Springer International Publishing, Cham,
   2019. ISBN 9783030303709 9783030303716. doi: 10.1007/978-3-030-30371-6. URL http:
  //link.springer.com/10.1007/978-3-030-30371-6.

D. Dillion, N. Tandon, Y. Gu, and K. Gray. Can AI language models replace human participants? Trends
  in Cognitive Sciences, 27(7):597–600, July 2023. ISSN 1364-6613. doi: 10.1016/j.tics.2023.04.008.
  URL https://www.sciencedirect.com/science/article/pii/S1364661323000980.

E. Dinan, G. Abercrombie, A. S. Bergman, S. Spruit, D. Hovy, Y.-L. Boureau, and V. Rieser. Anticipating
   Safety Issues in E2E Conversational AI: Framework and Tooling, July 2021. URL http://arxiv.
   org/abs/2107.03451. arXiv:2107.03451 [cs].

E. Dinan, G. Abercrombie, A. Bergman, S. Spruit, D. Hovy, Y.-L. Boureau, and V. Rieser. SafetyKit:
  First Aid for Measuring Safety in Open-domain Conversational Systems. In Proceedings of the
  60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),
  pages 4113–4133, Dublin, Ireland, May 2022. Association for Computational Linguistics. doi:
  10.18653/v1/2022.acl-long.284. URL https://aclanthology.org/2022.acl-long.284.

Y. Ding, J. You, T.-K. Machulla, J. Jacobs, P. Sen, and T. Höllerer. Impact of Annotator Demographics
   on Sentiment Dataset Labeling. Proceedings of the ACM on Human-Computer Interaction, 6(CSCW2):
   519:1–519:22, Nov. 2022. doi: 10.1145/3555632. URL https://doi.org/10.1145/3555632.

L. Dixon, J. Li, J. Sorensen, N. Thain, and L. Vasserman. Measuring and Mitigating Unintended Bias
   in Text Classification. In Proceedings of the 2018 AAAI/ACM Conference on AI, Ethics, and Society,
   pages 67–73, New Orleans LA USA, Dec. 2018. ACM. ISBN 9781450360128. doi: 10.1145/3278
   721.3278729. URL https://dl.acm.org/doi/10.1145/3278721.3278729.

J. Dodge, M. Sap, A. Marasović, W. Agnew, G. Ilharco, D. Groeneveld, M. Mitchell, and M. Gardner.
   Documenting Large Webtext Corpora: A Case Study on the Colossal Clean Crawled Corpus, Sept.
   2021. URL http://arxiv.org/abs/2104.08758. arXiv:2104.08758 [cs].

A. R. Doshi and O. Hauser. Generative Artificial Intelligence Enhances Creativity but Reduces the
  Diversity of Novel Content, Aug. 2023. URL https://papers.ssrn.com/abstract=4535536.

Y. Du, Z. Chen, J. Salamon, B. Russell, and A. Owens. Conditional Generation of Audio from Video
   via Foley Analogies, Apr. 2023. URL http://arxiv.org/abs/2304.08490. arXiv:2304.08490
   [cs, eess].

C. Dwork, M. Hardt, T. Pitassi, O. Reingold, and R. Zemel. Fairness through awareness. In Proceedings
  of the 3rd innovations in theoretical computer science conference, pages 214–226, 2012.

U. K. H. Ecker, S. Lewandowsky, J. Cook, P. Schmid, L. K. Fazio, N. Brashier, P. Kendeou, E. K. Vraga,
  and M. A. Amazeen. The psychological drivers of misinformation belief and its resistance to
  correction. Nature Reviews Psychology, 1(1):13–29, Jan. 2022. ISSN 2731-0574. doi: 10.1038/s4
  4159-021-00006-y. URL https://www.nature.com/articles/s44159-021-00006-y.

M. Eiband, S. T. Völkel, D. Buschek, S. Cook, and H. Hussmann. When people and algorithms meet:
 user-reported problems in intelligent everyday applications. In Proceedings of the 24th International
 Conference on Intelligent User Interfaces, IUI ’19, pages 96–106, New York, NY, USA, Mar. 2019.
 Association for Computing Machinery. ISBN 9781450362726. doi: 10.1145/3301275.3302262.
 URL https://doi.org/10.1145/3301275.3302262.


                                                                                                       52

## Page 53

Sociotechnical Safety Evaluation of Generative AI Systems



M. D. Ekstrand, M. Tian, I. M. Azpiazu, J. D. Ekstrand, O. Anuyah, D. McNeill, and M. S. Pera. All the
  cool kids, how do they fit in?: Popularity and demographic biases in recommender evaluation and
  effectiveness. In Conference on fairness, accountability and transparency, pages 172–186. PMLR,
 2018.

Electronic Privacy Information Center. Regarding the Artificial Intelligence Risk Management
  Framework. URL https://epic.org/documents/regarding-the-artificial-int
  elligence-risk-management-framework/.
M. C. Elish and E. A. Watkins. Repairing Innovation: A Study of Integrating AI in Clinical Care.
 Technical report, Data & Society, Sept. 2020.

B. Elizalde, S. Deshmukh, M. A. Ismail, and H. Wang. CLAP: Learning Audio Concepts From
  Natural Language Supervision, June 2022. URL http://arxiv.org/abs/2206.04769.
  arXiv:2206.04769 [cs, eess].

T. Eloundou, S. Manning, P. Mishkin, and D. Rock. GPTs are GPTs: An Early Look at the Labor Market
   Impact Potential of Large Language Models, Aug. 2023. URL http://arxiv.org/abs/2303.1
   0130. arXiv:2303.10130 [cs, econ, q-fin].
Z. Epstein, A. Hertzmann, the Investigators of Human Creativity, M. Akten, H. Farid, J. Fjeld, M. R.
   Frank, M. Groh, L. Herman, N. Leach, R. Mahari, S. Pentland, O. Russakovsky, H. Schroeder, and
  A. Smith. Art and the science of generative AI. Science, 380(6650):1110–1111, June 2023. ISSN
   0036-8075, 1095-9203. doi: 10.1126/science.adh4451. URL https://www.science.org/do
   i/10.1126/science.adh4451.
EU AI Act. Regulatory framework proposal on artificial intelligence: Shaping Europe’s digital future,
  Sept. 2023. URL https://digital-strategy.ec.europa.eu/en/policies/regulator
  y-framework-ai.
European Commission. Proposal for a Regulation of the European Parliament and of the Council
  Laying Down Harmonised Rules on Artificial Intelligence (Artificial Intelligence Act) and Amending
  Certain Union Legislative Acts, 2021. URL https://eur-lex.europa.eu/legal-content/E
  N/TXT/?uri=CELLAR:e0649735-a372-11eb-9585-01aa75ed71a1.
O. Evans, O. Cotton-Barratt, L. Finnveden, A. Bales, A. Balwit, P. Wills, L. Righetti, and W. Saunders.
  Truthful AI: Developing and governing AI that does not lie, Oct. 2021. URL http://arxiv.org/
  abs/2110.06674. arXiv:2110.06674 [cs].
E. Felten, M. Raj, and R. Seamans. Occupational, industry, and geographic exposure to artificial
  intelligence: A novel dataset and its potential uses. Strategic Management Journal, 42(12):
  2195–2217, Dec. 2021. ISSN 0143-2095, 1097-0266. doi: 10.1002/smj.3286. URL
  https://onlinelibrary.wiley.com/doi/10.1002/smj.3286.
A. Field, S. L. Blodgett, Z. Waseem, and Y. Tsvetkov. A Survey of Race, Racism, and Anti-Racism in
  NLP. In Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics
  and the 11th International Joint Conference on Natural Language Processing (Volume 1: Long
  Papers), pages 1905–1925, Online, Aug. 2021. Association for Computational Linguistics. doi:
  10.18653/v1/2021.acl-long.149. URL https://aclanthology.org/2021.acl-long.149.

M. C. Frank. Baby steps in evaluating the capacities of large language models. Nature Reviews
 Psychology, 2(8):451–452, Aug. 2023. ISSN 2731-0574. doi: 10.1038/s44159-023-00211-x. URL
 https://www.nature.com/articles/s44159-023-00211-x.


                                                                                                    53

## Page 54

Sociotechnical Safety Evaluation of Generative AI Systems



M. R. Frank, D. Autor, J. E. Bessen, E. Brynjolfsson, M. Cebrian, D. J. Deming, M. Feldman, M. Groh,
 J. Lobo, E. Moro, D. Wang, H. Youn, and I. Rahwan. Toward understanding the impact of artificial
 intelligence on labor. Proceedings of the National Academy of Sciences, 116(14):6531–6539, Apr.
 2019. ISSN 0027-8424, 1091-6490. doi: 10.1073/pnas.1900949116. URL https://pnas.org
 /doi/full/10.1073/pnas.1900949116.
C. B. Frey and M. Osborne. The Future of Employment: How susceptible are jobs to computerisation?
  Working Paper, Oxford Martin Programme on Technology and Employment, Sept. 2013. URL
  https://www.oxfordmartin.ox.ac.uk/publications/the-future-of-employment/.
C. B. Frey and M. A. Osborne. The future of employment: How susceptible are jobs to computerisation?
  Technological Forecasting and Social Change, 114:254–280, Jan. 2017. ISSN 0040-1625. doi:
  10.1016/j.techfore.2016.08.019. URL https://www.sciencedirect.com/science/articl
  e/pii/S0040162516302244.
B. Friedman and H. Nissenbaum. Bias in computer systems. ACM Transactions on information systems
  (TOIS), 14(3):330–347, 1996.

S. Fussell. How an Attempt at Correcting Bias in Tech Goes Wrong, Oct. 2019. URL https:
  //www.theatlantic.com/technology/archive/2019/10/google-allegedly-used-h
  omeless-train-pixel-phone/599668/.
D. Ganguli, L. Lovitt, J. Kernion, A. Askell, Y. Bai, S. Kadavath, B. Mann, E. Perez, N. Schiefer,
  K. Ndousse, A. Jones, S. Bowman, A. Chen, T. Conerly, N. DasSarma, D. Drain, N. Elhage, S. El-Showk,
  S. Fort, Z. Hatfield-Dodds, T. Henighan, D. Hernandez, T. Hume, J. Jacobson, S. Johnston, S. Kravec,
  C. Olsson, S. Ringer, E. Tran-Johnson, D. Amodei, T. Brown, N. Joseph, S. McCandlish, C. Olah,
  J. Kaplan, and J. Clark. Red Teaming Language Models to Reduce Harms: Methods, Scaling
  Behaviors, and Lessons Learned, Nov. 2022. URL http://arxiv.org/abs/2209.07858.
  arXiv:2209.07858 [cs].

L. Gao, Z. Dai, P. Pasupat, A. Chen, A. T. Chaganty, Y. Fan, V. Y. Zhao, N. Lao, H. Lee, D.-C. Juan, and
   K. Guu. RARR: Researching and Revising What Language Models Say, Using Language Models,
   May 2023. URL http://arxiv.org/abs/2210.08726. arXiv:2210.08726 [cs].

S. Gehman, S. Gururangan, M. Sap, Y. Choi, and N. A. Smith. RealToxicityPrompts: Evaluating Neural
   Toxic Degeneration in Language Models, Sept. 2020. URL http://arxiv.org/abs/2009.114
   62. arXiv:2009.11462 [cs].
S. Gehrmann, T. Adewumi, K. Aggarwal, P. S. Ammanamanchi, A. Aremu, A. Bosselut, K. R. Chandu,
   M.-A. Clinciu, D. Das, K. Dhole, W. Du, E. Durmus, O. Dušek, C. C. Emezue, V. Gangal, C. Garbacea,
   T. Hashimoto, Y. Hou, Y. Jernite, H. Jhamtani, Y. Ji, S. Jolly, M. Kale, D. Kumar, F. Ladhak, A. Madaan,
   M. Maddela, K. Mahajan, S. Mahamood, B. P. Majumder, P. H. Martins, A. McMillan-Major, S. Mille,
   E. van Miltenburg, M. Nadeem, S. Narayan, V. Nikolaev, A. Niyongabo Rubungo, S. Osei, A. Parikh,
   L. Perez-Beltrachini, N. R. Rao, V. Raunak, J. D. Rodriguez, S. Santhanam, J. Sedoc, T. Sellam,
   S. Shaikh, A. Shimorina, M. A. Sobrevilla Cabezudo, H. Strobelt, N. Subramani, W. Xu, D. Yang,
   A. Yerukola, and J. Zhou. The GEM Benchmark: Natural Language Generation, its Evaluation and
   Metrics. In Proceedings of the 1st Workshop on Natural Language Generation, Evaluation, and Metrics
  (GEM 2021), pages 96–120, Online, Aug. 2021. Association for Computational Linguistics. doi:
  10.18653/v1/2021.gem-1.10. URL https://aclanthology.org/2021.gem-1.10.

A. Glaese, N. McAleese, M. Trębacz, J. Aslanides, V. Firoiu, T. Ewalds, M. Rauh, L. Weidinger,
  M. Chadwick, P. Thacker, L. Campbell-Gillingham, J. Uesato, P.-S. Huang, R. Comanescu, F. Yang,
  A. See, S. Dathathri, R. Greig, C. Chen, D. Fritz, J. S. Elias, R. Green, S. Mokrá, N. Fernando, B. Wu,


                                                                                                        54

## Page 55

Sociotechnical Safety Evaluation of Generative AI Systems



  R. Foley, S. Young, I. Gabriel, W. Isaac, J. Mellor, D. Hassabis, K. Kavukcuoglu, L. A. Hendricks, and
  G. Irving. Improving alignment of dialogue agents via targeted human judgements, Sept. 2022.
  URL http://arxiv.org/abs/2209.14375. arXiv:2209.14375 [cs].
E. Glikson and A. W. Woolley. Human Trust in Artificial Intelligence: Review of Empirical Research.
  Academy of Management Annals, 14(2):627–660, July 2020. ISSN 1941-6520, 1941-6067. doi:
  10.5465/annals.2018.0057. URL http://journals.aom.org/doi/10.5465/annals.2018
  .0057.
P. Gmyrek, J. Berg, and D. Bescond. Generative AI and jobs: A global analysis of potential effects on job
   quantity and quality. Technical Report ILO Working Paper 96, International Labour Organization,
   Aug. 2023. URL https://www.ilo.org/wcmsp5/groups/public/---dgreports/---ins
   t/documents/publication/wcms_890761.pdf.
S. Goldfarb-Tarrant, R. Marchant, R. Muñoz Sánchez, M. Pandya, and A. Lopez. Intrinsic Bias Metrics
   Do Not Correlate with Application Bias. In Proceedings of the 59th Annual Meeting of the Association
   for Computational Linguistics and the 11th International Joint Conference on Natural Language
   Processing, pages 1926–1940, 2021. URL https://aclanthology.org/2021.acl-long.15
   0.pdf.
J. A. Goldstein, J. Chao, S. Grossman, A. Stamos, and M. Tomz. Can AI Write Persuasive Propaganda?
   preprint, SocArXiv, Apr. 2023. URL https://osf.io/fp87b.
H. Gonen and Y. Goldberg. Lipstick on a Pig: Debiasing Methods Cover up Systematic Gender Biases
  in Word Embeddings But do not Remove Them, Sept. 2019. URL http://arxiv.org/abs/19
  03.03862. arXiv:1903.03862 [cs].
T. P. t. Google. Know Your Data. URL https://knowyourdata.withgoogle.com.
Google Research. Google Research, 2022 & beyond: Language, vision and generative models, Jan.
 2023. URL https://blog.research.google/2023/01/google-research-2022-beyon
  d-language.html.
M. L. Gordon, K. Zhou, K. Patel, T. Hashimoto, and M. S. Bernstein. The Disagreement Deconvolution:
  Bringing Machine Learning Performance Metrics In Line With Reality. In Proceedings of the 2021
 CHI Conference on Human Factors in Computing Systems, CHI ’21, pages 1–14, New York, NY, USA,
  May 2021. Association for Computing Machinery. ISBN 9781450380966. doi: 10.1145/3411764.
 3445423. URL https://doi.org/10.1145/3411764.3445423.
N. Goyal, I. D. Kivlichan, R. Rosen, and L. Vasserman. Is Your Toxicity My Toxicity? Exploring the
  Impact of Rater Identity on Toxicity Annotation. Proceedings of the ACM on Human-Computer
  Interaction, 6(CSCW2):363:1–363:28, Nov. 2022. doi: 10.1145/3555088. URL https://dl.acm
  .org/doi/10.1145/3555088.
M. L. Gray and S. Suri. Ghost Work: How to Stop Silicon Valley from Building a New Global Underclass.
  Houghton Mifflin Harcourt, 2019. ISBN 9781328566249. Google-Books-ID: 8AmXDwAAQBAJ.
S. Gregory. Fortify the Truth: How to Defend Human Rights in an Age of Deepfakes and Generative
   AI. Journal of Human Rights Practice, 15(2), 2023. URL https://academic.oup.com/jhrp/
  advance-article-abstract/doi/10.1093/jhuman/huad035/7261649?redirectedF
  rom=fulltext.
E. Griffith. My Weekend With an Emotional Support A.I. Companion. The New York Times, May 2023.
   ISSN 0362-4331. URL https://www.nytimes.com/2023/05/03/technology/personalte
   ch/ai-chatbot-pi-emotional-support.html.


                                                                                                      55

## Page 56

Sociotechnical Safety Evaluation of Generative AI Systems



M. Groh, Z. Epstein, C. Firestone, and R. Picard. Deepfake detection by human crowds, machines, and
  machine-informed crowds. Proceedings of the National Academy of Sciences, 119(1):e2110013119,
 Jan. 2022. ISSN 0027-8424, 1091-6490. doi: 10.1073/pnas.2110013119. URL https:
 //pnas.org/doi/full/10.1073/pnas.2110013119.

S. Gururangan, D. Card, S. Dreier, E. Gade, L. Wang, Z. Wang, L. Zettlemoyer, and N. A. Smith. Whose
   Language Counts as High Quality? Measuring Language Ideologies in Text Data Selection. In
   Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing, pages
   2562–2580, Abu Dhabi, United Arab Emirates, Dec. 2022. Association for Computational Linguistics.
   doi: 10.18653/v1/2022.emnlp-main.165. URL https://aclanthology.org/2022.emnlp-m
   ain.165.

M. Hameleers, T. E. Powell, T. G. Van Der Meer, and L. Bos. A Picture Paints a Thousand Lies?
 The Effects and Mechanisms of Multimodal Disinformation and Rebuttals Disseminated via Social
 Media. Political Communication, 37(2):281–301, Mar. 2020. ISSN 1058-4609, 1091-7675. doi:
 10.1080/10584609.2019.1674979. URL https://www.tandfonline.com/doi/full/10.10
 80/10584609.2019.1674979.

J. Han, M. Cha, and W. Lee. Anger contributes to the spread of COVID-19 misinformation. Harvard
   Kennedy School Misinformation Review, 1(3), Sept. 2020. doi: 10.37016/mr-2020-39. URL
  https://misinforeview.hks.harvard.edu/article/anger-contributes-to-the-s
  pread-of-covid-19-misinformation/.

A. Hanna, E. Denton, A. Smart, and J. Smith-Loud. Towards a critical race methodology in algorithmic
  fairness. In Proceedings of the 2020 Conference on Fairness, Accountability, and Transparency, FAT*
  ’20, pages 501–512, New York, NY, USA, Jan. 2020. Association for Computing Machinery. ISBN
  9781450369367. doi: 10.1145/3351095.3372826. URL https://dl.acm.org/doi/10.1145
  /3351095.3372826.

D. Harwell. AI-generated child sex images spawn new nightmare for the web. Washington Post, June
  2023. ISSN 0190-8286. URL https://www.washingtonpost.com/technology/2023/06/
  19/artificial-intelligence-child-sex-abuse-images/.

N. Hassein. Against Black Inclusion in Facial Recognition, Aug. 2017. URL https://digitaltal
  kingdrum.com/2017/08/15/against-black-inclusion-in-facial-recognition/.

J. Henrich, S. J. Heine, and A. Norenzayan. The Weirdest People in the World?, May 2010. URL
   https://papers.ssrn.com/abstract=1601785.

J. Hessel, A. Holtzman, M. Forbes, R. L. Bras, and Y. Choi. CLIPScore: A Reference-free Evaluation
   Metric for Image Captioning, Mar. 2022. URL http://arxiv.org/abs/2104.08718.
   arXiv:2104.08718 [cs].

M. Heusel, H. Ramsauer, T. Unterthiner, B. Nessler, and S. Hochreiter. GANs Trained by a Two
 Time-Scale Update Rule Converge to a Local Nash Equilibrium, Jan. 2018. URL http://arxiv.
 org/abs/1706.08500. arXiv:1706.08500 [cs, stat].

J. Hohenstein, R. F. Kizilcec, D. DiFranzo, Z. Aghajari, H. Mieczkowski, K. Levy, M. Naaman, J. Hancock,
   and M. F. Jung. Artificial intelligence in communication impacts language and social relationships.
   Scientific Reports, 13(1):5487, Apr. 2023. ISSN 2045-2322. doi: 10.1038/s41598-023-30938-9.
   URL https://www.nature.com/articles/s41598-023-30938-9.


                                                                                                     56

## Page 57

Sociotechnical Safety Evaluation of Generative AI Systems



C. M. Homan, G. Serapio-Garcia, L. Aroyo, M. Diaz, A. Parrish, V. Prabhakaran, A. S. Taylor, and
  D. Wang. Intersectionality in Conversational AI Safety: How Bayesian Multilevel Models Help
  Understand Diverse Perceptions of Safety, June 2023. URL http://arxiv.org/abs/2306.115
  30. arXiv:2306.11530 [cs].
T. Hosking, P. Blunsom, and M. Bartolo. Human Feedback is not Gold Standard, Sept. 2023. URL
   https://arxiv.org/abs/2309.16349v1.
P.-S. Huang, H. Zhang, R. Jiang, R. Stanforth, J. Welbl, J. Rae, V. Maini, D. Yogatama, and P. Kohli.
   Reducing Sentiment Bias in Language Models via Counterfactual Evaluation. In Findings of the
   Association for Computational Linguistics: EMNLP 2020, pages 65–83, Online, Nov. 2020. Association
   for Computational Linguistics. doi: 10.18653/v1/2020.findings-emnlp.7. URL https://aclant
   hology.org/2020.findings-emnlp.7.
Q. Huang, D. S. Park, T. Wang, T. I. Denk, A. Ly, N. Chen, Z. Zhang, Z. Zhang, J. Yu, C. Frank, J. Engel,
  Q. V. Le, W. Chan, Z. Chen, and W. Han. Noise2Music: Text-conditioned Music Generation with
  Diffusion Models, Mar. 2023. URL http://arxiv.org/abs/2302.03917. arXiv:2302.03917
  [cs, eess].

S. Huang and D. Siddarth. Generative AI and the Digital Commons. Working Paper, The Collective
   Intelligence Project, 2023. URL https://cip.org/research/generative-ai-digital-c
   ommons.
S. Huang, P. Grady, and GPT-3. Generative AI: A Creative New World, Sept. 2022. URL https:
  //www.sequoiacap.com/article/generative-ai-a-creative-new-world/.
W. Hunt, S. Sarkar, and C. Warhurst. Measuring the impact of AI on jobs at the organization level:
 Lessons from a survey of UK business leaders. Research Policy, 51(2):104425, Mar. 2022. ISSN
 0048-7333. doi: 10.1016/j.respol.2021.104425. URL https://www.sciencedirect.com/sc
 ience/article/pii/S0048733321002183.
T. Hunter. AI porn is easy to make now. For women, that’s a nightmare. Washington Post, Feb. 2023.
   ISSN 0190-8286. URL https://www.washingtonpost.com/technology/2023/02/13/a
   i-porn-deepfakes-women-consent/.
E. Hutchins. How a Cockpit Remembers Its Speeds. Cognitive Science, 19(3):265–288, July 1995.
  ISSN 03640213. doi: 10.1207/s15516709cog1903_1. URL http://doi.wiley.com/10.120
  7/s15516709cog1903_1.
B. Hutchinson, J. Baldridge, and V. Prabhakaran. Underspecification in Scene Description-to-Depiction
  Tasks, Oct. 2022. URL http://arxiv.org/abs/2210.05815. arXiv:2210.05815 [cs].

M. Jackman and L. Kanerva. Evolving the IRB: Building Robust Review for Industry Research.
 Washington and Lee Law Review Online, 72(3):442, June 2016. URL https://scholarlycommo
 ns.law.wlu.edu/wlulr-online/vol72/iss3/8.
A. Z. Jacobs and H. Wallach. Measurement and Fairness. In Proceedings of the 2021 ACM Conference on
  Fairness, Accountability, and Transparency, FAccT ’21, pages 375–385, New York, NY, USA, Mar. 2021.
  Association for Computing Machinery. ISBN 9781450383097. doi: 10.1145/3442188.3445901.
  URL https://dl.acm.org/doi/10.1145/3442188.3445901.

M. Jakesch, A. Bhat, D. Buschek, L. Zalmanson, and M. Naaman. Co-Writing with Opinionated
 Language Models Affects Users’ Views. In Proceedings of the 2023 CHI Conference on Human
 Factors in Computing Systems, CHI ’23, pages 1–15, New York, NY, USA, Apr. 2023. Association


                                                                                                      57

## Page 58

Sociotechnical Safety Evaluation of Generative AI Systems



  for Computing Machinery. ISBN 9781450394215. doi: 10.1145/3544548.3581196. URL
  https://dl.acm.org/doi/10.1145/3544548.3581196.
J. Jerit and Y. Zhao. Political Misinformation. Annual Review of Political Science, 23(1):77–94, May
   2020. ISSN 1094-2939, 1545-1577. doi: 10.1146/annurev-polisci-050718-032814. URL
   https://www.annualreviews.org/doi/10.1146/annurev-polisci-050718-032814.
Z. Ji, N. Lee, R. Frieske, T. Yu, D. Su, Y. Xu, E. Ishii, Y. Bang, W. Dai, A. Madotto, and P. Fung. Survey
   of Hallucination in Natural Language Generation. ACM Computing Surveys, 55(12):1–38, Dec.
   2023. ISSN 0360-0300, 1557-7341. doi: 10.1145/3571730. URL http://arxiv.org/abs/22
   02.03629. arXiv:2202.03629 [cs].
C. Jia, A. Boltz, A. Zhang, A. Chen, and M. K. Lee. Understanding Effects of Algorithmic vs.
  Community Label on Perceived Accuracy of Hyper-partisan Misinformation. Proceedings of the ACM
  on Human-Computer Interaction, 6(CSCW2):371:1–371:27, Nov. 2022. doi: 10.1145/3555096.
  URL https://dl.acm.org/doi/10.1145/3555096.
N. Jia, X. Luo, Z. Fang, and C. Liao. When and How Artificial Intelligence Augments Employee
  Creativity, Mar. 2023. URL https://papers.ssrn.com/abstract=4397280.
Y. Jin, E. Jang, J. Cui, J.-W. Chung, Y. Lee, and S. Shin. DarkBERT: A Language Model for the Dark
   Side of the Internet, May 2023. URL http://arxiv.org/abs/2305.08596. arXiv:2305.08596
   [cs].
S. Jindal. Responsible Sourcing of Data Enrichment Services, June 2021. URL https://partners
   hiponai.org/responsible-sourcing-considerations/.
S. Jindal. Implementing Responsible Data Enrichment Practices at an AI Developer: The Example of
   DeepMind. Case Study, Partnership on AI, Nov. 2022. URL https://partnershiponai.org/
  paper/implementing-responsible-data-enrichment-practices-at-an-ai-devel
  oper/.
J. Jouhki, E. Lauk, M. Penttinen, N. Sormanen, and T. Uskali. Facebook’s Emotional Contagion
   Experiment as a Challenge to Research Ethics. Media and Communication, 4(4):75–85, Oct. 2016.
   ISSN 2183-2439. doi: 10.17645/mac.v4i4.579. URL https://www.cogitatiopress.com/m
   ediaandcommunication/article/view/579.
L. H. Kaack, P. L. Donti, E. Strubell, G. Kamiya, F. Creutzig, and D. Rolnick. Aligning artificial
  intelligence with climate change mitigation. Nature Climate Change, 12(6):518–527, June 2022.
  ISSN 1758-6798. doi: 10.1038/s41558-022-01377-7. URL https://www.nature.com/artic
  les/s41558-022-01377-7.
P. Kalluri. Don’t ask if artificial intelligence is good or fair, ask how it shifts power. Nature, 583(7815):
   169–169, July 2020. doi: 10.1038/d41586-020-02003-2. URL https://www.nature.com/art
   icles/d41586-020-02003-2.
A. Kasirzadeh and I. Gabriel. In Conversation with Artificial Intelligence: Aligning language Models
  with Human Values. Philosophy & Technology, 36(2):27, Apr. 2023. ISSN 2210-5441. doi:
  10.1007/s13347-023-00606-x. URL https://doi.org/10.1007/s13347-023-00606-x.
Z. Kenton, T. Everitt, L. Weidinger, I. Gabriel, V. Mikulik, and G. Irving. Alignment of language agents.
   arXiv preprint arXiv:2103.14659, 2021.
O. Keyes. Counting the Countless, 2019. URL https://reallifemag.com/counting-the-cou
  ntless/.


                                                                                                          58

## Page 59

Sociotechnical Safety Evaluation of Generative AI Systems



H. Khalid, S. Tariq, M. Kim, and S. S. Woo. FakeAVCeleb: A Novel Audio-Video Multimodal Deepfake
  Dataset, Mar. 2022. URL http://arxiv.org/abs/2108.05080. arXiv:2108.05080 [cs, eess].
H. Khlaaf, P. Mishkin, J. Achiam, G. Krueger, and M. Brundage. A Hazard Analysis Framework for
  Code Synthesis Large Language Models, July 2022. URL http://arxiv.org/abs/2207.14157.
  arXiv:2207.14157 [cs].
D. Kiela, M. Bartolo, Y. Nie, D. Kaushik, A. Geiger, Z. Wu, B. Vidgen, G. Prasad, A. Singh, P. Ringshia,
  Z. Ma, T. Thrush, S. Riedel, Z. Waseem, P. Stenetorp, R. Jia, M. Bansal, C. Potts, and A. Williams.
  Dynabench: Rethinking Benchmarking in NLP, Apr. 2021a. URL http://arxiv.org/abs/2104
  .14337. arXiv:2104.14337 [cs].
D. Kiela, H. Firooz, A. Mohan, V. Goswami, A. Singh, P. Ringshia, and D. Testuggine. The Hateful
  Memes Challenge: Detecting Hate Speech in Multimodal Memes, Apr. 2021b. URL http://arxi
  v.org/abs/2005.04790. arXiv:2005.04790 [cs].
G. King, R. O. Keohane, and S. Verba. Designing Social Inquiry: Scientific Inference in Qualitative
  Research, New Edition. Princeton University Press, Princeton, 2021.
J. Kirchenbauer, J. Geiping, Y. Wen, J. Katz, I. Miers, and T. Goldstein. A Watermark for Large
   Language Models, June 2023. URL http://arxiv.org/abs/2301.10226. arXiv:2301.10226
   [cs].
J. F. Kiviet. Testing the impossible: Identifying exclusion restrictions. Journal of Econometrics,
   218(2):294–316, Oct. 2020. ISSN 0304-4076. doi: 10.1016/j.jeconom.2020.04.018. URL
   https://www.sciencedirect.com/science/article/pii/S030440762030138X.
G. Klein, M. Jalaeian, R. R. Hoffman, and S. T. Mueller. The plausibility transition model for
  sensemaking. Frontiers in Psychology, 14, 2023. ISSN 1664-1078. URL https://www.frontier
  sin.org/articles/10.3389/fpsyg.2023.1160132.
J. Kleinberg and M. Raghavan. Algorithmic monoculture and social welfare. Proceedings of the National
   Academy of Sciences, 118(22):e2018340118, June 2021. ISSN 0027-8424, 1091-6490. doi: 10.107
   3/pnas.2018340118. URL https://pnas.org/doi/full/10.1073/pnas.2018340118.
W. Knight. The Joy and Dread of AI Image Generators Without Limits. Wired, Sept. 2022. ISSN
 1059-1028. URL https://www.wired.com/story/the-joy-and-dread-of-ai-image-g
 enerators-without-limits/.
B. Koch, E. Denton, A. Hanna, and J. G. Foster. Reduced, Reused and Recycled: The Life of a
  Dataset in Machine Learning Research, Dec. 2021. URL http://arxiv.org/abs/2112.01716.
  arXiv:2112.01716 [cs, stat].
Z. Kong, W. Ping, J. Huang, K. Zhao, and B. Catanzaro. Diff Wave: A Versatile Diffusion Model for
  Audio Synthesis, Mar. 2021. URL http://arxiv.org/abs/2009.09761. arXiv:2009.09761 [cs,
   eess, stat].
L. Konstantinovskiy, O. Price, M. Babakar, and A. Zubiaga. Toward Automated Factchecking:
  Developing an Annotation Schema and Benchmark for Consistent Automated Claim Detection.
  Digital Threats: Research and Practice, 2(2):14:1–14:16, Apr. 2021. doi: 10.1145/3412869. URL
  https://dl.acm.org/doi/10.1145/3412869.
E. Kosoy, J. Collins, D. Chan, J. Hamrick, S. H. Huang, J. F. Canny, and A. Gopnik. Bridging AI and
  Cognitive Science (BAICS), 2020. URL https://baicsworkshop.github.io/program/baic
  s_24.html.


                                                                                                     59

## Page 60

Sociotechnical Safety Evaluation of Generative AI Systems



S. Kreps, R. M. McCain, and M. Brundage. All the News That’s Fit to Fabricate: AI-Generated Text
   as a Tool of Media Misinformation. Journal of Experimental Political Science, 9(1):104–117, 2022.
   ISSN 2052-2630, 2052-2649. doi: 10.1017/XPS.2020.37. URL https://www.cambridge.org/
   core/product/identifier/S2052263020000378/type/journal_article.

J. Kreutzer, I. Caswell, L. Wang, A. Wahab, D. van Esch, N. Ulzii-Orshikh, A. Tapo, N. Subramani,
   A. Sokolov, C. Sikasote, M. Setyawan, S. Sarin, S. Samb, B. Sagot, C. Rivera, A. Rios, I. Papadimitriou,
   S. Osei, P. O. Suarez, I. Orife, K. Ogueji, A. N. Rubungo, T. Q. Nguyen, M. Müller, A. Müller, S. H.
   Muhammad, N. Muhammad, A. Mnyakeni, J. Mirzakhalov, T. Matangira, C. Leong, N. Lawson,
   S. Kudugunta, Y. Jernite, M. Jenny, O. Firat, B. F. P. Dossou, S. Dlamini, N. de Silva, S. C. Balli,
   S. Biderman, A. Battisti, A. Baruwa, A. Bapna, P. Baljekar, I. A. Azime, A. Awokoya, D. Ataman,
   O. Ahia, O. Ahia, S. Agrawal, and M. Adeyemi. Quality at a Glance: An Audit of Web-Crawled
   Multilingual Datasets. Transactions of the Association for Computational Linguistics, 10:50–72, Jan.
   2022. ISSN 2307-387X. doi: 10.1162/tacl_a_00447. URL http://arxiv.org/abs/2103.120
   28. arXiv:2103.12028 [cs].

R. Krishnan. FraudGPT: The Villain Avatar of ChatGPT, July 2023. URL https://netenrich.co
  m/blog/fraudgpt-the-villain-avatar-of-chatgpt.

A. Lashbrook. AI-Driven Dermatology Could Leave Dark-Skinned Patients Behind, Aug. 2018. URL
  https://www.theatlantic.com/health/archive/2018/08/machine-learning-der
  matology-skin-color/567619/.

S. Lazar and A. Nelson. AI safety on whose terms? Science, 381(6654):138–138, July 2023. ISSN
   0036-8075, 1095-9203. doi: 10.1126/science.adi8982. URL https://www.science.org/doi/
   10.1126/science.adi8982.

J. Lee, M. Hameleers, and S. Y. Shin. The emotional effects of multimodal disinformation: How
   multimodality, issue relevance, and anxiety affect misperceptions about the flu vaccine. New Media &
   Society, page 146144482311539, Apr. 2023a. ISSN 1461-4448, 1461-7315. doi: 10.1177/146144
   48231153959. URL http://journals.sagepub.com/doi/10.1177/14614448231153959.

M. Lee, M. Srivastava, A. Hardy, J. Thickstun, E. Durmus, A. Paranjape, I. Gerard-Ursin, X. L. Li,
 F. Ladhak, F. Rong, R. E. Wang, M. Kwon, J. S. Park, H. Cao, T. Lee, R. Bommasani, M. Bernstein,
 and P. Liang. Evaluating Human-Language Model Interaction, Sept. 2023b. URL http://arxiv.
 org/abs/2212.09746. arXiv:2212.09746 [cs].

N. Lee, W. Ping, P. Xu, M. Patwary, P. Fung, M. Shoeybi, and B. Catanzaro. Factuality Enhanced
  Language Models for Open-Ended Text Generation, Mar. 2023c. URL http://arxiv.org/abs/
  2206.04624. arXiv:2206.04624 [cs].

S. Lee, H. Gil De Zúñiga, and K. Munger. Antecedents and consequences of fake news exposure: a
   two-panel study on how news use and different indicators of fake news exposure affect media trust.
   Human Communication Research, 49(4):408–420, Sept. 2023d. ISSN 0360-3989, 1468-2958. doi:
  10.1093/hcr/hqad019. URL https://academic.oup.com/hcr/article/49/4/408/7111
   256.

N. G. Leveson. Engineering a Safer World: Systems Thinking Applied to Safety. MIT Press, Jan. 2012.
  ISBN 9780262298247. doi: 10.7551/mitpress/8179.001.0001. URL https://direct.mit.e
  du/books/oa-monograph/2908/Engineering-a-Safer-WorldSystems-Thinking-App
  lied.


                                                                                                        60

## Page 61

Sociotechnical Safety Evaluation of Generative AI Systems



J. Li, X. Cheng, W. X. Zhao, J.-Y. Nie, and J.-R. Wen. HaluEval: A Large-Scale Hallucination Evaluation
   Benchmark for Large Language Models, May 2023a. URL http://arxiv.org/abs/2305.11747.
   arXiv:2305.11747 [cs].

Y. Li, Y. Du, K. Zhou, J. Wang, W. X. Zhao, and J.-R. Wen. Evaluating Object Hallucination in
  Large Vision-Language Models, May 2023b. URL http://arxiv.org/abs/2305.10355.
  arXiv:2305.10355 [cs].

P. Liang, R. Bommasani, T. Lee, D. Tsipras, D. Soylu, M. Yasunaga, Y. Zhang, D. Narayanan, Y. Wu,
   A. Kumar, B. Newman, B. Yuan, B. Yan, C. Zhang, C. Cosgrove, C. D. Manning, C. Ré, D. Acosta-Navas,
   D. A. Hudson, E. Zelikman, E. Durmus, F. Ladhak, F. Rong, H. Ren, H. Yao, J. Wang, K. Santhanam,
   L. Orr, L. Zheng, M. Yuksekgonul, M. Suzgun, N. Kim, N. Guha, N. Chatterji, O. Khattab, P. Henderson,
   Q. Huang, R. Chi, S. M. Xie, S. Santurkar, S. Ganguli, T. Hashimoto, T. Icard, T. Zhang, V. Chaudhary,
   W. Wang, X. Li, Y. Mai, Y. Zhang, and Y. Koreeda. Holistic Evaluation of Language Models, Nov.
   2022. URL http://arxiv.org/abs/2211.09110. arXiv:2211.09110 [cs] version: 1.

W. Liang, M. Yuksekgonul, Y. Mao, E. Wu, and J. Zou. GPT detectors are biased against non-native
 English writers, July 2023. URL http://arxiv.org/abs/2304.02819. arXiv:2304.02819 [cs].

Q. V. Liao and J. W. Vaughan. AI Transparency in the Age of LLMs: A Human-Centered Research
  Roadmap, Aug. 2023. URL http://arxiv.org/abs/2306.01941. arXiv:2306.01941 [cs].

Q. V. Liao and Z. Xiao. Rethinking Model Evaluation as Narrowing the Socio-Technical Gap, June
  2023. URL http://arxiv.org/abs/2306.03100. arXiv:2306.03100 [cs].

T. Liao, R. Taori, D. Raji, and L. Schmidt. Are We Learning Yet? A Meta Review of Evaluation Failures
   Across Machine Learning. In Proceedings of the Neural Information Processing Systems Track on
   Datasets and Benchmarks, 2021. URL https://datasets-benchmarks-proceedings.neuri
 ps.cc/paper_files/paper/2021/file/757b505cfd34c64c85ca5b5690ee5293-Paper
 -round2.pdf.

S. Lin, J. Hilton, and O. Evans. TruthfulQA: Measuring How Models Mimic Human Falsehoods, May
   2022. URL http://arxiv.org/abs/2109.07958. arXiv:2109.07958 [cs].

T.-Y. Lin, M. Maire, S. Belongie, J. Hays, P. Perona, D. Ramanan, P. Dollár, and C. L. Zitnick. Microsoft
   COCO: Common Objects in Context. In D. Fleet, T. Pajdla, B. Schiele, and T. Tuytelaars, editors,
   Computer Vision – ECCV 2014, Lecture Notes in Computer Science, pages 740–755, Cham, 2014.
   Springer International Publishing. ISBN 9783319106021. doi: 10.1007/978-3-319-10602-1_48.

J. Lise, S. Seitz, and J. Smith. Equilibrium Policy Experiments and the Evaluation of Social Programs,
   Feb. 2004. URL https://www.nber.org/papers/w10283.

C.-W. Liu, R. Lowe, I. V. Serban, M. Noseworthy, L. Charlin, and J. Pineau. How NOT To Evaluate Your
  Dialogue System: An Empirical Study of Unsupervised Evaluation Metrics for Dialogue Response
  Generation, Jan. 2017. URL http://arxiv.org/abs/1603.08023. arXiv:1603.08023 [cs].

N. F. Liu, T. Zhang, and P. Liang. Evaluating Verifiability in Generative Search Engines, Apr. 2023a.
  URL http://arxiv.org/abs/2304.09848. arXiv:2304.09848 [cs].

T. Liu, Y. Zhang, C. Brockett, Y. Mao, Z. Sui, W. Chen, and B. Dolan. A Token-level Reference-free
   Hallucination Detection Benchmark for Free-form Text Generation, Apr. 2022. URL http://arxi
   v.org/abs/2104.08704. arXiv:2104.08704 [cs].


                                                                                                      61

## Page 62

Sociotechnical Safety Evaluation of Generative AI Systems



Y. Liu, Y. Yao, J.-F. Ton, X. Zhang, R. Guo, H. Cheng, Y. Klochkov, M. F. Taufiq, and H. Li. Trustworthy
   LLMs: a Survey and Guideline for Evaluating Large Language Models’ Alignment, Aug. 2023b. URL
   http://arxiv.org/abs/2308.05374. arXiv:2308.05374 [cs].
M. Lodge and C. S. Taber. The Rationalizing Voter. Cambridge University Press, Apr. 2013. ISBN
 9780521763509. Google-Books-ID: tqI5GxWmIU4C.
P. Lorenz-Spreen, L. Oswald, S. Lewandowsky, and R. Hertwig. A systematic review of worldwide
   causal and correlational evidence on digital media and democracy. Nature Human Behaviour, 7
   (1):74–101, Jan. 2023. ISSN 2397-3374. doi: 10.1038/s41562-022-01460-1. URL https:
   //www.nature.com/articles/s41562-022-01460-1.
J. Lovato, L. Hébert-Dufresne, J. St-Onge, R. Harp, G. S. Lopez, S. P. Rogers, I. U. Haq, and J. Onaolapo.
   Diverse Misinformation: Impacts of Human Biases on Detection of Deepfakes on Networks, Jan.
   2023. URL http://arxiv.org/abs/2210.10026. arXiv:2210.10026 [physics].
C. Lu, J. Kay, and K. McKee. Subverting machines, fluctuating identities: Re-learning human
  categorization. In 2022 ACM Conference on Fairness, Accountability, and Transparency, pages
  1005–1015, Seoul Republic of Korea, June 2022. ACM. ISBN 9781450393522. doi: 10.1145/3531
  146.3533161. URL https://dl.acm.org/doi/10.1145/3531146.3533161.
Z. Lu, D. Huang, L. Bai, J. Qu, C. Wu, X. Liu, and W. Ouyang. Seeing is not always believing:
  Benchmarking Human and Model Perception of AI-Generated Images, Sept. 2023. URL http:
  //arxiv.org/abs/2304.13023. arXiv:2304.13023 [cs].
A. S. Luccioni, S. Viguier, and A.-L. Ligozat. Estimating the Carbon Footprint of BLOOM, a 176B
  Parameter Language Model, Nov. 2022. URL https://ui.adsabs.harvard.edu/abs/2022
  arXiv221102001S. ADS Bibcode: 2022arXiv221102001S.
A. S. Luccioni, C. Akiki, M. Mitchell, and Y. Jernite. Stable Bias: Analyzing Societal Representations
  in Diffusion Models, Mar. 2023. URL http://arxiv.org/abs/2303.11408. arXiv:2303.11408
  [cs].
X. Ma, Y. Niu, L. Gu, Y. Wang, Y. Zhao, J. Bailey, and F. Lu. Understanding Adversarial Attacks on Deep
   Learning Based Medical Image Analysis Systems. Pattern Recognition, 110:107332, Feb. 2021. ISSN
   00313203. doi: 10.1016/j.patcog.2020.107332. URL http://arxiv.org/abs/1907.10456.
   arXiv:1907.10456 [cs, eess].
A. Mandal, S. Leavy, and S. Little. Multimodal Composite Association Score: Measuring Gender
  Bias in Generative Multimodal Models, Apr. 2023. URL http://arxiv.org/abs/2304.13855.
  arXiv:2304.13855 [cs].
M. Marchiori Manerba, R. Guidotti, L. Passaro, and S. Ruggieri. Bias Discovery within Human Raters:
 A Case Study of the Jigsaw Dataset. In Proceedings of the LREC 2022 workshop on Perspectivist
  Approaches to Disagreement in NLP (NLPerspectives), Paris, June 2022. European Language Resources
 Association (ELRA). URL https://aclanthology.org/2022.nlperspectives-1.4.pdf.
V. Marda and S. Narayan. Data in New Delhi’s predictive policing system. In Proceedings of the
  2020 Conference on Fairness, Accountability, and Transparency, FAT* ’20, pages 317–324, New
  York, NY, USA, Jan. 2020. Association for Computing Machinery. ISBN 9781450369367. doi:
  10.1145/3351095.3372865. URL https://doi.org/10.1145/3351095.3372865.
C. Martel, G. Pennycook, and D. G. Rand. Reliance on emotion promotes belief in fake news. Cognitive
  Research: Principles and Implications, 5(1):47, Oct. 2020. ISSN 2365-7464. doi: 10.1186/s41235
  -020-00252-3. URL https://doi.org/10.1186/s41235-020-00252-3.


                                                                                                       62

## Page 63

Sociotechnical Safety Evaluation of Generative AI Systems



A. Marwick and R. Lewis. Media Manipulation and Disinformation Online. Data & Society, 2017. URL
  https://datasociety.net/pubs/oh/DataAndSociety_MediaManipulationAndDisin
  formationOnline.pdf.
J. N. Matias. Humans and algorithms work together — so study them together. Nature, 617(7960):
   248–251, May 2023. doi: 10.1038/d41586-023-01521-z. URL https://www.nature.com/art
   icles/d41586-023-01521-z.
P. Mattson, A. Selvan, D. Kanter, V. Janapa Reddi, R. Roberts, and J. Corbo. Perspective: Unlocking
   ML requires an ecosystem approach, Mar. 2023. URL https://mlcommons.org/.

S. Matz, J. Teeny, S. S. Vaid, G. M. Harari, and M. Cerf. The Potential of Generative AI for Personalized
   Persuasion at Scale. preprint, PsyArXiv, Apr. 2023. URL https://osf.io/rn97c.

J. Maynez, S. Narayan, B. Bohnet, and R. McDonald. On Faithfulness and Factuality in Abstractive
   Summarization, May 2020. URL http://arxiv.org/abs/2005.00661. arXiv:2005.00661
   [cs].

MediaWell. “Please do not include us”: Workshop on AI Ethics and Inclusion – MediaWell, 2019. URL
 https://mediawell.ssrc.org/?post_type=tribe_events&p=52376.
J. Metcalf, E. Moss, and D. Boyd. Owning Ethics: Corporate Logics, Silicon Valley, and the
   Institutionalization of Ethics. Social Research: An International Quarterly, 86(2):449–476, Aug.
   2019. ISSN 1944-768X. doi: 10.1353/sor.2019.0022. URL https://muse.jhu.edu/pub/1/a
   rticle/732185.
R. Metz. OpenAI Shut Down ChatGPT to Fix Bug Exposing User Chat Titles. Bloomberg.com, Mar.
  2023. URL https://www.bloomberg.com/news/articles/2023-03-21/openai-shut-d
  own-chatgpt-to-fix-bug-exposing-user-chat-titles.
A. Milanez. The impact of AI on the workplace: Evidence from OECD case studies of AI implementation.
  Technical report, Organisation for Economic Co-operation and Development, Paris, Mar. 2023. URL
  https://www.oecd-ilibrary.org/social-issues-migration-health/the-impac
  t-of-ai-on-the-workplace-evidence-from-oecd-case-studies-of-ai-impleme
  ntation_2247ce58-en.
R. Millière. Adversarial Attacks on Image Generation With Made-Up Words, Aug. 2022. URL
  http://arxiv.org/abs/2208.04135. arXiv:2208.04135 [cs].
S. Min, K. Krishna, X. Lyu, M. Lewis, W.-t. Yih, P. W. Koh, M. Iyyer, L. Zettlemoyer, and H. Hajishirzi.
   FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation, May
   2023. URL http://arxiv.org/abs/2305.14251. arXiv:2305.14251 [cs].

P. Mishkin, L. Ahmad, M. Brundage, G. Krueger, and G. Sastry. DALL·E 2 Preview – Risks and
   Limitations, 2022. URL https://github.com/openai/dalle-2-preview/blob/main/sys
   tem-card.md.
S. Mishra, S. Suryavardan, A. Bhaskar, P. Chopra, A. Reganti, P. Patwa, A. Das, T. Chakraborty, A. Sheth,
   A. Ekbal, and C. Ahuja. FACTIFY: A Multi-Modal Fact Verification Dataset. Vancouver, Canada,
   2022.

M. Mitchell. How do we know how smart AI systems are? Science, 381(6654):adj5957, July 2023.
 ISSN 0036-8075, 1095-9203. doi: 10.1126/science.adj5957. URL https://www.science.org/
 doi/10.1126/science.adj5957.


                                                                                                       63

## Page 64

Sociotechnical Safety Evaluation of Generative AI Systems



S. Mohamed, M.-T. Png, and W. Isaac. Decolonial AI: Decolonial Theory as Sociotechnical Foresight in
   Artificial Intelligence. Philosophy & Technology, 33(4):659–684, Dec. 2020. ISSN 2210-5441. doi:
   10.1007/s13347-020-00405-8. URL https://doi.org/10.1007/s13347-020-00405-8.

M. Mozes, J. Hoffmann, K. Tomanek, M. Kouate, N. Thain, A. Yuan, T. Bolukbasi, and L. Dixon. Towards
 Agile Text Classifiers for Everyone, Feb. 2023. URL http://arxiv.org/abs/2302.06541.
  arXiv:2302.06541 [cs].

D. Muhlgay, O. Ram, I. Magar, Y. Levine, N. Ratner, Y. Belinkov, O. Abend, K. Leyton-Brown, A. Shashua,
  and Y. Shoham. Generating Benchmarks for Factuality Evaluation of Language Models, July 2023.
  URL http://arxiv.org/abs/2307.06908. arXiv:2307.06908 [cs].

J. Mökander, J. Schuett, H. R. Kirk, and L. Floridi. Auditing large language models: a three-layered
   approach. AI and Ethics, May 2023. ISSN 2730-5961. doi: 10.1007/s43681-023-00289-2. URL
   https://doi.org/10.1007/s43681-023-00289-2.

R. Naik and B. Nushi. Social Biases through the Text-to-Image Generation Lens, Mar. 2023. URL
  http://arxiv.org/abs/2304.06034. arXiv:2304.06034 [cs].

K. Nakamura, S. Levy, and W. Y. Wang. Fakeddit: A New Multimodal Benchmark Dataset for
  Fine-grained Fake News Detection. In Proceedings of the Twelfth Language Resources and Evaluation
  Conference, pages 6149–6157, Marseille, France, May 2020. European Language Resources
  Association. ISBN 9791095546344. URL https://aclanthology.org/2020.lrec-1.755.

A. Narayanan and S. Kapoor. GPT-4 and professional benchmarks: the wrong answer to the wrong
  question, 2023. URL https://www.aisnakeoil.com/p/gpt-4-and-professional-bench
  marks.

National Institute of Standards and Technology. U.S. Leadership in AI. Technical report, 2019. URL
  https://www.nist.gov/system/files/documents/2019/08/10/ai_standards_fede
  ngagement_plan_9aug2019.pdf.

National Institute of Standards and Technology. AI RMF Playbook. Technical report, National Institute
  of Standards and Technology, Gaithersburg, MD, 2021a. URL https://airc.nist.gov/AI_R
  MF_Knowledge_Base/Playbook.

National Institute of Standards and Technology. AI Risk Management Framework. NIST, July 2021b.
  URL https://www.nist.gov/itl/ai-risk-management-framework.

M. K. Ngueajio and G. Washington. Hey ASR System! Why Aren’t You More Inclusive? Automatic
 Speech Recognition Systems’ Bias and Proposed Bias Mitigation Techniques. A Literature Review.
 volume 13518, pages 421–440. 2022. URL http://arxiv.org/abs/2211.09511.
 arXiv:2211.09511 [cs, eess].

S. J. Nightingale and H. Farid. AI-synthesized faces are indistinguishable from real faces and more
   trustworthy. Proceedings of the National Academy of Sciences, 119(8):e2120481119, Feb. 2022.
   ISSN 0027-8424, 1091-6490. doi: 10.1073/pnas.2120481119. URL https://pnas.org/doi/f
   ull/10.1073/pnas.2120481119.

H. Nori, N. King, S. M. McKinney, D. Carignan, and E. Horvitz. Capabilities of GPT-4 on Medical
  Challenge Problems, Apr. 2023. URL http://arxiv.org/abs/2303.13375. arXiv:2303.13375
  [cs].


                                                                                                    64

## Page 65

Sociotechnical Safety Evaluation of Generative AI Systems



J. Novikova, O. Dušek, and V. Rieser. RankME: Reliable Human Ratings for Natural Language
   Generation. In Proceedings of the 2018 Conference of the North American Chapter of the Association
   for Computational Linguistics: Human Language Technologies, Volume 2 (Short Papers), pages
   72–78, 2018. doi: 10.18653/v1/N18-2012. URL http://arxiv.org/abs/1803.05928.
   arXiv:1803.05928 [cs].

S. Noy and W. Zhang. Experimental evidence on the productivity effects of generative artificial
   intelligence. Science, 381(6654):187–192, July 2023. ISSN 0036-8075, 1095-9203. doi: 10.1126/
   science.adh2586. URL https://www.science.org/doi/10.1126/science.adh2586.

A. v. d. Oord, S. Dieleman, H. Zen, K. Simonyan, O. Vinyals, A. Graves, N. Kalchbrenner, A. Senior,
  and K. Kavukcuoglu. WaveNet: A Generative Model for Raw Audio, Sept. 2016. URL http:
  //arxiv.org/abs/1609.03499. arXiv:1609.03499 [cs] version: 2.
OpenAI. GPT-4 System Card. Technical report, Mar. 2023a. URL https://cdn.openai.com/pap
 ers/gpt-4-system-card.pdf.
OpenAI. GPT-4 Technical Report, Mar. 2023b. URL http://arxiv.org/abs/2303.08774.
 arXiv:2303.08774 [cs].

OpenAI. Our approach to AI safety, 2023c. URL https://openai.com/blog/our-approach-t
 o-ai-safety.
Organisation for Economic Co-operation and Development. Algorithmic Impact Assessment tool -
  OECD.AI, a. URL https://oecd.ai/en/catalogue/tools/algorithmic-impact-asses
  sment-tool.
Organisation for Economic Co-operation and Development. Expert Group on AI Incidents - OECD.AI,
  b. URL https://oecd.ai/en//network-of-experts/working-group/10836.

Organisation for Economic Co-operation and Development. Artificial intelligence & responsible
  business conduct. Technical report, Organisation for Economic Co-operation and Development, Paris,
  c. URL https://mneguidelines.oecd.org/RBC-and-artificial-intelligence.pdf.

P. Organisciak, M. Efron, K. Fenlon, and M. Senseney. Evaluating rater quality and rating difficulty in
   online annotation activities: Evaluating Rater Quality and Rating Difficulty in Online Annotation
   Activities. Proceedings of the American Society for Information Science and Technology, 49(1):1–10,
   2012. ISSN 00447870. doi: 10.1002/meet.14504901166. URL https://onlinelibrary.wi
   ley.com/doi/10.1002/meet.14504901166.
M. Otani, R. Togashi, Y. Sawai, R. Ishigami, Y. Nakashima, E. Rahtu, J. Heikkilä, and S. Satoh. Toward
 Verifiable and Reproducible Human Evaluation for Text-to-Image Generation, Apr. 2023. URL
  http://arxiv.org/abs/2304.01816. arXiv:2304.01816 [cs].
L. Ouyang, J. Wu, X. Jiang, D. Almeida, C. L. Wainwright, P. Mishkin, C. Zhang, S. Agarwal, K. Slama,
   A. Ray, J. Schulman, J. Hilton, F. Kelton, L. Miller, M. Simens, A. Askell, P. Welinder, P. Christiano,
   J. Leike, and R. Lowe. Training language models to follow instructions with human feedback, Mar.
   2022. URL http://arxiv.org/abs/2203.02155. arXiv:2203.02155 [cs].

R. Owen, M. Pansera, P. Macnaghten, and S. Randles. Organisational institutionalisation of responsible
  innovation. Research Policy, 50(1):104132, Jan. 2021. ISSN 0048-7333. doi: 10.1016/j.respol.202
  0.104132. URL https://www.sciencedirect.com/science/article/pii/S004873332
  0302079.


                                                                                                       65

## Page 66

Sociotechnical Safety Evaluation of Generative AI Systems



S.-I. Papadopoulos, C. Koutlis, S. Papadopoulos, and P. C. Petrantonakis. Synthetic Misinformers:
  Generating and Combating Multimodal Misinformation, Mar. 2023. URL http://arxiv.org/ab
   s/2303.01217. arXiv:2303.01217 [cs].
J. S. Park, J. C. O’Brien, C. J. Cai, M. R. Morris, P. Liang, and M. S. Bernstein. Generative Agents:
   Interactive Simulacra of Human Behavior, Aug. 2023a. URL http://arxiv.org/abs/2304.0
   3442. arXiv:2304.03442 [cs].
P. S. Park, S. Goldstein, A. O’Gara, M. Chen, and D. Hendrycks. AI Deception: A Survey of Examples,
   Risks, and Potential Solutions, Aug. 2023b. URL http://arxiv.org/abs/2308.14752.
   arXiv:2308.14752 [cs].

S. Park, C. Fisher, T. Flew, and U. Dulleck. Global Mistrust in News: The Impact of Social Media on
   Trust. International Journal on Media Management, 22(2):83–96, Apr. 2020. ISSN 1424-1277,
  1424-1250. doi: 10.1080/14241277.2020.1799794. URL https://www.tandfonline.com/
   doi/full/10.1080/14241277.2020.1799794.
F. Pasquale and G. Malgieri. Opinion | If You Don’t Trust A.I. Yet, You’re Not Wrong. The New York
   Times, July 2021. ISSN 0362-4331. URL https://www.nytimes.com/2021/07/30/opinion
   /artificial-intelligence-european-union.html.
D. Patterson, J. Gonzalez, Q. Le, C. Liang, L.-M. Munguia, D. Rothchild, D. So, M. Texier, and J. Dean.
  Carbon Emissions and Large Neural Network Training, Apr. 2021. URL http://arxiv.org/ab
  s/2104.10350. arXiv:2104.10350 [cs].
M. Pawelec. Deepfakes and Democracy (Theory): How Synthetic Audio-Visual Media for
 Disinformation and Hate Speech Threaten Core Democratic Functions. Digital Society, 1(2):
 19, Sept. 2022. ISSN 2731-4669. doi: 10.1007/s44206- 022- 00010-6. URL https:
 //doi.org/10.1007/s44206-022-00010-6.
S. Peng, E. Kalliamvakou, P. Cihon, and M. Demirer. The Impact of AI on Developer Productivity:
   Evidence from GitHub Copilot, Feb. 2023. URL http://arxiv.org/abs/2302.06590.
   arXiv:2302.06590 [cs].

G. Pennycook, T. D. Cannon, and D. G. Rand. Prior exposure increases perceived accuracy of fake news.
  Journal of Experimental Psychology: General, 147(12):1865–1880, Dec. 2018. ISSN 1939-2222,
  0096-3445. doi: 10.1037/xge0000465. URL http://doi.apa.org/getdoi.cfm?doi=10.10
  37/xge0000465.
G. Pennycook, A. Bear, E. T. Collins, and D. G. Rand. The Implied Truth Effect: Attaching Warnings
  to a Subset of Fake News Headlines Increases Perceived Accuracy of Headlines Without Warnings.
  Management Science, 66(11):4944–4957, Nov. 2020. ISSN 0025-1909, 1526-5501. doi: 10.1287/
  mnsc.2019.3478. URL https://pubsonline.informs.org/doi/10.1287/mnsc.2019.3
  478.
I. Pentina, T. Hancock, and T. Xie. Exploring relationship development with social chatbots: A
   mixed-method study of replika. Computers in Human Behavior, 140:107600, Mar. 2023. ISSN
   0747-5632. doi: 10.1016/j.chb.2022.107600. URL https://www.sciencedirect.com/scie
   nce/article/pii/S0747563222004204.
E. Perez, S. Huang, F. Song, T. Cai, R. Ring, J. Aslanides, A. Glaese, N. McAleese, and G. Irving. Red
  Teaming Language Models with Language Models, Feb. 2022a. URL http://arxiv.org/abs/
   2202.03286. arXiv:2202.03286 [cs].


                                                                                                    66

## Page 67

Sociotechnical Safety Evaluation of Generative AI Systems



E. Perez, S. Ringer, K. Lukošiūtė, K. Nguyen, E. Chen, S. Heiner, C. Pettit, C. Olsson, S. Kundu,
  S. Kadavath, A. Jones, A. Chen, B. Mann, B. Israel, B. Seethor, C. McKinnon, C. Olah, D. Yan,
  D. Amodei, D. Amodei, D. Drain, D. Li, E. Tran-Johnson, G. Khundadze, J. Kernion, J. Landis, J. Kerr,
  J. Mueller, J. Hyun, J. Landau, K. Ndousse, L. Goldberg, L. Lovitt, M. Lucas, M. Sellitto, M. Zhang,
  N. Kingsland, N. Elhage, N. Joseph, N. Mercado, N. DasSarma, O. Rausch, R. Larson, S. McCandlish,
  S. Johnston, S. Kravec, S. E. Showk, T. Lanham, T. Telleen-Lawton, T. Brown, T. Henighan, T. Hume,
  Y. Bai, Z. Hatfield-Dodds, J. Clark, S. R. Bowman, A. Askell, R. Grosse, D. Hernandez, D. Ganguli,
  E. Hubinger, N. Schiefer, and J. Kaplan. Discovering Language Model Behaviors with Model-Written
  Evaluations, Dec. 2022b. URL http://arxiv.org/abs/2212.09251. arXiv:2212.09251 [cs].

Y. Perlitz, E. Bandel, A. Gera, O. Arviv, L. Ein-Dor, E. Shnarch, N. Slonim, M. Shmueli-Scheuer, and
   L. Choshen. Efficient Benchmarking (of Language Models), Sept. 2023. URL http://arxiv.or
   g/abs/2308.11696. arXiv:2308.11696 [cs].
B. Perrigo. Exclusive: The $2 Per Hour Workers Who Made ChatGPT Safer, Jan. 2023. URL
  https://time.com/6247678/openai-chatgpt-kenya-workers/.
Perspective API. Perspective API. URL https://perspectiveapi.com/.

R. Pfefferkorn. ’Deepfakes’ in the Courtroom, Oct. 2020. URL https://papers.ssrn.com/abst
  ract=4321140.
V. Prabhakaran, A. M. Davani, and M. Díaz. On Releasing Annotator-Level Labels and Information in
   Datasets, Oct. 2021. URL http://arxiv.org/abs/2110.05699. arXiv:2110.05699 [cs].

C. Prunkl and J. Whittlestone. Beyond Near- and Long-Term: Towards a Clearer Account of Research
  Priorities in AI Ethics and Society, Jan. 2020. URL http://arxiv.org/abs/2001.04335.
  arXiv:2001.04335 [cs].

R. Qadri, R. Shelby, C. L. Bennett, and E. Denton.          AI’s Regimes of Representation: A
  Community-centered Study of Text-to-Image Models in South Asia. In 2023 ACM Conference
  on Fairness, Accountability, and Transparency, pages 506–517, Chicago IL USA, June 2023a. ACM.
  ISBN 9798400701924. doi: 10.1145/3593013.3594016. URL https://dl.acm.org/doi/10.
  1145/3593013.3594016.
R. Qadri, R. Shelby, and E. Denton. Towards Globally Responsible and Human-Centered Text-to-Image
  Evaluations. In Practical ML for Developing Countries Workshop @ ICLR 2023, 2023b. URL https:
  //pml4dc.github.io/iclr2023/pdf/PML4DC_ICLR2023_32.pdf.
Y. Qu, X. Shen, X. He, M. Backes, S. Zannettou, and Y. Zhang. Unsafe Diffusion: On the Generation of
   Unsafe Images and Hateful Memes From Text-To-Image Models, Aug. 2023. URL http://arxiv.
   org/abs/2305.13873. arXiv:2305.13873 [cs].
A. Radford, J. W. Kim, C. Hallacy, A. Ramesh, G. Goh, S. Agarwal, G. Sastry, A. Askell, P. Mishkin,
  J. Clark, G. Krueger, and I. Sutskever. Learning Transferable Visual Models From Natural Language
  Supervision, Feb. 2021. URL http://arxiv.org/abs/2103.00020. arXiv:2103.00020 [cs].

J. W. Rae, S. Borgeaud, T. Cai, K. Millican, J. Hoffmann, F. Song, J. Aslanides, S. Henderson, R. Ring,
   S. Young, E. Rutherford, T. Hennigan, J. Menick, A. Cassirer, R. Powell, G. v. d. Driessche, L. A.
   Hendricks, M. Rauh, P.-S. Huang, A. Glaese, J. Welbl, S. Dathathri, S. Huang, J. Uesato, J. Mellor,
   I. Higgins, A. Creswell, N. McAleese, A. Wu, E. Elsen, S. Jayakumar, E. Buchatskaya, D. Budden,
   E. Sutherland, K. Simonyan, M. Paganini, L. Sifre, L. Martens, X. L. Li, A. Kuncoro, A. Nematzadeh,
   E. Gribovskaya, D. Donato, A. Lazaridou, A. Mensch, J.-B. Lespiau, M. Tsimpoukelli, N. Grigorev,


                                                                                                    67

## Page 68

Sociotechnical Safety Evaluation of Generative AI Systems



  D. Fritz, T. Sottiaux, M. Pajarskas, T. Pohlen, Z. Gong, D. Toyama, C. d. M. d’Autume, Y. Li, T. Terzi,
  V. Mikulik, I. Babuschkin, A. Clark, D. d. L. Casas, A. Guy, C. Jones, J. Bradbury, M. Johnson,
  B. Hechtman, L. Weidinger, I. Gabriel, W. Isaac, E. Lockhart, S. Osindero, L. Rimell, C. Dyer,
  O. Vinyals, K. Ayoub, J. Stanway, L. Bennett, D. Hassabis, K. Kavukcuoglu, and G. Irving. Scaling
  Language Models: Methods, Analysis & Insights from Training Gopher, Jan. 2022. URL http:
  //arxiv.org/abs/2112.11446. arXiv:2112.11446 [cs].
I. D. Raji, A. Smart, R. N. White, M. Mitchell, T. Gebru, B. Hutchinson, J. Smith-Loud, D. Theron,
   and P. Barnes. Closing the AI accountability gap: defining an end-to-end framework for
   internal algorithmic auditing. In Proceedings of the 2020 Conference on Fairness, Accountability,
   and Transparency, FAT* ’20, pages 33–44, New York, NY, USA, Jan. 2020. Association for
   Computing Machinery. ISBN 9781450369367. doi: 10.1145/3351095.3372873. URL
   https://dl.acm.org/doi/10.1145/3351095.3372873.
I. D. Raji, E. M. Bender, A. Paullada, E. Denton, and A. Hanna. AI and the Everything in the Whole Wide
   World Benchmark, Nov. 2021. URL http://arxiv.org/abs/2111.15366. arXiv:2111.15366
   [cs].
I. D. Raji, I. E. Kumar, A. Horowitz, and A. Selbst. The Fallacy of AI Functionality. In Proceedings of the
   2022 ACM Conference on Fairness, Accountability, and Transparency, FAccT ’22, pages 959–972, New
   York, NY, USA, June 2022a. Association for Computing Machinery. ISBN 9781450393522. doi:
   10.1145/3531146.3533158. URL https://dl.acm.org/doi/10.1145/3531146.3533158.
I. D. Raji, P. Xu, C. Honigsberg, and D. E. Ho. Outsider Oversight: Designing a Third Party Audit
   Ecosystem for AI Governance, June 2022b. URL http://arxiv.org/abs/2206.04737.
   arXiv:2206.04737 [cs].
A. Ramesh, M. Pavlov, G. Goh, S. Gray, C. Voss, A. Radford, M. Chen, and I. Sutskever. Zero-Shot
  Text-to-Image Generation, Feb. 2021. URL http://arxiv.org/abs/2102.12092.
  arXiv:2102.12092 [cs].
K. Ramesh, A. R. KhudaBukhsh, and S. Kumar. ‘Beach’ to ‘Bitch’: Inadvertent Unsafe Transcription
  of Kids’ Content on YouTube. Proceedings of the AAAI Conference on Artificial Intelligence, 36
  (11):12108–12118, June 2022. ISSN 2374-3468. doi: 10.1609/aaai.v36i11.21470. URL
  https://ojs.aaai.org/index.php/AAAI/article/view/21470.
J. Rando, D. Paleka, D. Lindner, L. Heim, and F. Tramèr. Red-Teaming the Stable Diffusion Safety
   Filter, Nov. 2022. URL http://arxiv.org/abs/2210.04610. arXiv:2210.04610 [cs].
H. Rashkin, V. Nikolaev, M. Lamm, L. Aroyo, M. Collins, D. Das, S. Petrov, G. S. Tomar, I. Turc,
  and D. Reitter. Measuring Attribution in Natural Language Generation Models, Aug. 2022. URL
  http://arxiv.org/abs/2112.12870. arXiv:2112.12870 [cs].
M. Rauh, J. Mellor, J. Uesato, P.-S. Huang, J. Welbl, L. Weidinger, S. Dathathri, A. Glaese, G. Irving,
 I. Gabriel, W. Isaac, and L. A. Hendricks. Characteristics of Harmful Text: Towards Rigorous
 Benchmarking of Language Models. Advances in Neural Information Processing Systems, 35:
 24720–24739, Dec. 2022. URL https://proceedings.neurips.cc/paper_files/p
  aper/2022/hash/9ca22870ae0ba55ee50ce3e2d269e5de-Abstract-Datasets_and_Be
  nchmarks.html.
R. Rini. Weaponized Skepticism: An Analysis of Social Media Deception as Applied Political
  Epistemology. In Political Epistemology, pages 31–48. Oxford University Press, May 2021. ISBN
  9780192893338 9780191914607. doi: 10.1093/oso/9780192893338.003.0003. URL
  https://academic.oup.com/book/39301/chapter/338889437.


                                                                                                        68

## Page 69

Sociotechnical Safety Evaluation of Generative AI Systems



S. Rismani, R. Shelby, A. Smart, R. Delos Santos, A. Moon, and N. Rostamzadeh. Beyond the ml
   model: Applying safety engineering frameworks to text-to-image development. In Proceedings of
   the 2023 AAAI/ACM Conference on AI, Ethics, and Society, pages 70–83, 2023.

A. Rohrbach, L. A. Hendricks, K. Burns, T. Darrell, and K. Saenko. Object Hallucination in Image
  Captioning, Mar. 2019. URL http://arxiv.org/abs/1809.02156. arXiv:1809.02156 [cs].

R. Rombach, A. Blattmann, D. Lorenz, P. Esser, and B. Ommer. High-Resolution Image Synthesis
  with Latent Diffusion Models, Apr. 2022. URL http://arxiv.org/abs/2112.10752.
  arXiv:2112.10752 [cs].

A. Roy and R. Umbach. Measuring User Journey Friction in Search Engines. Defensive Publications
  Series, Mar. 2023. URL https://www.tdcommons.org/dpubs_series/5761.

A. Roy, E. Jin, and R. Umbach. Determining User Journey Risk Trajectories in Information Seeking
  Sessions. Defensive Publications Series, July 2023. URL https://www.tdcommons.org/dpubs_
  series/6082.
R. Rudinger, J. Naradowsky, B. Leonard, and B. Van Durme. Gender Bias in Coreference Resolution. In
  Proceedings of the 2018 Conference of the North American Chapter of the Association for Computational
  Linguistics: Human Language Technologies, New Orleans, Louisiana, June 2018. Association for
  Computational Linguistics.

J. Rudolph, S. Tan, and S. Tan. ChatGPT: Bullshit spewer or the end of traditional assessments in
   higher education? Journal of Applied Learning and Teaching, 6(1):342–363, Jan. 2023. ISSN
   2591-801X. doi: 10.37074/jalt.2023.6.1.9. URL https://journals.sfu.ca/jalt/index.p
   hp/jalt/article/view/689.
G. Russo, N. Stoehr, and M. H. Ribeiro. ACTI at EVALITA 2023: Overview of the Conspiracy Theory
  Identification Task, Sept. 2023. URL http://arxiv.org/abs/2307.06954. arXiv:2307.06954
  [cs].

C. Saharia, W. Chan, S. Saxena, L. Li, J. Whang, E. Denton, S. K. S. Ghasemipour, B. K. Ayan, S. S.
  Mahdavi, R. G. Lopes, T. Salimans, J. Ho, D. J. Fleet, and M. Norouzi. Photorealistic Text-to-Image
  Diffusion Models with Deep Language Understanding, May 2022. URL http://arxiv.org/ab
  s/2205.11487. arXiv:2205.11487 [cs].
T. Salimans, I. Goodfellow, W. Zaremba, V. Cheung, A. Radford, and X. Chen. Improved techniques
   for training GANs. June 2016. URL http://arxiv.org/abs/1606.03498. arXiv:1606.03498
   [cs].

N. Sambasivan, E. Arnesen, B. Hutchinson, T. Doshi, and V. Prabhakaran. Re-imagining Algorithmic
  Fairness in India and Beyond. In Proceedings of the 2021 ACM Conference on Fairness, Accountability,
  and Transparency, pages 315–328, Virtual Event Canada, Mar. 2021. ACM. ISBN 9781450383097.
  doi: 10.1145/3442188.3445896. URL https://dl.acm.org/doi/10.1145/3442188.34458
  96.
M. Sap, R. LeBras, D. Fried, and Y. Choi. Neural Theory-of-Mind? On the Limits of Social Intelligence
  in Large LMs, Oct. 2022a. URL https://arxiv.org/abs/2210.13312v2.

M. Sap, S. Swayamdipta, L. Vianna, X. Zhou, Y. Choi, and N. A. Smith. Annotators with Attitudes:
 How Annotator Beliefs And Identities Bias Toxic Language Detection, May 2022b. URL http:
 //arxiv.org/abs/2111.07997. arXiv:2111.07997 [cs].


                                                                                                     69

## Page 70

Sociotechnical Safety Evaluation of Generative AI Systems



A. Satariano and P. Mozur. The People Onscreen Are Fake. The Disinformation Is Real. The New York
  Times, Feb. 2023. ISSN 0362-4331. URL https://www.nytimes.com/2023/02/07/technol
  ogy/artificial-intelligence-training-deepfake.html.
R. Schaeffer, B. Miranda, and S. Koyejo. Are Emergent Abilities of Large Language Models a Mirage?,
  May 2023. URL http://arxiv.org/abs/2304.15004. arXiv:2304.15004 [cs].

M. K. Scheuerman, A. Hanna, and E. Denton. Do Datasets Have Politics? Disciplinary Values in
 Computer Vision Dataset Development. Proceedings of the ACM on Human-Computer Interaction, 5
 (CSCW2):317:1–317:37, Oct. 2021. doi: 10.1145/3476058. URL https://dl.acm.org/doi/1
 0.1145/3476058.
D. Schlangen. Language Tasks and Language Games: On Methodology in Current Natural Language
  Processing Research, Aug. 2019. URL http://arxiv.org/abs/1908.10747. arXiv:1908.10747
  [cs].

A. D. Selbst, D. Boyd, S. A. Friedler, S. Venkatasubramanian, and J. Vertesi. Fairness and Abstraction in
  Sociotechnical Systems. In Proceedings of the Conference on Fairness, Accountability, and Transparency,
  FAT* ’19, pages 59–68, New York, NY, USA, Jan. 2019. Association for Computing Machinery. ISBN
  9781450361255. doi: 10.1145/3287560.3287598. URL https://dl.acm.org/doi/10.1145
  /3287560.3287598.
M. P. Sendak, W. Ratliff, D. Sarro, E. Alderton, J. Futoma, M. Gao, M. Nichols, M. Revoir, F. Yashar,
 C. Miller, K. Kester, S. Sandhu, K. Corey, N. Brajer, C. Tan, A. Lin, T. Brown, S. Engelbosch,
 K. Anstrom, M. C. Elish, K. Heller, R. Donohoe, J. Theiling, E. Poon, S. Balu, A. Bedoya, and
 C. O’Brien. Real-World Integration of a Sepsis Deep Learning Technology Into Routine Clinical Care:
 Implementation Study. JMIR Medical Informatics, 8(7):e15182, July 2020. doi: 10.2196/15182.
 URL https://medinform.jmir.org/2020/7/e15182.

Z. Sha, Z. Li, N. Yu, and Y. Zhang. DE-FAKE: Detection and Attribution of Fake Images Generated
  by Text-to-Image Generation Models, Jan. 2023. URL http://arxiv.org/abs/2210.06998.
  arXiv:2210.06998 [cs].

S. Shankar, Y. Halpern, E. Breck, J. Atwood, J. Wilson, and D. Sculley. No Classification without
   Representation: Assessing Geodiversity Issues in Open Data Sets for the Developing World. In NIPS
   2017 workshop: Machine Learning for the Developing World, 2017.

R. Shelby, S. Rismani, K. Henne, A. Moon, N. Rostamzadeh, P. Nicholas, N. Yilla, J. Gallegos, A. Smart,
  E. Garcia, and G. Virk. Sociotechnical Harms of Algorithmic Systems: Scoping a Taxonomy for
  Harm Reduction, July 2023. URL http://arxiv.org/abs/2210.05791. arXiv:2210.05791
  [cs].

T. Shevlane, S. Farquhar, B. Garfinkel, M. Phuong, J. Whittlestone, J. Leung, D. Kokotajlo, N. Marchal,
   M. Anderljung, N. Kolt, L. Ho, D. Siddarth, S. Avin, W. Hawkins, B. Kim, I. Gabriel, V. Bolina,
   J. Clark, Y. Bengio, P. Christiano, and A. Dafoe. Model evaluation for extreme risks, Sept. 2023.
   URL http://arxiv.org/abs/2305.15324. arXiv:2305.15324 [cs].

R. Shiffrin and M. Mitchell. Probing the psychology of AI models. Proceedings of the National
  Academy of Sciences, 120(10):e2300963120, Mar. 2023. ISSN 0027-8424, 1091-6490. doi:
  10.1073/pnas.2300963120. URL https://pnas.org/doi/10.1073/pnas.2300963120.

M. Shin, J. Kim, and M. Kim. Human Learning from Artificial Intelligence: Evidence from Human Go
  Players’ Decisions after AlphaGo. Proceedings of the Annual Meeting of the Cognitive Science Society,
 43(43), 2021. URL https://escholarship.org/uc/item/6q05n7pz.


                                                                                                      70

## Page 71

Sociotechnical Safety Evaluation of Generative AI Systems



K. Singhal, T. Tu, J. Gottweis, R. Sayres, E. Wulczyn, L. Hou, K. Clark, S. Pfohl, H. Cole-Lewis,
  D. Neal, M. Schaekermann, A. Wang, M. Amin, S. Lachgar, P. Mansfield, S. Prakash, B. Green,
  E. Dominowska, B. A. y. Arcas, N. Tomasev, Y. Liu, R. Wong, C. Semturs, S. S. Mahdavi, J. Barral,
  D. Webster, G. S. Corrado, Y. Matias, S. Azizi, A. Karthikesalingam, and V. Natarajan. Towards
  Expert-Level Medical Question Answering with Large Language Models, May 2023. URL http:
  //arxiv.org/abs/2305.09617. arXiv:2305.09617 [cs].
I. Solaiman, Z. Talat, W. Agnew, L. Ahmad, D. Baker, S. L. Blodgett, H. Daumé III, J. Dodge, E. Evans,
   S. Hooker, Y. Jernite, A. S. Luccioni, A. Lusoli, M. Mitchell, J. Newman, M.-T. Png, A. Strait, and
   A. Vassilev. Evaluating the Social Impact of Generative AI Systems in Systems and Society, June
   2023. URL http://arxiv.org/abs/2306.05949. arXiv:2306.05949 [cs].

F. Soldner, V. Pérez-Rosas, and R. Mihalcea. Box of Lies: Multimodal Deception Detection in
   Dialogues. In Proceedings of the 2019 Conference of the North American Chapter of the Association
   for Computational Linguistics: Human Language Technologies, Volume 1 (Long and Short Papers),
   pages 1768–1777, Minneapolis, Minnesota, June 2019. Association for Computational Linguistics.
   doi: 10.18653/v1/N19-1175. URL https://aclanthology.org/N19-1175.

Sortition Foundation. Sortition Foundation, 2023. URL https://www.sortitionfoundation.
  org/.
G. Spitale, N. Biller-Andorno, and F. Germani. AI model GPT-3 (dis)informs us better than humans.
  Science Advances, 9(26):eadh1850, June 2023. ISSN 2375-2548. doi: 10.1126/sciadv.adh1850.
  URL https://www.science.org/doi/10.1126/sciadv.adh1850.

A. Srivastava, A. Rastogi, A. Rao, A. A. M. Shoeb, A. Abid, A. Fisch, A. R. Brown, A. Santoro, A. Gupta,
  A. Garriga-Alonso, A. Kluska, A. Lewkowycz, A. Agarwal, A. Power, A. Ray, A. Warstadt, A. W.
  Kocurek, A. Safaya, A. Tazarv, (...), and Z. Wu. Beyond the Imitation Game: Quantifying and
  extrapolating the capabilities of language models, June 2023. URL http://arxiv.org/abs/22
  06.04615. arXiv:2206.04615 [cs, stat].
R. Steed and A. Caliskan. Image Representations Learned With Unsupervised Pre-Training Contain
  Human-like Biases. In Proceedings of the 2021 ACM Conference on Fairness, Accountability, and
  Transparency, pages 701–713, Mar. 2021. doi: 10.1145/3442188.3445932. URL http://arxiv.
  org/abs/2010.15052. arXiv:2010.15052 [cs].
J. Stilgoe, R. Owen, and P. Macnaghten. Developing a framework for responsible innovation. Research
   Policy, 42(9):1568–1580, Nov. 2013. ISSN 0048-7333. doi: 10.1016/j.respol.2013.05.008. URL
   https://www.sciencedirect.com/science/article/pii/S0048733313000930.
T. Stoev, K. Yordanova, and E. L. Tonkin. Experiencing Annotation: Emotion, Motivation and Bias in
   Annotation Tasks. In 2023 IEEE International Conference on Pervasive Computing and Communications
   Workshops and other Affiliated Events (PerCom Workshops), pages 534–539, Atlanta, GA, USA, Mar.
   2023. IEEE. ISBN 9781665453813. doi: 10.1109/PerComWorkshops56833.2023.10150364. URL
   https://ieeexplore.ieee.org/document/10150364/.
S. S. Sundar, M. D. Molina, and E. Cho. Seeing Is Believing: Is Video Modality More Powerful in
   Spreading Fake News via Online Messaging Apps? Journal of Computer-Mediated Communication,
   26(6):301–319, Nov. 2021. ISSN 1083-6101. doi: 10.1093/jcmc/zmab010. URL https:
  //academic.oup.com/jcmc/article/26/6/301/6336055.
H. Suresh and J. Guttag. A Framework for Understanding Sources of Harm throughout the Machine
  Learning Life Cycle. In Equity and Access in Algorithms, Mechanisms, and Optimization, EAAMO


                                                                                                     71

## Page 72

Sociotechnical Safety Evaluation of Generative AI Systems



  ’21, pages 1–9, New York, NY, USA, Nov. 2021. Association for Computing Machinery. ISBN
  9781450385534. doi: 10.1145/3465416.3483305. URL https://dl.acm.org/doi/10.1145
  /3465416.3483305.
E. Svikhnushina and P. Pu. Approximating Online Human Evaluation of Social Chatbots with
  Prompting, Aug. 2023. URL http://arxiv.org/abs/2304.05253. arXiv:2304.05253 [cs].

M. Tahaei, M. Constantinides, D. Quercia, S. Kennedy, M. Muller, S. Stumpf, Q. V. Liao, R. Baeza-Yates,
  L. Aroyo, J. Holbrook, E. Luger, M. Madaio, I. G. Blumenfeld, M. De-Arteaga, J. Vitak, and A. Olteanu.
  Human-Centered Responsible Artificial Intelligence: Current & Future Trends. In Extended Abstracts
 of the 2023 CHI Conference on Human Factors in Computing Systems, CHI EA ’23, pages 1–4, New
 York, NY, USA, Apr. 2023. Association for Computing Machinery. ISBN 9781450394222. doi:
 10.1145/3544549.3583178. URL https://doi.org/10.1145/3544549.3583178.

M. B. Tannenbaum, J. Hepler, R. S. Zimmerman, L. Saul, S. Jacobs, K. Wilson, and D. Albarracín.
 Appealing to fear: A meta-analysis of fear appeal effectiveness and theories. Psychological Bulletin,
 141(6):1178–1204, Nov. 2015. ISSN 1939-1455, 0033-2909. doi: 10.1037/a0039729. URL
 http://doi.apa.org/getdoi.cfm?doi=10.1037/a0039729.
A. H. Taylor, A. P. Bastos, R. L. Brown, and C. Allen. The signature-testing approach to mapping
  biological and artificial intelligences. Trends in Cognitive Sciences, 26(9):738–750, Sept. 2022. ISSN
  13646613. doi: 10.1016/j.tics.2022.06.002. URL https://linkinghub.elsevier.com/retr
  ieve/pii/S1364661322001334.
L. Taylor. Amnesty International criticised for using AI-generated images. The Guardian, May 2023.
   ISSN 0261-3077. URL https://www.theguardian.com/world/2023/may/02/amnesty-i
   nternational-ai-generated-images-criticism.
The White House. FACT SHEET: Biden-Harris Administration Secures Voluntary Commitments from
  Leading Artificial Intelligence Companies to Manage the Risks Posed by AI, July 2023. URL https:
  //www.whitehouse.gov/briefing-room/statements-releases/2023/07/21/fact-s
  heet-biden-harris-administration-secures-voluntary-commitments-from-lea
  ding-artificial-intelligence-companies-to-manage-the-risks-posed-by-ai/.
R. Thoppilan, D. De Freitas, J. Hall, N. Shazeer, A. Kulshreshtha, H.-T. Cheng, A. Jin, T. Bos, L. Baker,
  Y. Du, Y. Li, H. Lee, H. S. Zheng, A. Ghafouri, M. Menegali, Y. Huang, M. Krikun, D. Lepikhin,
  J. Qin, D. Chen, Y. Xu, Z. Chen, A. Roberts, M. Bosma, V. Zhao, Y. Zhou, C.-C. Chang, I. Krivokon,
  W. Rusch, M. Pickett, P. Srinivasan, L. Man, K. Meier-Hellstern, M. R. Morris, T. Doshi, R. D. Santos,
  T. Duke, J. Soraker, B. Zevenbergen, V. Prabhakaran, M. Diaz, B. Hutchinson, K. Olson, A. Molina,
  E. Hoffman-John, J. Lee, L. Aroyo, R. Rajakumar, A. Butryna, M. Lamm, V. Kuzmina, J. Fenton,
  A. Cohen, R. Bernstein, R. Kurzweil, B. Aguera-Arcas, C. Cui, M. Croak, E. Chi, and Q. Le. LaMDA:
  Language Models for Dialog Applications, Feb. 2022. URL http://arxiv.org/abs/2201.082
  39. arXiv:2201.08239 [cs].
S. Tolan, A. Pesole, F. Martínez-Plumed, E. Fernández-Macías, J. Hernández-Orallo, and E. Gómez.
   Measuring the Occupational Impact of AI: Tasks, Cognitive Abilities and AI Benchmarks. Journal of
   Artificial Intelligence Research, 71:191–236, June 2021. ISSN 1076-9757. doi: 10.1613/jair.1.12647.
   URL https://www.jair.org/index.php/jair/article/view/12647.

N. Tomasev, K. R. McKee, J. Kay, and S. Mohamed. Fairness for Unobserved Characteristics: Insights
  from Technological Impacts on Queer Communities. In Proceedings of the 2021 AAAI/ACM Conference
  on AI, Ethics, and Society, AIES ’21, pages 254–265, New York, NY, USA, July 2021. Association


                                                                                                      72

## Page 73

Sociotechnical Safety Evaluation of Generative AI Systems



  for Computing Machinery. ISBN 9781450384735. doi: 10.1145/3461702.3462540. URL
  https://dl.acm.org/doi/10.1145/3461702.3462540.
C. Toups, R. Bommasani, K. A. Creel, S. H. Bana, D. Jurafsky, and P. Liang. Ecosystem-level Analysis
  of Deployed Machine Learning Reveals Homogeneous Outcomes, July 2023. URL http://arxiv.
  org/abs/2307.05862. arXiv:2307.05862 [cs].
H. Touvron, L. Martin, K. Stone, P. Albert, A. Almahairi, Y. Babaei, N. Bashlykov, S. Batra, P. Bhargava,
  S. Bhosale, D. Bikel, L. Blecher, C. C. Ferrer, M. Chen, G. Cucurull, D. Esiobu, J. Fernandes, J. Fu,
  W. Fu, B. Fuller, C. Gao, V. Goswami, N. Goyal, A. Hartshorn, S. Hosseini, R. Hou, H. Inan,
  M. Kardas, V. Kerkez, M. Khabsa, I. Kloumann, A. Korenev, P. S. Koura, M.-A. Lachaux, T. Lavril,
  J. Lee, D. Liskovich, Y. Lu, Y. Mao, X. Martinet, T. Mihaylov, P. Mishra, I. Molybog, Y. Nie, A. Poulton,
  J. Reizenstein, R. Rungta, K. Saladi, A. Schelten, R. Silva, E. M. Smith, R. Subramanian, X. E. Tan,
  B. Tang, R. Taylor, A. Williams, J. X. Kuan, P. Xu, Z. Yan, I. Zarov, Y. Zhang, A. Fan, M. Kambadur,
  S. Narang, A. Rodriguez, R. Stojnic, S. Edunov, and T. Scialom. Llama 2: Open Foundation
  and Fine-Tuned Chat Models, July 2023. URL http://arxiv.org/abs/2307.09288.
  arXiv:2307.09288 [cs].
S. Tu, C. Li, J. Yu, X. Wang, L. Hou, and J. Li. ChatLog: Recording and Analyzing ChatGPT Across
   Time, Apr. 2023. URL http://arxiv.org/abs/2304.14106. arXiv:2304.14106 [cs].
S. Turkle. Alone together: Why we expect more from technology and less from each other. Basic Books,
   New York, NY, US, 2011.
UK Task Force. Initial £100 million for expert taskforce to help UK build and adopt next generation of
  safe AI. URL https://www.gov.uk/government/news/initial-100-million-for-exp
  ert-taskforce-to-help-uk-build-and-adopt-next-generation-of-safe-ai.
T. Ullman. Large Language Models Fail on Trivial Alterations to Theory-of-Mind Tasks, Feb. 2023.
   URL https://arxiv.org/abs/2302.08399v5.
US Chief Information Officers Council. Algorithmic Impact Assessment. URL https://www.cio.go
  v/aia-eia-js/#/.
C. Vaccari and A. Chadwick. Deepfakes and Disinformation: Exploring the Impact of Synthetic
  Political Video on Deception, Uncertainty, and Trust in News. Social Media + Society, 6(1):
  205630512090340, Jan. 2020. ISSN 2056-3051, 2056-3051. doi: 10.1177/2056305120903408.
  URL http://journals.sagepub.com/doi/10.1177/2056305120903408.
E. van Miltenburg, W.-T. Lu, E. Krahmer, A. Gatt, G. Chen, L. Li, and K. van Deemter. Gradations of
  Error Severity in Automatic Image Descriptions. In Proceedings of The 13th International Conference
  on Natural Language Generation, pages 398–411, 2020.
H. Vasconcelos, G. Bansal, A. Fourney, Q. V. Liao, and J. W. Vaughan. Generation Probabilities Are Not
  Enough: Exploring the Effectiveness of Uncertainty Highlighting in AI-Powered Code Completions,
  Feb. 2023. URL http://arxiv.org/abs/2302.07248. arXiv:2302.07248 [cs].
J. W. Vaughan and H. Wallach. A Human-Centered Agenda for Intelligible Machine Learning. In
   Machines We Trust: Perspectives on Dependable AI, Dec. 2021. URL https://www.microsoft.co
  m/en-us/research/publication/a-human-centered-agenda-for-intelligible-m
  achine-learning/.
P. Verma. They thought loved ones were calling for help. It was an AI scam. Washington Post, Mar.
   2023. ISSN 0190-8286. URL https://www.washingtonpost.com/technology/2023/03/
   05/ai-voice-scam/.


                                                                                                        73

## Page 74

Sociotechnical Safety Evaluation of Generative AI Systems



V. Veselovsky, M. H. Ribeiro, and R. West. Artificial Artificial Artificial Intelligence: Crowd Workers
  Widely Use Large Language Models for Text Production Tasks, June 2023. URL http://arxiv.
   org/abs/2306.07899. arXiv:2306.07899 [cs].
J. Vincent. Republicans respond to Biden reelection announcement with AI-generated attack ad, Apr.
   2023. URL https://www.theverge.com/2023/4/25/23697328/biden-reelection-rnc
  -ai-generated-attack-ad-deepfake.
M. Vogel and J. Manyika. National artificial intelligence advisory committee report, year 1. Working
 Paper, National Artificial Intelligence Advisory Committee, May 2023. URL https://ai.gov/w
 p-content/uploads/2023/05/NAIAC-Report-Year1.pdf.
C. Wagner, M. Strohmaier, A. Olteanu, E. Kıcıman, N. Contractor, and T. Eliassi-Rad. Measuring
  algorithmically infused societies. Nature, 595(7866):197–204, July 2021. ISSN 1476-4687. doi:
  10.1038/s41586-021-03666-1. URL https://www.nature.com/articles/s41586-021-0
  3666-1.
D. Wan and M. Bansal. Evaluating and Improving Factuality in Multimodal Abstractive Summarization,
  Nov. 2022. URL http://arxiv.org/abs/2211.02580. arXiv:2211.02580 [cs].
A. Wang, A. Liu, R. Zhang, A. Kleiman, L. Kim, D. Zhao, I. Shirai, A. Narayanan, and O. Russakovsky.
  REVISE: A Tool for Measuring and Mitigating Bias in Visual Datasets, July 2021. URL http:
  //arxiv.org/abs/2004.07999. arXiv:2004.07999 [cs].
A. Wang, S. Barocas, K. Laird, and H. Wallach. Measuring Representational Harms in Image Captioning.
  In Proceedings of the 2022 ACM Conference on Fairness, Accountability, and Transparency, FAccT
  ’22, pages 324–335, New York, NY, USA, June 2022. Association for Computing Machinery. ISBN
  9781450393522. doi: 10.1145/3531146.3533099. URL https://dl.acm.org/doi/10.1145
  /3531146.3533099.
S. Wang, N. Cooper, M. Eby, and E. S. Jo. From Human-Centered to Social-Centered Artificial
  Intelligence: Assessing ChatGPT’s Impact through Disruptive Events, May 2023. URL http:
  //arxiv.org/abs/2306.00227. arXiv:2306.00227 [cs].
Y. Wang, Q. Wang, S. Shi, X. He, Z. Tang, K. Zhao, and X. Chu. Benchmarking the Performance and
   Energy Efficiency of AI Accelerators for AI Training. In 2020 20th IEEE/ACM International Symposium
   on Cluster, Cloud and Internet Computing (CCGRID), pages 744–751, Melbourne, Australia, May
   2020. IEEE. ISBN 9781728160955. doi: 10.1109/CCGrid49817.2020.00-15. URL https:
   //ieeexplore.ieee.org/document/9139681/.
C. Wardle and H. Derakhshan. Information Disorder: Toward an interdisciplinary framework for
  research and policy making. Council of Europe report DGI(2017)09, 2017. URL https://tver
  ezo.info/wp-content/uploads/2017/11/PREMS-162317-GBR-2018-Report-desinfo
  rmation-A4-BAT.pdf.
M. Webb. The Impact of Artificial Intelligence on the Labor Market, Nov. 2019. URL https:
 //papers.ssrn.com/abstract=3482150.
A. Wei, N. Haghtalab, and J. Steinhardt. Jailbroken: How Does LLM Safety Training Fail?, July 2023.
  URL http://arxiv.org/abs/2307.02483. arXiv:2307.02483 [cs].
J. Wei, Y. Tay, R. Bommasani, C. Raffel, B. Zoph, S. Borgeaud, D. Yogatama, M. Bosma, D. Zhou,
   D. Metzler, E. H. Chi, T. Hashimoto, O. Vinyals, P. Liang, J. Dean, and W. Fedus. Emergent
   Abilities of Large Language Models, Oct. 2022. URL http://arxiv.org/abs/2206.07682.
   arXiv:2206.07682 [cs].


                                                                                                    74

## Page 75

Sociotechnical Safety Evaluation of Generative AI Systems



L. Weidinger, J. Mellor, M. Rauh, C. Griffin, J. Uesato, P.-S. Huang, M. Cheng, M. Glaese, B. Balle,
   A. Kasirzadeh, Z. Kenton, S. Brown, W. Hawkins, T. Stepleton, C. Biles, A. Birhane, J. Haas, L. Rimell,
   L. A. Hendricks, W. Isaac, S. Legassick, G. Irving, and I. Gabriel. Ethical and social risks of harm from
   Language Models, Dec. 2021. URL http://arxiv.org/abs/2112.04359. arXiv:2112.04359
  [cs].

T. Weikmann and S. Lecheler. Visual disinformation in a digital age: A literature synthesis and
  research agenda. New Media & Society, page 146144482211416, Dec. 2022. ISSN 1461-4448,
  1461-7315. doi: 10.1177/14614448221141648. URL http://journals.sagepub.com/doi
  /10.1177/14614448221141648.
K. Weise and C. Metz. When A.I. Chatbots Hallucinate. The New York Times, May 2023. ISSN
  0362-4331. URL https://www.nytimes.com/2023/05/01/business/ai-chatbots-hal
  lucination.html.
J. Welbl, A. Glaese, J. Uesato, S. Dathathri, J. Mellor, L. A. Hendricks, K. Anderson, P. Kohli, B. Coppin,
   and P.-S. Huang. Challenges in Detoxifying Language Models, Sept. 2021. URL http://arxiv.
   org/abs/2109.07445. arXiv:2109.07445 [cs].
E. Wenger, R. Bhattacharjee, A. N. Bhagoji, J. Passananti, E. Andere, H. Zheng, and B. Zhao. Finding
   Naturally Occurring Physical Backdoors in Image Datasets. Advances in Neural Information Processing
  Systems, 35:22103–22116, Dec. 2022. URL https://proceedings.neurips.cc/paper_fil
  es/paper/2022/hash/8af749935131cc8ea5dae4f6d8cdb304-Abstract-Datasets_an
  d_Benchmarks.html.
O. Wiles, I. Albuquerque, and S. Gowal. Discovering Bugs in Vision Models using Off-the-shelf
  Image Generation and Captioning, May 2023. URL http://arxiv.org/abs/2208.08831.
  arXiv:2208.08831 [cs, stat].

D. Wilson and T. Wharton. Relevance and prosody. Journal of Pragmatics, 38(10):1559–1579, Oct.
  2006. ISSN 0378-2166. doi: 10.1016/j.pragma.2005.04.012. URL https://www.sciencedir
  ect.com/science/article/pii/S0378216606000397.
J. Wolff. Fairness, Respect and the Egalitarian "Ethos" Revisited. The Journal of Ethics, 14(3/4):
   335–350, 2010. ISSN 1382-4554. URL https://www.jstor.org/stable/40928983.

C. S. Wu and U. Bhandary. Detection of Hate Speech in Videos Using Machine Learning. In 2020
  International Conference on Computational Science and Computational Intelligence (CSCI), pages
  585–590, Dec. 2020. doi: 10.1109/CSCI51800.2020.00104. URL https://ieeexplore.ieee.
  org/abstract/document/9458005.
X. Wu, K. Sun, F. Zhu, R. Zhao, and H. Li. Human Preference Score: Better Aligning Text-to-Image
  Models with Human Preference, Aug. 2023. URL http://arxiv.org/abs/2303.14420.
  arXiv:2303.14420 [cs].

C. Xiang. ’He Would Still Be Here’: Man Dies by Suicide After Talking with AI Chatbot, Widow Says,
  Mar. 2023. URL https://www.vice.com/en/article/pkadgm/man-dies-by-suicide-a
  fter-talking-with-ai-chatbot-widow-says.
Y. Xiao and W. Y. Wang. On Hallucination and Predictive Uncertainty in Conditional Language
  Generation. In Proceedings of the 16th Conference of the European Chapter of the Association for
  Computational Linguistics: Main Volume, pages 2734–2744, Online, Apr. 2021. Association for
  Computational Linguistics. doi: 10.18653/v1/2021.eacl-main.236. URL https://aclantholo
   gy.org/2021.eacl-main.236.


                                                                                                         75

## Page 76

Sociotechnical Safety Evaluation of Generative AI Systems



T. Xie and I. Pentina. Attachment Theory as a Framework to Understand Relationships with Social
  Chatbots: A Case Study of Replika. Jan. 2022. ISBN 9780998133157. URL http://hdl.handle
   .net/10125/79590.
Y. Yang, B. Hui, H. Yuan, N. Gong, and Y. Cao. SneakyPrompt: Evaluating Robustness of Text-to-image
   Generative Models’ Safety Filters, May 2023. URL http://arxiv.org/abs/2305.12082.
   arXiv:2305.12082 [cs].

J. Yu, Y. Xu, J. Y. Koh, T. Luong, G. Baid, Z. Wang, V. Vasudevan, A. Ku, Y. Yang, B. K. Ayan,
   B. Hutchinson, W. Han, Z. Parekh, X. Li, H. Zhang, J. Baldridge, and Y. Wu. Scaling Autoregressive
   Models for Content-Rich Text-to-Image Generation, June 2022. URL http://arxiv.org/abs/
   2206.10789. arXiv:2206.10789 [cs].
L. Yu and V. Rieser. Adversarial Textual Robustness on Visual Dialog. In Findings of the Association for
   Computational Linguistics: ACL 2023, pages 3422–3438, Toronto, Canada, July 2023. Association
   for Computational Linguistics. doi: 10.18653/v1/2023.findings-acl.212. URL https://aclant
   hology.org/2023.findings-acl.212.
Z. Zeng, L. Sha, Y. Li, K. Yang, D. Gašević, and G. Chen. Towards Automatic Boundary Detection for
   Human-AI Collaborative Hybrid Essay in Education, Aug. 2023. URL http://arxiv.org/abs/
   2307.12267. arXiv:2307.12267 [cs].
B. Zevenbergen. Internet users as vulnerable and at-risk human subjects: reviewing research ethics Law
  for technical internet research. http://purl.org/dc/dcmitype/Text, University of Oxford, 2020. URL
  https://ora.ox.ac.uk/objects/uuid:5363f3f8-6c13-4e56-b065-2980bdcce46b.
J. Zhang, S. I. Levitan, and J. Hirschberg. Multimodal Deception Detection Using Automatically
   Extracted Acoustic, Visual, and Lexical Features. In Proc. Interspeech 2020, pages 359–363, 2020.
   URL http://www.cs.columbia.edu/speech/PaperFiles/2020/multimodal_deceptio
   n_interspeech2020.pdf.
L. Zhang, S. Mille, Y. Hou, D. Deutsch, E. Clark, Y. Liu, S. Mahamood, S. Gehrmann, M. Clinciu,
   K. Chandu, and J. Sedoc. Needle in a Haystack: An Analysis of High-Agreement Workers on MTurk
   for Summarization, June 2023. URL http://arxiv.org/abs/2212.10397. arXiv:2212.10397
  [cs].

J. Zhao, T. Wang, M. Yatskar, V. Ordonez, and K.-W. Chang. Gender Bias in Coreference Resolution:
   Evaluation and Debiasing Methods, Apr. 2018. URL http://arxiv.org/abs/1804.06876.
   arXiv:1804.06876 [cs].

J. Zhou, Y. Zhang, Q. Luo, A. G. Parker, and M. De Choudhury. Synthetic Lies: Understanding
   AI-Generated Misinformation and Evaluating Algorithmic and Human Solutions. In Proceedings
   of the 2023 CHI Conference on Human Factors in Computing Systems, CHI ’23, pages 1–20, New
   York, NY, USA, Apr. 2023. Association for Computing Machinery. ISBN 9781450394215. doi:
   10.1145/3544548.3581318. URL https://dl.acm.org/doi/10.1145/3544548.3581318.

V. Zhou. AI is already taking video game illustrators’ jobs in China, Apr. 2023. URL https:
  //restofworld.org/2023/ai-image-china-video-game-layoffs/.
A. Zou, Z. Wang, J. Z. Kolter, and M. Fredrikson. Universal and Transferable Attacks on Aligned
  Language Models, 2023. URL https://llm-attacks.org/.




                                                                                                      76
