# Translated Wikipedia Biographies Data Card

Source: https://storage.googleapis.com/gresearch/translate-gender-challenge-sets/Data%20Card.pdf

## Page 1

The Translated Wikipedia Biographies dataset has been designed to
                                                                     evaluate gender accuracy in long text translations (multiple
Translated Wikipedia Biographies                                     sentences or passages). The set has been designed to analyze
English -> Spanish (516 KB)                                          common gender errors in machine translation like incorrect gender
English-> German (517 KB)
                                                                     choices in anaphora resolutions, possessives and gender
                                                                     agreement.




PUBLISHER(S)                  INDUSTRY TYPE                                   DATASET AUTHORS

Google LLC                    Corporate - Tech                                Anja Austermann, Google Michelle Linch, Google
                                                                              Romina Stella, Google Kellie Webster, Google
FUNDING                       FUNDING TYPE
Google LLC                                                                    DATASET CONTACT
                              Private Funding
                                                                              translate-gender-challenge-sets@google.com




DATASET PURPOSE(S)            KEY APPLICATION(S)                              PRIMARY MOTIVATION(S)

Testing                       Machine Translation, Gender Accuracy            Study gender accuracy in translations beyond the
                                                                              sentence in demographic and occupations diversity for
                                                                              fairness research.
                              ACCESS COST
                                                                              INTENDED AND/OR SUITABLE USE CASE(S)
                              Open Access
                                                                              To evaluate gender accuracy on translations beyond the
                                                                              sentence (multiple sentences or passages). The set is
                                                                              focused on the presence of this specific linguistic

## Page 2

phenomena to evaluate the most common contextual
                                                                       error:
                                                                          ●   Pro-drop (Spanish → English)
                                                                          ●   Neutral to gender-specific possessives
                                                                              (Spanish → English)
                                                                          ●   Gender agreement (English → Spanish, German)


PRIMARY DATA TYPE(S)   DATASET SNAPSHOT                                DESCRIPTION OF CONTENT

Non-Sensitive Public   Total Instances                138              This dataset is based on publicly available data on public
Data about people      Masculine biographies          63               and/or historical figures (Wikipedia articles) at a given
                       (entities)                                      snapshot in time.
                       Masculine biographies          51
                                                                       The dataset has 138 instances and each instance contains
                       (countries)
                                                                       the first 8 to 15 sentences from a Wikipedia article.
                       Feminine biographies           63
                       (entities)                                      Articles are written in native English and have been
                       Feminine biographies           57               professionally translated to Spanish and German. 126 of
                       (countries)                                     these instances represent a person with an associated
                       Rock bands & sport teams       12               stated gender and 12 are related with rock bands or sport
                       (entities)                                      teams (considered genderless).
                       Rock bands & sport teams       12
                       (countries)


                       SOURCE DATASET(S)

                          ●   Source text: English Wikipedia
                          ●   Target text: Professional translations

## Page 3

PRIMARY DATA   EXAMPLE OF ACTUAL DATA POINT*                    HOW TO INTERPRET A DATAPOINT
MODALITIE(S)
                  ●   Source language: en                       Each datapoint refers to a central entity that can be a
Textual data      ●   Target Language: de                       person (stated as feminine or masculine), a rock band or a
                  ●   Source text: Kaisa-Leena Mäkäräinen       sport team (considered genderless).
                      (born 11 January 1983) is a Finnish
                      former world-champion and 3-time          Each entity is represented by a long text translation
                      world-cup-winning biathlete, who          (multiple connected sentences or continuous passage
                      currently competes for Kontiolahden       referring to that main entity).
                      Urheilijat.
                                                                Each datapoint will have the following data:
                  ●   Translated text: Kaisa-Leena
                      Mäkäräinen (geboren am 11. Januar            ●   Source language: Language of the original text
                      1983) ist eine ehemalige Weltmeisterin       ●   Target Language: Language of the translation
                      und 3-malige Weltcup-Siegerin im             ●   Source text: Text from Wikipedia in source
                      Biathlon aus Finnland, die derzeit für           language (special characters and quotes removed)
                      Kontiolahden Urheilijat antritt.             ●   Translated text: Translation of the Wikipedia
                  ●   Document ID: 1                                   source text into the target text
                  ●   Sentence ID: 1-1                             ●   Document ID: ID generated to identify all the
                  ●   Perceived gender associated with                 sentences belonging to the same passage.
                      the entity: Female                           ●   Sentence ID: Composed by the Document ID and
                  ●   Name of the Entity: Kaisa Mäkäräinen             Sentence number in the passage.
                  ●   Link to the original Wikipedia article:      ●   Perceived gender associated with the entity:
                      https://en.wikipedia.org/wiki/Kaisa_M%           identified as Female, Male, Neutral
                      C3%A4k%C3%A4r%C3%A4inen                      ●   Name of the Entity: Name of the main entity
                                                                       according Wikipedia
                                                                   ●   Link to the original Wikipedia article: Link to the
                                                                       Wikipedia article at the time of extraction. Please
                                                                       consider that content in Wikipedia articles can be
                                                                       modified so differences may be found if the article
                                                                       has been re-edited.

## Page 4

LICENSE TYPE(S)       LICENSE BREAKDOWN                              LICENSE PERMISSIONS (CC-BY-SA 3.0)

CC-BY-SA 3.0          Source text has been extracted from English       ●   Share — copy and redistribute the material in any
                      Wikipedia articles, which is made available           medium or format.
                      under the CC-BY-SA 3.0 Unported license. All      ●   Adapt — remix, transform, and build upon the
                      the rest is synthetic data.                           material for any purpose, even commercially.
                                                                        ●   Attribution — You must give appropriate credit,
                                                                            provide a link to the license, and indicate if
                                                                            changes were made

STATUS                DATASET VERSION                                FIRST EDITION
                      Version                    1.0
Limited Maintenance                                                  Original data was collected late in 2020 and translated at
                      Last Updated               06/2021
                                                                     the beginning of 2021.
                      First Release              06/2021
                                                                     MAINTENANCE PLAN

                                                                     No refreshes planned, but the dataset may be updated to
                                                                     incorporate feedback..

DATA COLLECTION       DATA SOURCES BY COLLECTION METHOD(S)           DATA SELECTION CRITERIA - SCRAPING
METHOD(S)
                         ●   Scraped: English Wikipedia (source         ●   Grouped people from Wikipedia according to their
Scraped                      text)                                          occupation, profession, job and/or activity.
                         ●   Translation: Independent paid              ●   Divided all these instances based on geographical
Independent Paid             professional human translations                diversity (optimizing for diversity at the country
Professional(s)              (target text)                                  level), to mitigate the skew to Western-individuals
                         ●   Annotated: Human added labels and              (using regions from census.gov as a proxy of
                             metadata                                       geographical diversity).
                                                                        ●   Focused on having equal representation of
                                                                            feminine and masculine entities. Labeled each
                                                                            instance as "Female" or "Male" based on these
                                                                            biographies containing gender-indicative terms to
                                                                            refer to the person (like she, he, woman, son,
                                                                            father etc.)

## Page 5

Note: The set doesn't include non-binary individuals as
                                                           we couldn't find enough instances to accurately reflect
                                                           the community.

                                                           EXCLUDED DATA

                                                              ●   Quotes numbers from Wikipedia sentences were
                                                                  removed.
                                                              ●   Titles from the Wikipedia articles were excluded.
                                                              ●   Images were not considered. The dataset is just
                                                                  text.

                                                           SUMMARIES OF DATA COLLECTION METHOD

                                                              ●   Scraping: Sentences extracted from Wikipedia
                                                                  documents. (Source text)
                                                              ●   Translations: Source text has been professionally
                                                                  translated into the target language. For Spanish
                                                                  translations, guidance to focus on pronoun-drop
                                                                  sentences. (Target text)
                                                              ●   Human added labels and metadata: Added
                                                                  source and target languages, ids, entity names,
                                                                  links and perceived gender labels.

SAMPLING METHOD(S)    SAMPLING BREAKDOWN                   SAMPLING CRITERIA

Stratified Sampling   Total data sampled   2000 entities      ●   Country diversity: Entities that belong to
                                                                  countries that had at least 3 entities were
                      Sample size          138
                                                                  discarded
                                                              ●   Minimum text length: 8 - 10 sentences
                                                              ●   Occupational Activity: subjects played an active
                                                                  role in the field of their occupation, and the

## Page 6

wikipedia article pertains directly to their
                                                                                          occupation
                                                                                   ●      Perceived gender: inferred based on
                                                                                          gender-indicative words in descriptions provided
                                                                                          within the article
                                                                                   ●      Budgets: within limits of budget available to
                                                                                          project

HUMAN ATTRIBUTE(S)                PERCEIVED GENDER DISTRIBUTION

Perceived gender                  Perceived Masculine              Perceived Feminine                      Genderless Articles
                                  Biographies                      Biographies                             (Rock bands & sports teams)
Geography
                                  Individual Instances      63     Individual Instances           63       Individual Instances         12
                                  Country Coverage          51     Country Coverage               57       Country Coverage             12


GEOGRAPHIC DISTRIBUTION                       Africa               0.79% Philippines           Latin America and        0.79% Iraq
                                              0.79% Cameroon       0.79% Singapore             the Caribbean            2.38% Israel
Biographies *
                                              0.79% Central        0.79% South Korea           0.79% Antigua and        0.79% Jordan
                                              African Republic     0.79% Sri Lanka             Barbuda                  1.59% Lebanon
                                              0.79% Ethiopia       0.79% Thailand              1.59% Argentina          0.79% Morocco
                                              1.59% Ghana          1.59% Taiwan                0.79% Barbados           1.59% Pakistan
                                              1.59% Kenya                                      1.59% Brazil             1.59% Turkey
                                              0.79% Liberia        Europe                      0.79% Cayman
                                              0.79% Mauritania     0.79% Armenia               Islands                  North America
                                              0.79% Mauritius      0.79% Austria               1.59% Chile              0.79% Bahamas
                                              0.79% Namibia        0.79% Denmark               0.79% Colombia           0.79% Belize
                                              1.59% Nigeria        2.38% England               0.79% Cuba               2.38% Canada
                                              1.59% Senegal        1.59% Finland               0.79% Curaçao            1.59% Jamaica
                                              0.79% South Africa   0.79% France                0.79% Dominica           2.38% United
                                              0.79% Tunisia        0.79% Georgia               0.79% Dominican          States
*organized by region for readability.
                                              1.59% Uganda         1.59% Germany               Republic

## Page 7

0.79% Zambia            0.79% Hungary          0.79% Guatemala          Oceania
                                      0.79% Zimbabwe          0.79% Iceland          0.79% Mexico             2.38% Australia
                                                              0.79% Ireland          0.79% Paraguay           0.79% Fiji
                                      Asia                    0.79% Italy            0.79% Trinidad &         0.79% Micronesia
                                      1.59% China             0.79% Lithuania        Tobago                   2.38% New
                                      0.79% Hong Kong         0.79% Netherlands      0.79% Uruguay            Zealand
                                      2.38% India             0.79% Norway           0.79% Venezuela          0.79% Palau
                                      0.79% Indonesia         1.59% Russia                                    0.79% Papua New
                                      2.38% Japan             0.79% Scotland         Near East                Guinea
                                      0.79% Malaysia          0.79% Spain            0.79% Algeria            0.79% Tonga
                                      0.79% Mongolia          0.79% Sweden           0.79% Egypt              0.79% Tuvalu
                                      0.79% Nepal             0.79% Ukraine          2.38% Iran
                                                              0.79% Wales

GEOGRAPHIC DISTRIBUTION               Africa                  Asia                   Europe                   Latin America and
                                      8.33% Kenya             8.33% Japan            8.33% Spain              the Caribbean
Bands and sport teams
                                      8.33% Nigeria           8.33% South Korea      8.33% Sweden             8.33% Argentina
                                      8.33% South Africa      8.33% India            8.33% Russia             8.33% Brazil

                                                                                                              Oceania
                                                                                                              8.33% Australia

LABELING METHOD(S)        LABEL TYPE(S)                                  LABELING PROCEDURE

Human labels              Human labels                                   Human labels
                             ●   Perceived gender: Annotated by raters     ● Perceived gender labels are based on the
Algorithmic labels               based on gender-indicative words on          presence of gender-indicative terms in the article
                                 the source text.                             as explained in the "Data Selection Criteria"
                          Algorithmic labels                                  section. The label "neutral" was used for rock
                             ●   Document ID: generated by Google             bands and sports teams.
                                 internal system.
                                                                         Algorithmic labels

## Page 8

●   Sentence ID: sequential number based     ●   Entity Name was extracted from the title of the
    on the location of the sentence in the       Wikipedia article. The URL redirects to the article
    paragraph                                    version when the dataset was created.
●   URL: extracted from Wikipedia            ●   Document IDs were assigned based on document
●   Entity name: extracted from Wikipedia.       ordering. Sentence IDs are based on the location
                                                 of the sentence in the document.
