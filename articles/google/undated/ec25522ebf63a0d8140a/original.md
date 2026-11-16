# Open Images Extended - MIAP Data Card

Source: https://storage.googleapis.com/openimages/open_images_extended_miap/Open%20Images%20Extended%20-%20MIAP%20-%20Data%20Card.pdf

## Page 1

This dataset was created for fairness research and
                                                   fairness evaluations in person detection. This
Open Images Extended -                             dataset contains 100,000 images sampled from
MIAP                                               Open Images V6 with additional annotations added.
                                                   Annotations include the image coordinates of
Link to dataset                                    bounding boxes for each visible person. Each box is
Link to paper                                      annotated with attributes for perceived gender
                                                   presentation and age range presentation. It can be
                                                   used in conjunction with Open Images V6.


Publishers
PUBLISHER(S)        INDUSTRY TYPE                        PUBLISHER CONTACT
Google LLC          Corporate - Tech                     Open Images Extended

                    AUTHOR CONTACT                       AUTHOR & AFFILIATIONS
                    open-images-extended+miap@               ●      Candice Schumann, Google, 2021
                    google.com                               ●      Susanna Ricco, Google, 2021
                                                             ●      Utsav Prabhu, Google, 2021
                                                             ●      Vittorio Ferrari, Google, 2021
                                                             ●      Caroline Pantofaru, Google, 2021

Licenses & Access
LICENSE TYPE(S)     LICENSE PERMISSIONS (CC-BY-4.0)
CC-BY-4.0           You are free to share and adapt.
                    Attribution required.
                    You cannot apply any additional restrictions.

ACCESS              ACCESS COST                          ACCESS PREREQUISITES
Open Access         Open Access                          Read the note on perceived gender presentation
                                                         and perceived age presentation and acceptable
                                                         use.

ACCESS              DIRECT LINKS TO DATASET              ACCESS DETAILS
DOCUMENTATION       Dataset website                      Dataset includes bounding box annotations
Available                                                only. Images are accessed separately.
                    LINKS TO DATASET DOCUMENTATION       Users should cite:
                    Research paper published at AIES     @inproceedings{miap_aies,
                    2021.                                  title = {A Step Toward More Inclusive
                                                         People Annotations for Fairness},
                                                           author = {Candice Schumann and Susanna
                                                         Ricco and Utsav Prabhu and Vittorio Ferrari
                                                         and Caroline Rebecca Pantofaru},
                                                           booktitle = {Proceedings of the AAAI/ACM
                                                         Conference on AI, Ethics, and Society
                                                         (AIES)},
                                                           year = {2021}
                                                         }

## Page 2

Dataset Snapshot
DATA TYPE          NATURE OF CONTENT                        KNOWN CORRELATIONS
Static Data        Bounding boxes of people with              ●     Gender presentation numbers are
                   perceived gender presentation                    skewed towards predominantly
                   attributes (predominantly feminine,              perceived as masculine and unknown.
                   predominantly masculine, unknown)          ●     Age range presentation range numbers
                   and age range presentation attributes            are skewed towards middle.
                   (young, middle, older, unknown).           ●     Perceived gender presentation is
                                                                    unknown for all bounding boxes with
                                                                    age range attribute annotated young.

PRIMARY DATA       BREAKDOWN - BY INSTANCE                  NOTES
FORMAT(S)          Total Instances             100,000      All annotated images included at least one
Annotations for    Training                    70,000       person bounding box in Open Images v6.
image data         Validation                  7,410        30,474 of the 100k images contain a
                   Testing                     22,590       MIAP-annotated bounding box with no
                   Total boxes                 454,331      corresponding annotation in Open Images.
                   Human Annotated             All labels   Almost 100,000 of the bounding boxes have
                   Labels                      manually     no corresponding annotation in Open
                                               annotated    Images. Attributes were annotated for all
                                                            boxes.

PRIMARY DATA       EXAMPLE OF ACTUAL DATA POINT             HOW TO INTERPRET A DATAPOINT
SUBJECT(S)                                                  Each datapoint includes a bounding box
                         ImageID         164b0e6d1fcf8e61
Person boxes                                                denoted by XMin, XMax, YMin, and YMax in
                       LabelName               /m/01g317
                                                            normalized image coordinates. The next five
                       Confidence                      1    attributes (IsOccluded through IsInsideOf)
                                                            follow the definitions from Open Images V6.
                          XMin                   0.897112

                          XMax                   0.987365   The last two values for each datapoint
                                                            correspond to the gender presentation
                          YMin                   0.615523
                                                            attribute and an age range presentation
                          YMax                   0.895307   attribute, respectively.

                       IsOccluded                      0
                                                            Each annotation is linked to an Open Images
                       IsTruncated                     1    key pointing to an image that can be found in
                                                            CVDF.
                        IsGroupOf                      0

                      IsDepictionOf                    0

                        IsInsideOf                     0

                    GenderPresentation      Predominantly
                                                Masculine

                     AgePresentation               Middle

## Page 3

Motivations & Use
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

## Page 4

Labelling Methods
LABELING METHOD(S)   LABEL TYPES AND SOURCES          LABEL DESCRIPTION
Human labels         Bounding boxes: Human            Bounding boxes were created around all people
                     annotators                       in an image and perceived age ranges as well
                     Perceived age range and gender   as perceived gender presentation were labeled.
                     presentation: Human annotators

LABEL TYPE:          LABEL TASK(S)                    LABEL DESCRIPTION
Bounding boxes          ●   Create the bounding box   A rectangular bounding box around each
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

LABEL TYPE:          LABEL TASK(S)                    LABEL DESCRIPTION
Perceived gender        ●   Label the perceived       Perceived gender presentation: predominantly
presentation and            gender presentation       feminine, predominantly masculine, unknown
age range               ●   Label the perceived age   Perceived age range: young, middle, older,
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

## Page 5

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

## Page 6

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

## Page 7

Methods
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
