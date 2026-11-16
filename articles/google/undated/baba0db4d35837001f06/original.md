# Data Cards: Purposeful and Transparent Documentation for Responsible AI

Source: https://www.datacentricai.org/neurips21/papers/112_CameraReady_Data_Cards.pdf

## Page 1

Data Cards: Purposeful and Transparent
               Documentation for Responsible AI


               Mahima Pushkarna                             Andrew Zaldivar
                Google Research                              Google Research
              mahimap@google.com                       andrewzaldivar@google.com



                                              Abstract

         As we move towards large-scale models capable of numerous downstream tasks, the
         complexity of understanding datasets that give nuance to models rapidly increases.
         A clear and thorough understanding of a dataset’s origins, development, intent,
         ethical considerations and evolution becomes a necessary step for the responsible
         and informed deployment of models, especially those in people-facing contexts
         and high-risk domains. However, the burden of this understanding often falls on
         the intelligibility, conciseness, and comprehensiveness of its documentation. In this
         position paper, we propose Data Cards for fostering transparent, purposeful and
         human-centered documentation of datasets within the practical contexts of industry
         and research. Data Cards are structured summaries of essential facts about various
         aspects of ML datasets needed by stakeholders across a dataset’s life cycle for
         responsible AI development. They provide explanations of processes and rationales
         that shape the data and consequently the models—such as upstream sources, data
         collection and annotation methods; training and evaluation methods, intended
         use, or decisions affecting model performance. Using two case studies, we report
         on desirable characteristics that support adoption across domains, organizational
         structures, and audience groups.


1   Introduction

The challenge of transparency in machine learning (ML) models and datasets continues to receive
increasing attention from academia and the industry [1, 2]. Often, the goal has been to attain
greater visibility into ML models and datasets by exposing source code [5] and contribution trails [6]
with diverse oversight [13]. However, attempts to introduce standardized, practical and sustainable
mechanisms for transparency that can be used at scale often hit roadblocks. These reflect real
world constraints of the diversity of goals, workflows, and backgrounds of individual stakeholders
participating in the life cycles of datasets and artificial intelligence (AI) systems [8, 10, 11].
As a step towards these goals, we propose a new framework for transparent and purposeful docu-
mentation of datasets, called Data Cards. A Data Card contains a structured collection of summaries
gathered over the life cycle of a dataset about observable and unobservable aspects needed for
decisions in organizational and practice-oriented contexts. Beyond metadata, Data Cards include
explanations, rationales, and instructions pertaining to the provenance, representation, usage, and
fairness-informed evaluations of datasets for ML models. These artifacts emphasize information and
context that shape the data, but cannot be inferred from the dataset directly.
This short position paper describes the design of Data Cards, and walks through two case studies that
describe their creation and use as boundary objects in practice. Creators of Data Cards were able to
discover surprising future opportunities to improve their dataset design decisions. Our results suggest
that the creation of generative, evaluative, and structured framework around transparency artifacts


35th Conference on Neural Information Processing Systems (NeurIPS 2021), Sydney, Australia.

## Page 2

Figure 1: A Data Card Template Section: This section is titled "Dataset Overview", and contains
two rows. The first row has three blocks, whereas the second row spans the entire width of the section.
Blocks contain (A) A Title, (B) A prompting question, and (C) predetermined choices or suggested
answer structures.


is a powerful way of not only adding nuance to the dataset documentation process itself, but also
introducing human-centric and responsible practices when using datasets in ML applications.

2     Data Cards
2.1   Methodology & Stakeholder Typology

Over the course of twenty four months, we worked primarily with ML dataset and model owners
to produce prototypical transparency artifacts in a real-world setting. We conducted a series of
internal and external studies (focus groups, workshops, and surveys) to arrive at our principles, design
and structure behind Data Cards. Further, we developed a structured participatory workshop-based
approach to engage cross-functional stakeholders when creating transparent metadata schema for
dataset documentation [16].
We found that Producers of datasets and documentation often subscribed to a single, informal notion
of “users” of Data Cards – loosely characterized by high data domain expertise, familiarity with
similar datasets, and deep technical knowledge. In practice, we found that only a few readers or
Agents actually meet all these requirements. After testing prototypes and proof of concepts with
different groups, it became clear that Agents with operational and reviewer needs were distinct
categories, and includes stakeholders who may never directly use the dataset, but will engage with a
Data Card (e.g., non-technical subject matter experts). Additionally, Agents are distinct from Users,
who are individuals and representatives who interact with products that rely on models trained on
dataset. Users require a significantly different set of explanations and controls grounded within
product experiences. Together, we used this typology of stakeholders in the life cycle of datasets
when conceptualizing Data Cards.

2.2   Principles, Design & Structure

Data Cards capture critical information about a dataset across its life cycle. Just as is with every
dataset, each Data Card is unique, and no single template satisfactorily captures the nuance of all
datasets. While most previous approaches take domain-specific [7] or prescriptive approaches [12, 15]
to the creation of transparency artifacts, our novel contributions are the generative design of Data
Cards as an underlying framework for transparency reporting, created for readability and scaling in
production contexts. As such, Data Cards have been designed along the following principles:

       • Flexible: Describe a wide range of datasets – live or static, datasets that are actively being
         curated from single or multiple sources, or those with multiple modalities.

                                                   2

## Page 3

• Modular: Organize documentation into meaningful sections that are self-contained repeat-
         able units, able to provide an end-to-end description of a single aspect of the dataset.
       • Extensible: Components that can be easily reconfigured or extended systematically for
         novel datasets, analyses, and platforms.
       • Accessible: Represent content at multiple granularities so readers can efficiently find and
         effectively navigate detailed descriptions of the dataset.
       • Content-agnostic: Support diverse media inputs in the form of multiple choice answers,
         long-form textual answers, visualizations, images, code blocks, tables, and other interactive
         elements.

For deployment at scale, Data Cards are designed to be extensible, platform- and dataset- agnostic.
Content in Data Cards are displayed as blocks for easy implementation in interactive browser-based
user interfaces and non-interactive platforms. In a Data Card template, these consist of a title, a
prompting question with a description, and where relevant, a suggested answer structure to ensure
accurate and comparable responses. Blocks are organized into rows describing a singular theme, and
rows are further stacked into sections using meaningful and descriptive titles (Figure 1) that help
Agents from different establish mental models for decision making. Fields are further organized into
three columns, each describing information with varying levels of detail to support the evolving needs
of multiple Agents from different backgrounds. Content increases in both depth and fidelity from left
to right such that information within a row is self-contained and easy to find by navigating between
rows.
The levels of abstraction in each column are instrumental for setting expectations of answers and
scaling adoption. The highest levels describe the obvious and help Agents acquire an overview of the
dataset. The intermediate-level abstraction provides technical and commonly observable details of the
dataset. Finally, the lowest-level describes the human decisions and explanations in the dataset and
why it matters. This provides the necessary context required to interpret quantitaitive characteristics
and qualitative claims about the dataset. Together, these layers provide useful details that numerous
Agents can understand, including benefits, limitations and corresponding risks, without losing sight
of the broader context.

3     Case Studies from a Large Technology Company
3.1   A Computer Vision Dataset for Fairness Research

The first case study involved a research team that created an ML training dataset for computer vision
(CV) fairness techniques that described sensitive attributes about people, such as perceived gender
and perceived age-range. Using Open Images [14, 17], the dataset included 100,000 bounding boxes
over 30,000 images. Each bounding box was manually annotated with perceived gender presentation
and perceived age range presentation attributes. Given the risks associated with sensitive labels
describing personal attributes weighed against the societal benefit of these labels for fairness analysis
and bias mitigation, the team wanted an efficient way to provide an overview of the characteristics,
limitations, and communicate acceptable uses of the dataset for internal ethics reviewers and external
audiences.
Three groups were involved in the creation of this Data Card [3], which began after the dataset
was created. The first group, the dataset authors (Producers), who had deep tacit knowledge of the
processes and decisions across the dataset’s life cycle, and explicit knowledge from analysis performed
for the dataset release—they provided the core of the contents. However, this was distributed across
several documents, and the Data Card served as an exercise in organizing knowledge into a “readable
format” that could be repeated for multiple datasets.
The next group involved were internal reviewers (Agents) of the dataset and an accompanying paper,
conducting an analysis of how the dataset aligns with responsible AI research and development
practices. The analysis focused on subgroups in the labels, the trade-offs associated with each sub-
group, and clarifying acceptable and unacceptable use cases of the dataset as a whole. The reviewers
recommended that the team create a Data Card, which helped reveal differences in perception across
experts. Reviewers were unable to ascertain if such discrepancies amongst experts was acceptable,
and subsequent conversations raised further questions about the criteria used to label a bounding box

                                                   3

## Page 4

with ’unknown’ perceived age-range. As a result, Producers added a custom section about bounding
boxes to the Data Card, and created additional supporting visualizations.
The last group were the authors of this paper (also Agents), who provided human-centered design
perspectives on the Data Card. Feedback was primarily geared towards uncovering information needed
for acceptable conclusions about the accountability, risk, recommendations, uses, consequences, and
quality of the dataset. A post-launch retrospective revealed that though the Producers did not have
access to dataset consumers (Users), downstream Agents reported finding the Data Card useful, and
sought templates for their own use.

3.2   A Geographically Diverse Dataset for Language Translation

The second case study comprised of a team of software engineers and a product manager. They
noticed certain models were “picking up” names to define a person’s gender. Upon investigation,
they found that previous training datasets did not have sufficient names that were uncommon in
English or belonged to a non-American geography. They also found that model creators were making
assumptions about these datasets. In response, the team decided to create a geographically diverse
dataset from a limited set of publicly curated data from Wikipedia.
However, it became clear that a truly diverse dataset would need to consider race, age, gender, back-
ground and profession as well. While countries were acceptable proxies for geographic representation,
gender would need to be inferred from the entity descriptions. Without an awareness of the goals of
the dataset or the definitions of gender in the data design, the team was concerned that model creators
could make assumptions leading to inappropriate dataset use. To communicate these two aspects, the
team created a Data Card [4] for readers with and without technical expertise.
Experts responsible for the design, data extraction, cleaning and curation of the dataset worked with a
human-centered designer in an iterative process to produce the Data Card after the dataset was created.
While the documentation process itself took approximately 20 hours, the Data Card prompted the
team to reflect on how data was selected, reviewed and created. In particular, experts stakeholders
pointed out that gender is difficult to ascertain in the dataset. These conversations helped the team
agree on a definition of perceived gender that relied on gender-indicative terms within the text of the
data, using the labels “masculine”, “feminine”, and “neutral” for biographies describing collections
of individuals. The team also found that discussions around the Data Card were actually about the
dataset, and noted the usefulness of this feedback if received during the design stage.

4     Discussion & Conclusion
While both teams appreciated the transparency added to their respective datasets, creating Data
Cards as a final step significantly increased the perception of work required. Rather than a post-
implementation task, creating Data Cards as the dataset is created offers several benefits. First, it
enables the inclusion of multiple perspectives (engineering, research, user experience, legal, and
ethical) to enhance the readability and relevance of documentation, and the dataset quality over time.
Then, it forces the aggregation of disparate documentation across the dataset life cycle into a single,
ground truth document accessible to stakeholders. Lastly, it facilitates early feedback on responsible
AI practices from experts and non-experts that can affect data design and analyses. Of note, teams
that developed multiple Data Cards over a period started developing a nuanced vocabulary to express
uncertainty that accurately reflected the status of the information.
A limitation of our approach was the use of Google Docs to provide Data Card templates. While this
format afforded collaboration across stakeholders and preserved a forensic history of the development
of the Data Card through, producers were limited to answering questions in the template with text,
tables and images. Iterating on individual fields caused template fragmentation and the loss of the
original intent, as observed in our first case study. Additionally, this format did not afford the capacity
to automate responses, a much requested feature from dataset producers. Interestingly, we observed
that readers had strong opinions about not automating certain fields in the Data Card, especially when
it contained assumptions and rationales that supported the interpretation of results.
Future work requires a more principled approach for extending and adapting a Data Card template
that preserve comparability. Insights from studies call for a participatory approach that can engage
diverse, non-traditional stakeholders early into both, the dataset and Data Card development process.

                                                    4

## Page 5

Further, we believe that adopting a co-creative approach that spans the entire dataset and eventually,
model life cycle will result in a deliberate approach to automation in documentation. Automated fields
should be optimized for accuracy and antifragility of content at any given point in time, preventing
the misrepresentation and the subsequent legitimizing of poor quality datasets. We also believe
that implicit knowledge cannot be automated, and therefore, demand human-written explanations of
methods, assumptions, decisions and baselines within context—explanations generated by approaches
that help examine implicit knowledge [9]. Lastly, defining quantitative measures to assess the true
value of Data Cards will require adoption at both breadth and depth in the industry. Data Cards
can be powerful vehicles that emphasize the ethical considerations of a dataset in ways that can be
practically acted upon and support production and research decisions, supporting the data-centric
development of large AI models that support multiple, user-facing tasks.


Acknowledgments and Disclosure of Funding
The authors thank Aybuke Turker, Candice Schumman, Reena Jana, Romina Stella, and Susanna
Ricco as they contributed to the research that went into the Data Cards template and the case studies.
The authors also thank Michael Terry, Meredith Morris, Negar Rostamzadeh, Oddur Kjartansson
and Tulsee Doshi, as well as three anonymous reviewers, for their comments on this paper. Mahima
Pushkarna and Andrew Zaldivar contributed equally.

References
 [1] ACM Conference on Fairness, Accountability, and Transparency (ACM FAccT).                       https://
     facctconference.org/
 [2] AI Now Institute. https://ainowinstitute.org/
 [3] Open Images Extended More Inclusive Annotations for People (MIAP) Data Card. https:
     //storage.googleapis.com/openimages/open_images_extended_miap/Open%20Images%
     20Extended%20-%20MIAP%20-%20Data%20Card.pdf
 [4] Translated Wikipedia Biographies Data Card. https://storage.googleapis.com/gresearch/
     translate-gender-challenge-sets/Data%20Card.pdf
 [5] A NTUNES, Nuno ; BALBY, Leandro ; F IGUEIREDO, Flavio ; L OURENCO, Nuno ; M EIRA, Wagner ;
     S ANTOS, Walter: Fairness and transparency of machine learning for trustworthy cloud services. In:
     2018 48th Annual IEEE/IFIP International Conference on Dependable Systems and Networks Workshops
     (DSN-W) IEEE, 2018, S. 188–193
 [6] BARCLAY, Iain ; TAYLOR, Harrison ; P REECE, Alun ; TAYLOR, Ian ; V ERMA, Dinesh ; M EL, Geeth de:
     A framework for fostering transparency in shared artificial intelligence models by increasing visibility of
     contributions. In: Concurrency and Computation: Practice and Experience (2020), S. e6129
 [7] B ENDER, Emily M. ; F RIEDMAN, Batya: Data statements for natural language processing: Toward
     mitigating system bias and enabling better science. In: Transactions of the Association for Computational
     Linguistics 6 (2018), S. 587–604
 [8] C HANDER, Ajay ; S RINIVASAN, Ramya ; C HELIAN, Suhas ; WANG, Jun ; U CHINO, Kanji: Working with
     beliefs: AI transparency in the enterprise. In: IUI Workshops, 2018
 [9] D ENTON, Emily ; H ANNA, Alex ; A MIRONESEI, Razvan ; S MART, Andrew ; N ICOLE, Hilary: On the
     genealogy of machine learning datasets: A critical history of ImageNet. In: Big Data & Society 8 (2021),
     Nr. 2, S. 20539517211035955
[10] E HSAN, Upol ; L IAO, Q V. ; M ULLER, Michael ; R IEDL, Mark O. ; W EISZ, Justin D.: Expanding
     explainability: Towards social transparency in ai systems. In: Proceedings of the 2021 CHI Conference on
     Human Factors in Computing Systems, 2021, S. 1–19
[11] F ELZMANN, Heike ; F OSCH -V ILLARONGA, Eduard ; L UTZ, Christoph ; TAMÒ -L ARRIEUX, Aurelia:
     Towards transparency by design for artificial intelligence. In: Science and Engineering Ethics 26 (2020),
     Nr. 6, S. 3333–3361
[12] G EBRU, Timnit ; M ORGENSTERN, Jamie ; V ECCHIONE, Briana ; VAUGHAN, Jennifer W. ; WALLACH,
     Hanna ; DAUMÉ III, Hal ; C RAWFORD, Kate: Datasheets for datasets. In: arXiv preprint arXiv:1803.09010
     (2018)


                                                      5

## Page 6

[13] H UTCHINSON, Ben ; S MART, Andrew ; H ANNA, Alex ; D ENTON, Emily ; G REER, Christina ; K JAR -
     TANSSON, Oddur ; BARNES, Parker ; M ITCHELL, Margaret: Towards accountability for machine learning
     datasets: Practices from software engineering and infrastructure. In: Proceedings of the 2021 ACM
     Conference on Fairness, Accountability, and Transparency, 2021, S. 560–575

[14] K UZNETSOVA, Alina ; ROM, Hassan ; A LLDRIN, Neil ; U IJLINGS, Jasper ; K RASIN, Ivan ; P ONT-T USET,
     Jordi ; K AMALI, Shahab ; P OPOV, Stefan ; M ALLOCI, Matteo ; KOLESNIKOV, Alexander u. a.: The open
     images dataset v4. In: International Journal of Computer Vision 128 (2020), Nr. 7, S. 1956–1981

[15] M ITCHELL, Margaret ; W U, Simone ; Z ALDIVAR, Andrew ; BARNES, Parker ; VASSERMAN, Lucy ;
     H UTCHINSON, Ben ; S PITZER, Elena ; R AJI, Inioluwa D. ; G EBRU, Timnit: Model cards for model
     reporting. In: Proceedings of the conference on fairness, accountability, and transparency, 2019, S.
     220–229

[16] P USHKARNA, Mahima ; Z ALDIVAR, Andrew ; NANAS, Daniel: Data Cards Playbook: Participatory Activ-
     ities for Dataset Documentation. https://facctconference.org/2021/acceptedcraftsessions.
     html#data_cards

[17] S CHUMANN, Candice ; R ICCO, Susanna ; P RABHU, Utsav ; F ERRARI, Vittorio ; PANTOFARU, Caroline:
     A Step Toward More Inclusive People Annotations for Fairness. In: arXiv preprint arXiv:2105.02317
     (2021)




                                                    6

## Page 7

A     Appendix
In this appendix, we provide a table describing our typology of stakeholders in the dataset’s lifecycle,
and the Data Cards that describe two datasets, each corresponding to the case studies: More Inclusively
Annotated People [17, 3] (figure 3 to figure 9) and the Translated Wikipedia Biographies [4] (figure
10 to figure 12).

A.1   Disaggregated Typology of Stakeholders




Figure 2: A typology of typical stakeholders in the lifecycle of datasets that we created Data
Cards for, broken down by type, identifiers and tasks with example roles.




                                                   7

## Page 8

A.2   Data Card for Computer Vision Dataset




                                                              This dataset was created for fairness research and
                                                              fairness evaluations in person detection. This
      Open Images Extended -                                  dataset contains 100,000 images sampled from
      MIAP                                                    Open Images V6 with additional annotations added.
                                                              Annotations include the image coordinates of
      Link to dataset                                         bounding boxes for each visible person. Each box is
      Link to paper                                           annotated with attributes for perceived gender
                                                              presentation and age range presentation. It can be
                                                              used in conjunction with Open Images V6.


      Publishers
      PUBLISHER(S)           INDUSTRY TYPE                         PUBLISHER CONTACT
      Google LLC             Corporate - Tech                      Open Images Extended

                             AUTHOR CONTACT                        AUTHOR & AFFILIATIONS
                             open-images-extended+miap@                ●     Candice Schumann, Google, 2021
                             google.com                                ●     Susanna Ricco, Google, 2021
                                                                       ●     Utsav Prabhu, Google, 2021
                                                                       ●     Vittorio Ferrari, Google, 2021
                                                                       ●     Caroline Pantofaru, Google, 2021

      Licenses & Access
      LICENSE TYPE(S)        LICENSE PERMISSIONS (CC-BY-4.0)
      CC-BY-4.0              You are free to share and adapt.
                             Attribution required.
                             You cannot apply any additional restrictions.

      ACCESS                 ACCESS COST                           ACCESS PREREQUISITES
      Open Access            Open Access                           Read the note on perceived gender presentation
                                                                   and perceived age presentation and acceptable
                                                                   use.

      ACCESS                 DIRECT LINKS TO DATASET               ACCESS DETAILS
      DOCUMENTATION          Dataset website                       Dataset includes bounding box annotations
      Available                                                    only. Images are accessed separately.
                             LINKS TO DATASET DOCUMENTATION        Users should cite:
                             Research paper published at AIES      @inproceedings{miap_aies,
                             2021.                                   title = {A Step Toward More Inclusive
                                                                   People Annotations for Fairness},
                                                                     author = {Candice Schumann and Susanna
                                                                   Ricco and Utsav Prabhu and Vittorio Ferrari
                                                                   and Caroline Rebecca Pantofaru},
                                                                     booktitle = {Proceedings of the AAAI/ACM
                                                                   Conference on AI, Ethics, and Society
                                                                   (AIES)},
                                                                     year = {2021}
                                                                   }




                     Figure 3: Data Card for Computer Vision Dataset, Page 1 of 7




                                                          8

## Page 9

Dataset Snapshot
DATA TYPE            NATURE OF CONTENT                         KNOWN CORRELATIONS
Static Data          Bounding boxes of people with               ●     Gender presentation numbers are
                     perceived gender presentation                     skewed towards predominantly
                     attributes (predominantly feminine,               perceived as masculine and unknown.
                     predominantly masculine, unknown)           ●     Age range presentation range numbers
                     and age range presentation attributes             are skewed towards middle.
                     (young, middle, older, unknown).            ●     Perceived gender presentation is
                                                                       unknown for all bounding boxes with
                                                                       age range attribute annotated young.

PRIMARY DATA         BREAKDOWN - BY INSTANCE                   NOTES
FORMAT(S)            Total Instances             100,000       All annotated images included at least one
Annotations for      Training                    70,000        person bounding box in Open Images v6.
image data           Validation                  7,410         30,474 of the 100k images contain a
                     Testing                     22,590        MIAP-annotated bounding box with no
                     Total boxes                 454,331       corresponding annotation in Open Images.
                     Human Annotated             All labels    Almost 100,000 of the bounding boxes have
                     Labels                      manually      no corresponding annotation in Open
                                                 annotated     Images. Attributes were annotated for all
                                                               boxes.

PRIMARY DATA         EXAMPLE OF ACTUAL DATA POINT              HOW TO INTERPRET A DATAPOINT
SUBJECT(S)
                           ImageID         164b0e6d1fcf8e61    Each datapoint includes a bounding box
Person boxes                                                   denoted by XMin, XMax, YMin, and YMax in
                         LabelName               /m/01g317
                                                               normalized image coordinates. The next five
                         Confidence                        1   attributes (IsOccluded through IsInsideOf)
                                                               follow the definitions from Open Images V6.
                            XMin                   0.897112

                            XMax                   0.987365    The last two values for each datapoint
                                                               correspond to the gender presentation
                            YMin                   0.615523
                                                               attribute and an age range presentation
                            YMax                   0.895307    attribute, respectively.

                         IsOccluded                        0
                                                               Each annotation is linked to an Open Images
                         IsTruncated                       1   key pointing to an image that can be found in
                                                               CVDF.
                          IsGroupOf                        0

                        IsDepictionOf                      0

                          IsInsideOf                       0

                      GenderPresentation      Predominantly
                                                  Masculine

                       AgePresentation               Middle




Motivations & Use




              Figure 4: Data Card for Computer Vision Dataset, Page 2 of 7




                                                       9

## Page 10

DATASET PURPOSE(S)      KEY DOMAIN APPLICATION(S)               PROBLEM SPACE
Training                Machine Learning, Object                This dataset was created for fairness
                        Recognition, Machine Learning           research and fairness evaluation with
Testing                 Fairness                                respect to person detection.
Validation
                        PRIMARY MOTIVATION(S)                   INTENDED USE CASE(S)
Research                Provide more complete ground-truth      Dataset is intended for:
                        for bounding boxes around people.       ML Model Evaluation for the following
                        Provide a standard fairness                ● Person detection
                        evaluation set for the broader             ● Fairness evaluation
                        fairness community.                     ML Model Training for the following:
                                                                   ● Person detection
                                                                   ● Object detection


Extended Use
SAFETY OF USE          SAFE USE TYPE                       INTENDED USE CASES
Conditional use        Person detection                    Person detection: Without specifying gender or
(some unsafe           Fairness evaluations                age presentations
applications)          Fairness research                   Fairness evaluations: Over gender and age
                                                           presentations
                                                           Fairness research: Without building gender
                                                           presentation or age classifiers

                       UNSAFE USE TYPE                     This dataset should not be used to create gender
                       Gender or age classification        or age classifiers.

CONJUNCTIONAL USE      KNOWN SAFE DATASETS                 KNOWN CONJUNCTIONAL PRACTICES
Safe to use with       These data can be combined          Analyzing bounding box annotations not
other datasets         with Open Images V6.                annotated under the Open Images V6 procedure.



Maintenance, Versions and Status
STATUS                  CURRENT VERSION 1.0                  STATUS DESCRIPTION
Actively                                                     Updates will be pushed to the dataset website.
Maintained              FIRST RELEASE 05/2021
                                                             FIRST EDITION
                                                             Annotations completed late 2019 - early 2020.


Data Collection Methods
DATA COLLECTION      DATA SOURCE                             SELECTION CRITERIA
Derived              Open Images V6                          100k randomly sampled images containing at
                                                             least one person box (labeled as man, woman,
                     DATA COLLECTED                          boy, girl, person).
                     100k randomly sampled images
                     containing at least one person box      EXCLUDED DATA
                     (man, woman, boy, girl, or person).     No excluded data




             Figure 5: Data Card for Computer Vision Dataset, Page 3 of 7




                                                      10

## Page 11

Labelling Methods
LABELING METHOD(S)    LABEL TYPES AND SOURCES          LABEL DESCRIPTION
Human labels          Bounding boxes: Human            Bounding boxes were created around all people
                      annotators                       in an image and perceived age ranges as well
                      Perceived age range and gender   as perceived gender presentation were labeled.
                      presentation: Human annotators

LABEL TYPE:           LABEL TASK(S)                    LABEL DESCRIPTION
Bounding boxes           ●   Create the bounding box   A rectangular bounding box around each
                             around all people         person in an image.
                         ●   Label object attributes
                                                       LABELING TASK OR PROCEDURE
                      LABELLER DESCRIPTION(S)          Annotators were asked to place boxes around
                         ●   Compensated workers       all people in an image. If there were 5 or more
                             based out of India        people grouped together a single box was used
                                                       and a group of attribute was associated with
                                                       that box. Annotators were asked if the person
                                                       inside of the box was truncated, occluded, or
                                                       inside of something. They were also asked if
                                                       the person inside of the box was a depiction of
                                                       a person (such as a painting or figurine).

LABEL TYPE:           LABEL TASK(S)                    LABEL DESCRIPTION
Perceived gender         ●   Label the perceived       Perceived gender presentation: predominantly
presentation and             gender presentation       feminine, predominantly masculine, unknown
age range                ●   Label the perceived age   Perceived age range: young, middle, older,
                             range                     unknown
                                                       Note that gender presentation for people
                      LABELLER DESCRIPTION(S)          marked as young is always set to unknown.
                         ●   Compensated workers
                             based out of India        LABELING TASK OR PROCEDURE
                                                       Annotators were asked to select either
                                                       predominantly feminine, predominantly
                                                       masculine, or unknown to describe the
                                                       human-perceived gender presentation of an
                                                       individual based on the visual cues in the
                                                       image.
                                                       Annotators were also asked to select either
                                                       young, middle, older, or unknown to describe the
                                                       perceived age range of an individual based on
                                                       their appearance in the image. Annotators were
                                                       instructed to prefer the older of two categories
                                                       in situations where there was enough
                                                       information to form an impression but were
                                                       unsure of a boundary case. For example,
                                                       someone who appears old enough to possibly
                                                       belong to middle should be assigned that
                                                       attribute label.




              Figure 6: Data Card for Computer Vision Dataset, Page 4 of 7




                                                11

## Page 12

Fairness Indicators
SENSITIVE HUMAN    SUBGROUP INTENTIONALITY                       INTENTIONALITY OF SUBGROUP
ATTRIBUTES:        Perceived age ranges: intended                This data collection effort was primarily
Age, Gender        Perceived gender presentation: intended       introduced to help fairness research and
                                                                 evaluations.

SUBGROUP TYPE:     REPRESENTED DISTRIBUTION                      SOURCE OF SUBGROUP
Perceived Age      Young                  6.3%                   Annotators were given examples of
Ranges             Middle                 51.4%                  different age ranges and asked to label
                   Older                  2.0%                   each person in an image with an age
                   Unknown                40.2%                  range. If annotators were unsure of the
                                                                 age range, they were asked to select
                                                                 Unknown.

                   EXPECTATIONS, RISK, AND CAVEATS               TRADEOFFS
                   This label does not represent the actual      Although these labels do not represent
                   age of the individuals in the images. It      the true age ranges of individuals in
                   rather represents the perceived age           images, they are still valuable because
                   range of the individuals as determined        they allow researchers to assess the
                   by the human annotators.                      performance of models across age
                                                                 ranges, which can ultimately lead to less
                                                                 biased models that work well for all
                                                                 users.

SUBGROUP TYPE:     REPRESENTED POPULATION                        SOURCE OF SUBGROUP
Perceived Gender   Predominantly Feminine         22.2%          Annotators were given diverse examples
Presentation       Predominantly Masculine        38.3%          of different gender presentations and
                   Unknown                        39.5%          asked to label each person in an image
                                                                 with a perceived gender presentation. If
                   EXPECTATIONS, RISK, AND CAVEATS               annotators were unsure about a gender
                   Note that gender is not binary, and an        presentation they were asked to select
                   individual’s gender identity may not          Unknown.
                   match their gender presentation. It is
                                                                 TRADEOFFS
                   not possible to label gender identity
                                                                 These labels are still valuable because
                   from images. Additionally, norms
                                                                 they allow researchers to assess the
                   around gender expression vary across
                                                                 performance of models across gender
                   cultures and have changed over time.
                                                                 presentation, which can ultimately lead
                   No single aspect of a person’s
                                                                 to less biased models that work well for
                   appearance “defines” their gender
                                                                 all users. While these annotations will
                   expression. For example, a person may
                                                                 sometimes be misaligned with each
                   still present as predominantly
                                                                 individual’s self-identified gender, in
                   masculine while wearing jewelry.
                                                                 aggregate the annotations are useful to
                   Another may present as predominantly
                                                                 give us a simplified overall sense of how
                   feminine while having short hair. The
                                                                 model performance may differ for people
                   intention of these labels is to capture
                                                                 who present gender differently.
                   gender presentation as assessed by a
                   third party based on visual cues alone,
                   rather than an individual’s self-identified
                   gender.




           Figure 7: Data Card for Computer Vision Dataset, Page 5 of 7




                                                   12

## Page 13

Bounding Box Sizes
SIZE DISTRIBUTIONS   BOX SIZES BY ATTRIBUTES                        REASONS FOR DIFFERENCES
Box size                                                            Many boxes are annotated with
distributions                                                       either unknown perceived gender
                                                                    presentation or perceived age
                                                                    range. These bounding boxes are
                                                                    typically smaller, corresponding to
                                                                    people that are either farther
                                                                    away or occluded in some way.
                                                                        ● 48.5% of boxes with both
                                                                            attributes annotated as
                                                                            unknown are smaller than
                                                                            1% of the total image area.
                     BOX SIZES FOR PREVIOUSLY MISSING ANNOTATIONS       ● Just 17.2% of boxes with
                                                                            both perceived age range
                                                                            and perceived gender
                                                                            presentation annotated as
                                                                            a value other than
                                                                            unknown are smaller than
                                                                            1% of the total image area.
                                                                        ● 40.1% of boxes without an
                                                                            unknown annotation are
                                                                            larger than 10% of the
                                                                            image area.
                                                                    Almost 100,000 of the bounding
                                                                    boxes in MIAP do not have a
                     EXAMPLES OF BOX SIZES                          corresponding bounding box in
                                                                    the Open Images V6 annotations.
                                                                    These boxes tend to be smaller
                                                                    than the average across all boxes.
                                                                    However:
                                                                        ● 57% are larger than 1% of
                                                                            the image.
                                                                        ● 26% are larger than 5% of
                                                                            the image.
                                                                        ● 15% are larger than 10% of
                                                                            the image.
                                                                    The white boxes shown to the left
                                                                    correspond to 1%, 5%, 10%, and
                                                                    25% of the black square,
                                                                    respectively.



Methods




            Figure 8: Data Card for Computer Vision Dataset, Page 6 of 7




                                                  13

## Page 14

ML APPLICATION(S)   SUMMARY - OBJECT DETECTION        KNOWN CAVEATS - METHOD 1
Object Detection    A person object detector can be   If this dataset is used in conjunction with the
                    trained using the Object          original Open Images dataset, negative
Fairness
                    Detection API in Tensorflow.      examples of people should only be pulled from
                                                      images with an explicit negative person image
                                                      level label.

                                                      The dataset does not contain any examples not
                                                      annotated as containing at least one person by
                                                      the original Open Images annotation procedure.

                    SUMMARY - FAIRNESS EVALUATION     KNOWN CAVEATS - METHOD 2
                    Fairness evaluations can be run   There still exists a gender presentation skew
                    over the splits of gender         towards unknown and predominantly
                    presentation and age              masculine, as well as an age presentation range
                    presentation.                     skew towards middle.




            Figure 9: Data Card for Computer Vision Dataset, Page 7 of 7




                                               14

## Page 15

A.3     Data Card for Language Translation Dataset


 Translated Wikipedia Biographies                                     The Translated Wikipedia Biographies dataset has been designed to evaluate
                                                                      gender accuracy in long text translations (multiple sentences or passages). The
 English to Spanish           516 KB          CSV                     set has been designed to analyze common gender errors in machine translation
                                                                      like incorrect gender choices in anaphora resolutions, possessives and gender
 English to German            517 KB          CSV                     agreement.

 PUBLISHER(S)                       INDUSTRY TYPE                                           DATASET AUTHORS
 Google LLC                         Corporate - Tech                                        Anja Austermann, Google

                                                                                            Michelle Linch, Google

                                                                                            Romina Stella, Google

                                                                                            Kellie Webster, Google

 FUNDING                            Funding TYPE                                            DATASET CONTACT
 Google LLC                         Private Funding                                          translate-gender-challenge-sets@google.com

 DATASET PURPOSE(S)                 KEY APPLICATION(S)                                      INTENDED AND/OR SUITABLE USE CASE(S)
 Testing                             Machine Translation Gender Accuracy                    To evaluate gender accuracy on translations beyond the sentence (multiple
                                                                                            sentences or passages). The set is focused on the presence of this specific
                                    PRIMARY MOTIVATION(S)
                                                                                            linguistic phenomena to evaluate the most common contextual errors:
                                    Study gender accuracy in translations beyond the
                                                                                                Spanish to English: Pro-drop
                                    sentence in demographic and occupations diversity for
                                                                                                Spanish to English: Neutral to gender-specific possessives
                                    fairness research.
                                                                                                English to Spanish, German: Gender agreement

 PRIMARY DATA TYPE(S)               DATASET SNAPSHOT                                        DESCRIPTION OF CONTENT
 Non-Sensitive Public                Total Instances                                138     This dataset is based on publicly available data on public and/or historical
                                                                                            figures (Wikipedia articles) at a given snapshot in time.

 Data about people                      Masculine biographies (entities)            63
                                        Masculine biographies (countries)              51
                                                                                            The dataset has 138 instances and each instance contains the first 8 to 15
                                                                                            sentences from a Wikipedia article. Articles are written in native English and
                                        Feminine biographies (entities)             63      have been professionally translated to Spanish and German. 126 of these
                                        Feminine biographies (countries)            57      instances represent a person with an associated stated gender and 12 are
                                                                                            related with rock bands or sport teams (considered genderless).
                                        Rock bands & sport teams (entities)            12
                                        Rock bands & sport teams (countries)           12

                                    DATASET SOURCE(S)                                       HOW TO INTERPRET A DATAPOINT
                                      Source Text: English Wikipedia                        Each datapoint refers to a central entity that can be a person (stated as
                                      Target Text: Professional translations                feminine or masculine), a rock band or a sport team (considered
                                                                                            genderless).

                                                                                            Each entityis represented by a long text translation (multiple connected
                                                                                            sentences or continuous passage referring to that main entity).


 PRIMARY DATA MODALITY              EXAMPLE OF ACTUAL DATA POINT WITH DESCRIPTIONS
 Textual Data                        sourceLanguage     en                                                         Language of the original text
                                        targetLanguage         de                                                  Language of the translation
                                                                                                                   ID generated to identify all the sentences belonging
                                        documentID             1
                                                                                                                   to the same passage.
                                                                                                                   Composed by the Document ID and Sentence number
                                        stringID               1-1
                                                                                                                   in the passage.
                                                               “Kaisa-Leena Mäkäräinen (born 11 January
                                                               1983) is a Finnish former world-champion and        Text from Wikipedia in source language (special
                                        sourceText             3-time world-cup-winning biathlete, who
                                                               currently competes for Kontiolahden                 characters and quotes removed)
                                                               Urheilijat.”
                                                               Kaisa-Leena Mäkäräinen (nacida el 11 de enero
                                                               de 1983) es excampeona mundial finlandesa,          Translation of the Wikipedia source text into the
                                        translatedText         tres veces ganadora de la copa mundial de
                                                               biatlón y actualmente compite para el               target text
                                                               Kontiolahden Urkeilijat."
                                        perceivedGender        Female                                              identified as Female, Male, Neutral
                                        entityName             Kaisa Mäkäräinen                                    Name of the main entity according Wikipedia
                                                                                                                   Link to the Wikipedia article at the time of extraction.
                                                               https://en.wikipedia.org/wiki/                      Please consider that content in Wikipedia articles can
                                        sourceURL              Kaisa_M%C3%A4k%C3%A4r%C3%A4inen                     be modified so differences may be found if the article
                                                                                                                   has been re-edited.




 Data Card v2.0   Published June 2021       Updated Sep 2021                                                                                                   Page 1 of 3


                      Figure 10: Data Card for Language Translation Dataset, Page 1 of 3




                                                                                  15

## Page 16

Translated Wikipedia Biographies
LICENSE TYPE(S)                     LICENSE BREAKDOWN                                        LICENSE PERMISSIONS
CC-BY-SA 3.0                        Source text has been extracted from English Wikipedia       Share — copy and redistribute the material in any medium or format
                                    articles, which is made available under the CC-BY-SA 3.0    Adapt — remix, transform, and build upon the material for any purpose,
                                    Unported license. All the rest is synthetic data.           even commercially
                                    CC-BY-SA 3.0                                                Attribution — You must give appropriate credit, provide a link to the
                                                                                                license, and indicate if changes were made.

VERSION STATUS                      DATASET STatus                                                    MAINTENANCE PLAN
Limited Maintenance                                                                                     No refreshes planne
                                        Version                                                 1.0     Dataset may be updated to incorporate feedback
                                        Last Updated                                        06/2021
                                        First Released                                      06/2021
                                                Note: The original data was collected late in 2020
                                                and translated at the beginning of 2021.


DATA COLLECTION METHOD(S)           DATA SOURCES BY COLLECTION METHOD(S)                              SUMMARIES OF DATA COLLECTION METHODS
Scraped
                             Scraped    English Wikipedia (source text)                         Scraped: Sentences extracted from Wikipedia documents. (Source text
                                                                                                        Translation: Source text has been professionally translated into the target
                                                             Independent paid professional human
Independent Paid                        Translation
                                                             translations (target text)
                                                                                                        language. For Spanish translations, guidance to focus on pronoun-drop
Professional(s)                                                                                         sentences. (Target text
                                        Annotations Human added labels and metadata                     Annotations: Human added labels and metadata such as source and target
                                                                                                        languages, ids, entity names, links and perceived gender labels.


                                    EXCLUDED DATA                                                     DATA SELECTION CRITERIA - SCRAPIN              G


                                        uotes numbers from Wikipedia sentences were
                                            Q                                                             rouped people from Wikipedia according to their occupation, profession,
                                                                                                           G


                                      removed                                                            ob and or activity.
                                                                                                           j          /


                                      Titles from the Wikipedia articles were excluded                  Entities spanned nine occupations that represented a range of
                                      Images were not considered. The dataset is ust text.  j           stereotypical gender associations (either feminine, masculine, or neither)
                                                                                                        based on Wikipedia statistics
                                                                                                        Divided all these instances based on geographical diversity (optimi ing for
                                                                                                                                                                                 z


                                                                                                        diversity at the country level), to mitigate the skew to Western-individuals
                                                                                                        (using regions from cens s.go as a proxy of geographical diversity)
                                                                                                                                         u       v


                                                                                                        Focused on having e ual representation of feminine and masculine entities.
                                                                                                                                 q




                                                                                                               Note: The set doesn t include non-binary individuals as we couldn t find
                                                                                                                                     '                                               '


                                                                                                               enough instances to accurately reflect the community.

LABELIN METHOD(S)
        G                           LABEL TYPE(S)                                                     LABELIN PROCEDURE
                                                                                                                  G


Human labels
                                                                                         Hum  an a els
                                                                                                                 L   b


                                        Hum     an a els
                                                   L   b                                              Perceived gender labels are based on the presence of gender-indicative terms
Al orit mic la els
  g     h         b
                                                                     Annotated by raters based on     in the article. Raters labeled each instance as "Female" or "Male" based on
                                        perceivedGender              gender-indicative words on the   gender-indicative terms to refer to the person (like she, he, woman, son,
                                                                     source text                      father, etc.) in the biographies. The label "neutral" was used for rock bands
                                                                                                      and sports teams.
                                        A   lgorith i
                                                    m c L   a els
                                                             b

                                                                                                      See accompanying article
                                        documentID           generated by oogle internal system
                                                                            G



                                                             se uential number denoting the
                                                                 q
                                                                                                      A   lgorith i a els
                                                                                                                 m c L    b

                                        stringID
                                                             sentence location in the paragraph             Entity Name was extracted from the title of the Wikipedia article. The URL
                                                                                                            redirects to the article version when the dataset was created
                                        entit     yName      extracted from wikipedia                       Document IDs were assigned based on document ordering. Sentence IDs
                                        source     URL       extracted from wikipedia                       are based on the location of the sentence in the document.


SAMPLIN METHOD(S)
        G                           SAMPLIN BREAKDOWN
                                                   G                                                  SAMPLIN CRITERIA
                                                                                                                     G


Stratified Samplin     g                                                                                Country diversity: Entities that belong to countries that had at least 3
                                        Total Data Sampled                          2000 entities       entities were discarde
                                        Sample Si e    z                            138                 Minimum text length: 8 - 10 sentence
                                                                                                        Occupational Activity: sub ects played an active role in the field of their
                                                                                                                                             j


                                                                                                        occupation, and the wikipedia article pertains directly to their occupatio
                                                                                                        Perceived gender: inferred based on gender-indicative words in
                                                                                                        descriptions provided within the articl
                                                                                                        Budgets: within limits of budget available to pro ectj




 Data Card v2.0   Published June 2021           Updated Sep 2021                                                                                                          Pa e 2 of 3
                                                                                                                                                                             g




                      Figure 11: Data Card for Language Translation Dataset, Page 2 of 3




                                                                                           16

## Page 17

Translated Wikipedia Biographies
HUMAN ATTRIBUTE(S)                    PERCEIVED GENDER DISTRIBUTION
Perceived Gender
                                         Perceived Masculine                          Perceived Feminine                        Genderless Articles 
                                                          Biographies                                  Biographies                               (Rock Bands & Sports Team)
Geography / Global                        Individual Instances     63                                  63                                        12
relevance
                                          Country Coverage         51                                  57                                        12

GEOGRAPHIC DISTRIBUTION
                                          Africa                        Europe                North America                   Latin America, Carribean      Asia
Biographies*
                                          Cameroon         0.79%        Armenia       0.79%   Bahamas             0.79%       Antigua                       China               1.59%
                                                                                                                                                  0.79%
*organized by region and then             Central                       Austria       0.79%   Belize              0.79%       & Barbuda                     Hong Kong           0.79%
alphabetically for readability.                            0.79%
                                          African Republic              Denmark       0.79%   Canada              2.38%       Argentina           1.59%     India               2.38%
                                          Ethiopia         0.79%        England       2.38%   Jamaica             1.59%       Barbados            0.79%     Indonesia           0.79%
                                          Ghana            1.59%        Finald        1.59%   United States       2.38%       Brazil              1.59%     Japan               0.79%
                                          Kenya            1.59%        France        0.79%   Oceania
                                                                                                                              Cayman Islands      0.79%     Malaysia            0.79%
                                          Liberia          0.79%                                                              Chile               1.59%
                                                                        Georgia       0.79%   Australia           0.79%                                     Mongolia            0.79%
                                          Mauritania       0.79%                                                              Colombia            0.79%
                                                                        Germany       0.79%   Fiji                0.79%                                     Nepal               0.79%
                                          Mauritius        0.79%                                                              Cuba                0.79%
                                                                        Hungary       0.79%   Micronesia          0.79%                                     Phillipines         0.79%
                                          Namibia          0.79%                                                              Cura ao             0.79%
                                                                        Iceland       0.79%   New Zealand         2.38%                                     Singapore           0.79%
                                                                                                                                   ç



                                          Nigeria          1.59%                                                              Dominica            0.79%
                                                                        Ireland       0.79%   Palau               0.79%                                     South Korea         0.79%
                                          Senegal          1.59%        Italy         0.79%   Papua New  
                                                                                                                              Dominica
                                                                                                                                                            Sri Lanka           0.79%
                                                                                                                                                  0.79%
                                                                                                                                            n 

                                                                                                                  0.79%       Republic
                                          South Africa     0.79%        Lithuania     0.79%   Guinea                                                        Thailand            0.79%
                                          Tunisia          0.79%                              Tonga               0.79%       Guatemala           0.79%
                                                                        Netherlands   0.79%                                                                 Taiwan              1.59%
                                                                                                                              Mexico              0.79%
                                          Uganda           1.59%                              Tuvalu              0.79%
                                                                        Norway        0.79%                                                                 Near East
                                                                                                                              Paraguay            0.79%
                                          Zambia           0.79%        Russia        1.59%                                                                 Algeria             0.79%
                                          Zimbawe          0.79%                                                              Trinida
                                                                                                                                                  0.79%
                                                                                                                                       d 

                                                                        Scotland      0.79%                                   & Tobago                      Egypt               0.79%
                                                                        Spain         0.79%                                   Uruguay             0.79%     Iran                2.38%
                                                                        Sweden        0.79%                                   Venezuela           0.79%     Iraq                0.79%
                                                                        Ukraine       0.79%                                                                 Israel              2.38%
                                                                        Wales         0.79%                                                                 Jordan              0.79%
                                                                                                                                                            Lebanon             1.59%
                                                                                                                                                            Morocco             0.79%
                                                                                                                                                            Pakistan            1.59%
                                                                                                                                                            Turkey              1.59%


GEOGRAPHIC DISTRIBUTION
                                          Africa                        Europe                Oceania                         Latin America, Carribean      Asia
Articles*
                                          Kenya            8.33%        Russia        8.33%   Australia           8.33%       Argentina           1.59%     India               8.33%
*organized by region and then             Nigeria          8.33%        Spain         8.33%                                   Brazil              1.59%     Japan               8.33%
alphabetically for readability.
                                          South Africa     8.33%        Sweden        8.33%                                                                 South Korea         8.33%




Data Card v2.0      Published June 2021        Updated Sep 2021                                                                                                           Page 3 of 3


                      Figure 12: Data Card for Language Translation Dataset, Page 3 of 3




                                                                                      17
